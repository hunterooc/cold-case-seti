# scout-54: 1499.153 MHz toward Hip42080 (third set)

Kind: scout. Status: open. Issue: #86.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-54/<your-github-name>.json

## Inputs

- s4a303: star Hip42080, RA 128.6507 deg, Dec +65.1451 deg (J2000)
  frequency 1499.153365 MHz (topocentric, as measured), drift -0.2200 Hz/s, start of scan 2016-07-29 18:46 UTC, Green Bank Telescope, band L
  S/N on the star 3 (not above), 98, 3 (not above); off the star 3 (not above), 6 (not above), 3 (not above)
  page: https://coldcaseseti.org/t/s4a303/
  other stars in the survey's hit tables: 0 within 1 kHz, 1 within 10 kHz
  other observations of this star: absent in 2 other observations (1 with on-star scans only)
  other stars that session: absent toward other stars in 5 scans within 30 minutes
  allocation: 1435 to 1525 MHz, Aeronautical mobile telemetry
  note: off-star scan(s) 3 hold a stronger line of another drift beside the predicted place, so their tracks are not counted
  note: 67% of the track's power is in one time sample, but the track still stands above its controls without it (S/N 48.1 against 4.29)
  note: the track keeps 49% of its S/N without its strongest time sample (S/N 98.48 on the whole scan, 48.1 without it); steady test signals kept 74% or more
  the set as one file: https://coldcaseseti.org/data/third.json

Above its controls in the scan where the survey found it, and not closed by any rule we run. Rule D4 closes a line as a burst when half or more of its track's power sits in one time sample and nothing of the track stands above its controls without that sample; the notes say how close this one comes.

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
- 1435 to 1525 MHz: Aeronautical mobile telemetry

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
