"""Run from project root with python -m v3.evaluate."""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from gpu_predict import BACKEND, ROOT, SAMPLE, CropDiseasePredictor, torch
from PIL import Image
import numpy as np
from .audit import OUT, digest


def read_image(path):
    with Image.open(path) as image:
        return np.asarray(image.convert("RGB").resize((224, 224), Image.Resampling.BILINEAR))


def metrics(matrix, labels):
    tp = matrix.diagonal()
    support = matrix.sum(axis=1)
    predicted = matrix.sum(axis=0)
    f1 = 2 * tp / np.maximum(1, support + predicted)
    return dict(count=int(matrix.sum()), accuracy=float(tp.sum() / matrix.sum()),
                macro_f1_present=float(f1[support > 0].mean()),
                recall={label: float(hit / n) if n else None
                        for label, hit, n in zip(labels, tp, support)},
                labels=labels, confusion_true_by_predicted=matrix.tolist())


@torch.no_grad()
def evaluate(predictor, paths):
    labels = predictor.labels
    matrix = np.zeros((len(labels), len(labels)), dtype=int)
    with ThreadPoolExecutor(4) as pool:
        for start in range(0, len(paths), 32):
            chunk = paths[start:start + 32]
            batch = np.stack(list(pool.map(read_image, chunk)))
            x = torch.as_tensor(batch, dtype=torch.float32, device="cuda")
            scores = predictor.model(x, training=False)
            if not scores.is_cuda or not torch.isfinite(scores).all().item():
                raise ValueError("Invalid output")
            for path, index in zip(chunk, scores.argmax(-1).tolist()):
                matrix[labels.index(path.parent.name), index] += 1
            if start % 1024 == 0:
                print(start + len(chunk), "/", len(paths), flush=True)
    return metrics(matrix, labels)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", type=Path, default=ROOT / "test")
    args = parser.parse_args()
    paths = sorted(p for p in args.folder.glob("*/*") if p.suffix.lower() in
                   {".jpg", ".jpeg", ".png", ".webp"})
    if not paths:
        parser.error("Expected images in class subfolders")
    predictor = CropDiseasePredictor()
    unknown = {p.parent.name for p in paths} - set(predictor.labels)
    if unknown:
        parser.error(str(unknown))
    OUT.mkdir(parents=True, exist_ok=True)
    samples = {}
    for path in sorted(SAMPLE.parent.glob("sample-*.jpg")) + list((ROOT / "test").glob("*/205f8753-*.jpg")):
        samples[path.name] = {}
        for method in ("nearest", "bilinear", "bicubic"):
            top = predictor.top_three(path, method)
            samples[path.name][method] = top
            print(path.name, method, top[0], flush=True)
    (OUT / "samples.json").write_text(json.dumps(samples, indent=2))
    result = evaluate(predictor, paths)
    result.update(model_sha256=digest(BACKEND / "custom_cnn_v2_best.keras"),
                  resize="bilinear", dataset=args.folder.name,
                  images=[p.relative_to(args.folder).as_posix() for p in paths])
    (OUT / f"v2_{args.folder.name}.json").write_text(json.dumps(result, indent=2))
    print(result["accuracy"], result["macro_f1_present"])


if __name__ == "__main__":
    main()
