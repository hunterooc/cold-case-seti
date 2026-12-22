# refute-18: Does the closure of q00522 by D1 hold? (HIP12843, 2272.466 MHz)

Kind: refute. Status: open. Issue: #127.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-18/<your-github-name>.json

## Inputs

- q00522: star HIP12843
  frequency 2272.465974 MHz (topocentric, as measured), drift -0.9088 Hz/s, start of scan 2017-03-26 19:19 UTC, Green Bank Telescope, band S
  S/N on the star 18, 4 (not above), 4 (not above); off the star 5, 4 (not above), 5
  page: https://coldcaseseti.org/c/q00522/
  closed by D1 on one reason (index 0 on the page):
  D1: stacked OFF 13.0 above control maximum 11.9
  the set as one file: https://coldcaseseti.org/data/ledger.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This part of D1 adds the three off-star scans along the predicted track and closes the line when the sum stands more than 1.0 above the strongest control window. This one passes by little. Does the excess belong to this line, or to a neighbour or a crowded band under the track? Does one scan make the whole sum? The reason counts scans from 0 across all six; the page's table counts from 1. If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
