"""Reference: the six scan strips of one case, as the home and case pages show them.

Reads the case's cutouts (data/cutouts/*.npz, the arrays investigate.py plots)
and writes <out>/<id>/scan<n>.webp, n = 1..6 in the order observed.

In the build this belongs beside waterfall.png in coldcase/investigate.py
(_plots), drawing from the same `cuts`. This script is the spec and the
one-off backfill for cases already measured.

usage (repo root):  python -I docs/design-handover/scripts/scan_crops.py q00491 [--out site/plots]

What it does, and why:
- Window: +-2 kHz around the case frequency, the same window for all six
  scans, low frequency on the left. The page labels it -2 kHz / f / +2 kHz.
- Each time row is divided by its median (flattens the bandpass), then the
  whole scan is scaled by its MAD: z = (x - median) / (1.4826 * MAD).
- Channels are area-averaged to 1200 px, then z is measured again so the
  noise keeps the same look after averaging.
- Colour: viridis over z in [-3, 12]. The last step of the scale is the
  site's signal yellow #f4d84a. Noise stays under about 5, so it never
  reaches yellow: yellow appears only where there is a line.
- A scan where the line is above all its controls is drawn 14 px per time
  sample (16 samples: 224 px); the others 3 px per sample (48 px). The page
  stretches them to 208 px and 26 px on a desktop, 150 px and 22 px on a phone.
- WebP quality 82: about 30 kB for a tall scan, 15 kB for a thin one.
"""
import argparse
import json
from pathlib import Path

import cv2
import matplotlib
import numpy as np
from PIL import Image

HALF_HZ = 2000.0
WIDTH = 1200
Z_MIN, Z_MAX = -3.0, 12.0
ROWS_TALL, ROWS_THIN = 14, 3
SIGNAL_YELLOW = (0xF4, 0xD8, 0x4A)


def lut():
    t = (matplotlib.colormaps["viridis"](np.linspace(0, 1, 256))[:, :3] * 255).astype(np.uint8)
    t[-1] = SIGNAL_YELLOW
    return t


def cutout(cut_dir, url, freq):
    """The cutout of one scan at the case frequency; the narrowest one that holds +-2 kHz."""
    name = url.rsplit("/", 1)[-1]
    best = None
    for p in cut_dir.glob(f"{name}__{freq:.6f}__*.npz"):
        d = np.load(p, allow_pickle=True)
        info = json.loads(str(d["info"]))
        span = abs(info["foff"]) * d["data"].shape[1] * 1e6 / 2
        if span >= HALF_HZ and (best is None or span < best[0]):
            best = (span, d["data"], info)
    return None if best is None else best[1:]


def z_window(data, info, freq):
    n = data.shape[1]
    off = (info["fch1"] + np.arange(n) * info["foff"] - freq) * 1e6
    sel = np.where(np.abs(off) <= HALF_HZ)[0]
    sel = sel[np.argsort(off[sel])]  # low frequency on the left
    b = data[:, sel].astype(np.float64)
    b = b / np.median(b, axis=1, keepdims=True)
    med = np.median(b)
    z = (b - med) / (1.4826 * np.median(np.abs(b - med)))
    z = cv2.resize(z.astype(np.float32), (WIDTH, z.shape[0]), interpolation=cv2.INTER_AREA)
    med = np.median(z)
    return (z - med) / (1.4826 * np.median(np.abs(z - med)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case")
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default="site/plots")
    a = ap.parse_args()
    root = Path(a.root)
    ev = json.loads((root / "cases" / "evidence" / a.case / "evidence.json").read_text())
    freq = ev["case"]["freq_mhz"]
    out = root / a.out / a.case
    out.mkdir(parents=True, exist_ok=True)
    colours = lut()
    for s in ev["scans"]:
        got = cutout(root / "data" / "cutouts", s["url"], freq)
        if got is None:
            print(f"{a.case} scan {s['pos'] + 1}: no cutout holds +-2 kHz, skipped")
            continue
        z = z_window(*got, freq)
        idx = np.clip((z - Z_MIN) / (Z_MAX - Z_MIN) * 255, 0, 255).astype(np.uint8)
        rows = ROWS_TALL if s.get("track_exceeds_all_controls") else ROWS_THIN
        img = Image.fromarray(np.repeat(colours[idx], rows, axis=0))
        path = out / f"scan{s['pos'] + 1}.webp"
        img.save(path, quality=82, method=6)
        print(path, img.size, f"{path.stat().st_size / 1e3:.0f} kB")


if __name__ == "__main__":
    main()
