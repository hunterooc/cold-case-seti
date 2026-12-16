"""Rules D6, D8 and D9 on the nine candidates of the second set.

The second set (round 3, ids s3r...) was decided without D6, D8 and D9
(paper/REVIEW.md, 9 December). This reads what the existing code measured for
the nine and says what each rule would do. It closes nothing and writes no
ledger: a closure here is a proposal for Luiz's approval.

  D9  coldcase.probe and coldcase.probe_perm, run per case beforehand
      (cases/evidence/<id>/probe_week.json and probe_perm.json); decided by
      probe_perm.closure, with the fixed factor D9_K.
  D8  coldcase.companions leads, measure and members, run beforehand
      (cases/companions/<id>.json); decided by triage.companion_rule.
  D6  coldcase.harmonics families over every open line of the queue plus the
      open lines of the second set and their measured companions, so the
      nine meet the same lines the queue's events do.

usage: uv run python tools/second_rules.py   writes cases/second_rules/result.json
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from coldcase import harmonics, probe_perm, triage  # noqa: E402

NINE = "s3r078 s3r092 s3r098 s3r102 s3r109 s3r160 s3r236 s3r251 s3r287".split()
EVID = ROOT / "cases" / "evidence"
COMP = ROOT / "cases" / "companions"
OUT = ROOT / "cases" / "second_rules" / "result.json"


def d9(cid):
    p = EVID / cid / probe_perm.NAME
    if not p.exists():
        return {"ran": False, "text": "not probed yet"}
    out = json.loads(p.read_text())
    close = probe_perm.closure(out)
    return {
        "ran": True,
        "closes": bool(close),
        "P_corrected": out.get("P_corrected"),
        "scans_used": out.get("scans_used"),
        "text": close or probe_perm.describe(out),
    }


def d8(cid, b):
    p = COMP / f"{cid}.json"
    if not p.exists():
        return {"ran": False, "text": "companions not measured yet"}
    comp = json.loads(p.read_text())
    text, flag = triage.companion_rule(b, comp)
    n = sum(1 for x in comp.get("leads", []) if x.get("outcome") == "companion")
    return {
        "ran": True,
        "closes": bool(text),
        "companions": n,
        "text": text or flag or "no line elsewhere in the band rises and falls with it",
    }


def second_lines():
    """Open lines of the second set, in the shape harmonics.load_lines gives."""
    d = json.loads((ROOT / "site_data" / "second.json").read_text())
    lines = []
    for c in d["cases"]:
        if c.get("status") != "open":
            continue
        p = EVID / c["id"] / "evidence.json"
        if not p.exists():
            continue
        b = json.loads(p.read_text())
        seed = b["seed"]
        sc = next((s for s in b["scans"] if s["pos"] == seed["seed_pos"]), None)
        if sc is None or not sc.get("url") or not seed.get("recovered"):
            continue
        base = {
            "target": c["star"],
            "scan": sc["url"],
            "mjd": sc["mjd"],
            "pos": seed["seed_pos"],
        }
        lines.append(
            base
            | {
                "id": c["id"],
                "status": "open",
                "f": seed["freq_mhz"],
                "drift": seed["drift"],
            }
        )
        cp = COMP / f"{c['id']}.json"
        if cp.exists():
            for x in json.loads(cp.read_text()).get("leads", []):
                if x.get("outcome") == "companion":
                    lines.append(
                        base
                        | {
                            "id": f"{c['id']} companion {x['freq_mhz']:.4f} MHz",
                            "status": "companion",
                            "f": x["freq_mhz"],
                            "drift": x["drift"],
                            "companion_of": c["id"],
                        }
                    )
    return lines


def d6():
    lines = harmonics.load_lines() + second_lines()
    fams = harmonics.find_families(lines)
    flags = harmonics.flag_singles(lines, fams)
    res = {}
    for cid in NINE:
        mine = [
            f for f in fams if any(x["id"].split(" ")[0] == cid for x in f["lines"])
        ]
        fl = [f for f in flags if f["id"].split(" ")[0] == cid]
        passing = [f for f in mine if f["passes"]]
        res[cid] = {
            "ran": True,
            "closes": bool(passing),
            "text": (
                passing[0]["text"]
                if passing
                else mine[0]["text"] + " (does not pass)"
                if mine
                else "; ".join(f["text"] for f in fl)
                if fl
                else "no clock family among the lines of its scan"
            ),
            "flag": bool(fl) and not passing,
        }
    res["_lines_compared"] = len(lines)
    res["_pairs"] = harmonics.n_pairs(lines)
    return res


def main():
    six = d6()
    out = {}
    for cid in NINE:
        b = json.loads((EVID / cid / "evidence.json").read_text())
        out[cid] = {
            "target": b["case"]["target"],
            "freq_mhz": b["seed"]["freq_mhz"],
            "D6": six[cid],
            "D8": d8(cid, b),
            "D9": d9(cid),
        }
    out["_D6"] = {"lines_compared": six["_lines_compared"], "pairs": six["_pairs"]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1))
    for cid in NINE:
        r = out[cid]
        print(f"{cid} {r['target']} {r['freq_mhz']:.3f} MHz")
        for k in ("D6", "D8", "D9"):
            x = r[k]
            tag = "CLOSES" if x.get("closes") else ("flag" if x.get("flag") else "-")
            print(f"  {k} {tag}: {x['text']}")
    print(f"D6 compared {six['_lines_compared']} lines, {six['_pairs']} pairs")


if __name__ == "__main__":
    main()
