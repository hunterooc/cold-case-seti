# refute-11: Does the closure of s3r092 by D8 hold? (HIP21402, 1380.501 MHz)

Kind: refute. Status: open. Issue: #70.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-11/<your-github-name>.json

## Inputs

- s3r092: star HIP21402
  frequency 1380.501299 MHz (topocentric, as measured), drift -0.5644 Hz/s, start of scan 2017-05-30 16:13 UTC, Green Bank Telescope, band L
  S/N on the star 429, 190, 416; off the star 100 (not above), 154 (not above), 63 (not above)
  page: https://coldcaseseti.org/s/s3r092/
  closed by D8 (index 0 on the page):
  D8: its companion at 1380.809298 MHz, which rises and falls with it, is itself closed: D1: a line at the candidate's drift within 300 Hz of the predicted place in 3 of 3 OFF scans (scan 1: S/N 214.6 at -45 Hz); chance of an unrelated line 0.007
  the set as one file: https://coldcaseseti.org/data/second.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This case met the written definition of a candidate until rule D8 closed it, the first closure by that rule. D8 finds lines elsewhere in the band whose strength rises and falls with the signal across the six scans, measures each as a case of its own, and closes the signal when one of them is itself closed as local. Is the companion the same source as the signal (same scans, same drift behaviour, a plausible frequency relation), or could two unrelated lines rise and fall together by chance or because of the receiver? Is the companion's own closure sound? If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
