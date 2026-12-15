"""The link-preview picture (1200 x 630) that Reddit, X, LinkedIn, Bluesky and
chat apps show when someone shares coldcaseseti.org, and the same card at
1280 x 640 for the README banner and the GitHub social preview
(docs/img/banner.png).

usage: uv run python -I tools/og_card.py .   (export first; the build copies
       the card to /og.png, so build after)

The numbers are the home page's combined totals, from site_data through
coldcase.site.home_totals(), the same function the home page and the card's
alt text (coldcase.site.og_alt) use: signals examined, and of those shown to
be local, bursts, not found again and still open. The card is HTML rendered
with headless Chrome, in the site's own fonts.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(ROOT))
from coldcase import site  # noqa: E402

h = site.og_numbers()
FONTS = (ROOT / "coldcase" / "site_templates" / "fonts").as_uri()

for W, H, out in (
    (1200, 630, ROOT / "coldcase" / "site_templates" / "og.png"),
    (1280, 640, ROOT / "docs" / "img" / "banner.png"),
):
    cells = "".join(
        f'<div><b class="{cls}">{num}</b><i>{label}</i></div>'
        for cls, num, label in (
            ("", h["all_examined"], "discarded signals examined"),
            ("t", h["all_local"], "shown to be local"),
            ("tb", h["all_burst"], "bursts"),
            ("s", h["all_none"], "not found again"),
            ("a", h["all_open"], "still open"),
        )
    )
    card = f"""<!doctype html><html><head><meta charset="utf-8">
    <style>
    @font-face{{font-family:'Plex Sans';src:url('{FONTS}/ibm-plex-sans-latin-wght-normal.woff2') format('woff2');font-weight:100 700}}
    @font-face{{font-family:'Plex Serif';src:url('{FONTS}/ibm-plex-serif-latin-500-normal.woff2') format('woff2');font-weight:500}}
    html,body{{margin:0;width:{W}px;height:{H}px;background:#f2f4f3;color:#1d1933}}
    .c{{box-sizing:border-box;width:{W}px;height:{H}px;padding:56px 64px;display:flex;flex-direction:column}}
    .top{{display:flex;justify-content:space-between;align-items:baseline;font:500 30px 'Plex Serif',Georgia,serif;border-bottom:2px solid #1d1933;padding-bottom:18px}}
    .top span{{font:600 22px 'Plex Sans',sans-serif;color:#0f6e6a}}
    h1{{font:500 54px/1.12 'Plex Serif',Georgia,serif;margin:34px 0 0;letter-spacing:-0.01em}}
    .n{{display:grid;grid-template-columns:1.25fr repeat(4,1fr);gap:20px;margin-top:auto;border-top:1px solid #c9cdcb;padding-top:22px}}
    .n b{{display:block;font:500 64px/1 'Plex Serif',Georgia,serif;font-variant-numeric:tabular-nums}}
    .n i{{display:block;font:600 20px/1.3 'Plex Sans',sans-serif;font-style:normal;margin-top:10px}}
    .t{{color:#0f6e6a}} .tb{{color:#3d8d88}} .s{{color:#565b67}} .a{{color:#8f5200}}
    </style></head><body><div class="c">
    <div class="top">Cold Case <span>coldcaseseti.org</span></div>
    <h1>A second look at the signals a search for extraterrestrial technology threw away.</h1>
    <div class="n">{cells}</div></div></body></html>"""

    tmp = Path(tempfile.mkdtemp())
    src = tmp / "og.html"
    src.write_text(card)
    subprocess.run(
        [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--allow-file-access-from-files",
            f"--user-data-dir={tmp / 'profile'}",
            f"--window-size={W},{H}",
            "--virtual-time-budget=4000",
            f"--screenshot={out}",
            src.as_uri(),
        ],
        check=True,
        capture_output=True,
    )
    print(
        out,
        h["all_examined"],
        h["all_local"],
        h["all_burst"],
        h["all_none"],
        h["all_open"],
    )
