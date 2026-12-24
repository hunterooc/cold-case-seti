"""Other-galaxies check (D15): did the blind search find the same line toward
other galaxies?

Rule D3 closes a case of the survey when its hit tables list the same
frequency and drift toward two or more other stars. The blind search of
galaxies (tools/bl_extra.py) has no hit tables, so D3 could not run on it.
Here the search's own lines take their place, open and closed alike; the test
signals planted in it never count.

The limits are D3's (triage.SAME_HZ, drift_tol, CHANCE_MAX, D3_MIN_STARS),
taken before any line was scored with them. Two things are new. Many of these
galaxies lie in groups, some closer together than the telescope's beam, and
one real source could then be seen toward two of them; so the galaxies
counted must lie MIN_SEP_DEG or more from the line's own and from each other.
And the chance is that of two unrelated galaxies matching, which is what the
rule asks for, where D3 takes the chance of one. With D3's chance the rule
closed 2 of 213 open lines and passed its test (24 December 2026); the change
was made after that count was seen, so it is scored only on blocks searched
later (tools/d15_rule.py fresh).

A verdict can change as the search goes on, from open to closed only: new
blocks add lines. It is therefore not part of the first pass. `list` shows
what the rule would close and writes nothing. `apply` closes the cases named
by hand, after a person has read that list: it writes
cases/evidence/<id>/othergalaxies.json and the ledger.

usage: python -m coldcase.othergalaxies list
       python -m coldcase.othergalaxies apply CASE_ID...
"""

import json
import math
import sys
import time

import numpy as np

from .remote import ROOT

NAME = "othergalaxies.json"
MIN_SEP_DEG = 1.0
NEAR_HZ = 10000.0  # the neighbourhood the chance is estimated from, as in D3


def sep_deg(a, b):
    """Angle between two (ra, dec) in degrees."""
    (r1, d1), (r2, d2) = np.radians(a), np.radians(b)
    s = (
        np.sin((d1 - d2) / 2) ** 2
        + np.cos(d1) * np.cos(d2) * np.sin((r1 - r2) / 2) ** 2
    )
    return float(np.degrees(2 * np.arcsin(np.sqrt(min(1.0, s)))))


def line_of(cid, target, bundle):
    """What the check needs of a stored case, or None when no line was found."""
    s, p = bundle["seed"], bundle["pointing"]
    if not s.get("recovered"):
        return None
    return {
        "id": cid,
        "target": target.upper(),
        "freq": s["freq_mhz"],
        "drift": s["drift"],
        "at": (p["ra_hours"] * 15.0, p["dec_deg"]),
    }


def pool(led):
    """Every real line of the blind search, sorted by frequency."""
    out = []
    for cid, target in led.execute("select case_id, target from bl_extra").fetchall():
        path = ROOT / "cases" / "evidence" / cid / "evidence.json"
        if path.exists():
            x = line_of(cid, target, json.loads(path.read_text()))
            if x:
                out.append(x)
    return sorted(out, key=lambda x: x["freq"])


def apart(at, others):
    """The largest-first choice of galaxies that lie MIN_SEP_DEG or more from
    `at` and from each other. others: [(target, (ra, dec))], in order."""
    kept = []
    for t, p in others:
        if sep_deg(at, p) >= MIN_SEP_DEG and all(
            sep_deg(p, q) >= MIN_SEP_DEG for _, q in kept
        ):
            kept.append((t, p))
    return [t for t, _ in kept]


def chance_of(k, mean):
    """Chance of k or more unrelated matches when `mean` are expected."""
    return 1.0 - sum(math.exp(-mean) * mean**i / math.factorial(i) for i in range(k))


def measure(x, lines, freqs=None):
    """The record of line x against the lines of the search."""
    from .triage import CHANCE_MAX, D3_MIN_STARS, SAME_HZ, drift_tol

    freqs = np.array([y["freq"] for y in lines]) if freqs is None else freqs
    a, b = np.searchsorted(
        freqs, [x["freq"] - NEAR_HZ / 1e6, x["freq"] + NEAR_HZ / 1e6]
    )
    near = [
        y
        for y in lines[a:b]
        if y["target"] != x["target"]
        and abs(y["drift"] - x["drift"]) <= drift_tol(x["drift"])
    ]
    gap = lambda y: abs(y["freq"] - x["freq"]) * 1e6
    same = sorted((y for y in near if gap(y) <= SAME_HZ), key=gap)
    first = {}
    for y in same:
        first.setdefault(y["target"], y)
    kept = apart(x["at"], [(t, y["at"]) for t, y in first.items()])
    # as in D3, the galaxies expected to match by chance: those with a similar
    # drift within 10 kHz that do not match, scaled to the width of the match
    rest = {y["target"] for y in near} - set(first)
    chance = chance_of(D3_MIN_STARS, len(rest) * SAME_HZ / NEAR_HZ)
    return {
        "galaxies": kept,
        "too_close": sorted(set(first) - set(kept)),
        "matches": [
            {
                "case": first[t]["id"],
                "target": t,
                "gap_hz": round(gap(first[t]), 1),
                "drift": first[t]["drift"],
            }
            for t in kept
        ],
        "unrelated_within_10khz": len(rest),
        "chance": round(chance, 3),
        "closes": bool(len(kept) >= D3_MIN_STARS and chance < CHANCE_MAX),
    }


def closure(rec):
    """Text of rule D15 for a stored record that closes, or None."""
    if not rec or not rec.get("closes"):
        return None
    m = rec["matches"][0]
    return (
        f"D15: the blind search found the same frequency and drift toward "
        f"{len(rec['galaxies'])} other galaxies, e.g. {m['target']}, "
        f"{m['gap_hz']:.0f} Hz away; chance of two unrelated galaxies {rec['chance']:.3f}"
    )


def candidates(led):
    """(line, record) of every open line of the blind search."""
    lines = pool(led)
    freqs = np.array([y["freq"] for y in lines])
    is_open = {
        r[0]
        for r in led.execute("select case_id from bl_extra where status = 'open'")
    }
    return [(x, measure(x, lines, freqs)) for x in lines if x["id"] in is_open]


def apply(led, ids, say=print):
    """Close the named cases that the rule closes now."""
    from . import triage

    got = {x["id"]: r for x, r in candidates(led)}
    for cid in ids:
        r = got.get(cid)
        if not r or not r["closes"]:
            say(f"{cid}: not closed by D15 (or not open)")
            continue
        path = ROOT / "cases" / "evidence" / cid / NAME
        path.write_text(json.dumps(r, indent=1))
        dec = triage.decide_case(cid)
        if dec["status"] != "closed":
            path.unlink()
            say(f"{cid}: triage leaves it open, nothing written")
            continue
        led.execute(
            "update bl_extra set status=?, verdict=?, why=?, updated=? where case_id=?",
            (
                dec["status"],
                dec["verdict"],
                json.dumps(dec["direct_evidence"]),
                time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime()),
                cid,
            ),
        )
        led.commit()
        say(f"{cid}: closed, {closure(r)}")


def main():
    from . import ledger

    a = sys.argv[1:]
    if a[:1] == ["list"]:
        got = candidates(ledger.connect())
        for x, r in got:
            if r["closes"]:
                print(
                    f"{x['id']} {x['target']} {x['freq']:.6f} MHz "
                    f"drift {x['drift']:+.3f}: {closure(r)}"
                )
        print(f"{sum(r['closes'] for _, r in got)} of {len(got)} open lines")
    elif a[:1] == ["apply"] and a[1:]:
        apply(ledger.connect(), a[1:])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
