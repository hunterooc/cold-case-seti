# refute-23: Does the closure of q00123 by D4 hold? (HIP105769, 1635.927 MHz)

Kind: refute. Status: open. Issue: #132.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-23/<your-github-name>.json

## Inputs

- q00123: star HIP105769
  frequency 1635.926636 MHz (topocentric, as measured), drift -0.4335 Hz/s, start of scan 2016-03-11 18:22 UTC, Green Bank Telescope, band L
  S/N on the star 16, 3 (not above), 4 (not above); off the star 4 (not above), 4 (not above), 3 (not above)
  page: https://coldcaseseti.org/c/q00123/
  closed by D4 on one reason (index 0 on the page):
  D4: nothing is left of the track without its strongest time sample (S/N 16.27 on the whole scan, 9.66 without it, against 9.8 in its control windows): a flash
  the set as one file: https://coldcaseseti.org/data/ledger.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This part of D4 closes a line when nothing is left of its track above the control windows once the strongest time sample is taken out. Here what is left misses the strongest control by very little. Is it a flash, or a steady or varying line with one bright sample? Is the strongest control window a fair yardstick, or does it hold a line of its own? The reason counts scans from 0 across all six; the page's table counts from 1. If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
