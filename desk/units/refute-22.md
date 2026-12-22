# refute-22: Does the closure of s4a238 by D1 hold? (HIP37766, 2489.566 MHz)

Kind: refute. Status: open. Issue: #131.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-22/<your-github-name>.json

## Inputs

- s4a238: star HIP37766
  frequency 2489.565639 MHz (topocentric, as measured), drift +0.5166 Hz/s, start of scan 2017-02-26 04:28 UTC, Green Bank Telescope, band S
  S/N on the star 3 (not above), 87, 4 (not above); off the star 3 (not above), 4 (not above), 3 (not above)
  page: https://coldcaseseti.org/t/s4a238/
  closed by D1 on one reason (index 0 on the page):
  D1: a line at the candidate's drift within 1000 Hz of the predicted place in 1 of 3 OFF scans (scan 5: S/N 12.5 at -912 Hz); chance of an unrelated line 0.030
  the set as one file: https://coldcaseseti.org/data/third.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This part of D1 closes a line when an off-star scan holds a line at the same drift within 300 Hz (or 1,000 Hz) of the predicted place. It was corrected on 2026-12-22, after two hand-ins of this Desk showed that it could count a neighbour. Is the off-star line this line, moved, or another one? Does it also stand at that distance in the on-star scans, perhaps too weak for the search to list it? The reason counts scans from 0 across all six; the page's table counts from 1. If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
