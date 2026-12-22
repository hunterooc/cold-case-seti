"""Fix and test the fine-comb check's limits (coldcase/finecomb.py, D14).

Everything is split in two halves by a hash of the case's name, so a case and
its test signals never sit in both. `dev` fixes the limits, `test` scores the
limits written in finecomb.py on the other half.

  sky      the test signals planted on the sky, where the search found the
           planted line itself (tools/d1_replay.py, planted)
  in comb  the hard case: windows of real events that hold a comb on the star
           and off it, with a tone planted on the star only, 100 to 2,000 Hz
           from the event's line, PER_EVENT per window. Half of them drift as
           the comb's line does, and so keep their place on it in every scan
  closed   real events closed as local by the other rules: the power
  open     never read here

usage: python tools/d14_null.py dev|test
"""

import hashlib
import json
import random
import sqlite3
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from coldcase import finecomb as fc  # noqa: E402
from coldcase import investigate  # noqa: E402
from d1_replay import planted, wilson  # noqa: E402

EV = ROOT / "cases" / "evidence"
PER_EVENT = 6
SLACKS = (0, 1)
GRID = [
    (sl, h, sh, off)
    for sl in SLACKS
    for h in (0.2, 0.3, 0.5)
    for sh in (0.02, 0.03, 0.05, 0.08, 0.12)
    for off in (0.0, 0.5, 1.0)
]
IN_COMB_MAX = 0.03  # wrongly flagged inside a comb, on the development half
TABLES = ("controls", "followup_controls", "s3_pilot_controls", "external_controls")


def half(parent):
    return (
        "dev" if int(hashlib.sha1(parent.encode()).hexdigest(), 16) % 2 else "test"
    )


def items(which):
    led = sqlite3.connect(f"file:{ROOT / 'cases' / 'ledger.sqlite'}?mode=ro", uri=True)
    out = []
    for t in TABLES:
        col = "grp" if t == "controls" else "event"
        out += [
            ("sky", cid)
            for cid, parent, kind in led.execute(f"select case_id, {col}, kind from {t}")
            if kind != "leak" and half(str(parent)) == which
        ]
    seen = set()
    for name in ("ledger", "second", "third"):
        for c in json.loads((ROOT / "site_data" / f"{name}.json").read_text())["cases"]:
            if (
                c.get("status") == "closed"
                and c.get("kind") == "local"
                and c.get("rule") != "D14"
                and c["id"] not in seen
                and half(c["id"]) == which
            ):
                seen.add(c["id"])
                out.append(("closed", c["id"]))
    return out


def both(scans, cuts, pos, f0, drift):
    return [fc.measure_cuts(scans, cuts, pos, f0, drift, sl) for sl in SLACKS]


def one(job):
    kind, cid = job
    p = EV / cid / "evidence.json"
    try:
        b = json.loads(p.read_text())
        seed = b["seed"]
        if not seed.get("recovered") or (kind == "sky" and not planted(b)):
            return []
        got = investigate._cached_cuts(b["case"], b)
        if got is None:
            return []
        scans, cuts, _ = got
        pos, f0, d = seed["seed_pos"], seed["freq_mhz"], seed["drift"]
        recs = both(scans, cuts, pos, f0, d)
        out = [(kind, cid, recs)]
        r = recs[0]
        if kind == "sky" or not (
            r["step_hz"]
            and r["height"] >= 0.2
            and any(s["role"] == "OFF" and s["height"] >= 0.2 for s in r["scans"])
        ):
            return out
        rng = random.Random(cid)
        clean = [None if "error" in c else c["data"].copy() for c in cuts]
        i = next(n for n, s in enumerate(scans) if s["pos"] == pos)
        for n in range(PER_EVENT):
            for c, x in zip(cuts, clean):
                if x is not None:
                    c["data"] = x.copy()
            dn = d if n % 2 == 0 else round(rng.uniform(-1.0, 1.0), 4)
            fn = f0 + rng.choice((-1, 1)) * rng.uniform(100, 2000) * 1e-6
            t0 = min(c["tstart"] for c in cuts if "error" not in c)
            spec = {
                # the tone's place at the start of the scan it is tested in
                "f0_mhz": fn - dn * (cuts[i]["tstart"] - t0) * 86400.0 * 1e-6,
                "drift": dn,
                "snr": round(rng.uniform(15, 80), 1),
                "present_on": [1] * 6,
                "scint": [1.0] * 6,
            }
            investigate.apply_injection({"inject": spec}, scans, cuts)
            out.append(
                (
                    "in comb, its drift" if n % 2 == 0 else "in comb, other drift",
                    cid,
                    both(scans, cuts, pos, fn, dn),
                )
            )
        return out
    except Exception as e:  # noqa: BLE001
        return [("error", cid, f"{type(e).__name__}: {e}"[:160])]


def holds(recs, sl, h):
    r = recs[SLACKS.index(sl)]
    return bool(
        r["step_hz"]
        and r["height"] >= h
        and any(s["role"] == "OFF" and s["height"] >= h for s in r["scans"])
    )


def table(rows, sl, h, sh, off):
    out = {}
    for kind in ("sky", "in comb, its drift", "in comb, other drift", "closed"):
        k = [r[2] for r in rows if r[0] == kind]
        hit = sum(fc.decide(r[SLACKS.index(sl)], h, sh, off) for r in k)
        out[kind] = (hit, len(k), sum(holds(r, sl, h) for r in k))
    return out


def main():
    which = sys.argv[1]
    path = ROOT / "cases" / f"d14_{which}.json"
    if "--stored" in sys.argv:
        rows = json.loads(path.read_text())
    else:
        with ProcessPoolExecutor(max_workers=5) as ex:
            rows = [r for x in ex.map(one, items(which), chunksize=8) for r in x]
        path.write_text(json.dumps(rows))
    err = [r for r in rows if r[0] == "error"]
    print(f"{which}: {len(rows)} measured, {len(err)} errors {err[:2]}")
    if which == "dev":
        ok = []
        for g in GRID:
            t = table(rows, *g)
            c = [t["in comb, its drift"], t["in comb, other drift"]]
            worst = max(x[0] / max(1, x[1]) for x in c)
            if worst <= IN_COMB_MAX:
                ok.append((t["closed"][0], -worst, g, t))
        for n, w, g, t in sorted(ok, key=lambda x: x[:2], reverse=True)[:8]:
            print(f"slack {g[0]} height {g[1]} share {g[2]} off {g[3]}: ", end="")
            print("; ".join(f"{k} {v[0]}/{v[1]}" for k, v in t.items()))
        return
    t = table(rows, fc.SEED_SLACK, fc.HEIGHT_MIN, fc.SHARE_MAX, fc.OFF_MIN)
    for k, (hit, n, held) in t.items():
        print(f"  {k}: flagged {wilson(hit, n)}; {held} hold a comb on and off the star")


if __name__ == "__main__":
    main()
