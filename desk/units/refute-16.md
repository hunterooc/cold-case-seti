# refute-16: Does the closure of s3r176 by D1 hold? (HIP10723, 2611.568 MHz)

Kind: refute. Status: open. Issue: #125.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-16/<your-github-name>.json

## Inputs

- s3r176: star HIP10723
  frequency 2611.567763 MHz (topocentric, as measured), drift +0.0000 Hz/s, start of scan 2016-12-01 03:18 UTC, Green Bank Telescope, band S
  S/N on the star 155, 304, 1807; off the star 20 (not above), 22 (not above), 509 (not above)
  page: https://coldcaseseti.org/s/s3r176/
  closed by D1 on one reason (index 0 on the page):
  D1: a line of S/N 8 or more at the predicted place in 3 of 3 OFF scans (scan 1: S/N 20.5 at -13.7 Hz, where 6 of 46 control windows hold one as strong); chance of an unrelated line that close 0.050
  the set as one file: https://coldcaseseti.org/data/second.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This part of D1 closes a line when a line of S/N 8 or more sits at the predicted place in an off-star scan and an unrelated line that close is unlikely: a chance under 0.05. This one is just under. Is the line off the star the same line as the one on it (frequency, drift, shape)? Is the chance computed on a fair stretch of the band? The reason counts scans from 0 across all six; the page's table counts from 1. If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
