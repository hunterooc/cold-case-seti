# refute-25: Does the closure of s3r025 by D14 hold? (Hip32010, 1600.401 MHz)

Kind: refute. Status: open. Issue: #134.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-25/<your-github-name>.json

## Inputs

- s3r025: star Hip32010
  frequency 1600.400574 MHz (topocentric, as measured), drift -0.5644 Hz/s, start of scan 2016-08-13 15:42 UTC, Green Bank Telescope, band L
  S/N on the star 65, 41 (not above), 54 (not above); off the star 56 (not above), 48 (not above), 19 (not above)
  page: https://coldcaseseti.org/s/s3r025/
  closed by D14 on one reason (index 0 on the page):
  D14: the line is one tooth of a comb of lines about 1000 Hz apart that fills its window (2.0% of places on the comb are as bright), and the predicted place is on a tooth of the same comb in 2 of the 3 off-star scan(s) that hold it
  the set as one file: https://coldcaseseti.org/data/second.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

D14 closes a line that is one tooth of a comb of evenly spaced lines when the comb is there off the star too. The share of places on the comb as bright as the line must be 2.0% or less; this one is at that limit. Is the line on the comb in its own scan and off the star, and is it the same comb? A window can hold two. The reason counts scans from 0 across all six; the page's table counts from 1. If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
