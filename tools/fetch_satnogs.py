"""Fetch the SatNOGS transmitter database and keep the downlinks in the two
survey receivers (1.1 to 2.8 GHz), for rule D10 (coldcase/sat_doppler.py).

SatNOGS DB (https://db.satnogs.org), data under CC BY-SA 4.0. The file goes to
data/satellites/satnogs_transmitters.csv, beside the orbit files, and is not
redistributed from this repository.

The database holds what contributors entered, mostly nominal frequencies. A
row's precision is read from its trailing zeros: 2304100000 Hz is stated to
100 kHz, so it can only flag; sat_doppler.py lets a row close only when it is
stated to 100 Hz or better.

usage: uv run python tools/fetch_satnogs.py
"""

import csv
import json
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

URL = "https://db.satnogs.org/api/transmitters/?format=json"
OUT = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "satellites"
    / "satnogs_transmitters.csv"
)
LO_HZ, HI_HZ = 1.1e9, 2.8e9
FIELDS = [
    "norad",
    "downlink_low_hz",
    "downlink_high_hz",
    "mode",
    "description",
    "status",
    "service",
    "updated",
    "uuid",
    "fetched",
]


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "cold-case-client"})
    with urllib.request.urlopen(req, timeout=120) as r:
        rows = json.load(r)
    fetched = datetime.now(UTC).strftime("%Y-%m-%d")
    keep = []
    for x in rows:
        lo, hi = x.get("downlink_low"), x.get("downlink_high")
        if not lo or not x.get("norad_cat_id") or not LO_HZ <= lo <= HI_HZ:
            continue
        keep.append(
            {
                "norad": x["norad_cat_id"],
                "downlink_low_hz": lo,
                "downlink_high_hz": hi or lo,
                "mode": x.get("mode") or "",
                "description": (x.get("description") or "").replace("\n", " "),
                "status": x.get("status") or "",
                "service": x.get("service") or "",
                "updated": x.get("updated") or "",
                "uuid": x.get("uuid") or "",
                "fetched": fetched,
            }
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(sorted(keep, key=lambda k: (k["norad"], k["downlink_low_hz"])))
    print(
        f"{len(rows):,} transmitters read, {len(keep):,} downlinks in 1.1-2.8 GHz -> {OUT}"
    )


if __name__ == "__main__":
    main()
