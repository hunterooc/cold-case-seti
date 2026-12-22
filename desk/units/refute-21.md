# refute-21: Does the closure of s3r029 by D1 hold? (HIP109388, 1381.051 MHz)

Kind: refute. Status: open. Issue: #130.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-21/<your-github-name>.json

## Inputs

- s3r029: star HIP109388
  frequency 1381.051364 MHz (topocentric, as measured), drift -0.3540 Hz/s, start of scan 2016-07-05 10:22 UTC, Green Bank Telescope, band L
  S/N on the star 6594, 3555 (not above), 45 (not above); off the star 3 (not above), 263 (not above), 4 (not above)
  page: https://coldcaseseti.org/s/s3r029/
  closed by D1 on one reason (index 0 on the page):
  D1: a line at the candidate's drift within 300 Hz of the predicted place in 1 of 3 OFF scans (scan 3: S/N 262.6 at -71 Hz); chance of an unrelated line 0.030
  the set as one file: https://coldcaseseti.org/data/second.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This part of D1 closes a line when an off-star scan holds a line at the same drift within 300 Hz (or 1,000 Hz) of the predicted place. It was corrected on 2026-12-22, after two hand-ins of this Desk showed that it could count a neighbour. Is the off-star line this line, moved, or another one? Does it also stand at that distance in the on-star scans, perhaps too weak for the search to list it? The reason counts scans from 0 across all six; the page's table counts from 1. If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
