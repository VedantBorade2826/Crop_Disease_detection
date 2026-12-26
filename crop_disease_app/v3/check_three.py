"""Evaluate a completed three-class run on its filtered reconstructed test subset."""
import argparse
import csv
import json
from pathlib import Path

from .train import CLASSES, MANIFEST, ROOT, Leaves, digest, keras, torch


@torch.no_grad()
def check(run):
    labels = json.loads((run/"class_names.json").read_text())
    config = json.loads((run/"config.json").read_text())
    assert labels == CLASSES and config["manifest_sha256"] == digest(MANIFEST)
    model_path = run/"custom_cnn_v3_best.keras"
    model = keras.models.load_model(model_path, compile=False).to("cuda")
    assert model.output_shape[-1]==3
    with (run/"split.csv").open() as f:
        used = {row["sha256"] for row in csv.DictReader(f)}
    samples = []
    with MANIFEST.open() as f:
        for row in csv.DictReader(f):
            path=Path(row["path"])
            split, cls, _ = path.parts
            if split=="test" and cls in labels:
                assert row["sha256"] not in used
                samples.append((ROOT/path,row["sha256"],labels.index(cls)))
    assert len(samples)==123
    counts = torch.zeros((3,3),dtype=torch.long)
    for x,y in torch.utils.data.DataLoader(Leaves(samples),batch_size=32):
        scores=model(x.to("cuda",dtype=torch.float32),training=False)
        assert torch.isfinite(scores).all()
        for actual,pred in zip(y,scores.argmax(-1).cpu()):
            counts[actual,pred]+=1
    with (run/"history.csv").open() as f:
        history=list(csv.DictReader(f))
    result=dict(labels=labels,epochs=len(history),best=min(history,key=lambda r:float(r["val_loss"])),
                model_sha256=digest(model_path),confusion_true_by_predicted=counts.tolist(),
                correct=int(counts.trace()),total=int(counts.sum()),
                limitation="Reconstructed split. Original V2 training membership unknown.")
    (run/"test_metrics.json").write_text(json.dumps(result,indent=2))
    print(result)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("run",type=Path)
    check(parser.parse_args().run)
