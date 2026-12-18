"""Satellite Doppler fit (rule D10): does a catalogued satellite with a known
carrier put a line at the event's frequency and drift in every on-star scan
where the line was measured?

A satellite moving away from the telescope at range rate v is received at
f0 (1 - v/c), and its line drifts at -f0 a / c, a the range acceleration.
Both come from the orbit (the element sets picked by coldcase/satellites.py
index), by finite differences of the range from Green Bank. Every payload
above the horizon counts, not only one near the beam: a strong transmitter
reaches the telescope through its sidelobes.

Carriers come from two tables:

  coldcase/transmitters.csv       navigation carriers, from their interface
                                  documents, to a few hertz; a 1 ms spreading
                                  code adds lines every 1 kHz around the
                                  carrier (comb_hz), which count too; and two
                                  geostationary operators at band level
  data/satellites/satnogs_transmitters.csv
                                  SatNOGS DB (tools/fetch_satnogs.py), what
                                  contributors entered; a row's precision is
                                  read from its trailing zeros

A carrier can close a case only when its row in transmitters.csv says so, it
is known to 100 Hz or better (CLOSE_TOL_HZ) and the catalogue lists its payload
as working (OPERATIONAL); the rest only flag. SatNOGS rows only flag
(SATNOGS_CAN_CLOSE). The catalogue gives today's status, not the status on
the event's date: a payload working now and in orbit then was working then,
while one dead now may or may not have been, so it only flags. The survey kept drifts within about
4 Hz/s, so low satellites, which drift far faster, rarely match: navigation
and geostationary satellites do.

The chance of a match by coincidence: the same fit for N_NULL pretend lines
8 to 15 kHz away, each seen at the line's frequency and drift in its first
scan and then drifting as a line from the sky would (null_track). With one
scan that is the line moved; with more, a pretend line must follow a
satellite's Doppler curve from scan to scan, as a satellite's own line does.
triage.doppler_rule closes only when the 95% upper bound of that share is
under 5%, and a line of a code's comb only when measured in two scans.

Nothing here closes a case by itself. triage.doppler_rule reads the file.
--open writes no evidence files: it lists what D10 would close, in
cases/sat_doppler_review.json, for a person to read first; --write saves.

usage: python -m coldcase.sat_doppler CASE_ID ...          print, write nothing
       python -m coldcase.sat_doppler --open               review list of every open event
       python -m coldcase.sat_doppler --open --write       and save evidence files
       python -m coldcase.sat_doppler selftest
"""

import csv
import json
import re
import sys

import numpy as np

from . import ledger, triage
from .remote import ROOT
from .satellites import DIR, ELEMENTS, _site, payloads, sat_dirs

NAME = "sat_doppler.json"
HAND = ROOT / "coldcase" / "transmitters.csv"
SATNOGS = DIR / "satnogs_transmitters.csv"
REVIEW = ROOT / "cases" / "sat_doppler_review.json"
C_KMS = 299792.458
H_S = 2.0  # step for the finite differences of the range
ORBIT_MS = 2.0  # range-rate error allowed for an element set, m/s
DRIFT_TOL = 0.03  # Hz/s: about three drift steps of a five-minute scan
CHAN_HZ = 2.7939677
CLOSE_TOL_HZ = 100.0
# CelesTrak operational status codes: operational, partially operational,
# backup, spare, extended mission
OPERATIONAL = {"+", "P", "B", "S", "X"}
# 400, not 40 (2026-12-18): triage.doppler_rule asks for a 95% upper bound
# under 5%, which 40 tries cannot give even with none matching
N_NULL = 400
# SatNOGS rows only flag (2026-12-18): the digits a contributor typed say
# nothing about the oscillator, some rows are FM or wideband, and no SatNOGS
# line was ever planted in tools/d10_test.py
SATNOGS_CAN_CLOSE = False


def _precision_hz(f):
    """Place value of the last nonzero digit of an integer frequency in Hz."""
    f, p = int(round(f)), 1
    while f and f % (p * 10) == 0 and p < 1e9:
        p *= 10
    return p


def carriers(pay=None):
    """NORAD number -> list of carriers {f0, tol, comb, half, close, label}."""
    pay = pay if pay is not None else payloads()
    out = {}
    with open(HAND, newline="") as fh:
        hand = list(csv.DictReader(line for line in fh if not line.startswith("#")))
    def working(norad):
        return pay[norad].get("OPS_STATUS_CODE", "") in OPERATIONAL

    for r in hand:
        rx = re.compile(r["name_regex"])
        for norad, row in pay.items():
            if r.get("min_launch") and row["LAUNCH_DATE"] < r["min_launch"]:
                continue
            if rx.search(row["OBJECT_NAME"]):
                out.setdefault(norad, []).append(
                    {
                        "f0": float(r["f0_mhz"]) * 1e6,
                        "tol": float(r["tol_hz"]),
                        "comb": float(r["comb_hz"] or 0),
                        "half": float(r["comb_half_mhz"] or 0) * 1e6,
                        "close": r["can_close"] == "1" and working(norad),
                        "label": f"{r['system']} {r['band']}",
                        "source": r["source"],
                    }
                )
    if SATNOGS.exists():
        with open(SATNOGS, newline="") as fh:
            for r in csv.DictReader(fh):
                norad = int(r["norad"])
                if norad not in pay:
                    continue
                lo, hi = float(r["downlink_low_hz"]), float(r["downlink_high_hz"])
                if hi > lo:
                    f0, tol = (lo + hi) / 2, (hi - lo) / 2 + _precision_hz(lo) / 2
                else:
                    f0, tol = lo, max(1.0, _precision_hz(lo) / 2)
                out.setdefault(norad, []).append(
                    {
                        "f0": f0,
                        "tol": tol,
                        "comb": 0.0,
                        "half": 0.0,
                        "close": SATNOGS_CAN_CLOSE
                        and tol <= CLOSE_TOL_HZ
                        and working(norad),
                        "label": f"SatNOGS {r['mode']} {r['description']}".strip(),
                        "source": f"SatNOGS DB {r['uuid']} (fetched {r['fetched']})",
                    }
                )
    return out


def measured_scans(b):
    """On-star scans where the line was measured: the seed scan, and every
    other on-star scan whose track stands above all its control windows."""
    seed = b["seed"]["seed_pos"]
    return [
        s
        for s in b["scans"]
        if s["role"] == "ON"
        and (s.get("track") or {}).get("in_cutout")
        and (s["pos"] == seed or s.get("track_exceeds_all_controls"))
    ]


def kinematics(sets, mjds):
    """Range rate (km/s), range acceleration (km/s2) and whether above the
    horizon, arrays [satellite, time], for the element sets given."""
    from sgp4.api import Satrec, SatrecArray

    sats = SatrecArray([Satrec.twoline2rv(a, c) for a, c in sets])
    obs, up = _site("GBT")
    t = np.asarray(mjds, dtype=float)
    h = H_S / 86400.0
    dirs, r0 = sat_dirs(sats, t, obs)
    _, rm = sat_dirs(sats, t - h, obs)
    _, rp = sat_dirs(sats, t + h, obs)
    v = (rp - rm) / (2 * H_S)
    a = (rp - 2 * r0 + rm) / H_S**2
    above = (dirs @ up) > 0
    return v, a, above


def fit(fm, dm, v, a, above, table):
    """Vectorised over carriers. fm, dm: measured frequency (Hz) and drift
    (Hz/s) per scan; v, a, above: per carrier and scan. Returns a boolean
    match per carrier, the comb index used and the residuals."""
    f0, tol, comb, half = (table[k][:, None] for k in ("f0", "tol", "comb", "half"))
    d = 1.0 - v / C_KMS
    n = np.where(comb > 0, np.round((fm / d - f0) / np.where(comb > 0, comb, 1)), 0)
    in_comb = np.abs(n * comb) <= half
    same_n = np.all(n == n[:, :1], axis=1)
    f0p = f0 + n[:, :1] * comb
    rf = fm - f0p * d
    rd = dm - (-f0p * (a * 1e3) / (C_KMS * 1e3))
    ok_f = np.abs(rf) <= tol + f0p * ORBIT_MS / (C_KMS * 1e3) + 3 * CHAN_HZ
    ok_d = np.abs(rd) <= DRIFT_TOL
    match = np.all(in_comb & ok_f & ok_d & above, axis=1) & same_n
    return match, n[:, 0], rf, rd


def null_offsets():
    """N_NULL pretend offsets, 8 to 15 kHz either side, fixed but not round:
    evenly spaced ones put four on whole kilohertz, where a 1 kHz code comb
    always matches again (found 2026-12-18, tools/d10_test.py)."""
    m = np.random.default_rng(20261218).uniform(8e3, 15e3, N_NULL)
    return m * np.where(np.arange(N_NULL) % 2, -1.0, 1.0)


def null_track(b, mjds, fm, dm):
    """The track an unrelated line would follow: seen at the line's frequency
    and drift in its first measured scan, then drifting as a line from the
    sky does, by the telescope's motion (checks.sky_frame_prediction) plus the
    line's own drift, held constant. Frequencies (Hz) and drifts (Hz/s) per
    scan. With one scan it is the line itself.

    Set 2026-12-18: the pretend frequencies used to be the measured track
    moved as a whole, which keeps its shape; inside a code comb a move of
    about a whole number of comb lines then matches again in every scan, so
    the test measured the comb's duty cycle (4% or more), not the chance that
    an unrelated line follows a satellite's Doppler curve from scan to scan."""
    from . import checks

    t = np.asarray(mjds, dtype=float)
    fm, dm = np.asarray(fm, dtype=float), np.asarray(dm, dtype=float)
    i0 = int(np.argmin(t))
    p = b.get("pointing")
    if p:
        pr = checks.sky_frame_prediction(
            p["ra_hours"], p["dec_deg"], b.get("site", "GBT"), t[i0], fm[i0] / 1e6, t
        )
        sky_f, sky_d = np.array(pr["freq_mhz"]) * 1e6, np.array(pr["drift"])
    else:
        sky_f, sky_d = np.full_like(t, fm[i0]), np.zeros_like(t)
    own = dm[i0] - sky_d[i0]
    dt = (t - t[i0]) * 86400.0
    return sky_f + own * dt, sky_d + own


def run(case_id, b=None, save=False, say=print, fm=None, dm=None):
    """Fit one event. fm, dm override the measured frequencies and drifts
    (test signals). Returns the result dict."""
    folder = ROOT / "cases" / "evidence" / case_id
    b = b or json.loads((folder / "evidence.json").read_text())
    out = {"case_id": case_id}

    def done(outcome, text):
        out["summary"] = {"outcome": outcome, "text": text}
        if outcome == "checked":
            t, st = triage.doppler_rule(out)
            out["summary"].update(st, direct_evidence=t)
        if save:
            (folder / NAME).write_text(json.dumps(out, indent=1))
        return out

    ep = ELEMENTS / f"{case_id}.json"
    if not b["seed"].get("recovered") or b.get("site", "GBT") != "GBT":
        return done("not_checked", "not checked: needs a recovered Green Bank event")
    if not ep.exists():
        return done("not_checked", "not checked: no element sets for this event")
    sets = json.loads(ep.read_text())["sets"]
    scans = measured_scans(b)
    if not sets or not scans:
        return done("not_checked", "not checked: no element sets or no measured scan")
    tab = carriers()
    rows = [(int(k), c) for k, v in sets.items() if int(k) in tab for c in tab[int(k)]]
    norads = sorted({k for k, _ in rows})
    if not rows:
        return done("checked", "no catalogued carrier for any payload in orbit")
    mjds = [s["mjd"] for s in scans]
    v, a, above = kinematics([sets[str(k)] for k in norads], mjds)
    idx = np.array([norads.index(k) for k, _ in rows])
    table = {
        k: np.array([c[k] for _, c in rows], dtype=float)
        for k in ("f0", "tol", "comb", "half")
    }
    close = np.array([c["close"] for _, c in rows])
    fm = np.array(
        fm if fm is not None else [s["track"]["freq_mhz"] * 1e6 for s in scans]
    )
    dm = np.array(dm if dm is not None else [s["track"]["drift"] for s in scans])
    V, A, U = v[idx], a[idx], above[idx]
    match, n, rf, rd = fit(fm, dm, V, A, U, table)
    pay = payloads()
    out["scans"] = [
        {"pos": s["pos"], "mjd": s["mjd"], "freq_hz": float(f), "drift": float(x)}
        for s, f, x in zip(scans, fm, dm)
    ]
    out["carriers_tried"] = len(rows)
    out["payloads_with_carriers"] = len(norads)
    out["matches"] = sorted(
        (
            {
                "norad": rows[i][0],
                "name": pay[rows[i][0]]["OBJECT_NAME"],
                "carrier": rows[i][1]["label"],
                "source": rows[i][1]["source"],
                "can_close": bool(close[i]),
                "comb_line": int(n[i]),
                "comb_hz": float(table["comb"][i]),
                "range_rate_km_s": [round(float(x), 4) for x in V[i]],
                "freq_residual_hz": [round(float(x), 1) for x in rf[i]],
                "drift_residual_hz_s": [round(float(x), 4) for x in rd[i]],
            }
            for i in np.flatnonzero(match)
        ),
        key=lambda m: (not m["can_close"], max(abs(x) for x in m["freq_residual_hz"])),
    )
    hit_any = hit_close = 0
    offs = null_offsets()
    tf, td = null_track(b, mjds, fm, dm)
    for off in offs:
        m, *_ = fit(tf + off, td, V, A, U, table)
        hit_any += bool(m.any())
        hit_close += bool((m & close).any())
    out["null"] = {
        "offsets": len(offs),
        "track": "sky line from the first scan",
        "share_any_match": round(hit_any / len(offs), 4),
        "share_closing_match": round(hit_close / len(offs), 4),
    }
    if not out["matches"]:
        text = (
            f"no match among {len(rows)} carriers of {len(norads)} payloads in orbit; "
            f"a pretend frequency matched in {out['null']['share_any_match']:.0%}"
        )
    else:
        m = out["matches"][0]
        text = (
            f"{m['name']} {m['carrier']}"
            + (f" (code line {m['comb_line']:+d} kHz)" if m["comb_line"] else "")
            + f" fits within {max(abs(x) for x in m['freq_residual_hz']):.0f} Hz in "
            f"{len(scans)} on-star scan{'s' if len(scans) > 1 else ''}"
        )
    out = done("checked", text)
    say(f"{case_id}: {out['summary']['text']}")
    return out


def open_ids():
    return [
        r[0]
        for r in ledger.connect().execute(
            "select case_id from queue where status in ('open','open_unread') "
            "order by case_id"
        )
    ]


def review(write=False, say=print):
    rows = []
    for cid in open_ids():
        try:
            r = run(cid, save=write, say=lambda *_: None)
        except Exception as e:  # recorded, not hidden
            say(f"{cid}: error {e!r}")
            continue
        s = r["summary"]
        rows.append(
            {
                "case": cid,
                "outcome": s["outcome"],
                "would_close": bool(s.get("direct_evidence")),
                "text": s.get("direct_evidence") or s["text"],
                "matches": r.get("matches", [])[:3],
                "null": r.get("null"),
            }
        )
    REVIEW.write_text(json.dumps(rows, indent=1))
    k = [r for r in rows if r["would_close"]]
    f = [r for r in rows if r.get("matches") and not r["would_close"]]
    say(
        f"{len(rows)} open events: D10 would close {len(k)}, flags {len(f)} more; "
        f"list in {REVIEW.relative_to(ROOT)}"
    )
    for r in k:
        say(f"  close {r['case']}: {r['text']}")
    return rows


def selftest(say=print):
    """A planted line that follows a navigation satellite's Doppler curve
    must close; the same line 1 kHz off the code comb must not."""
    pay = payloads()
    tab = carriers(pay)
    for cid in open_ids():
        ep = ELEMENTS / f"{cid}.json"
        if not ep.exists():
            continue
        b = json.loads(
            (ROOT / "cases" / "evidence" / cid / "evidence.json").read_text()
        )
        scans = measured_scans(b)
        sets = json.loads(ep.read_text())["sets"]
        nav = [
            int(k)
            for k in sets
            if int(k) in tab and any(c["close"] and c["comb"] == 0 for c in tab[int(k)])
        ]
        if not scans or not nav:
            continue
        mjds = [s["mjd"] for s in scans]
        v, a, above = kinematics([sets[str(k)] for k in nav], mjds)
        for i, k in enumerate(nav):
            if not above[i].all():
                continue
            c = next(c for c in tab[k] if c["close"] and c["comb"] == 0)
            d = 1 - v[i] / C_KMS
            fm = c["f0"] * d
            dm = -c["f0"] * a[i] * 1e3 / (C_KMS * 1e3)
            if np.any(np.abs(dm) > 4):
                continue
            hit = run(cid, b=b, fm=fm + 1.0, dm=dm, say=lambda *_: None)
            miss = run(cid, b=b, fm=fm + 1500.0, dm=dm, say=lambda *_: None)
            ok_hit = any(m["norad"] == k for m in hit.get("matches", []))
            ok_miss = not any(m["norad"] == k for m in miss.get("matches", []))
            say(
                f"{'PASS' if ok_hit else 'FAIL'}  {pay[k]['OBJECT_NAME']} {c['label']} "
                f"planted in {cid}: matched"
            )
            say(
                f"{'PASS' if ok_miss else 'FAIL'}  the same line 1.5 kHz off: not matched"
            )
            return ok_hit and ok_miss
    say("no open event with a navigation satellite above the horizon")
    return False


def main():
    args = sys.argv[1:]
    if args[:1] == ["selftest"]:
        sys.exit(0 if selftest() else 1)
    if "--open" in args:
        review(write="--write" in args)
        return
    for cid in args:
        r = run(cid)
        for m in r.get("matches", [])[:5]:
            print("   ", json.dumps(m))
        if r.get("null"):
            print("    null:", r["null"])


if __name__ == "__main__":
    main()
