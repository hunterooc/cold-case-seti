# refute-14: Does the closure of s4a031 by D4 hold? (HIP112748, 2266.342 MHz)

Kind: refute. Status: open. Issue: #91.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-14/<your-github-name>.json

## Inputs

- s4a031: star HIP112748
  frequency 2266.341778 MHz (topocentric, as measured), drift -3.6257 Hz/s, start of scan 2016-12-09 23:58 UTC, Green Bank Telescope, band S
  S/N on the star 24, 4 (not above), 4 (not above); off the star 4 (not above), 5 (not above), 4 (not above)
  page: https://coldcaseseti.org/t/s4a031/
  closed by D4 (index 0 on the page):
  D4: 51% of the track's power is in one time sample
  the set as one file: https://coldcaseseti.org/data/third.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

Rule D4 closes a line when half or more of its track's power sits in one time sample of the scan and the track does not stand above its controls without that sample: a burst, which a steady transmitter far away would not make. This closure is one of the three nearest that threshold. Is the burst real, or could a steady line look like this, for example by drifting out of the measured track, by a gap or glitch in the data, or by scintillation? Is there a sample where the code should measure the track again? If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
