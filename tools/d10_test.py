"""Test signals for rule D10 (satellite Doppler fit). D10 reads only the
measured frequency and drift of the line in each on-star scan, so the test
signals are planted in those numbers, at each open event's own scan times and
pointing; nothing is downloaded and the measurement itself is not tested.

  sky        a transmitter at the star: fixed frequency in the solar system
             barycentre frame, its drift from the telescope's motion only.
             Planted anywhere in the event's receiver band, again within
             20 kHz of a carrier that can close, and again anywhere inside the
             code comb of a carrier that can close on a payload above the
             horizon in every scan (comb zone), where a frequency lands on a
             code line by chance and D10 is most at risk. Every closure is a
             false one; "matched" counts how often the fit found a closing
             carrier at all. In the comb zone again with a drift of its own
             (up to 4 Hz/s either way). And a mimic per satellite line: on
             the satellite's line and at its drift in the first scan, then
             drifting as a line from the sky does, the hardest case for D10's
             chance test, which only the later scans can tell apart.
  satellite  a line that follows a working payload's predicted Doppler curve
             on a carrier that can close (drift within 4 Hz/s, above the
             horizon), plus a measurement error of up to 3 Hz and 0.01 Hz/s.
             D10 should close it.

Rates are given by kind, by comb spacing (plain carrier, 1 kHz, 250 Hz) and
by the number of on-star scans measured. Writes cases/d10_test.json, with the
chance shares of every test signal.

usage: uv run python tools/d10_test.py [--per-event 4]
"""

import hashlib
import json
import sys
from pathlib import Path

import numpy as np

from coldcase import checks, sat_doppler, triage
from coldcase.remote import ROOT

OUT = ROOT / "cases" / "d10_test.json"
BANDS = {"L": (1100e6, 1900e6), "S": (1800e6, 2800e6)}


def result(r):
    text, st = triage.doppler_rule(r)
    null = r.get("null") or {}
    return {
        "closed": bool(text),
        "matched": any(m["can_close"] for m in r.get("matches") or []),
        "share_closing_match": null.get("share_closing_match"),
        "share_closing_upper": st.get("share_closing_upper"),
        "n_scans": len(r.get("scans") or []),
    }


def comb_class(comb):
    return "plain" if not comb else f"comb {comb:g} Hz"


def main():
    args = sys.argv[1:]
    per = int(args[args.index("--per-event") + 1]) if "--per-event" in args else 4
    pay = sat_doppler.payloads()
    tab = sat_doppler.carriers(pay)
    closing = sorted({c["f0"] for v in tab.values() for c in v if c["close"]})
    rows = []
    for cid in sat_doppler.open_ids():
        ep = sat_doppler.ELEMENTS / f"{cid}.json"
        if not ep.exists():
            continue
        b = json.loads(
            (ROOT / "cases" / "evidence" / cid / "evidence.json").read_text()
        )
        scans = sat_doppler.measured_scans(b)
        sets = json.loads(ep.read_text())["sets"]
        if not scans or not sets or "pointing" not in b:
            continue
        g = np.random.default_rng(int(hashlib.sha1(f"d10:{cid}".encode()).hexdigest()[:8], 16))
        mjds = [s["mjd"] for s in scans]
        ra, dec = b["pointing"]["ra_hours"], b["pointing"]["dec_deg"]
        band = "L" if b["seed"]["freq_mhz"] < 1900 else "S"

        def sky(f_hz, own=0.0):
            p = checks.sky_frame_prediction(ra, dec, "GBT", mjds[0], f_hz / 1e6, mjds)
            dt = (np.array(mjds) - mjds[0]) * 86400.0
            return np.array(p["freq_mhz"]) * 1e6 + own * dt, np.array(p["drift"]) + own

        def quiet(*_):
            pass

        # comb zones: closing comb carriers of payloads above the horizon in
        # every scan, inside the receiver band
        lo, hi = BANDS[band]
        up_k = [int(k) for k in sets if int(k) in tab]
        zones = []
        if up_k:
            _, _, up = sat_doppler.kinematics([sets[str(k)] for k in up_k], mjds)
            zones = sorted(
                {
                    (c["f0"], c["half"])
                    for k, u in zip(up_k, up)
                    if u.all()
                    for c in tab[k]
                    if c["close"] and c["comb"] and lo <= c["f0"] <= hi
                }
            )

        for i in range(per):
            lo, hi = BANDS[band]
            fm, dm = sky(g.uniform(lo, hi))
            r = sat_doppler.run(cid, b=b, fm=fm, dm=dm, say=quiet)
            rows.append({"case": cid, "kind": "sky_anywhere", **result(r)})
            near = [f for f in closing if lo <= f <= hi]
            if near:
                fm, dm = sky(g.choice(near) + g.uniform(-20e3, 20e3))
                r = sat_doppler.run(cid, b=b, fm=fm, dm=dm, say=quiet)
                rows.append({"case": cid, "kind": "sky_near_carrier", **result(r)})
            if zones:
                f0, half = zones[g.integers(len(zones))]
                fm, dm = sky(f0 + g.uniform(-half, half))
                r = sat_doppler.run(cid, b=b, fm=fm, dm=dm, say=quiet)
                rows.append(
                    {"case": cid, "kind": "sky_comb_zone", "zone_mhz": f0 / 1e6, **result(r)}
                )
                # the same, with a drift of its own
                f0, half = zones[g.integers(len(zones))]
                fm, dm = sky(f0 + g.uniform(-half, half), g.uniform(-4, 4))
                r = sat_doppler.run(cid, b=b, fm=fm, dm=dm, say=quiet)
                rows.append(
                    {"case": cid, "kind": "sky_comb_drift", "zone_mhz": f0 / 1e6, **result(r)}
                )
        # satellite lines: every working payload above the horizon with a carrier
        # that can close, up to per of them
        ks = [
            int(k)
            for k in sets
            if int(k) in tab and any(c["close"] for c in tab[int(k)])
        ]
        if not ks:
            continue
        v, a, above = sat_doppler.kinematics([sets[str(k)] for k in ks], mjds)
        tried = 0
        for j in g.permutation(len(ks)):
            if tried >= per or not above[j].all():
                continue
            k = ks[j]
            c = [c for c in tab[k] if c["close"]]
            c = c[g.integers(len(c))]
            f0 = c["f0"] + (
                c["comb"] * g.integers(-3, 4) if c["comb"] and c["half"] >= 3e3 else 0
            )
            d = 1 - v[j] / sat_doppler.C_KMS
            fm = f0 * d + g.uniform(-3, 3, len(mjds))
            dm = -f0 * a[j] * 1e3 / (sat_doppler.C_KMS * 1e3) + g.uniform(
                -0.01, 0.01, len(mjds)
            )
            if np.any(np.abs(dm) > 4):
                continue
            tried += 1
            r = sat_doppler.run(cid, b=b, fm=fm, dm=dm, say=quiet)
            rows.append(
                {
                    "case": cid,
                    "kind": "satellite",
                    "source": "satnogs"
                    if c["source"].startswith("SatNOGS")
                    else "navigation",
                    "norad": k,
                    "carrier": c["label"],
                    "comb": comb_class(c["comb"]),
                    **result(r),
                }
            )
            # a mimic: a line from the sky that sits on this satellite's line,
            # at its drift, in the first scan, then drifts as a sky line does
            tf, td = sat_doppler.null_track(b, mjds, fm, dm)
            r = sat_doppler.run(cid, b=b, fm=tf, dm=td, say=quiet)
            rows.append(
                {
                    "case": cid,
                    "kind": "sky_mimic",
                    "norad": k,
                    "carrier": c["label"],
                    "comb": comb_class(c["comb"]),
                    **result(r),
                }
            )
    OUT.write_text(json.dumps(rows, indent=1))

    def line(name, xs):
        k = sum(r["closed"] for r in xs)
        mt = sum(r["matched"] for r in xs)
        print(f"{name}: {k} of {len(xs)} closed, {mt} matched a closing carrier")

    for kind in (
        "sky_anywhere",
        "sky_near_carrier",
        "sky_comb_zone",
        "sky_comb_drift",
        "sky_mimic",
    ):
        xs = [r for r in rows if r["kind"] == kind]
        line(kind, xs)
        for one in (True, False):
            ys = [r for r in xs if (r["n_scans"] < 2) == one]
            line(f"  {'1 scan' if one else '2+ scans'}", ys)
    sat = [r for r in rows if r["kind"] == "satellite"]
    line("satellite", sat)
    for cls in sorted({r["comb"] for r in sat}):
        for one in (True, False):
            ys = [r for r in sat if r["comb"] == cls and (r["n_scans"] < 2) == one]
            if ys:
                line(f"  {cls}, {'1 scan' if one else '2+ scans'}", ys)
    for src in sorted({r["source"] for r in sat}):
        line(f"  {src}", [r for r in sat if r["source"] == src])


if __name__ == "__main__":
    main()
