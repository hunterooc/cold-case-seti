# refute-08: Does the closure of bxace8d7_1889648_h11 hold? (NGC2403, 1890.036 MHz)

Kind: refute. Status: open. Issue: #60.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-08/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy.

- bxace8d7_1889648_h11: galaxy NGC2403, RA 114.1655 deg, Dec +65.6125 deg (file header), elevation 38.4 deg, azimuth 31.4 deg
  frequency 1890.036335 MHz (topocentric, as measured), drift +0.0478 Hz/s, start of scan 2022-10-08 06:29 UTC, Green Bank Telescope, band S
  S/N on the galaxy 16 (not above), 21, 20 (not above); off it, on a star beside it, 20 (not above), 17 (not above), 3 (not above)
  page: https://coldcaseseti.org/b/bxace8d7_1889648_h11/
  closed by D1 on one reason (index 0 on the page):
  D1: a line of S/N 8 or more at the predicted place in 2 of 3 OFF scans (scan 3: S/N 16.7 at -12.3 Hz, where 1 of 46 control windows hold one as strong); chance of an unrelated line that close 0.037
  the search as one file: https://coldcaseseti.org/data/blind.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

The closure rests on one reason whose chance figure is close to the 0.05 limit. Look at the page, the plot and the per-scan numbers (the reason counts scans from 0 across all six; the page's table counts from 1). Is the line off the galaxy the same line as the one on it (frequency, drift, shape)? Is the chance figure computed on a fair window? Is there a data problem? If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
