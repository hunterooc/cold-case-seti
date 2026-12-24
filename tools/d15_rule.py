"""Could the other-galaxies check (coldcase/othergalaxies.py, D15) close a case?

Nothing is picked here: the limits are rule D3's, written down before this
script first ran.

  dev, test   the first version, whose chance was that of one unrelated
              galaxy, was scored on these halves on 24 December 2026 (test:
              0 of 832 planted, 18 of 37,280 moved). Both have been seen, so
              neither can judge the version that is here now
  fresh       what counts for this version: only blocks searched after FRESH,
              the moment it was written. To be run once, when the search run
              that began on 24 December has ended; it refuses with fewer than
              FRESH_MIN planted signals

  planted   the test signals planted on the sky in the blind search and found
            by it (dev and test: halves by a hash of their id). A closure
            is wrong. The bar, set in advance: at most WRONG_MAX
  moved     every real line moved by 20 to 500 kHz, either way, MOVES times:
            how often a place with no line of its own matches. Bar: MOVED_MAX
  close by  the same, moved by 1 to 10 kHz, into the line's own crowd, which
            is what the chance estimate is up against. Bar: CLOSE_MAX
  local     real lines that D1 closed: how many D15 would close too. Planted
            leaks cannot measure this, each being planted toward one galaxy

Reads the ledger and the stored evidence; writes nothing.

usage: python tools/d15_rule.py dev|test|fresh
"""

import hashlib
import json
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from coldcase import ledger  # noqa: E402
from coldcase import othergalaxies as og  # noqa: E402
from d1_replay import wilson  # noqa: E402

WRONG_MAX, MOVED_MAX, CLOSE_MAX, MOVES = 0.005, 0.01, 0.05, 20
FRESH, FRESH_MIN = "2026-12-24T13:21:54", 400  # UTC


def half(cid):
    return "dev" if hashlib.md5(cid.encode()).digest()[0] % 2 else "test"


def rate(name, n, of, bar=None):
    verdict = "" if bar is None else ("  PASS" if n <= bar * of else "  FAIL")
    print(f"{name}: {wilson(n, of)}{verdict}")


def main():
    if sys.argv[1:] not in (["dev"], ["test"], ["fresh"]):
        raise SystemExit(__doc__)
    which = sys.argv[1]
    led = ledger.connect()
    lines = og.pool(led)
    freqs = np.array([y["freq"] for y in lines])
    late = {
        (c, round(f, 3))
        for c, f in led.execute(
            "select cadence, block_mhz from bl_extra_blocks "
            "where error is null and updated > ?",
            (FRESH,),
        )
    }
    block = {
        i: (c, round(f, 3))
        for t in ("bl_extra", "bl_extra_controls")
        for i, c, f in led.execute(f"select case_id, cadence, block_mhz from {t}")
    }
    mine_is = lambda cid: (
        block[cid] in late
        if which == "fresh"
        else block[cid] not in late and half(cid) == which
    )
    if which == "fresh":
        n = led.execute(
            "select case_id from bl_extra_controls where found = 1 and kind like 'sky%'"
        ).fetchall()
        n = sum(mine_is(i) for (i,) in n)
        print(f"{len(late)} blocks since {FRESH} UTC, {n} planted sky signals found")
        if n < FRESH_MIN:
            raise SystemExit(f"too early: at least {FRESH_MIN} are needed")
    hit = lambda x: og.measure(x, lines, freqs)["closes"]
    print(f"{len(lines)} real lines in the pool")
    sky = []
    target = dict(led.execute("select cadence, target from bl_extra_blocks").fetchall())
    for kind in ("sky_persistent", "sky_intermittent"):
        got = []
        for cid, cad in led.execute(
            "select case_id, cadence from bl_extra_controls where found = 1 and kind = ?",
            (kind,),
        ).fetchall():
            if mine_is(cid):
                b = json.loads(
                    (ROOT / "cases" / "evidence" / cid / "evidence.json").read_text()
                )
                x = og.line_of(cid, target[cad], b)
                if x:
                    got.append((cid, hit(x)))
        rate(f"planted, {kind}", sum(h for _, h in got), len(got))
        print("   ", [c for c, h in got if h][:12])
        sky += got
    rate("planted, all", sum(h for _, h in sky), len(sky), WRONG_MAX)
    rng = random.Random({"dev": 15, "test": 1515, "fresh": 151515}[which])
    mine = [x for x in lines if mine_is(x["id"])]
    for name, lo, hi, bar in (
        ("moved 20 to 500 kHz", 0.02, 0.5, MOVED_MAX),
        ("moved 1 to 10 kHz", 0.001, 0.01, CLOSE_MAX),
    ):
        n = sum(
            hit({**x, "freq": x["freq"] + rng.choice((-1, 1)) * rng.uniform(lo, hi)})
            for x in mine
            for _ in range(MOVES)
        )
        rate(name, n, MOVES * len(mine), bar)
    d1 = {
        r[0]
        for r in led.execute(
            "select case_id from bl_extra where status = 'closed' and why like '%\"D1:%'"
        )
    }
    loc = [x for x in mine if x["id"] in d1]
    rate("closed by D1, D15 too", sum(map(hit, loc)), len(loc))


if __name__ == "__main__":
    main()
