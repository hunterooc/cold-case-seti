"""Is an open event's frequency a line in Green Bank's own RFI scans?

The observatory scans its radio environment with the GBT's receivers every
few weeks and serves the spectra through NRAO's DRIFT tool
(https://drift.nrao.edu, public API, no login). For an event seen at the GBT,
this takes the scan of the same receiver nearest in time (at most MAX_DAYS
away), reads the spectrum WINDOW_KHZ either side of the event's frequency,
and looks for a line there: a channel LINE_DB or more above the median of
the channels around it, the highest within 3 channels. A line within TOL_KHZ
of the event's frequency is a match. The chance of an unrelated line that
close and that strong comes from the lines of the same window at least as
strong; the test itself (any line within TOL_KHZ) is also tried at
NULL_OFFSETS other frequencies of each window.

A match is a flag, not evidence: the scan is of the telescope's surroundings
on another day, and a line there says something at that frequency transmits
near Green Bank, not that it made this event. DRIFT's L-band scans cover
2009 to 2015 and April 2019 onward; the 1,327-star survey (2016 to 2019)
mostly falls in the gap.

usage: python -m coldcase.drift_rfi CASE_ID ...   (writes drift_rfi.json)
       python -m coldcase.drift_rfi --open        (every open case at the GBT)
       python -m coldcase.drift_rfi --summary     (counts and the null)
"""

import json
import math
import sqlite3
import sys
import time
import urllib.error
import urllib.request
from datetime import date

from .remote import ROOT

API = "https://drift.nrao.edu/api"
CACHE = ROOT / "data" / "drift"
RECEIVERS = (("Rcvr1_2", 1100.0, 1900.0), ("Rcvr2_3", 1730.0, 2800.0))
MAX_DAYS = 60
WINDOW_KHZ = 500.0
TOL_KHZ = 3.0
LINE_DB = 6.0
MEDIAN_HALF = 50
CHANCE_MAX = 0.05
NULL_OFFSETS = 20
NAME = "drift_rfi.json"
MJD0 = date(1858, 11, 17)


def _get(url, path):
    if path.exists():
        return json.loads(path.read_text())
    path.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "coldcase-drift-check"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.loads(r.read())
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                d = {}  # no data for this scan and range: remembered as such
                break
            if attempt == 2:
                raise
            time.sleep(5)
        except Exception:  # noqa: BLE001
            if attempt == 2:
                raise
            time.sleep(5)
    path.write_text(json.dumps(d))
    return d


def scans(receiver):
    """The DRIFT scans of one GBT receiver: (mjd, name, id), cached a day."""
    p = CACHE / f"scans_{receiver}.json"
    if p.exists() and time.time() - p.stat().st_mtime > 86400:
        p.unlink()
    d = _get(f"{API}/scans/?instrument=GBT&receiver={receiver}&polarization=I", p)
    out = []
    for day, xs in d["scan_by_date"].items():
        mjd = (date.fromisoformat(day) - MJD0).days
        out += [(mjd, x["scan_name"], x["scan_id"]) for x in xs]
    return sorted(out)


def spectrum(scan_id, freq_mhz):
    lo = round(freq_mhz - WINDOW_KHZ / 1e3, 3)
    hi = round(freq_mhz + WINDOW_KHZ / 1e3, 3)
    d = _get(
        f"{API}/readings/?plot_type=spectral&scan_id={scan_id}"
        f"&min_frequency={lo / 1e3:.6f}&max_frequency={hi / 1e3:.6f}",
        CACHE / "readings" / f"{scan_id}_{lo:.3f}_{hi:.3f}.json",
    )
    x = (d.get("data") or [{}])[0]
    f, y = x.get("frequency") or [], x.get("y_value") or []
    return [v * 1e3 for v in f], y


def lines(f, y):
    """Channels LINE_DB above the local median and highest within 3."""
    out = []
    n = len(y)
    for i in range(n):
        a, b = max(0, i - MEDIAN_HALF), min(n, i + MEDIAN_HALF + 1)
        if b - a < MEDIAN_HALF:
            continue
        med = sorted(y[a:b])[(b - a) // 2]
        if y[i] - med >= LINE_DB and y[i] == max(y[max(0, i - 3) : i + 4]):
            out.append((f[i], round(y[i] - med, 1)))
    return out


def nearest(found, freq_mhz):
    if not found:
        return None
    return min(found, key=lambda x: abs(x[0] - freq_mhz))


def check(freq_mhz, mjd):
    """The nearest scan in time that covers the frequency, and what it shows."""
    rec = [r for r, lo, hi in RECEIVERS if lo <= freq_mhz <= hi]
    cands = sorted(
        (abs(m - mjd), m, name, sid, r)
        for r in rec
        for m, name, sid in scans(r)
        if abs(m - mjd) <= MAX_DAYS
    )
    for _, m, name, sid, r in cands[:4]:
        f, y = spectrum(sid, freq_mhz)
        if not f or not (f[0] < freq_mhz < f[-1]):
            continue
        found = lines(f, y)
        near = nearest(found, freq_mhz)
        off = (near[0] - freq_mhz) * 1e3 if near else None
        span = (f[-1] - f[0]) * 1e3
        # lines elsewhere in the window at least as strong as the one found
        floor = near[1] if near else LINE_DB
        others = [
            x for x in found if abs(x[0] - freq_mhz) * 1e3 > TOL_KHZ and x[1] >= floor
        ]
        chance = 1 - math.exp(-len(others) * 2 * TOL_KHZ / span) if span else 1.0
        # the same test at other frequencies of the window
        step = span / (NULL_OFFSETS + 1)
        null = []
        for k in range(1, NULL_OFFSETS + 1):
            g = f[0] + k * step / 1e3
            if abs(g - freq_mhz) * 1e3 < 20:
                continue
            nn = nearest(found, g)
            null.append(bool(nn and abs(nn[0] - g) * 1e3 <= TOL_KHZ))
        return {
            "scan": name,
            "scan_id": sid,
            "receiver": r,
            "days_apart": round(m - mjd, 1),
            "channels": len(f),
            "channel_khz": round(span / max(1, len(f) - 1), 2),
            "lines_in_window": len(found),
            "matched": off is not None and abs(off) <= TOL_KHZ,
            "offset_khz": round(off, 2) if off is not None else None,
            "db_above": near[1] if near else None,
            "chance": round(chance, 4),
            "null_tried": len(null),
            "null_matched": sum(null),
        }
    return {
        "none": f"no DRIFT scan of the GBT within {MAX_DAYS} days covers this frequency"
    }


def rule(d):
    """A flag from a drift_rfi.json, or None."""
    if not d or not d.get("matched") or d["chance"] >= CHANCE_MAX:
        return None
    when = (
        f"{abs(d['days_apart']):g} days {'after' if d['days_apart'] > 0 else 'before'}"
    )
    return (
        f"Green Bank's own RFI scan {d['scan']} ({when}) shows a line "
        f"{d['offset_khz']:+.1f} kHz from this frequency, {d['db_above']} dB above its "
        f"surroundings; chance of an unrelated line that close and strong "
        f"{'under 0.001' if d['chance'] < 0.001 else format(d['chance'], '.3f')}"
    )


def run_case(cid):
    folder = ROOT / "cases" / "evidence" / cid
    c = json.loads((folder / "evidence.json").read_text())["case"]
    if c.get("site") != "GBT":
        return None
    out = dict(
        check(c["freq_mhz"], c["mjd"]), case=cid, freq_mhz=c["freq_mhz"], mjd=c["mjd"]
    )
    (folder / NAME).write_text(json.dumps(out, indent=1))
    return out


def open_cases():
    from . import ledger

    led = sqlite3.connect(f"file:{ledger.PATH}?mode=ro", uri=True)
    ids = [
        r[0] for r in led.execute("select case_id from bl_extra where status = 'open'")
    ]
    ids += [
        r[0]
        for r in led.execute(
            "select case_id from queue where status in ('open', 'open_unread')"
        )
    ]
    for name in ("second", "third"):
        p = ROOT / "site_data" / f"{name}.json"
        if p.exists():
            ids += [
                c["id"]
                for c in json.loads(p.read_text())["cases"]
                if c["status"] == "open"
            ]
    return ids


def summary(ids):
    rows = []
    for cid in ids:
        p = ROOT / "cases" / "evidence" / cid / NAME
        if p.exists():
            rows.append(json.loads(p.read_text()))
    have = [r for r in rows if "none" not in r]
    return {
        "checked": len(rows),
        "with_a_scan": len(have),
        "matched": sum(r["matched"] for r in have),
        "flagged": sum(1 for r in have if rule(r)),
        "null": f"{sum(r['null_matched'] for r in have)} of {sum(r['null_tried'] for r in have)}",
        "flagged_cases": [r["case"] for r in have if rule(r)],
    }


def main():
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    if a[0] in ("--open", "--summary"):
        ids = open_cases()
        if a[0] == "--open":
            for cid in ids:
                try:
                    r = run_case(cid)
                except Exception as e:  # noqa: BLE001
                    print(f"{cid}: failed: {type(e).__name__}: {e}"[:200], flush=True)
                    continue
                if r:
                    print(
                        cid,
                        r.get("none") or (rule(r) or f"{r['scan']}: no match"),
                        flush=True,
                    )
        print(json.dumps(summary(ids), indent=1))
        return
    for cid in a:
        print(json.dumps(run_case(cid), indent=1))


if __name__ == "__main__":
    main()
