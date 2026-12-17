# scout-47: 1599.657 to 1599.731 MHz toward Hip114971 (second set)

Kind: scout. Status: open. Issue: #79.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-47/<your-github-name>.json

## Inputs

- s3r014: star Hip114971, RA 349.2914 deg, Dec +3.2823 deg (J2000)
  frequency 1599.656652 MHz (topocentric, as measured), drift -0.9949 Hz/s, start of scan 2016-08-01 09:28 UTC, Green Bank Telescope, band L
  S/N on the star 66 (not above), 7 (not above), 3 (not above); off the star 50 (not above), 4 (not above), 5 (not above)
  page: https://coldcaseseti.org/s/s3r014/
  other stars in the survey's hit tables: 354 within 1 kHz, 566 within 10 kHz
  other observations of this star: no other observation in this band
  other stars that session: absent toward other stars in 4 scans within 30 minutes
  allocation: 1559 to 1610 MHz, Radionavigation satellite
  note: a line of S/N 8 or more at the predicted place in 1 of 3 OFF scans (scan 1: S/N 50.3 at +63.6 Hz, where 12 of 46 control windows hold one as strong); chance of an unrelated line that close 0.839
  note: not distinct from its surroundings: in every on-star scan the comparison windows hold a line as strong as its track at least 5% of the time (scan 0: S/N 65.7, 6%, scan 2: S/N 6.6, 51%, scan 4: S/N 3.0, 70%)
  note: in a satellite downlink band (Radionavigation satellite, 1559 to 1610 MHz); listed apart, not closed: the band says satellites transmit here, not that this line is one
- s3r062: star Hip114971, RA 349.2914 deg, Dec +3.2823 deg (J2000)
  frequency 1599.730656 MHz (topocentric, as measured), drift -1.0045 Hz/s, start of scan 2016-08-01 09:28 UTC, Green Bank Telescope, band L
  S/N on the star 72 (not above), 6 (not above), 2 (not above); off the star 57 (not above), 3 (not above), 6 (not above)
  page: https://coldcaseseti.org/s/s3r062/
  other stars in the survey's hit tables: 376 within 1 kHz, 623 within 10 kHz
  other observations of this star: no other observation in this band
  other stars that session: absent toward other stars in 4 scans within 30 minutes
  allocation: 1559 to 1610 MHz, Radionavigation satellite
  note: off-star scan(s) 3 hold a stronger line of another drift beside the predicted place, so their tracks are not counted
  note: a line of S/N 8 or more at the predicted place in 1 of 3 OFF scans (scan 1: S/N 57.1 at +66.7 Hz, where 10 of 46 control windows hold one as strong); chance of an unrelated line that close 0.714
  note: not distinct from its surroundings: in every on-star scan the comparison windows hold a line as strong as its track at least 5% of the time (scan 0: S/N 71.7, 9%, scan 2: S/N 6.2, 54%, scan 4: S/N 1.8, 75%)
  note: in a satellite downlink band (Radionavigation satellite, 1559 to 1610 MHz); listed apart, not closed: the band says satellites transmit here, not that this line is one
  the set as one file: https://coldcaseseti.org/data/second.json

Lines within 100 kHz of each other toward one star, none closed by the rules we run; a line lies at the predicted place in at least one off-star scan, which our rule does not count as enough to close it.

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
- 1559 to 1610 MHz: Radionavigation satellite

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
