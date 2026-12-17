# scout-48: 1600.401 to 1600.427 MHz toward GJ166 and Hip32010 (second set)

Kind: scout. Status: open. Issue: #80.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-48/<your-github-name>.json

## Inputs

- s3r025: star Hip32010, RA 100.3155 deg, Dec +23.9577 deg (J2000)
  frequency 1600.400574 MHz (topocentric, as measured), drift -0.5644 Hz/s, start of scan 2016-08-13 15:42 UTC, Green Bank Telescope, band L
  S/N on the star 65, 41 (not above), 54 (not above); off the star 56 (not above), 48 (not above), 19 (not above)
  page: https://coldcaseseti.org/s/s3r025/
  other stars in the survey's hit tables: 430 within 1 kHz, 716 within 10 kHz
  other observations of this star: no other observation in this band
  other stars that session: absent toward other stars in 4 scans within 30 minutes
  allocation: 1559 to 1610 MHz, Radionavigation satellite
  note: a line at the candidate's drift within 300 Hz of the predicted place in 1 of 3 OFF scans, but 8 more such lines farther away put the chance of an unrelated line at 0.43
  note: a line of S/N 8 or more at the predicted place in 3 of 3 OFF scans (scan 5: S/N 18.6 at +79.1 Hz, where 9 of 24 control windows hold one as strong); chance of an unrelated line that close 0.205
  note: in a satellite downlink band (Radionavigation satellite, 1559 to 1610 MHz); listed apart, not closed: the band says satellites transmit here, not that this line is one
- s3r011: star GJ166, RA 63.8180 deg, Dec -7.6529 deg (J2000)
  frequency 1600.426567 MHz (topocentric, as measured), drift -0.9656 Hz/s, start of scan 2016-03-07 23:27 UTC, Green Bank Telescope, band L
  S/N on the star 65 (not above), 21 (not above), 5 (not above); off the star 51 (not above), 5 (not above), 3 (not above)
  page: https://coldcaseseti.org/s/s3r011/
  other stars in the survey's hit tables: 482 within 1 kHz, 658 within 10 kHz
  other observations of this star: absent in 1 other observation (1 with on-star scans only)
  other stars that session: absent toward other stars in 5 scans within 30 minutes
  allocation: 1559 to 1610 MHz, Radionavigation satellite
  note: off-star scan(s) 3 hold a stronger line of another drift beside the predicted place, so their tracks are not counted
  note: a line of S/N 8 or more at the predicted place in 1 of 3 OFF scans (scan 1: S/N 50.6 at +57.8 Hz, where 11 of 46 control windows hold one as strong); chance of an unrelated line that close 0.726
  note: not distinct from its surroundings: in every on-star scan the comparison windows hold a line as strong as its track at least 5% of the time (scan 0: S/N 64.9, 13%, scan 2: S/N 20.6, 54%, scan 4: S/N 4.7, 71%)
  note: in a satellite downlink band (Radionavigation satellite, 1559 to 1610 MHz); listed apart, not closed: the band says satellites transmit here, not that this line is one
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
- 1559 to 1610 MHz: Radionavigation satellite

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
