# refute-20: Does the closure of s4a398 by D1 hold? (HIP46843, 1827.564 MHz)

Kind: refute. Status: open. Issue: #129.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-20/<your-github-name>.json

## Inputs

- s4a398: star HIP46843
  frequency 1827.564156 MHz (topocentric, as measured), drift -3.8649 Hz/s, start of scan 2016-10-17 14:47 UTC, Green Bank Telescope, band S
  S/N on the star 9 (not above), 4 (not above), 4 (not above); off the star 8, 4 (not above), 3 (not above)
  page: https://coldcaseseti.org/t/s4a398/
  closed by D1 on one reason (index 0 on the page):
  D1: OFF scan margin over controls scan 1: +1.6
  the set as one file: https://coldcaseseti.org/data/third.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This part of D1 closes a line when its track in one off-star scan stands 1.5 or more above the strongest control window. This one passes by 0.1. Is there a line in that scan, or a chance peak or a neighbour that the track crosses? The reason counts scans from 0 across all six; the page's table counts from 1. If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
