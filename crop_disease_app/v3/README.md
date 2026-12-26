# CNN V3 development

Keep the trained V2 files in ../backend relative to the project root unchanged.
Run the baseline from the project root with .\.venv\Scripts\python.exe gpu_predict.py.
For notebooks set os.environ["KERAS_BACKEND"] = "torch" before importing keras.

Use v3/checkpoints for new models and v3/results for reports.
Keep photos from the same leaf or source together. Record image IDs, source URLs,
licenses, verified labels and split membership. Reserve independent evaluation and
demo photos before fine-tuning. Compare V2 and V3 on identical held-out images.
The historical 97.37% came from a reconstructed split with possible training overlap.

## Local baseline and V3 preparation

Run from the project root. Reports under v3/results are regenerated on rerun.

```powershell
.\.venv\Scripts\python.exe -m v3.audit
.\.venv\Scripts\python.exe -m v3.filter_manifest
.\.venv\Scripts\python.exe -m v3.evaluate
.\.venv\Scripts\python.exe -m v3.candidate
```

V2 scored 8026/8179 (98.13% accuracy, 97.85% macro F1) on the full reconstructed
test folder using Pillow bilinear RGB resizing, 224 by 224 and internal rescaling.
This run differs from Colab (97.37%). Pillow and TensorFlow resizing may differ.
Original training membership is unknown. Do not use the difference as evidence of improvement.
See v2_test.json for per-class recall and confusion counts, and samples.json for top three scores.

Use results/v3_manifest.csv for future development. Paths are relative to the project root.
The filter drops all copies across splits or conflicting labels and retains one copy within
each split and label. It checks exact bytes only. It cannot remove related photos or undo
V2 training exposure. The evaluation command reads folders directly, not the filtered CSV.

For verified field development photos use the exact label names as subfolders of v3/field_dev
and run the evaluation command with --folder v3/field_dev. Keep final evaluation separate.
The candidate command checks initialization only. It enables the last two convolutions and
both dense layers with frozen batch normalization and Adam at 1e-5. No weights are saved.

## Leaf pilot

Use pilot/leaves and pilot/leaves.csv only for exploratory development. The collection
contains leaf-focused images with no visible fruit on review. Source identifications
and health status require verification. Do not train or report accuracy from these hints.
The pilot/sources.csv file is the raw search log including rejected IDs. Rejected
images have been removed. CC BY attribution and source URLs are in leaves.csv.
Run python -m v3.score_leaves for the three resize comparisons. Run python -m v3.contact
to preview the selected photos. The initial downloader is a raw search tool only and
does not screen for fruit. Keep the raw search log to prevent accidental reruns.
