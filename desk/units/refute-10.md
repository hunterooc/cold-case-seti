# refute-10: Does the closure of bx57ea43_1775977_h08 hold? (MESSIER59, 1774.970 MHz)

Kind: refute. Status: open. Issue: #62.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-10/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy.

- bx57ea43_1775977_h08: galaxy MESSIER59, RA 190.5180 deg, Dec +11.6440 deg (file header), elevation 35.1 deg, azimuth 255.8 deg
  frequency 1774.969892 MHz (topocentric, as measured), drift +0.0287 Hz/s, start of scan 2020-01-26 13:17 UTC, Green Bank Telescope, band L
  S/N on the galaxy 9 (not above), 25, 15 (not above); off it, on a star beside it, 9 (not above), 12 (not above), 15 (not above)
  page: https://coldcaseseti.org/b/bx57ea43_1775977_h08/
  closed by D1 on one reason (index 0 on the page):
  D1: a line at the candidate's drift within 1000 Hz of the predicted place in 1 of 3 OFF scans (scan 3: S/N 20.8 at -633 Hz); chance of an unrelated line 0.030
  the search as one file: https://coldcaseseti.org/data/blind.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

The closure rests on one reason whose chance figure is close to the 0.05 limit. Look at the page, the plot and the per-scan numbers (the reason counts scans from 0 across all six; the page's table counts from 1). Is the line off the galaxy the same line as the one on it (frequency, drift, shape)? Is the chance figure computed on a fair window? Is there a data problem? If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
