# refute-17: Does the closure of s4a256 by D1 hold? (Hip14954, 2731.989 MHz)

Kind: refute. Status: open. Issue: #126.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-17/<your-github-name>.json

## Inputs

- s4a256: star Hip14954
  frequency 2731.988669 MHz (topocentric, as measured), drift -0.0383 Hz/s, start of scan 2016-09-04 11:49 UTC, Green Bank Telescope, band S
  S/N on the star 4 (not above), 3 (not above), 52; off the star 4 (not above), 15 (not above), 2 (not above)
  page: https://coldcaseseti.org/t/s4a256/
  closed by D1 on one reason (index 0 on the page):
  D1: a line of S/N 8 or more at the predicted place in 1 of 3 OFF scans (scan 3: S/N 15.0 at -4.7 Hz, where 3 of 46 control windows hold one as strong); chance of an unrelated line that close 0.046
  the set as one file: https://coldcaseseti.org/data/third.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This part of D1 closes a line when a line of S/N 8 or more sits at the predicted place in an off-star scan and an unrelated line that close is unlikely: a chance under 0.05. This one is just under. Is the line off the star the same line as the one on it (frequency, drift, shape)? Is the chance computed on a fair stretch of the band? The reason counts scans from 0 across all six; the page's table counts from 1. If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
