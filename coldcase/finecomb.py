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

A flag (decide), and since 2026-12-21 a closure on stricter limits (strict,
rule D14), fixed and tested by tools/d14_rule.py. The flag's limits were fixed on half of the test signals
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
SEEN_MIN = 0.6  # share of the comb's places that must hold a tooth
TOOTH_MIN = 1.0  # noise units above the middle of the spectrum
# where the search for the step starts, in channels: a share must not hang on it
STARTS = (0.0, -0.5, -0.25, 0.25, 0.5)
OFF_MIN = 0.5  # share of the off-star scans holding the comb that must agree

# the stricter limits of strict(), fixed by tools/d14_rule.py dev; a limit on
# the brightness (excess) spared no planted tone, so none is set
RULE_HEIGHT, RULE_SHARE, RULE_OFF, RULE_EXCESS, RULE_N_OFF = 0.4, 0.02, 0.5, np.inf, 1


def profile(cut, f0_mhz, drift, clip=CLIP):
    """(offset Hz from f0, mean spectrum) of one cutout, straightened along
    drift from f0 at the start of the scan. Offsets run with the channels."""
    flat = dd.flatten(cut["data"])
    med = np.median(flat)
    mad = 1.4826 * np.median(np.abs(flat - med)) or 1.0
    z = np.clip((flat - med) / mad, -2.0, clip)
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


def _at(off, x, places, reach):
    """Brightest value within reach Hz of each place inside the window."""
    out = []
    for p in places:
        w = np.abs(off - p) <= reach
        if w.any() and abs(p) < np.abs(off).max():
            out.append(float(x[w].max()))
    return np.array(out)


def _seen(off, x, k):
    """Share of the places of a comb of step k that hold a tooth, the line
    left out."""
    ch = abs(off[1] - off[0])
    step, m = _fold(off, x, k)
    phase = m.argmax() / len(m) * step
    n = int(W_HZ / step) + 1
    places = [p for p in phase + np.arange(-n, n + 1) * step if abs(p) > MASK_HZ]
    t = _at(off, x, places, 1.5 * ch)
    return float(np.mean(t > np.median(x) + TOOTH_MIN)) if len(t) else 0.0


def true_step(off, x, k, h):
    """The comb's own step in channels. The highest autocorrelation peak may
    stand at several steps, or between two teeth of a comb with gaps, so its
    parts and multiples are tried, the smallest first; a step counts when the
    autocorrelation stands at all its multiples below k and SEEN_MIN of its
    places hold a tooth. None when no step does."""
    ac = _acf(off, x)
    for m in range(16, 1, -1):
        q = k / m
        if q < LAG_MIN:
            continue
        lags = [int(round(q * n)) for n in range(1, m)]
        if (
            min(ac[j - 2 : j + 3].max() for j in lags) > 0.5 * h
            and _seen(off, x, q) >= SEEN_MIN
        ):
            return q
    for m in (1, 2, 3):
        if k * m < len(off) // TEETH_MIN and _seen(off, x, k * m) >= SEEN_MIN:
            return k * m
    return None


def height_at(off, x, k):
    """Autocorrelation of another scan at a known step, to two channels."""
    k = int(round(k))
    return float(_acf(off, x)[k - 2 : k + 3].max())


def _fold(off, x, k, start=0.0):
    """(step in Hz, mean brightness by phase) of the sharpest fold near k
    channels, the line left out. Phase 0 is the line's. start moves the steps
    tried, in channels."""
    ch = abs(off[1] - off[0])
    keep = np.abs(off) > MASK_HZ
    o, y = off[keep], x[keep]
    best = None
    lo, hi = (k - 1.5 + start) * ch, (k + 1.5 + start) * ch
    for step in np.arange(lo, hi, 0.5 * ch * k * ch / W_HZ):
        nb = max(LAG_MIN, int(round(step / ch)))
        b = np.round((o % step) / step * nb).astype(int) % nb
        n = np.bincount(b, minlength=nb)
        m = np.bincount(b, y, minlength=nb) / np.maximum(n, 1)
        if best is None or m.max() > best[0]:
            best = (m.max(), step, m)
    return float(best[1]), best[2]


def fold(off, x, k, slack=1):
    """(step in Hz, share) of the comb near k channels: share is the part of
    all phases at least as bright as the line's, each taken as the brightest
    within slack channels. The largest share over STARTS counts, so that a
    place which is on a tooth for one choice of steps only is not on one."""
    steps, shares = [], []
    for start in STARTS:
        step, m = _fold(off, x, k, start)
        near = np.max([np.roll(m, j) for j in range(-slack, slack + 1)], axis=0)
        steps.append(step)
        shares.append(float(np.mean(near >= near[0])))
    return steps[0], max(shares)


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
    k = true_step(*p, *got)
    if k is None:
        return out
    h = height_at(*p, k)
    step, share = fold(*p, k, slack)
    # brightness of the line beside the brightest of the other teeth, without
    # the clip: a tooth is no brighter than its kind, a tone on top of one is
    ch = abs(cuts[i]["foff"]) * 1e6
    o, raw = profile(cuts[i], f0_mhz, drift, np.inf)
    n = int(W_HZ / step) + 1
    kin = _at(o, raw, [j * step for j in range(-n, n + 1) if j], 2.5 * ch)
    line = _at(o, raw, [0.0], 1.5 * ch)
    out.update(
        step_hz=round(step, 1),
        height=round(h, 3),
        share=round(share, 4),
        excess=round(float(line[0] / max(kin.max(), 1e-3)), 3),
    )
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


def strict(
    rec,
    height=RULE_HEIGHT,
    share=RULE_SHARE,
    off=RULE_OFF,
    excess=RULE_EXCESS,
    n_off=RULE_N_OFF,
):
    """The stricter reading that tools/d14_rule.py tests for a closure: the
    line's own scan holds it on a tooth no brighter than the comb explains,
    and so do enough of the off-star scans."""
    if not rec or not rec.get("step_hz") or rec["excess"] > excess:
        return False
    if rec["height"] < height or rec["share"] > share:
        return False
    held = [s for s in rec["scans"] if s["role"] == "OFF" and s["height"] >= height]
    n = sum(s["share"] <= SHARE_MAX for s in held)
    return n >= n_off and n >= off * len(held)


def closure(rec):
    """Text of rule D14 for a stored record that meets strict(), or None."""
    if not strict(rec):
        return None
    held = [s for s in rec["scans"] if s["role"] == "OFF" and s["height"] >= RULE_HEIGHT]
    n = sum(s["share"] <= SHARE_MAX for s in held)
    return (
        f"D14: the line is one tooth of a comb of lines about {rec['step_hz']:.0f} Hz "
        f"apart that fills its window ({rec['share']:.1%} of places on the comb are as "
        f"bright), and the predicted place is on a tooth of the same comb in {n} of the "
        f"{len(held)} off-star scan(s) that hold it"
    )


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
    """Flag text for a stored record that does not close its case, or None."""
    if not rec or not rec.get("flag") or strict(rec):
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
