"""Development set, null test and injection test of the co-occurrence rule
(coldcase/cooccur.py, would be D11).

  dev     the reading at the three widths for
            - events other rules have already closed as local (queue and
              follow-up list): how many would D11 close?
            - every injected control that was measured as injected: a
              control's frequency was drawn, so any closure is a false one.
          The width kept is the narrowest of those that close the most
          already-closed events while closing no control. If none closes no
          control, no width is kept and the rule is not adopted.
  null    each already-closed event is moved to pretend frequencies 20 to
          500 kHz away, toward the same star, and read at the width kept.
          Every closure is a false one.
  inject  the same pretend frequencies, with a line added to the hit tables
          in half the other-star scans where one band of interference that
          was on in the event's own scans is on: the case the rule is for.
          Every one should be closed.

Nothing near the signals that prompted the rule is used (LEFT_OUT). Open
events and outside signals are not read. Hit tables only; the ledger is not
touched. Writes cases/d11_dev.json, cases/d11_null.json, cases/d11_inject.json.

usage: python tools/d11_null.py dev
       python tools/d11_null.py null [--per-event 20] [--width HZ]
       python tools/d11_null.py inject [--per-event 5] [--width HZ]
"""

import json
import sys
from pathlib import Path

import numpy as np

from coldcase import cooccur, db, ledger, recur

ROOT = Path(__file__).resolve().parent.parent
# MHz ranges: 1412.484 (xp02, xp03), the block near 2200.92 (s3r251, s3r287
# and the HIP33955 signal) and the scout-08 line (s3r236), each +-10 kHz
LEFT_OUT = ((1412.474, 1412.494), (2200.907, 2200.958), (2178.802, 2178.822))
FAMILY = 200


def left_out(f):
    return any(lo <= f <= hi for lo, hi in LEFT_OUT)


def closed_local(led):
    """(id, target, mjd, MHz) of events closed as local by the other rules."""
    out = []
    for cid, target, f, mjd, verdict in led.execute(
        "select q.case_id, q.target, q.freq_mhz, q.mjd, (select v.verdict from verdicts v "
        "where v.case_id=q.case_id order by v.created desc limit 1) "
        "from queue q where q.status='closed' order by q.case_id"
    ):
        if verdict in ("rfi_identified", "rfi_probable") and not left_out(f):
            out.append((cid, target, mjd, f))
    for cid, target, mjd, f in led.execute(
        "select case_id, target, mjd, freq_mhz from followup where status='closed' "
        "and verdict in ('rfi_identified','rfi_probable') order by case_id"
    ):
        if not left_out(f):
            out.append((cid, target, mjd, f))
    return out


def controls(led):
    """(id, target, mjd, MHz) of injected controls measured as injected."""
    grp = {
        g: (t, m)
        for g, t, m in led.execute(
            "select grp, min(target), min(mjd) from queue group by grp"
        )
    }
    return [
        (cid, *grp[g], f)
        for cid, g, f in led.execute(
            "select case_id, grp, freq_mhz from controls where masked=0 order by case_id"
        )
        if g in grp and not left_out(f)
    ]


def slim(o):
    return [
        {
            "half_hz": w["half_hz"],
            "scans_with_line": w["scans_with_line"],
            "block": w["block"]
            and {
                k: w["block"][k] for k in ("mhz", "log10_fisher", "scans_with_both", "days")
            },
            "P": w["P"],
            "draws_read": w["draws_read"],
            "meets": cooccur.meets(w),
        }
        for w in o["widths"]
    ]


def dev():
    led, con = ledger.connect(), db.connect()
    res = {"closed_local": [], "controls": []}
    for name, items in (
        ("closed_local", closed_local(led)),
        ("controls", controls(led)),
    ):
        for i, (cid, target, mjd, f) in enumerate(items):
            o = cooccur.measure(con, target, mjd, f, cid)
            if o is None:
                continue
            res[name].append(
                {"case_id": cid, "target": target, "freq_mhz": f, "widths": slim(o)}
            )
            if i % 100 == 0:
                print(name, i, len(items), flush=True)
    summary = []
    for j, w_hz in enumerate(cooccur.WIDTHS_HZ):
        row = {"half_hz": w_hz}
        for name in res:
            ws = [r["widths"][j] for r in res[name]]
            row[name] = {
                "n": len(ws),
                "with_block": sum(w["block"] is not None for w in ws),
                "meet_d11": sum(w["meets"] for w in ws),
            }
        summary.append(row)
        print(row)
    ok = [r for r in summary if r["controls"]["meet_d11"] == 0]
    kept = (
        max(ok, key=lambda r: (r["closed_local"]["meet_d11"], -r["half_hz"]))
        if ok
        else None
    )
    if kept and kept["closed_local"]["meet_d11"] == 0:
        kept = None  # a width that closes nothing is not a rule
    res["summary"], res["width_kept_hz"] = summary, kept and kept["half_hz"]
    print("width kept:", res["width_kept_hz"])
    (ROOT / "cases" / "d11_dev.json").write_text(json.dumps(res, indent=1))


def _width(a):
    if "--width" in a:
        return float(a[a.index("--width") + 1])
    if cooccur.W_HZ is None:
        raise SystemExit(
            "no width kept (cooccur.W_HZ); pass --width to test one anyway"
        )
    return cooccur.W_HZ


def _pretend(cid, f, k, rng):
    while True:
        ff = f + rng.choice((-1, 1)) * rng.uniform(2e4, 5e5) / 1e6
        if not left_out(ff):
            return ff


def null(per_event, w):
    led, con = ledger.connect(), db.connect()
    rows, closed = [], 0
    for i, (cid, target, mjd, f) in enumerate(closed_local(led)):
        bname, on = cooccur.on_scans(con, target, mjd)
        if bname is None:
            continue
        ev = cooccur.Event(con, cooccur.band(con, bname), target, f, on)
        rng = np.random.default_rng(recur.seed_of("null11" + cid))
        for k in range(per_event):
            ff = _pretend(cid, f, k, rng)
            x = cooccur.read(ev, ff, recur.seed_of(f"{cid}:{k}"), (w,))["widths"][0]
            hit = cooccur.meets(x)
            closed += hit
            rows.append(
                {
                    "event": cid,
                    "freq_mhz": ff,
                    "scans_with_line": x["scans_with_line"],
                    "block": x["block"] and x["block"]["mhz"],
                    "P": x["P"],
                    "closed": hit,
                }
            )
        if i % 20 == 0:
            print(i, len(rows), closed, flush=True)
    n = len(rows)
    rate = closed / n
    out = {
        "width_hz": w,
        "pretend_frequencies": n,
        "with_block": sum(r["block"] is not None for r in rows),
        "closed": closed,
        "rate": rate,
        "family": FAMILY,
        "family_rate": 1 - (1 - rate) ** FAMILY,
        "family_rate_if_one_more": 1 - (1 - (closed + 1) / n) ** FAMILY,
        "rows": rows,
    }
    print({k: v for k, v in out.items() if k != "rows"})
    (ROOT / "cases" / "d11_null.json").write_text(json.dumps(out, indent=1))


def inject(per_event, w):
    """A line added at a pretend frequency in half the scans of one block."""
    led, con = ledger.connect(), db.connect()
    rows = []
    for i, (cid, target, mjd, f) in enumerate(closed_local(led)):
        bname, on = cooccur.on_scans(con, target, mjd)
        if bname is None:
            continue
        B = cooccur.band(con, bname)
        ev = cooccur.Event(con, B, target, f, on)
        hf, hr = ev.hf.copy(), ev.hr.copy()
        own = B.star == recur.star_of(target)
        rng = np.random.default_rng(recur.seed_of("inject11" + cid))
        for k in range(per_event):
            ff = _pretend(cid, f, k, rng)
            cols = np.flatnonzero(
                ev.lit & (np.abs(B.mhz - ff) * 1e6 > cooccur.GUARD_HZ)
            )
            if not len(cols):
                rows.append(
                    {
                        "event": cid,
                        "freq_mhz": ff,
                        "block": None,
                        "closed": False,
                        "why": "no block on in the event's own scans",
                    }
                )
                continue
            c = int(rng.choice(cols))
            on_rows = np.flatnonzero((B.M[:, c] == 1) & ~own)
            pick = rng.choice(
                on_rows, max(cooccur.MIN_SCANS, len(on_rows) // 2), replace=False
            )
            add_f = ff + rng.uniform(-0.2 * w, 0.2 * w, len(pick)) / 1e6
            o = np.argsort(np.concatenate([hf, add_f]))
            ev.hf, ev.hr = np.concatenate([hf, add_f])[o], np.concatenate([hr, pick])[o]
            x = cooccur.read(ev, ff, recur.seed_of(f"inj{cid}:{k}"), (w,))["widths"][0]
            ev.hf, ev.hr = hf, hr
            rows.append(
                {
                    "event": cid,
                    "freq_mhz": ff,
                    "block": round(float(B.mhz[c]), 3),
                    "added": int(len(pick)),
                    "kept_block": x["block"] and x["block"]["mhz"],
                    "P": x["P"],
                    "closed": cooccur.meets(x),
                }
            )
        if i % 20 == 0:
            print(i, len(rows), sum(r["closed"] for r in rows), flush=True)
    n = len(rows)
    out = {
        "width_hz": w,
        "injected": n,
        "closed": sum(r["closed"] for r in rows),
        "no_block_on": sum(r["block"] is None for r in rows),
        "rows": rows,
    }
    print({k: v for k, v in out.items() if k != "rows"})
    (ROOT / "cases" / "d11_inject.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["dev"]:
        dev()
    elif a[:1] == ["null"]:
        null(
            int(a[a.index("--per-event") + 1]) if "--per-event" in a else 20, _width(a)
        )
    elif a[:1] == ["inject"]:
        inject(
            int(a[a.index("--per-event") + 1]) if "--per-event" in a else 5, _width(a)
        )
    else:
        print(__doc__)
