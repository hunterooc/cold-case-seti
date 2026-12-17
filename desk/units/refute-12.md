# refute-12: Does the closure of s3r236 by D8 hold? (HIP93805, 2178.812 MHz)

Kind: refute. Status: open. Issue: #71.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/refute-12/<your-github-name>.json

## Inputs

- s3r236: star HIP93805
  frequency 2178.812373 MHz (topocentric, as measured), drift +0.0197 Hz/s, start of scan 2016-04-26 10:27 UTC, Green Bank Telescope, band S
  S/N on the star 286, 213, 174; off the star 97 (not above), 202 (not above), 162 (not above)
  page: https://coldcaseseti.org/s/s3r236/
  closed by D8 (index 0 on the page):
  D8: its companion at 2181.145848 MHz, which rises and falls with it, is itself closed: D1: a line of S/N 8 or more at the predicted place in 3 of 3 OFF scans (scan 1: S/N 162.5 at +2.2 Hz, where 13 of 46 control windows hold one as strong); chance of an unrelated line that close 0.034
  the set as one file: https://coldcaseseti.org/data/second.json
  the rules and their error rates: https://coldcaseseti.org/rules/

## What to do

This case met the written definition of a candidate until rule D8 closed it, the first closure by that rule. D8 finds lines elsewhere in the band whose strength rises and falls with the signal across the six scans, measures each as a case of its own, and closes the signal when one of them is itself closed as local. Is the companion the same source as the signal (same scans, same drift behaviour, a plausible frequency relation), or could two unrelated lines rise and fall together by chance or because of the receiver? Is the companion's own closure sound? If the closure holds, say so: that is a result too. Hand in where the code should measure again; it decides.
