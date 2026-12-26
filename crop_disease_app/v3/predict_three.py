"""GPU inference for the V3 three-class model only."""
import argparse
import json
from pathlib import Path

from .train import CLASSES, V3, keras, torch
from .evaluate import read_image


class ThreeClassPredictor:
    def __init__(self, run):
        self.labels = json.loads((run/"class_names.json").read_text())
        self.model = keras.models.load_model(run/"custom_cnn_v3_best.keras",compile=False).to("cuda")
        if self.labels != CLASSES or self.model.output_shape[-1]!=3:
            raise ValueError("Expected the V3 three-class model and ordered labels")

    @torch.no_grad()
    def predict(self, image_path):
        batch = torch.as_tensor(read_image(image_path).copy(),device="cuda",dtype=torch.float32)[None]
        scores = self.model(batch,training=False)[0]
        if not torch.isfinite(scores).all():
            raise ValueError("Nonfinite scores")
        confidence, label = scores.max(0)
        return {"class":self.labels[label.item()], "confidence":round(100*confidence.item(),4)}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Closed set. Only apple cedar rust, healthy potato and tomato mosaic.")
    parser.add_argument("image",type=Path)
    parser.add_argument("--run",type=Path,default=V3/"checkpoints/three_class/run_20261226_151924")
    args=parser.parse_args()
    print(ThreeClassPredictor(args.run).predict(args.image))
