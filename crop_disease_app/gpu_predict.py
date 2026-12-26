"""Read-only CNN V2 inference for native Windows."""
import os
os.environ["KERAS_BACKEND"] = "torch"

import argparse
import json
from pathlib import Path

import torch
import keras

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT.parent / "backend"
SAMPLE = ROOT.parent / "frontend/public/images/sample-apple-scab.jpg"


class CropDiseasePredictor:
    def __init__(self):
        if keras.backend.backend() != "torch" or not torch.cuda.is_available():
            raise RuntimeError("Use the project .venv with KERAS_BACKEND=torch and CUDA.")
        self.labels = json.loads(
            (BACKEND / "custom_cnn_v2_class_names.json").read_text(encoding="utf-8")
        )
        self.model = keras.models.load_model(
            BACKEND / "custom_cnn_v2_best.keras", compile=False
        ).to("cuda")
        if not isinstance(self.labels, list) or not (
            self.model.output_shape[-1] == len(self.labels) == len(set(self.labels)) == 38
        ):
            raise ValueError("Expected 38 unique ordered V2 labels and outputs")

    @torch.no_grad()
    def top_three(self, image_path, interpolation="nearest"):
        image = keras.utils.load_img(image_path, color_mode="rgb",
                                     target_size=(224, 224), interpolation=interpolation)
        # V2 includes its own Rescaling layer.
        batch = torch.as_tensor(keras.utils.img_to_array(image), device="cuda")[None]
        scores = self.model(batch, training=False)[0]
        if not scores.is_cuda or not torch.isfinite(scores).all().item():
            raise RuntimeError("Expected finite GPU output")
        values, indices = scores.topk(3)
        return [{"class": self.labels[i], "confidence": round(100 * score, 4)}
                for i, score in zip(indices.tolist(), values.tolist())]

    def predict(self, image_path):
        return self.top_three(image_path)[0]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("image", nargs="?", type=Path, default=SAMPLE)
    args = parser.parse_args()
    print(torch.__version__, torch.version.cuda, keras.__version__, keras.backend.backend())
    print(torch.cuda.get_device_name(0), torch.ones(2, device="cuda").sum().item())
    predictor = CropDiseasePredictor()
    print(next(predictor.model.parameters()).device, args.image)
    for method in ("nearest", "bilinear"):
        print(method, predictor.top_three(args.image, method))
