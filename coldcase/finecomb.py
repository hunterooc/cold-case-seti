"""Fine-comb check (D14): is the line one tooth of a comb that fills its own
few kilohertz, on the star and off it?

Some transmitters lay lines tens to a thousand hertz apart across the whole
window of a case. The off-star rule (D1) asks the off-star track to beat its
control windows, and there the other teeth stand in those windows, so the
line can be plainly present off the star and the case stays open. Prompted by
four refute hand-ins of @ivolunu-rgb (refute-01, 02, 11, 12), who saw such
combs in the public plots.

The scan the line was found in is straightened along the line's drift,
clipped and averaged in time, with the line itself masked. A comb is a peak
of the autocorrelation, with a valley before it, that repeats at two and
three steps. The spectrum is then folded at that step, and `share` is the
share of all phases at least as bright as the line's own phase: small when
the line sits on a tooth, and uniform for a line that has nothing to do with
the comb. The same step is then asked of the off-star scans, at the place
the drift predicts.

The shares of different scans are not multiplied: a signal from the sky that
drifts as the comb does keeps its place on it from scan to scan, so one
coincidence is repeated in all of them. A comb seen only on the star counts
for nothing here.

A flag, never a closure. The limits were fixed on half of the test signals
planted on the sky by tools/d14_null.py (docs/notebook.md, D14).
Writes cases/evidence/<id>/finecomb.json. Reads the cutout cache only.

usage: python -m coldcase.finecomb open|CASE_ID...
"""

import json
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from . import dedoppler as dd
from .remote import ROOT

NAME = "finecomb.json"
W_HZ = 2500.0  # the window of the plots
MASK_HZ = 30.0  # the line itself, left out of the comb it is tested on
LAG_MIN = 8  # channels: below this two teeth are not apart
TEETH_MIN = 4  # the window must hold this many steps
CLIP = 8.0  # noise units, so that one bright tooth is not the comb
HEIGHT_MIN = 0.2  # autocorrelation at one step
SHARE_MAX = 0.08  # largest share of phases as bright as the line's
SEED_SLACK = 0  # channels the line may lie from the tooth in its own scan
OFF_MIN = 0.5  # share of the off-star scans holding the comb that must agree


def profile(cut, f0_mhz, drift):
    """(offset Hz from f0, mean spectrum) of one cutout, straightened along
    drift from f0 at the start of the scan. Offsets run with the channels."""
    flat = dd.flatten(cut["data"])
    med = np.median(flat)
    mad = 1.4826 * np.median(np.abs(flat - med)) or 1.0
    z = np.clip((flat - med) / mad, -2.0, CLIP)
    foff = cut["foff"] * 1e6
    for i in range(z.shape[0]):
        z[i] = np.roll(z[i], -int(round(drift * (i + 0.5) * cut["tsamp"] / foff)))
    x = z.mean(0)
    i0 = int(round((f0_mhz - cut["fch1"]) * 1e6 / foff))
    w = int(W_HZ / abs(foff))
    a, b = max(0, i0 - w), min(len(x), i0 + w + 1)
    if b - a < w:
        return None
    return (np.arange(a, b) - i0) * foff, x[a:b]


def _acf(off, x):
    """Autocorrelation with the line itself masked."""
    keep = np.abs(off) > MASK_HZ
    y = np.where(keep, x - x[keep].mean(), 0.0)
    n = len(y)
    f = np.fft.rfft(y, 2 * n)
    ac = np.fft.irfft(f * np.conj(f))[:n]
    return ac / ac[0] * n / (n - np.arange(n)) if ac[0] > 0 else np.zeros(n)


def find_step(off, x):
    """(step in channels, height) of the comb, or None. The highest separate
    peak that repeats at two and three steps with half its height or more."""
    ac = _acf(off, x)
    best = None
    for k in range(LAG_MIN, len(ac) // TEETH_MIN):
        v = ac[k]
        if v < 0.1 or (best and v <= best[1]) or v < ac[k - 1] or v < ac[k + 1]:
            continue
        if ac[1:k].min() > 0.5 * v:  # no valley before it: one wide line
            continue
        if min(ac[2 * k - 2 : 2 * k + 3].max(), ac[3 * k - 3 : 3 * k + 4].max()) > (
            0.5 * v
        ):
            best = (k, float(v))
    return best


def height_at(off, x, k):
    """Autocorrelation of another scan at a known step, to two channels."""
    return float(_acf(off, x)[k - 2 : k + 3].max())


def fold(off, x, k, slack=1):
    """(step in Hz, share) of the comb near k channels: share is the part of
    all phases at least as bright as the line's, each taken as the brightest
    within slack channels."""
    ch = abs(off[1] - off[0])
    keep = np.abs(off) > MASK_HZ
    o, y = off[keep], x[keep]
    best = None
    for step in np.arange((k - 1.5) * ch, (k + 1.5) * ch, 0.5 * ch * k * ch / W_HZ):
        nb = max(LAG_MIN, int(round(step / ch)))
        b = np.round((o % step) / step * nb).astype(int) % nb
        n = np.bincount(b, minlength=nb)
        m = np.bincount(b, y, minlength=nb) / np.maximum(n, 1)
        if best is None or m.max() > best[0]:
            best = (m.max(), step, m)
    _, step, m = best
    near = np.max([np.roll(m, j) for j in range(-slack, slack + 1)], axis=0)
    return float(step), float(np.mean(near >= near[0]))


def measure_cuts(scans, cuts, seed_pos, f0_mhz, drift, slack=SEED_SLACK):
    """The comb record of a line at f0_mhz (start of scan seed_pos) and drift.
    scans: dicts with pos and role, beside their cutouts."""
    i = next(n for n, s in enumerate(scans) if s["pos"] == seed_pos)
    t0 = cuts[i]["tstart"]
    out = {"seed_pos": seed_pos, "step_hz": None, "scans": []}
    p = profile(cuts[i], f0_mhz, drift)
    got = find_step(*p) if p else None
    if not got:
        return out
    k, h = got
    step, share = fold(*p, k, slack)
    out.update(step_hz=round(step, 1), height=round(h, 3), share=round(share, 4))
    for s, c in zip(scans, cuts):
        if "error" in c or s["pos"] == seed_pos:
            continue
        dt = (c["tstart"] - t0) * 86400.0
        q = profile(c, f0_mhz + drift * dt * 1e-6, drift)
        if q is None:
            continue
        ch = abs(c["foff"]) * 1e6
        # the drift is known to half a search step
        err = 0.5 * dd.drift_step(ch, c["tsamp"], c["data"].shape[0]) * abs(dt)
        out["scans"].append(
            {
                "pos": s["pos"],
                "role": s["role"],
                "height": round(height_at(*q, k), 3),
                "share": round(fold(*q, k, 1 + int(np.ceil(err / ch)))[1], 4),
            }
        )
    return out


def decide(rec, height=HEIGHT_MIN, share=SHARE_MAX, off=OFF_MIN):
    """Is the line a tooth, on the star and off it?"""
    if not rec or not rec.get("step_hz"):
        return False
    if rec["height"] < height or rec["share"] > share:
        return False
    held = [s for s in rec["scans"] if s["role"] == "OFF" and s["height"] >= height]
    on_tooth = [s for s in held if s["share"] <= share]
    return bool(on_tooth) and len(on_tooth) >= off * len(held)


def measure(bundle):
    """The comb record of a stored case, or None without a recovered seed or
    with a cutout no longer in the cache."""
    from . import investigate

    seed = bundle.get("seed") or {}
    if not seed.get("recovered"):
        return None
    got = investigate._cached_cuts(bundle["case"], bundle)
    if got is None:
        return None
    scans, cuts, _ = got
    rec = measure_cuts(scans, cuts, seed["seed_pos"], seed["freq_mhz"], seed["drift"])
    return {"case": bundle["case"]["id"], **rec, "flag": decide(rec)}


def rule(rec):
    """Flag text for a stored record, or None."""
    if not rec or not rec.get("flag"):
        return None
    held = [s for s in rec["scans"] if s["role"] == "OFF" and s["height"] >= HEIGHT_MIN]
    n = sum(s["share"] <= SHARE_MAX for s in held)
    return (
        f"the line sits on a tooth of a comb of lines about {rec['step_hz']:.0f} Hz "
        f"apart that fills its window, and the predicted place sits on a tooth in "
        f"{n} of {len(held)} off-star scan(s) that hold the comb; "
        f"{rec['share']:.1%} of places on the comb are as bright; "
        "not enough to close a case"
    )


def _work(cid):
    path = ROOT / "cases" / "evidence" / cid / "evidence.json"
    try:
        rec = measure(json.loads(path.read_text()))
        if rec is not None:
            (path.parent / NAME).write_text(json.dumps(rec, indent=1))
        return cid, rec
    except Exception as e:  # noqa: BLE001
        return cid, f"{type(e).__name__}: {e}"[:200]


def run(ids, workers=4):
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return dict(ex.map(_work, ids, chunksize=4))


def main():
    from .curvature import ids_for

    res = run([c for a in sys.argv[1:] for c in ids_for(a)])
    bad = {i: r for i, r in res.items() if isinstance(r, str)}
    recs = [r for r in res.values() if isinstance(r, dict)]
    print(
        f"{len(recs)} measured, {sum(r is None for r in res.values())} not measured, "
        f"{len(bad)} errors; comb in {sum(bool(r['step_hz']) for r in recs)}; "
        f"flagged {sum(r['flag'] for r in recs)}"
    )
    for r in recs:
        if r["flag"]:
            print(f"  {r['case']}: {rule(r)}")
    for i, e in bad.items():
        print(f"  {i}: {e}")


if __name__ == "__main__":
    main()
