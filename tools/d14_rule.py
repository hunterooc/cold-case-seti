"""Could the fine-comb check (coldcase/finecomb.py, D14) close a case?

Tones are planted on the star only, inside windows of real events that hold a
comb on the star and off it, 100 to 2,000 Hz from the event's line. Two
thirds drift as that line does, which is the hard case: on a tooth once, on a
tooth in every scan. A closure of any of them is wrong.

  dev    windows of the events closed as local. Picks the limits: of the
         settings that wrongly close at most WRONG_MAX of the tones, the one
         that would close the most of those events
  test   windows of the events closed as a burst or as no signal; scored with
         the limits written in finecomb.py. None of them holds a comb on and
         off the star, so this scores only the test signals below
  open   windows of the open events, whose combs no limit was fixed on, with
         twice as many tones in each: the test that counts
  chain  the open windows again, but the tone's place is not given: the
         pipeline's own seed search looks for it first, as it does for a hit
  folds  the dev windows in ten parts, each scored with the limits the other
         nine would pick: what choosing the limits adds to the error

dev and test also score the test signals planted on the sky anywhere (halves
as in tools/d14_null.py). Intervals for the tones come from drawing whole windows
again, since tones of one window share its comb.

Cases that D14 itself closed count as open here, and are left out of dev.
A comb closer than about 140 Hz has too few phases for the share to reach the
limit, so the rates are also given for the tones where the rule can act.

usage: python tools/d14_rule.py dev|test|open|chain|folds [--stored]
"""

import itertools
import json
import random
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from coldcase import finecomb as fc  # noqa: E402
from coldcase import investigate  # noqa: E402
from d1_replay import planted, wilson  # noqa: E402
from d14_null import items as null_items  # noqa: E402

EV = ROOT / "cases" / "evidence"
PER_WINDOW = 12
CHANNEL_HZ = 2.7939677
WRONG_MAX = 0.003
GRID = [
    dict(height=h, share=s, off=o, excess=e, n_off=n)
    for h, s, o, e, n in itertools.product(
        (0.2, 0.3, 0.4, 0.5),
        (0.015, 0.02, 0.03, 0.05),
        (0.5, 0.6, 1.0),
        (1.0, 1.5, 2.0, 3.0, np.inf),
        (1, 2),
    )
]

KINDS = ("sky", "same drift", "other drift", "real")


def items(which):
    if which in ("open", "chain"):
        return [
            ("open", c["id"])
            for name in ("ledger", "second", "third", "blind")
            for c in json.loads((ROOT / "site_data" / f"{name}.json").read_text())[
                "cases"
            ]
            if c.get("status") == "open" or c.get("rule") == "D14"
        ]
    out = [j for j in null_items(which) if j[0] == "sky"]
    seen = set()
    kinds = ("local",) if which == "dev" else ("burst", "none")
    for name in ("ledger", "second", "third"):
        for c in json.loads((ROOT / "site_data" / f"{name}.json").read_text())["cases"]:
            if (
                c.get("status") == "closed"
                and c.get("kind") in kinds
                and c.get("rule") != "D14"
                and c["id"] not in seen
            ):
                seen.add(c["id"])
                out.append(("real", c["id"]))
    return out


def can_act(r):
    """Has the comb enough phases, and is it on the star and off it?"""
    return bool(
        r["step_hz"]
        and r["height"] >= fc.RULE_HEIGHT
        and r["step_hz"] * fc.RULE_SHARE >= CHANNEL_HZ
        and any(s["role"] == "OFF" and s["height"] >= fc.RULE_HEIGHT for s in r["scans"])
    )


def found(b, scans, cuts, i, half, fn, dn):
    """The record of whatever the seed search finds for a tone at fn (start of
    scan i), and how far from the tone that is, in Hz."""
    case = dict(
        b["case"], freq_mhz=fn, drift=dn, freq_exact=True, mjd=cuts[i]["tstart"]
    )
    si, info = investigate.pick_seed(case, scans, cuts, half)
    if not info or not info.get("recovered"):
        return {"step_hz": None, "scans": [], "miss_hz": None}
    dt = (cuts[si]["tstart"] - cuts[i]["tstart"]) * 86400.0
    miss = (info["freq_mhz"] - fn) * 1e6 - dn * dt
    r = fc.measure_cuts(scans, cuts, scans[si]["pos"], info["freq_mhz"], info["drift"])
    return {**r, "miss_hz": round(miss, 1)}


def one(job, chain=False):
    kind, cid = job
    try:
        b = json.loads((EV / cid / "evidence.json").read_text())
        seed = b["seed"]
        if not seed.get("recovered") or (kind == "sky" and not planted(b)):
            return []
        got = investigate._cached_cuts(b["case"], b)
        if got is None:
            return []
        scans, cuts, half = got
        pos, f0, d = seed["seed_pos"], seed["freq_mhz"], seed["drift"]
        r = fc.measure_cuts(scans, cuts, pos, f0, d)
        out = [(kind, cid, r)]
        if kind == "sky" or not (
            r["step_hz"]
            and any(
                s["role"] == "OFF" and s["height"] >= fc.HEIGHT_MIN for s in r["scans"]
            )
        ):
            return out
        rng = random.Random("rule" + cid)
        clean = [None if "error" in c else c["data"].copy() for c in cuts]
        i = next(n for n, s in enumerate(scans) if s["pos"] == pos)
        t0 = min(c["tstart"] for c in cuts if "error" not in c)
        for n in range(PER_WINDOW * (2 if kind == "open" else 1)):
            for c, x in zip(cuts, clean):
                if x is not None:
                    c["data"] = x.copy()
            dn = d if n % 3 else round(rng.uniform(-1.0, 1.0), 4)
            fn = f0 + rng.choice((-1, 1)) * rng.uniform(100, 2000) * 1e-6
            spec = {
                "f0_mhz": fn - dn * (cuts[i]["tstart"] - t0) * 86400.0 * 1e-6,
                "drift": dn,
                "snr": round(rng.uniform(15, 80), 1),
                "present_on": [1] * 6,
                "scint": [1.0] * 6,
            }
            investigate.apply_injection({"inject": spec}, scans, cuts)
            out.append(
                (
                    "same drift" if n % 3 else "other drift",
                    cid,
                    found(b, scans, cuts, i, half, fn, dn)
                    if chain
                    else fc.measure_cuts(scans, cuts, pos, fn, dn),
                )
            )
        return out
    except Exception as e:  # noqa: BLE001
        return [("error", cid, f"{type(e).__name__}: {e}"[:160])]


def by_window(rows, kind, **g):
    w = {}
    for k, cid, r in rows:
        if k == kind:
            a = w.setdefault(cid, [0, 0])
            a[0] += fc.strict(r, **g)
            a[1] += 1
    return np.array(list(w.values()) or [[0, 0]])


def spread(w, n=2000):
    """95% interval of the share, whole windows drawn again."""
    rng = np.random.default_rng(1)
    d = w[rng.integers(0, len(w), (n, len(w)))].sum(1)
    return np.percentile(d[:, 0] / np.maximum(d[:, 1], 1), (2.5, 97.5))


def pick(rows):
    """The settings that keep to WRONG_MAX, the most closures first."""
    res = []
    for g in GRID:
        t = {k: by_window(rows, k, **g) for k in KINDS}
        tones = np.vstack([t["same drift"], t["other drift"]]).sum(0)
        hard = t["same drift"].sum(0)
        worst = max(tones[0] / tones[1], hard[0] / hard[1])
        res.append((worst <= WRONG_MAX, t["real"].sum(0)[0], -worst, g, t))
    return sorted(res, key=lambda x: x[:3], reverse=True)


def folds():
    rows = json.loads((ROOT / "cases" / "d14_rule_dev.json").read_text())
    ids = sorted({r[1] for r in rows if r[0] != "sky"})
    random.Random(0).shuffle(ids)
    tot = {k: np.zeros(2, int) for k in KINDS[1:]}
    for f in range(10):
        out = set(ids[f::10])
        g = pick([r for r in rows if r[1] not in out])[0][3]
        for k in tot:
            tot[k] += by_window([r for r in rows if r[1] in out], k, **g).sum(0)
    for k, (hit, n) in tot.items():
        print(f"  {k}: would close {wilson(int(hit), int(n))}")


def main():
    which = sys.argv[1]
    if which == "folds":
        return folds()
    path = ROOT / "cases" / f"d14_rule_{which}.json"
    if "--stored" in sys.argv:
        rows = json.loads(path.read_text())
    else:
        jobs = items(which)
        random.Random(0).shuffle(jobs)
        with ProcessPoolExecutor(max_workers=6) as ex:
            work = partial(one, chain=which == "chain")
            rows = [r for x in ex.map(work, jobs, chunksize=4) for r in x]
        path.write_text(json.dumps(rows))
    err = [r for r in rows if r[0] == "error"]
    print(f"{which}: {len(rows)} measured, {len(err)} errors {err[:2]}")
    if which == "dev":
        for r in pick(rows)[:8]:
            print(r[2], r[3], {k: "/".join(map(str, w.sum(0))) for k, w in r[4].items()})
    for k in KINDS + ("open",):
        w = by_window(rows, k)
        hit, n = w.sum(0)
        if not n:
            continue
        line = f"  {k}: would close {wilson(int(hit), int(n))}"
        if k.endswith("drift"):
            lo, hi = spread(w)
            line += f"; {len(w)} windows, {int((w[:, 0] > 0).sum())} with one"
            line += f", by window {lo:.2%} to {hi:.2%}"
            able = [r for q, _, r in rows if q == k and can_act(r)]
            hit = sum(fc.strict(r) for r in able)
            if able:
                line += f"; where it can act {wilson(hit, len(able))}"
            if which == "chain":
                far = [r for q, _, r in rows if q == k and abs(r["miss_hz"] or 0) > 25]
                line += f"; another line found {len(far)}, closed "
                line += f"{sum(fc.strict(r) for r in far)}"
        print(line)


if __name__ == "__main__":
    main()
