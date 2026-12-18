"""Test signals for rule R1 (back on another day at the Earth-shifted
frequency, on the star only). R1 flags and never closes, so here a false
result is a false flag.

For a sample of open events that have another usable day, the event is moved
to pretend telescope frequencies 8 to 15 kHz away, at its own drift, and
measured on the same other days as the real event:

  null   nothing is added. A pretend event has no sky signal, so every R1
         flag is a false one, made by unrelated lines.
  sky    a tone is added at the shifted frequency, on the star only, on one
         other day that has scans away from the star (coldcase/repeat.py,
         inject='sky'). R1 should flag it.

Downloads cutouts at the pretend frequencies; nothing is written to the
ledger or to cases/evidence/. Takes turns with the runner. Writes
cases/r1_test.json. Run it with taskpolicy -b (project rule for long jobs).

usage: taskpolicy -b uv run python tools/r1_test.py [--events 30] [--per-event 4] [--max-gb 15]
"""

import copy
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

from coldcase import ledger, remote, repeat, triage

OUT = Path(__file__).resolve().parent.parent / "cases" / "r1_test.json"
SALT = "r1-2026-12-17:"


def rng_for(text):
    return np.random.default_rng(
        int(hashlib.sha1((SALT + text).encode()).hexdigest()[:8], 16)
    )


def sample(n):
    """Open events whose repeat check found at least one usable other day."""
    ids = [
        r[0]
        for r in ledger.connect().execute(
            "select case_id from queue where status in ('open','open_unread') "
            "order by case_id"
        )
    ]

    def days(cid):
        p = remote.ROOT / "cases" / "evidence" / cid / "repeat.json"
        if not p.exists():
            return 0
        return json.loads(p.read_text()).get("summary", {}).get("days_counted", 0)

    pool = [i for i in ids if days(i) > 0]
    return [pool[i] for i in rng_for("events").permutation(len(pool))[:n]]


def one(cid, b, off_hz):
    p = copy.deepcopy(b)
    p["seed"]["freq_mhz"] = b["seed"]["freq_mhz"] + off_hz * 1e-6
    q = dict(verbose=False, save=False, bundle=p)
    rp = repeat.run(cid, **q)
    rp_sky = repeat.run(cid, inject="sky", **q)
    r1, s1 = triage.sky_repeat_rule(p, rp)
    r1s, s1s = triage.sky_repeat_rule(p, rp_sky)
    return {
        "case": cid,
        "offset_hz": round(off_hz, 1),
        "r1_null": {"flagged": bool(r1), **s1},
        "r1_sky": {
            "injected": bool(rp_sky.get("injected")),
            "flagged": bool(r1s),
            **s1s,
        },
        "net_mb": round(rp["summary"]["net_mb"] + rp_sky["summary"]["net_mb"], 1),
    }


def tally(rows, say=print):
    xs = [r["r1_null"] for r in rows if r["r1_null"]["days_counted"] > 0]
    say(
        f"R1 null: {sum(x['flagged'] for x in xs)} of {len(xs)} pretend events "
        "with a usable other day flagged (false)"
    )
    xs = [r["r1_sky"] for r in rows if r["r1_sky"]["injected"]]
    say(f"R1 sky: {sum(x['flagged'] for x in xs)} of {len(xs)} injected tones flagged")


def main():
    args = sys.argv[1:]

    def opt(name, default, kind=int):
        return kind(args[args.index(name) + 1]) if name in args else default

    n_ev, per, cap_gb = (
        opt("--events", 30),
        opt("--per-event", 4),
        opt("--max-gb", 15.0, float),
    )
    ids = [a for a in args if a.startswith("q")] or sample(n_ev)
    rows, used = [], 0.0
    with repeat._turn():
        for cid in ids:
            if used / 1e3 >= cap_gb:
                print(f"stopped at {cap_gb} GB; {cid} and later not done", flush=True)
                break
            b = json.loads(
                (remote.ROOT / "cases" / "evidence" / cid / "evidence.json").read_text()
            )
            offs = rng_for(cid).uniform(8e3, 15e3, per) * np.array(
                [(-1) ** i for i in range(per)]
            )
            for off in offs:
                try:
                    r = one(cid, b, float(off))
                except Exception as e:  # recorded, not hidden
                    r = {
                        "case": cid,
                        "offset_hz": round(float(off), 1),
                        "error": repr(e),
                    }
                    print(cid, "error", repr(e)[:200], flush=True)
                rows.append(r)
                used += r.get("net_mb", 0)
                if "error" not in r:
                    print(
                        f"{cid} {r['offset_hz']:+8.0f} Hz | null flagged "
                        f"{r['r1_null']['flagged']} | sky flagged {r['r1_sky']['flagged']} "
                        f"| {r['net_mb']} MB",
                        flush=True,
                    )
                OUT.write_text(json.dumps(rows, indent=1))
    tally([r for r in rows if "error" not in r])


if __name__ == "__main__":
    main()
