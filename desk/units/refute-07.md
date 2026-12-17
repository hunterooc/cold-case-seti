# refute-07: Does the closure of bx96efee_1177734_h17 hold? (DW1, 1176.585 MHz)

Kind: refute. Status: open. Issue: #59.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-07/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy.

- bx96efee_1177734_h17: galaxy DW1, RA 44.2237 deg, Dec +58.9130 deg (file header), elevation 61.0 deg, azimuth 34.4 deg
  frequency 1176.585370 MHz (topocentric, as measured), drift -0.1435 Hz/s, start of scan 2022-10-08 05:02 UTC, Green Bank Telescope, band L
  S/N on the galaxy 2 (not above), 2 (not above), 12 (not above); off it, on a star beside it, 3 (not above), 4 (not above), 14 (not above)
  page: https://coldcaseseti.org/b/bx96efee_1177734_h17/
  closed by D1 on one reason (index 0 on the page):
  D1: a line of S/N 8 or more at the predicted place in 1 of 3 OFF scans (scan 5: S/N 14.0 at +3.9 Hz, where 4 of 46 control windows hold one as strong); chance of an unrelated line that close 0.046
  the search as one file: https://coldcaseseti.org/data/blind.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

The closure rests on one reason whose chance figure is close to the 0.05 limit. Look at the page, the plot and the per-scan numbers (the reason counts scans from 0 across all six; the page's table counts from 1). Is the line off the galaxy the same line as the one on it (frequency, drift, shape)? Is the chance figure computed on a fair window? Is there a data problem? If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
