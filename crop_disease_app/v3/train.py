"""Fine-tune V3 in an isolated run. Launch from the project root with python -m v3.train."""
import csv
import io
import json
import os
from datetime import datetime
from pathlib import Path
from time import monotonic, sleep
import argparse

from gpu_predict import BACKEND, ROOT, keras, torch
CLASSES = ["Apple___Cedar_apple_rust", "Potato___healthy", "Tomato___Tomato_mosaic_virus"]
from .audit import digest
from PIL import Image
import numpy as np
import hashlib

V3 = ROOT / "v3"
MANIFEST = V3 / "results/v3_manifest.csv"
LABELS = BACKEND / "custom_cnn_v2_class_names.json"
BASE = BACKEND / "custom_cnn_v2_best.keras"


class Leaves(torch.utils.data.Dataset):
    def __init__(self, rows):
        self.rows = rows

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, i):
        path, key, label = self.rows[i]
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != key:
            raise ValueError(f"Changed image: {path}")
        with Image.open(io.BytesIO(data)) as im:
            x = np.array(im.convert("RGB").resize((224,224), Image.Resampling.BILINEAR))
        return torch.from_numpy(x), label


def atomic_save(model, dest):
    tmp = dest.with_suffix(".tmp.keras")
    model.save(tmp)
    for attempt in range(60):
        try:
            os.replace(tmp, dest)
            return
        except PermissionError:
            if attempt == 59:
                raise
            sleep(1)


def three_class_model(original):
    base = keras.models.load_model(BASE, compile=False)
    indices = [original.index(label) for label in CLASSES]
    kernel, bias = base.layers[-1].get_weights()
    base.pop()
    head = keras.layers.Dense(3, activation="softmax", name="three_class_output")
    base.add(head)
    head.set_weights([kernel[:,indices],bias[indices]])
    conv = [layer for layer in base.layers if isinstance(layer,keras.layers.Conv2D)]
    for layer in base.layers:
        layer.trainable = layer in conv[-2:] or isinstance(layer,keras.layers.Dense)
    base.name = "cnn_v3_three"
    base.to("cuda")
    base.compile(optimizer=keras.optimizers.Adam(learning_rate=1e-5),
                 loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    assert base.output_shape[-1] == 3
    return base


def main():
    keras.utils.set_random_seed(42)
    parser=argparse.ArgumentParser()
    parser.add_argument("--resume")
    resume=parser.parse_args().resume
    if resume and (not resume.startswith("run_") or Path(resume).name != resume):
        parser.error("Pass the run folder name only")
    run = V3 / "checkpoints" / "three_class" / (resume or datetime.now().strftime("run_%Y%m%d_%H%M%S"))
    if not resume: run.mkdir(parents=True)
    print("Run", run, "GPU", torch.cuda.get_device_name(0))
    original = json.loads(LABELS.read_text())
    labels = CLASSES
    splits = {"train": [], "val": []}
    seen = set()
    with MANIFEST.open(newline="") as f:
        for row in csv.DictReader(f):
            path = Path(row["path"])
            key = row["sha256"]
            if key in seen:
                raise ValueError("Duplicate manifest entry")
            seen.add(key)
            split, cls, _ = path.parts
            if split in splits and cls in labels:
                splits[split].append((ROOT / path, key, labels.index(cls)))
    counts = {k:len(v) for k,v in splits.items()}
    if counts != {"train":559, "val":118} or len(labels)!=3:
        raise ValueError(counts)
    with (V3/"field_review/manifest.csv").open(encoding="utf-8-sig") as f:
        if any(row["sha256"] in seen for row in csv.DictReader(f)):
            raise ValueError("Field image overlap")
    print(counts)
    config = dict(counts=counts, labels=labels, seed=42, batch_size=16, epochs=30,
                  patience=5, learning_rate=1e-5, base_sha256=digest(BASE),
                  manifest_sha256=digest(MANIFEST), field_training=False)
    history=[]
    if resume:
        if json.loads((run/"config.json").read_text())!=config:
            raise ValueError("Configuration mismatch")
        with (run/"history.csv").open() as f:
            history=list(csv.DictReader(f))
        model=keras.models.load_model(run/"latest.keras").to("cuda")
        if model.output_shape[-1]!=3 or int(model.optimizer.iterations.value.item())!=len(history)*35:
            raise ValueError("Checkpoint does not match history")
        if float(history[-1]["val_loss"])==min(float(r["val_loss"]) for r in history):
            atomic_save(model,run/"custom_cnn_v3_best.keras")
        keras.utils.set_random_seed(42+len(history))
    else:
        (run/"config.json").write_text(json.dumps(config,indent=2))
        (run/"class_names.json").write_text(json.dumps(labels,indent=2))
        with (run/"split.csv").open("w",newline="") as f:
            writer=csv.writer(f)
            writer.writerow(["path","sha256","index"])
            for samples in splits.values():
                for path,key,label in samples:
                    writer.writerow([path.relative_to(ROOT).as_posix(),key,label])
        model = three_class_model(original)
    print(labels,model.output_shape)
    loaders = {k:torch.utils.data.DataLoader(Leaves(v),batch_size=16 if k=="train" else 32,
                   shuffle=k=="train",num_workers=0) for k,v in splits.items()}
    best, stale, step = float("inf"), 0, 0
    initial = model.trainable_weights[-1].value.detach().clone()
    if history:
        losses=[float(r["val_loss"]) for r in history]
        best=min(losses)
        stale=len(losses)-1-losses.index(best)
        step=len(losses)*35
    with (run/"history.csv").open("a",newline="") as f:
        log=csv.writer(f)
        if not history: log.writerow(["epoch","loss","accuracy","val_loss","val_accuracy"])
        for epoch in range(len(history)+1,31):
            start = monotonic()
            results=[]
            for phase, loader in loaders.items():
                sums=np.zeros(2)
                model.reset_metrics()
                for i,(x,y) in enumerate(loader,1):
                    model.reset_metrics()
                    x=x.to("cuda",dtype=torch.float32)
                    y=y.to("cuda")
                    if phase=="train":
                        # V2 already includes geometric augmentation, contrast and rescaling.
                        gain=torch.empty((len(x),1,1,1),device="cuda").uniform_(0.75,1.25)
                        x=(x*gain).clamp_(0,255)
                        if step%5==3:
                            x=torch.nn.functional.avg_pool2d(x.permute(0,3,1,2),3,1,1,
                                count_include_pad=False).permute(0,2,3,1)
                        metrics=model.train_on_batch(x,y,return_dict=True)
                        step+=1
                        if step==1:
                            if torch.equal(initial,model.trainable_weights[-1].value):
                                raise RuntimeError("No weight update")
                            print("Confirmed first CUDA weight update",metrics)
                        if step==10 or step%500==0:
                            atomic_save(model,run/"progress.keras")
                    else:
                        metrics=model.test_on_batch(x,y,return_dict=True)
                    if not np.isfinite(metrics["loss"]):
                        raise ValueError("Nonfinite loss")
                    sums+=len(y)*np.array([float(metrics["loss"]),float(metrics["accuracy"])])
                    if i in (1,10,50) or i%100==0 or i==len(loader):
                        print(epoch,phase,i,"/",len(loader),metrics,round(monotonic()-start,1),"s")
                results.extend((sums/len(loader.dataset)).tolist())
            print("Epoch",epoch,results)
            log.writerow([epoch,*results])
            f.flush()
            atomic_save(model,run/"latest.keras")
            if results[2] < best:
                best,stale=results[2],0
                atomic_save(model,run/"custom_cnn_v3_best.keras")
            else:
                stale+=1
            if stale>=5:
                break
    if digest(BASE)!=config["base_sha256"]:
        raise RuntimeError("V2 changed externally")
    print("Finished",epoch,"best validation loss",best)


if __name__=="__main__":
    main()
