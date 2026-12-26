"""Exclude cross-split or conflicting copies and keep one of each remaining hash."""
import csv
from collections import Counter, defaultdict
from .audit import OUT


def filter_manifest():
    groups = defaultdict(list)
    with (OUT / "manifest.csv").open(newline="") as source:
        for row in csv.DictReader(source):
            groups[row["sha256"]].append(row["path"])
    counts = Counter()
    with (OUT / "v3_manifest.csv").open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["path", "sha256"])
        for key, paths in groups.items():
            if len({p.rsplit("/", 1)[0] for p in paths}) != 1:
                continue
            writer.writerow([paths[0], key])
            counts[paths[0].split("/")[0]] += 1
    print(counts)


if __name__ == "__main__":
    filter_manifest()
