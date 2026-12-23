"""The Hugging Face copy of the public dataset: the tables of
tools/export_dataset.py as typed Parquet, with the plots inside as images.
Reads only; writes to a new folder under data/, which is never committed.

    uv run --no-project --with datasets --with pillow python \\
        tools/export_huggingface.py data/dataset-v1.2 data/hf-v1.2

The page itself (README.md) is written by hand: take the one now at
https://huggingface.co/datasets/Luizeduardop/cold-case-seti and bring its
numbers, version and DOI up to date. In it, write "arXiv 1906.07391" with no
colon and no link, or Hugging Face shows that paper as this dataset's own.
"""

import csv
import hashlib
import re
import sys
import zipfile
from pathlib import Path

from datasets import Dataset, Features, Image, Value

TABLES = [
    "signals",
    "scans",
    "blind_lines",
    "blind_channels",
    "test_signals",
    "rules",
    "ai_readers",
    "stars",
]
# Columns that look like numbers but are names, or one digit a scan ("010").
TEXT = {
    "on_scans_above_controls",
    "off_scans_above_controls",
    "signal_id",
    "event_id",
    "rule",
    "id",
    "closed_with",
}
INT = re.compile(r"-?\d+$")
FLOAT = re.compile(r"-?\d+(\.\d+)?([eE][-+]?\d+)?$")
TYPES = {str: "string", int: "int64", float: "float64"}
PARTS = 24  # keeps each file of plots under 10 MB, the browser tool's limit
PLOT = ["signal_id", "image", "set", "status", "closed_as", "rule", "reasons"]


def rows(src, name):
    with open(src / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def kind(col, values):
    """The type every filled cell of a column fits."""
    filled = [v for v in values if v != ""]
    if col in TEXT or not filled:
        return str
    if all(INT.match(v) for v in filled):
        return int
    return float if all(FLOAT.match(v) for v in filled) else str


def table(src, out, name):
    rs = rows(src, name)
    kinds = {c: kind(c, [r[c] for r in rs]) for c in rs[0]}
    data = {c: [None if r[c] == "" else k(r[c]) for r in rs] for c, k in kinds.items()}
    features = Features({c: Value(TYPES[k]) for c, k in kinds.items()})
    (out / name).mkdir()
    Dataset.from_dict(data, features).to_parquet(out / name / "train.parquet")
    print(name, len(rs))


def plots(src, out):
    about = {
        r["signal_id"]: [r[c] or None for c in PLOT[2:]] for r in rows(src, "signals")
    }
    for r in rows(src, "blind_lines"):
        about[r["signal_id"]] = ["blind", r["status"], None, None, r["reasons"] or None]
    features = Features({c: Image() if c == "image" else Value("string") for c in PLOT})
    (out / "plots").mkdir()
    with zipfile.ZipFile(src / "plots.zip") as z:
        names = [n for n in z.namelist() if re.fullmatch(r"full/.+\.webp", n)]
        # A fixed shuffle, so the first rows shown are not all from one set.
        names.sort(key=lambda n: hashlib.md5(n.encode()).hexdigest())
        step = -(-len(names) // PARTS)
        for i in range(PARTS):
            data = {c: [] for c in PLOT}
            for n in names[i * step : (i + 1) * step]:
                sid = Path(n).stem
                image = {"bytes": z.read(n), "path": Path(n).name}
                for c, v in zip(PLOT, [sid, image, *about[sid]], strict=True):
                    data[c].append(v)
            path = out / "plots" / f"train-{i:05d}-of-{PARTS:05d}.parquet"
            Dataset.from_dict(data, features).to_parquet(path, batch_size=50)
            if path.stat().st_size > 10e6:
                print(f"{path.name} is over 10 MB: raise PARTS")
    print("plots", len(names))


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True)
    for name in TABLES:
        table(src, out, name)
    plots(src, out)


if __name__ == "__main__":
    main()
