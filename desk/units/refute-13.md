# refute-13: Does the closure of s4a261 by D4 hold? (HIP18324, 2210.778 MHz)

Kind: refute. Status: open. Issue: #90.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-13/<your-github-name>.json

## Inputs

- s4a261: star HIP18324
  frequency 2210.778044 MHz (topocentric, as measured), drift -2.5447 Hz/s, start of scan 2016-11-15 06:44 UTC, Green Bank Telescope, band S
  S/N on the star 8, 4 (not above), 4 (not above); off the star 4 (not above), 4 (not above), 4
  page: https://coldcaseseti.org/t/s4a261/
  closed by D4 (index 0 on the page):
  D4: 50% of the track's power is in one time sample
  the set as one file: https://coldcaseseti.org/data/third.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

Rule D4 closes a line when half or more of its track's power sits in one time sample of the scan and the track does not stand above its controls without that sample: a burst, which a steady transmitter far away would not make. This closure is one of the three nearest that threshold. Is the burst real, or could a steady line look like this, for example by drifting out of the measured track, by a gap or glitch in the data, or by scintillation? Is there a sample where the code should measure the track again? If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
