# refute-24: Does the closure of q00276 by D4 hold? (HIP82817, 2264.179 MHz)

Kind: refute. Status: open. Issue: #133.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-24/<your-github-name>.json

## Inputs

- q00276: star HIP82817
  frequency 2264.178713 MHz (topocentric, as measured), drift -3.4248 Hz/s, start of scan 2017-09-23 00:02 UTC, Green Bank Telescope, band S
  S/N on the star 19, 4 (not above), 5 (not above); off the star 4 (not above), 4 (not above), 5 (not above)
  page: https://coldcaseseti.org/c/q00276/
  closed by D4 on one reason (index 0 on the page):
  D4: 51% of the track's power is in one time sample
  the set as one file: https://coldcaseseti.org/data/ledger.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This part of D4 closes a line when half or more of its track's power sits in one time sample and the track does not stand above its controls without it. This one is at 51%. Is the burst real, or could a steady line look like this, for example by drifting out of the measured track, by a glitch, or by scintillation? The reason counts scans from 0 across all six; the page's table counts from 1. If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
