# refute-09: Does the closure of bx957624_1122070_h10 hold? (NGC1052, 1121.982 MHz)

Kind: refute. Status: open. Issue: #61.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-09/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy.

- bx957624_1122070_h10: galaxy NGC1052, RA 40.2701 deg, Dec -8.4220 deg (file header), elevation 35.9 deg, azimuth 216.6 deg
  frequency 1121.982314 MHz (topocentric, as measured), drift +0.0191 Hz/s, start of scan 2021-07-10 14:43 UTC, Green Bank Telescope, band L
  S/N on the galaxy 55 (not above), 57 (not above), 53 (not above); off it, on a star beside it, 58 (not above), 55 (not above), 54 (not above)
  page: https://coldcaseseti.org/b/bx957624_1122070_h10/
  closed by D1 on one reason (index 0 on the page):
  D1: a line at the candidate's drift within 300 Hz of the predicted place in 3 of 3 OFF scans (scan 1: S/N 57.6 at +11 Hz); chance of an unrelated line 0.033
  the search as one file: https://coldcaseseti.org/data/blind.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

The closure rests on one reason whose chance figure is close to the 0.05 limit. Look at the page, the plot and the per-scan numbers (the reason counts scans from 0 across all six; the page's table counts from 1). Is the line off the galaxy the same line as the one on it (frequency, drift, shape)? Is the chance figure computed on a fair window? Is there a data problem? If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
