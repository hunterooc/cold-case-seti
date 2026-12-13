"""Drift check (D12): does the line drift like a source on the ground, or like
one on the sky?

The dish does not move relative to a transmitter fixed on the ground, so a
steady one shows no drift. A transmitter at rest on the sky drifts by what the
Earth's rotation and orbit give at the star's position and the scan's time
(checks.expected_drift, about 0.05 to 0.25 Hz/s at L and S band from the GBT).
A transmitter on another world adds its own, unknown drift, so a line that
drifts like neither says nothing: that is what such a signal would do. A line
with no drift while the sky asks for a clear one is different: the star's own
drift would have to cancel the Earth's to within the search's resolution.

The drift used is the seed's, found on the search's grid; one grid step is
the channel width over the scan length (about 0.0096 Hz/s). A line is "like
ground" when it sits within K_STEPS steps of zero and the sky's drift is more
than 2 K_STEPS + 1 steps away; "like sky" when within K_STEPS steps of the
sky's; "neither"; or "undefined" when the sky's drift is too small to tell
the two apart. "Like ground" is a flag for a person, never a closure.

From the stored evidence only; nothing is downloaded and the ledger is not
touched. The pointing's declination is the corrected one (positions.py).
Writes cases/evidence/<id>/drift.json. K_STEPS was fixed on closed-as-local
events and injected controls by tools/d12_null.py.

usage: python -m coldcase.driftcheck open|closed|controls|CASE_ID...
"""

import json
import sys
from concurrent.futures import ProcessPoolExecutor

from . import checks, positions
from . import dedoppler as dd
from .curvature import ids_for
from .remote import ROOT

K_STEPS = 2  # fixed by tools/d12_null.py dev, 2026-12-13: 13 of 1,386 controls


def classify(d, sky, step, k=K_STEPS):
    """Class of a drift d against the sky's, both in Hz/s, with grid step."""
    near_zero = abs(d) <= (k + 0.5) * step
    near_sky = abs(d - sky) <= (k + 0.5) * step
    if abs(sky) <= (2 * k + 1.5) * step:
        return "undefined"
    if near_zero:
        return "like ground"
    if near_sky:
        return "like sky"
    return "neither"


def measure(cid, bundle):
    """The drift record of a stored case, or None without a recovered seed."""
    s = bundle.get("seed") or {}
    if not s.get("recovered") or not bundle.get("pointing"):
        return None
    scan = next(x for x in bundle["scans"] if x["pos"] == s["seed_pos"])
    step = dd.drift_step(scan["chan_hz"], scan["tsamp_s"], scan["n_time"])
    mjd = scan["mjd"] + scan["n_time"] * scan["tsamp_s"] / 2 / 86400
    ra, dec = positions.pointing(bundle)
    site = bundle.get("site", "GBT")
    sky = checks.expected_drift(ra, dec, mjd, site, s["freq_mhz"])["drift_hz_s"]
    d = s["drift"]
    out = {
        "case": cid,
        "freq_mhz": s["freq_mhz"],
        "drift_hz_s": d,
        "sky_hz_s": sky,
        "step_hz_s": round(step, 5),
        "steps_from_zero": round(abs(d) / step, 1),
        "steps_from_sky": round(abs(d - sky) / step, 1),
        "class": classify(d, sky, step),
    }
    out["flag"] = out["class"] == "like ground"
    return out


def rule(dr):
    """Flag text for a stored drift record, or None."""
    if not dr or not dr.get("flag"):
        return None
    return (
        f"the line drifts {dr['drift_hz_s']:+.4f} Hz/s, within {K_STEPS} search steps of zero, "
        f"while a source on the sky would drift {dr['sky_hz_s']:+.3f} Hz/s here "
        f"({dr['steps_from_sky']:.0f} steps away): like a transmitter on the ground; "
        "not enough to close a case"
    )


def _work(cid):
    try:
        path = ROOT / "cases" / "evidence" / cid / "evidence.json"
        if not path.exists():
            return cid, None
        out = measure(cid, json.loads(path.read_text()))
        if out is not None:
            (path.parent / "drift.json").write_text(json.dumps(out, indent=1))
        return cid, out
    except Exception as e:
        return cid, f"{type(e).__name__}: {e}"[:200]


def run(ids, workers=6):
    """{id: record or None or error text} for these case ids."""
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return dict(ex.map(_work, ids, chunksize=8))


def main():
    ids = [c for a in sys.argv[1:] for c in ids_for(a)]
    res = run(ids)
    counts = {}
    for cid, out in res.items():
        if isinstance(out, str):
            print(cid, out)
            continue
        if not out:
            counts["no seed"] = counts.get("no seed", 0) + 1
            continue
        counts[out["class"]] = counts.get(out["class"], 0) + 1
        if out["flag"] or len(ids) <= 10:
            print(
                f"{cid}  {out['freq_mhz']:.6f} MHz  drift {out['drift_hz_s']:+.4f}  sky "
                f"{out['sky_hz_s']:+.4f}  step {out['step_hz_s']}  {out['class']}"
            )
    print(
        f"{len(ids)} cases: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
    )


if __name__ == "__main__":
    main()
