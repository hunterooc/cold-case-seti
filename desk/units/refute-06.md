# refute-06: Does the closure of bx638545_1599609_h02 hold? (NGC720, 1599.966 MHz)

Kind: refute. Status: open. Issue: #58.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-06/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy.

- bx638545_1599609_h02: galaxy NGC720, RA 28.2518 deg, Dec -13.7387 deg (file header), elevation 19.7 deg, azimuth 127.1 deg
  frequency 1599.966262 MHz (topocentric, as measured), drift +0.0383 Hz/s, start of scan 2022-11-03 01:01 UTC, Green Bank Telescope, band L
  S/N on the galaxy 391 (not above), 304 (not above), 222 (not above); off it, on a star beside it, 291 (not above), 443 (not above), 157 (not above)
  page: https://coldcaseseti.org/b/bx638545_1599609_h02/
  closed by D1 on one reason (index 0 on the page):
  D1: a line of S/N 8 or more at the predicted place in 3 of 3 OFF scans (scan 3: S/N 442.6 at -33.7 Hz, where 2 of 46 control windows hold one as strong); chance of an unrelated line that close 0.047
  the search as one file: https://coldcaseseti.org/data/blind.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

The closure rests on one reason whose chance figure is close to the 0.05 limit. Look at the page, the plot and the per-scan numbers (the reason counts scans from 0 across all six; the page's table counts from 1). Is the line off the galaxy the same line as the one on it (frequency, drift, shape)? Is the chance figure computed on a fair window? Is there a data problem? If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
