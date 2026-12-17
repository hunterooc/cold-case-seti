# scout-49: 1923.216 to 1923.302 MHz toward HIP66249 and HIP81833 (second set)

Kind: scout. Status: open. Issue: #81.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-49/<your-github-name>.json

## Inputs

- s3r143: star HIP81833, RA 250.7240 deg, Dec +38.9223 deg (J2000)
  frequency 1923.215543 MHz (topocentric, as measured), drift +0.0287 Hz/s, start of scan 2016-11-23 20:44 UTC, Green Bank Telescope, band S
  S/N on the star 12 (not above), 11 (not above), 22 (not above); off the star 6 (not above), 8 (not above), 7
  page: https://coldcaseseti.org/s/s3r143/
  other stars in the survey's hit tables: 626 within 1 kHz, 2291 within 10 kHz
  other observations of this star: absent in 1 other observation (1 with on-star scans only)
  other stars that session: absent toward other stars in 4 scans within 30 minutes
  note: a line of S/N 8 or more at the predicted place in 1 of 3 OFF scans (scan 3: S/N 8.2 at +2.1 Hz, where 18 of 46 control windows hold one as strong); chance of an unrelated line that close 0.135
  note: not distinct from its surroundings: in every on-star scan the comparison windows hold a line as strong as its track at least 5% of the time (scan 0: S/N 11.6, 17%, scan 2: S/N 11.4, 47%, scan 4: S/N 21.8, 21%)
- s3r112: star HIP66249, RA 203.6733 deg, Dec -0.5958 deg (J2000)
  frequency 1923.302453 MHz (topocentric, as measured), drift +0.0383 Hz/s, start of scan 2017-02-28 08:23 UTC, Green Bank Telescope, band S
  S/N on the star 73 (not above), 82 (not above), 58 (not above); off the star 60 (not above), 53 (not above), 98 (not above)
  page: https://coldcaseseti.org/s/s3r112/
  other stars in the survey's hit tables: 566 within 1 kHz, 1913 within 10 kHz
  other observations of this star: absent in 1 other observation (1 with on-star scans only)
  other stars that session: absent toward other stars in 5 scans within 30 minutes
  note: a line at the candidate's drift within 300 Hz of the predicted place in 2 of 3 OFF scans, but 16 more such lines farther away put the chance of an unrelated line at 0.27
  note: a line of S/N 8 or more at the predicted place in 3 of 3 OFF scans (scan 1: S/N 59.7 at -6.7 Hz, where 10 of 46 control windows hold one as strong); chance of an unrelated line that close 0.056
  note: not distinct from its surroundings: in every on-star scan the comparison windows hold a line as strong as its track at least 5% of the time (scan 0: S/N 72.6, 19%, scan 2: S/N 81.5, 11%, scan 4: S/N 58.3, 9%)
  the set as one file: https://coldcaseseti.org/data/second.json

Lines within 100 kHz of each other toward 2 stars, none closed by the rules we run; a line lies at the predicted place in at least one off-star scan, which our rule does not count as enough to close it.

## What to do

Questions, in this order; stop when one is answered with a source:
1. Has any other telescope or survey observed this star near this frequency?
   Published SETI searches of the star, archives of other telescopes.
2. Is there a known or licensed transmitter at this frequency that the Green
   Bank Telescope (38.433 N, 79.840 W, inside the US National Radio Quiet
   Zone) could see at that date? US and international allocation tables,
   licence databases, published interference surveys at Green Bank.
3. Is there a satellite or spacecraft downlink at this frequency then?
   Published frequency lists of missions and satellite systems.
4. Is there a known artefact of the telescope's receivers or of the
   Breakthrough Listen backend at this frequency (for example a clock
   harmonic or a known spur)? Published instrument papers and RFI reports.

How close is close: a transmitter on the ground shows at its own frequency,
give or take its stability. A satellite's is shifted by its motion, by up to
about 25 parts per million for a low orbit (about 35 kHz at 1.4 GHz, 55 kHz
at 2.2 GHz) and far less for a geostationary one. Report any match within
that, with the size of the gap.

## Already known

Our table of spectrum use (https://github.com/luizpersechini/cold-case-seti/blob/main/coldcase/allocations.csv; its satellite rows were checked against the FCC table of allocations, the rest were written from memory) puts this frequency in:
- no row of the table

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
