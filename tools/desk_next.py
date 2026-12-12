"""The queue of next steps for the code, from the Desk reviews.

Every review by the Claude reader (tools/desk_review.py) ends with
next_step_for_code: what the pipeline could measure or run to take the
hand-in further. This gathers them from cases/desk_reviews/pr*.json into one
list, so that hand-ins become work for the code and not only comments.

Each step keeps a status of its own (todo, done, dropped) with a note, in
cases/desk_next.json; refreshing adds new steps and never overwrites a
status. cases/desk_next.md is the list to read. Both stay local, like the
reviews they come from.

A step from a hand-in that was not accepted is listed apart: the maintainer
has not yet said the hand-in holds.

usage: python tools/desk_next.py                 refresh and print the list
       python tools/desk_next.py done PR "note"  mark a step done
       python tools/desk_next.py drop PR "note"  mark a step dropped
"""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REVIEWS = ROOT / "cases" / "desk_reviews"
STATE = ROOT / "cases" / "desk_next.json"
OUT = ROOT / "cases" / "desk_next.md"
LEDGER = ROOT / "desk" / "ledger.json"
UNITS = ROOT / "desk" / "units"


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def title(unit):
    p = UNITS / f"{unit}.md"
    if not p.exists():
        return ""
    first = p.read_text().splitlines()[0]
    return first.split(":", 1)[1].strip() if ":" in first else ""


def refresh():
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    accepted = set()
    if LEDGER.exists():
        accepted = {e["pr"] for e in json.loads(LEDGER.read_text())["accepted"]}
    for p in sorted(REVIEWS.glob("pr*.json")):
        r = json.loads(p.read_text())
        op = r.get("opinion") or {}
        step = (op.get("next_step_for_code") or "").strip()
        pr = int(p.stem[2:])
        if not step:
            continue
        s = state.setdefault(
            str(pr), {"status": "todo", "note": "", "added": now(), "updated": now()}
        )
        if s.get("step") not in (None, step):
            s["history"] = s.get("history", []) + [
                s["step"]
            ]  # a new head, a new review
        s.update(
            pr=pr,
            unit=r.get("unit"),
            github=r.get("github"),
            sha=(r.get("sha") or "")[:7],
            title=title(r.get("unit") or ""),
            reader=op.get("recommendation"),
            accepted=pr in accepted,
            step=step,
        )
    STATE.write_text(json.dumps(state, indent=1, ensure_ascii=False) + "\n")
    write(state)
    return state


def write(state):
    rows = sorted(state.values(), key=lambda s: s["pr"])
    out = ["# Next steps for the code, from Desk reviews", ""]
    out.append(f"Built {now()} by tools/desk_next.py from cases/desk_reviews/. Local.")
    for head, pick in (
        (
            "To do, from accepted hand-ins",
            lambda s: s["status"] == "todo" and s["accepted"],
        ),
        (
            "To do, hand-in not accepted yet",
            lambda s: s["status"] == "todo" and not s["accepted"],
        ),
        ("Done", lambda s: s["status"] == "done"),
        ("Dropped", lambda s: s["status"] == "dropped"),
    ):
        part = [s for s in rows if pick(s)]
        if not part:
            continue
        out += ["", f"## {head} ({len(part)})", ""]
        for s in part:
            out.append(
                f"- PR {s['pr']}, {s['unit']} ({s['title']}), @{s['github']}, "
                f"reader: {s['reader']}"
            )
            out.append(f"  {s['step']}")
            if s.get("note"):
                out.append(f"  Note ({s['updated']}): {s['note']}")
    OUT.write_text("\n".join(out) + "\n")


def mark(pr, status, note):
    state = refresh()
    if str(pr) not in state:
        raise SystemExit(f"no step from pull request {pr}")
    state[str(pr)].update(status=status, note=note, updated=now())
    STATE.write_text(json.dumps(state, indent=1, ensure_ascii=False) + "\n")
    write(state)


def main():
    a = sys.argv[1:]
    if a[:1] in (["done"], ["drop"]) and len(a) >= 2:
        mark(int(a[1]), "done" if a[0] == "done" else "dropped", " ".join(a[2:]))
    elif a:
        print(__doc__)
        return
    else:
        refresh()
    print(OUT.read_text())


if __name__ == "__main__":
    main()
