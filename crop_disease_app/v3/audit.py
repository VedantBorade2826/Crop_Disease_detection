"""Inventory the reconstructed split without changing any images."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "v3/results"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    labels = json.loads((ROOT.parent / "backend/custom_cnn_v2_class_names.json").read_text())
    groups = defaultdict(list)
    counts = Counter()
    with (OUT / "manifest.csv").open("w", newline="") as file, ThreadPoolExecutor(6) as pool:
        writer = csv.writer(file)
        writer.writerow(["path", "sha256"])
        for split in ("train", "val", "test"):
            folder = ROOT / split
            if sorted(p.name for p in folder.iterdir() if p.is_dir()) != sorted(labels):
                raise ValueError(split)
            paths = sorted(p for p in folder.glob("*/*") if p.is_file())
            for path, key in zip(paths, pool.map(digest, paths)):
                name = path.relative_to(ROOT).as_posix()
                writer.writerow([name, key])
                counts[split] += 1
                groups[key].append(name)
            print(split, counts[split], flush=True)
    duplicates = [paths for paths in groups.values() if len(paths) > 1]
    overlap = [paths for paths in duplicates if len({p.split("/")[0] for p in paths}) > 1]
    report = dict(counts=counts, unique=len(groups), duplicate_groups=len(duplicates),
                  cross_split_groups=len(overlap))
    print(report)
    (OUT / "audit.json").write_text(json.dumps(dict(report, duplicates=duplicates), indent=2))
