"""Fix and test the drift check's width (coldcase/driftcheck.py, D12).

  dev     measure every event the other rules closed as local and every
          injected control measured as injected, and count, for K_STEPS of
          0, 1 and 2, how many each class holds. The widest K_STEPS that flags
          no more than 1% of the controls is the one kept. Open events are not
          read. Writes cases/d12_dev.json.
  null    the controls as the null: none was injected with a drift under
          0.03 Hz/s, so every one flagged "like ground" is a false flag. Gives
          the rate with a 95% upper bound, the flag rate by injected drift, and
          what each false flag measured. Reads cases/d12_dev.json.
  inject  the power: of the events closed as local, how many are flagged,
          by the rule that closed them. No new signals are injected: the
          cached chunks are gone, and the controls never had a zero drift.

usage: python tools/d12_null.py dev|null|inject
"""

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from coldcase import driftcheck, ledger  # noqa: E402
import d11_null  # noqa: E402

OUT = ROOT / "cases" / "d12_dev.json"
KS = (0, 1, 2)
CONTROL_MAX = 0.01


def dev():
    led = ledger.connect()
    groups = {
        "closed_local": [c[0] for c in d11_null.closed_local(led)],
        "controls": [c[0] for c in d11_null.controls(led)],
    }
    res = {}
    for name, ids in groups.items():
        got = driftcheck.run(ids)
        bad = {k: v for k, v in got.items() if isinstance(v, str)}
        if bad:
            print(name, "errors:", list(bad.items())[:3])
        res[name] = [v for v in got.values() if isinstance(v, dict)]
    table = {}
    for k in KS:
        row = {}
        for name, recs in res.items():
            c = Counter(
                driftcheck.classify(r["drift_hz_s"], r["sky_hz_s"], r["step_hz_s"], k)
                for r in recs
            )
            row[name] = dict(c, n=len(recs))
        table[k] = row
        cl, co = row["closed_local"], row["controls"]
        print(
            f"K={k}: closed as local {cl.get('like ground', 0)}/{cl['n']} like ground, "
            f"controls {co.get('like ground', 0)}/{co['n']}; "
            f"controls by class {dict(sorted((x, y) for x, y in co.items() if x != 'n'))}"
        )
    ok = [
        k
        for k in KS
        if table[k]["controls"].get("like ground", 0)
        <= CONTROL_MAX * table[k]["controls"]["n"]
    ]
    keep = max(ok) if ok else None
    print("K_STEPS to keep:", keep)
    OUT.write_text(json.dumps({"keep": keep, "table": table, "records": res}, indent=1))


def _upper95(k, n):
    """One-sided 95% upper bound on a binomial rate (Clopper-Pearson), by
    bisection on the binomial tail."""
    from math import comb

    if k >= n:
        return 1.0

    def cdf(p):
        return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))

    lo, hi = k / n, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cdf(mid) > 0.05 else (lo, mid)
    return hi


def null():
    d = json.loads(OUT.read_text())
    k = driftcheck.K_STEPS
    led = ledger.connect()
    inj = dict(led.execute("select case_id, drift from controls"))
    recs = d["records"]["controls"]
    flagged = [
        r
        for r in recs
        if driftcheck.classify(r["drift_hz_s"], r["sky_hz_s"], r["step_hz_s"], k)
        == "like ground"
    ]
    n = len(recs)
    print(
        f"K_STEPS={k}: {len(flagged)}/{n} controls flagged, rate {len(flagged) / n:.4f}, "
        f"95% upper bound {_upper95(len(flagged), n):.4f}"
    )
    bins = [(0.03, 0.05), (0.05, 0.1), (0.1, 0.2), (0.2, 0.5)]
    for lo, hi in bins:
        inb = [r for r in recs if lo <= abs(inj[r["case"]]) < hi + 1e-9]
        fb = [r for r in inb if r in flagged]
        print(f"  injected |drift| {lo}-{hi} Hz/s: {len(fb)}/{len(inb)} flagged")
    for r in flagged:
        print(
            f"  {r['case']}  injected {inj[r['case']]:+.4f}  measured {r['drift_hz_s']:+.4f}  "
            f"sky {r['sky_hz_s']:+.4f}"
        )


def inject():
    d = json.loads(OUT.read_text())
    k = driftcheck.K_STEPS
    led = ledger.connect()
    kinds = {}
    for cid, why in led.execute(
        "select case_id, rationale from verdicts v where created = (select max(created) "
        "from verdicts w where w.case_id = v.case_id)"
    ):
        kinds[cid] = {t.split(":")[0] for t in (why or "").split("; ") if t[:1] == "D"}
    recs = d["records"]["closed_local"]
    cls = Counter(
        driftcheck.classify(r["drift_hz_s"], r["sky_hz_s"], r["step_hz_s"], k)
        for r in recs
    )
    print(f"K_STEPS={k}: closed as local, {len(recs)} measured: {dict(cls)}")
    for r in recs:
        if (
            driftcheck.classify(r["drift_hz_s"], r["sky_hz_s"], r["step_hz_s"], k)
            == "like ground"
        ):
            print(
                f"  {r['case']}  {r['freq_mhz']:.6f} MHz  drift {r['drift_hz_s']:+.4f}  "
                f"sky {r['sky_hz_s']:+.4f}  {sorted(kinds.get(r['case'], []))}"
            )


if __name__ == "__main__":
    {"dev": dev, "null": null, "inject": inject}[sys.argv[1]]()
