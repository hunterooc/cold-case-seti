"""Who owns the cutouts in data/cutouts? Read only: nothing is deleted, moved
or written.

A cutout file is named <scan file>__<centre MHz>__<half-width kHz>__<tag>.npz
(coldcase/remote.py). Its scan is identified by the source and the start MJD
in the scan file name (guppi_<day>_<seconds>_<source>_...), because several
records (probe_week.json among them) keep a scan's source and MJD but not
its URL.

References are collected from every JSON file under cases/: the evidence
bundles (cases/evidence/<id>/), the control specs (cases/controls/) and the
other result files. Inside a file, a dict with "source" and "mjd", or with an
HDF5 "url", names a scan; any number under a key holding "freq" or "mhz",
between 300 and 30,000, names a frequency. A cutout belongs to an owner when
the owner names its scan and a frequency inside the cutout (within its
half-width plus 1 kHz); when the owner names the scan only, it is counted as
"scan only".

Each owner is put in a category from the ledger (cases/ledger.sqlite, opened
read only): open case, closed case, blind search, control or injection, or
other. A cutout claimed by several owners goes to the first of OPEN, CLOSED,
BLIND, CONTROL, OTHER. Sizes are in GB of 10^9 bytes.

usage: uv run python tools/cache_report.py [--json]
"""

import json
import re
import sqlite3
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CUTS = ROOT / "data" / "cutouts"
CASES = ROOT / "cases"
LEDGER = CASES / "ledger.sqlite"

ORDER = ["open", "closed", "blind", "control", "other", "unreferenced"]
LABEL = {
    "open": "open cases",
    "closed": "closed cases",
    "blind": "blind search (galaxies)",
    "control": "controls and synthetic injections",
    "other": "other (pilot, holdout, known answers, analysis files)",
    "unreferenced": "no reference",
}
AGES = [
    (7, "0-7 d"),
    (14, "8-14 d"),
    (30, "15-30 d"),
    (60, "31-60 d"),
    (1e9, "over 60 d"),
]
SCAN = re.compile(r"guppi_(\d{5})_(\d{5})_(.+?)_\d{4}\.")
SKIP_DIRS = {"backup"}
# file names of the known answers (cases/known/), which have no guppi scan name
KNOWN = re.compile(r"^Voyager1\.|^blc\d\d_.+_S_2019-04-29T")


def scan_key(source, mjd):
    return (str(source).upper().removesuffix("_OFF"), round(float(mjd), 3))


def key_from_name(name):
    m = SCAN.search(name)
    if not m:
        return None
    day, secs, source = m.groups()
    return scan_key(source, int(day) + int(secs) / 86400.0)


def statuses():
    """case id -> category, from the ledger."""
    con = sqlite3.connect(f"file:{LEDGER}?mode=ro", uri=True)
    cat = {}
    for table in ("followup", "external", "queue", "s3_pilot"):
        for cid, st in con.execute(f"select case_id, status from {table}"):
            cat[cid] = (
                "open"
                if st and st.startswith("open")
                else ("closed" if st == "closed" else "other")
            )
    for table in ("bl_extra", "bl_extra_old"):
        for (cid,) in con.execute(f"select case_id from {table}"):
            cat[cid] = "blind"
    for table in (
        "controls",
        "followup_controls",
        "s3_pilot_controls",
        "external_controls",
        "bl_extra_controls",
        "bl_extra_controls_old",
    ):
        for (cid,) in con.execute(f"select case_id from {table}"):
            cat[cid] = "control"
    for cid, origin in con.execute("select id, origin from cases"):
        if cid not in cat:
            cat[cid] = "control" if origin == "control" else "other"
    con.close()
    return cat


def file_category(path):
    """Category for a result file that names no case id."""
    n = path.name.lower()
    if any(w in n for w in ("inject", "null", "control", "test", "d57")):
        return "control"
    return "other"


def walk(x, owner, out, freqs_of):
    """Collect scan keys and frequencies per owner. A dict with a string
    "case_id" or "id" starts a new owner for its subtree."""
    if isinstance(x, dict):
        own = x.get("case_id") if isinstance(x.get("case_id"), str) else None
        own = own or (x.get("id") if isinstance(x.get("id"), str) else None)
        if own:
            owner = own
        src, mjd = x.get("source"), x.get("mjd")
        if isinstance(src, str) and isinstance(mjd, (int, float)):
            out[owner].add(scan_key(src, mjd))
        url = x.get("url")
        if isinstance(url, str) and url.endswith(".h5"):
            k = key_from_name(url.rsplit("/", 1)[-1])
            if k:
                out[owner].add(k)
        for k, v in x.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                kl = k.lower()
                if ("freq" in kl or "mhz" in kl) and 300 <= v <= 30000:
                    freqs_of[owner].append(float(v))
            elif isinstance(v, (dict, list)):
                walk(v, owner, out, freqs_of)
    elif isinstance(x, list):
        for v in x:
            walk(v, owner, out, freqs_of)


def references():
    scans_of, freqs_of, cat_hint = defaultdict(set), defaultdict(list), {}
    for path in CASES.rglob("*.json"):
        rel = path.relative_to(CASES).parts
        if rel[0] in SKIP_DIRS:
            continue
        try:
            data = json.loads(path.read_text())
        except (ValueError, UnicodeDecodeError):
            continue
        if rel[0] == "evidence" and len(rel) > 2:
            owner = rel[1]
        elif rel[0] == "controls":
            owner = path.stem
        else:
            owner = "file:" + "/".join(rel)
            cat_hint[owner] = file_category(path)
        walk(data, owner, scans_of, freqs_of)
    by_scan = defaultdict(list)
    for owner, keys in scans_of.items():
        for k in keys:
            by_scan[k].append(owner)
    return by_scan, {o: sorted(set(f)) for o, f in freqs_of.items()}, cat_hint


def owner_category(owner, cat, cat_hint):
    if owner in cat:
        return cat[owner]
    if owner in cat_hint:
        return cat_hint[owner]
    return "other"


def main():
    t0 = time.time()
    cat = statuses()
    by_scan, freqs_of, cat_hint = references()
    now = time.time()
    table = defaultdict(lambda: [0, 0])  # (category, age) -> [files, bytes]
    scan_only = defaultdict(lambda: [0, 0])
    unparsed = [0, 0]
    for p in CUTS.glob("*.npz"):
        st = p.stat()
        age_d = (now - st.st_mtime) / 86400.0
        age = next(lab for lim, lab in AGES if age_d <= lim)
        parts = p.name[: -len(".npz")].rsplit("__", 3)
        k = key_from_name(parts[0]) if len(parts) == 4 else None
        if k is None:
            unparsed[0] += 1
            unparsed[1] += st.st_size
            best = "other" if KNOWN.search(parts[0]) else "unreferenced"
        else:
            fc, half = float(parts[1]), float(parts[2])
            owners = by_scan.get(k, [])
            hit = [
                o
                for o in owners
                if any(abs(f - fc) * 1e3 <= half + 1.0 for f in freqs_of.get(o, []))
            ]
            cats = {owner_category(o, cat, cat_hint) for o in (hit or owners)}
            best = next((c for c in ORDER if c in cats), "unreferenced")
            if owners and not hit:
                scan_only[best][0] += 1
                scan_only[best][1] += st.st_size
        table[(best, age)][0] += 1
        table[(best, age)][1] += st.st_size

    rows = {
        c: [
            sum(table[(c, a)][0] for _, a in AGES),
            sum(table[(c, a)][1] for _, a in AGES),
        ]
        for c in ORDER
    }
    total = [sum(r[0] for r in rows.values()), sum(r[1] for r in rows.values())]
    if "--json" in sys.argv:
        print(
            json.dumps(
                {
                    "total": total,
                    "by_category": rows,
                    "by_category_and_age": {
                        f"{c}|{a}": table[(c, a)] for c in ORDER for _, a in AGES
                    },
                    "scan_only": scan_only,
                    "names_not_parsed": unparsed,
                },
                indent=1,
            )
        )
        return
    gb = lambda b: b / 1e9
    print(
        f"data/cutouts: {total[0]:,} files, {gb(total[1]):.1f} GB "
        f"({time.time() - t0:.0f} s to read)\n"
    )
    print(f"{'category':58s} {'files':>8s} {'GB':>7s}  of which scan only")
    for c in ORDER:
        so = scan_only.get(c, [0, 0])
        print(
            f"{LABEL[c]:58s} {rows[c][0]:8,d} {gb(rows[c][1]):7.1f}  "
            f"{so[0]:,} files, {gb(so[1]):.1f} GB"
        )
    print("\nby age of the file (GB; files)")
    print(f"{'category':58s} " + " ".join(f"{a:>15s}" for _, a in AGES))
    for c in ORDER:
        cells = [table[(c, a)] for _, a in AGES]
        print(
            f"{LABEL[c]:58s} " + " ".join(f"{gb(b):6.1f}; {n:>7,d}" for n, b in cells)
        )
    cells = [[sum(table[(c, a)][i] for c in ORDER) for i in (0, 1)] for _, a in AGES]
    print(f"{'all':58s} " + " ".join(f"{gb(b):6.1f}; {n:>7,d}" for n, b in cells))
    if unparsed[0]:
        print(
            f"\nnames with no scan in them: {unparsed[0]:,} files, {gb(unparsed[1]):.1f} GB "
            f"(the known answers, BLC1 at Parkes and Voyager 1, counted as other; "
            f"the rest as no reference)"
        )


if __name__ == "__main__":
    main()
