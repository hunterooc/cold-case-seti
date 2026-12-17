# scout-46: 1599.535 to 1599.553 MHz toward HIP114886 and Hip61174 (second set)

Kind: scout. Status: open. Issue: #78.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-46/<your-github-name>.json

## Inputs

- s3r066: star HIP114886, RA 349.0757 deg, Dec +30.6702 deg (J2000)
  frequency 1599.534796 MHz (topocentric, as measured), drift -1.2218 Hz/s, start of scan 2016-06-05 13:43 UTC, Green Bank Telescope, band L
  S/N on the star 48 (not above), 5 (not above), 2 (not above); off the star 34 (not above), 2 (not above), 14 (not above)
  page: https://coldcaseseti.org/s/s3r066/
  other stars in the survey's hit tables: 326 within 1 kHz, 486 within 10 kHz
  other observations of this star: no other observation in this band
  other stars that session: absent toward other stars in 4 scans within 30 minutes
  allocation: 1559 to 1610 MHz, Radionavigation satellite
  note: a line of S/N 8 or more at the predicted place in 2 of 3 OFF scans (scan 5: S/N 14.5 at -272.8 Hz, where 10 of 12 control windows hold one as strong); chance of an unrelated line that close 1.000
  note: the payload TEMPSAT 2 (catalogue number 4168) passed 0.02 deg from the line of sight +1 s from the signal's peak; a payload came that close in 0.0% of 200 other times that night. Not counted as evidence: the catalogue does not say whether it was still working
  note: not distinct from its surroundings: in every on-star scan the comparison windows hold a line as strong as its track at least 5% of the time (scan 0: S/N 47.8, 13%, scan 2: S/N 5.2, 62%, scan 4: S/N 1.7, 94%)
  note: in a satellite downlink band (Radionavigation satellite, 1559 to 1610 MHz); listed apart, not closed: the band says satellites transmit here, not that this line is one
- s3r045: star Hip61174, RA 188.0176 deg, Dec -16.1960 deg (J2000)
  frequency 1599.552551 MHz (topocentric, as measured), drift -0.3348 Hz/s, start of scan 2016-07-15 01:10 UTC, Green Bank Telescope, band L
  S/N on the star 80, 58, 43 (not above); off the star 63 (not above), 56 (not above), 41 (not above)
  page: https://coldcaseseti.org/s/s3r045/
  other stars in the survey's hit tables: 306 within 1 kHz, 490 within 10 kHz
  other observations of this star: no other observation in this band
  other stars that session: absent toward other stars in 3 scans within 30 minutes
  allocation: 1559 to 1610 MHz, Radionavigation satellite
  note: a line at the candidate's drift within 300 Hz of the predicted place in 1 of 3 OFF scans, but 14 more such lines farther away put the chance of an unrelated line at 0.65
  note: a line of S/N 8 or more at the predicted place in 3 of 3 OFF scans (scan 5: S/N 41.4 at -72.4 Hz, where 6 of 36 control windows hold one as strong); chance of an unrelated line that close 0.124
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
