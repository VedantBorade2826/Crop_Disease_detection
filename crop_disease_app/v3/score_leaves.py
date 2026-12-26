"""Score leaf-only development photos without treating source labels as truth."""
import csv
import hashlib
from gpu_predict import CropDiseasePredictor, ROOT

base = ROOT / "v3/pilot"
rows = list(csv.DictReader((base/"leaves.csv").open(encoding="utf-8")))
predictor = CropDiseasePredictor()
with (base/"predictions.csv").open("w",newline="",encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id","source_hint_unverified","resize","first","score_pct","second","score_pct_2","third","score_pct_3"])
    for row in rows:
        path = base/"leaves"/(row["id"]+".jpg")
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(path)
        for method in ("nearest","bilinear","bicubic"):
            top = predictor.top_three(path,method)
            w.writerow([row["id"],row["candidate"],method]+[v for p in top for v in (p["class"],p["confidence"])])
print(len(rows), "leaf photos scored")
