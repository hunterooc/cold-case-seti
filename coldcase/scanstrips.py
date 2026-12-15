"""The six scan strips of a case, as the home and case pages show them.

One WebP per scan, scan<n>.webp, n = 1..6 in the order observed. investigate
writes them beside waterfall.png from the same cutouts; for cases measured
before, `python -I -m coldcase.scanstrips <id> ...` (or --open) draws them
again from the cache in data/cutouts/. The site's export copies them to
site_data/plots/<id>/.

What a strip is (docs/design-handover/HANDOVER.md 7.2):
- +-2 kHz around the case frequency, the same window for all six scans, low
  frequency on the left.
- Each time row divided by its median (flattens the bandpass), then the scan
  scaled by its MAD: z = (x - median) / (1.4826 MAD).
- Channels area-averaged to 1200 px, then z measured again so the noise
  keeps its look after averaging.
- Viridis over z in [-3, 12], the last step the site's signal yellow
  #f4d84a: noise stays under about 5, so yellow appears only on a line.
- A scan above all its controls is 14 px per time sample, the others 3 px.
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "cases" / "evidence"
CUTS = ROOT / "data" / "cutouts"
HALF_HZ = 2000.0
WIDTH = 1200
Z_MIN, Z_MAX = -3.0, 12.0
ROWS_TALL, ROWS_THIN = 14, 3
SIGNAL_YELLOW = (0xF4, 0xD8, 0x4A)
_LUT = []


def lut():
    if not _LUT:
        import matplotlib

        t = (
            matplotlib.colormaps["viridis"](np.linspace(0, 1, 256))[:, :3] * 255
        ).astype(np.uint8)
        t[-1] = SIGNAL_YELLOW
        _LUT.append(t)
    return _LUT[0]


def _area(n, w):
    """An n x w matrix that averages n bins into w by overlap (area resampling)."""
    edges = np.linspace(0, n, w + 1)
    m = np.zeros((n, w))
    for j in range(w):
        a, b = edges[j], edges[j + 1]
        for i in range(int(np.floor(a)), min(int(np.ceil(b)), n)):
            m[i, j] = min(b, i + 1) - max(a, i)
    return m / m.sum(axis=0, keepdims=True)


def _z(x):
    med = np.median(x)
    mad = np.median(np.abs(x - med))
    return (x - med) / (1.4826 * mad if mad > 0 else 1.0)


def z_window(data, fch1, foff, freq):
    """z of the +-2 kHz window, low frequency on the left, WIDTH px wide."""
    n = data.shape[1]
    off = (fch1 + np.arange(n) * foff - freq) * 1e6
    sel = np.where(np.abs(off) <= HALF_HZ)[0]
    sel = sel[np.argsort(off[sel])]
    b = data[:, sel].astype(np.float64)
    b = b / np.median(b, axis=1, keepdims=True)
    return _z(_z(b) @ _area(b.shape[1], WIDTH))


def draw(data, fch1, foff, freq, tall):
    from PIL import Image

    z = z_window(data, fch1, foff, freq)
    idx = np.clip((z - Z_MIN) / (Z_MAX - Z_MIN) * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(
        np.repeat(lut()[idx], ROWS_TALL if tall else ROWS_THIN, axis=0)
    )


def write(cuts, above, freq, out):
    """Strips from cutouts in memory (investigate). cuts: one dict per scan in
    the order observed, with data, fch1, foff, or error; above: one bool per
    scan. Returns how many were written."""
    n = 0
    for i, (c, up) in enumerate(zip(cuts, above)):
        path = out / f"scan{i + 1}.webp"
        span = (
            abs(c["foff"]) * c["data"].shape[1] * 1e6 / 2
            if "error" not in c and "data" in c
            else 0.0
        )
        if span < HALF_HZ:
            # no strip for this scan now: an old one would show another measurement
            path.unlink(missing_ok=True)
            continue
        draw(c["data"], c["fch1"], c["foff"], freq, up).save(
            path, quality=82, method=6
        )
        n += 1
    return n


def _cached(url, freq):
    """The narrowest cached cutout of one scan that holds +-2 kHz."""
    name = url.rsplit("/", 1)[-1]
    best = None
    for p in CUTS.glob(f"{name}__{freq:.6f}__*.npz"):
        d = np.load(p, allow_pickle=False)
        info = json.loads(str(d["info"]))
        span = abs(info["foff"]) * d["data"].shape[1] * 1e6 / 2
        if span >= HALF_HZ and (best is None or span < best[0]):
            best = (span, {"data": d["data"], **info})
    return None if best is None else best[1]


def backfill(cid):
    """The strips of a case already measured, from the cache. Returns
    (written, missing scan numbers)."""
    ev = json.loads((EV / cid / "evidence.json").read_text())
    freq = ev["case"]["freq_mhz"]
    cuts, above, miss = [], [], []
    for s in ev["scans"]:
        c = _cached(s["url"], freq)
        if c is None:
            miss.append(s["pos"] + 1)
            c = {"error": "no cutout"}
        cuts.append(c)
        above.append(bool(s.get("track_exceeds_all_controls")))
    return write(cuts, above, freq, EV / cid), miss


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--open", action="store_true", help="every open case on the site")
    a = ap.parse_args(argv)
    ids = list(a.ids)
    if a.open:
        data = ROOT / "site_data"
        for name in ("ledger", "second", "third"):
            f = data / f"{name}.json"
            if f.exists():
                ids += [
                    c["id"]
                    for c in json.loads(f.read_text())["cases"]
                    if c["status"] in ("open", "member")
                ]
    bad = 0
    for cid in ids:
        if not (EV / cid / "evidence.json").exists():
            print(f"{cid}: no evidence.json, skipped")
            bad += 1
            continue
        n, miss = backfill(cid)
        print(f"{cid}: {n} strips" + (f", no cutout for scan {miss}" if miss else ""))
        bad += bool(miss)
    print(f"{len(ids)} cases, {bad} with a scan missing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
