# scout-37: 1830.55 MHz toward NGC 4239 (2022)

Kind: scout. Status: open. Issue: #65.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-37/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy. 1 line, strongest first within each observation; lines within 100 kHz of each other in one observation most likely have one source.

- bx01299d_1831055_h01: galaxy NGC4239, RA 184.3119 deg, Dec +16.5316 deg (file header), elevation 17.9 deg, azimuth 83.0 deg
  frequency 1830.554659 MHz (topocentric, as measured), drift +0.1148 Hz/s, start of scan 2022-11-19 08:24 UTC, Green Bank Telescope, band L
  S/N on the galaxy 48, 3 (not above), 3 (not above); off it, on a star beside it, 4 (not above), 3 (not above), 3 (not above)
  page: https://coldcaseseti.org/b/bx01299d_1831055_h01/

One line, drifting +0.11 Hz/s. The survey's catalogue of signals toward stars (hit tables of Price et al. 2020; Green Bank, January 2016 to November 2018) lists signals within 1 kHz toward 1 star on 1 day of 2016, and within 10 kHz toward 6 stars on 3 days (2016 and 2018); the nearest is 0.81 kHz away. No other galaxy observation of our search holds a line within 10 kHz. 1780 to 1850 MHz is federal fixed and mobile, with space operations uplinks at 1761 to 1842 MHz.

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
For this unit take questions 2, 3 and 4 before 1. These lines were found by our own search, so no other survey lists them; and several lines a few kHz apart, each with its own drift, are most likely a transmitter near the telescope, an aircraft or a satellite.

How close is close: a transmitter on the ground shows at its own frequency,
give or take its stability. A satellite's is shifted by its motion, by up to
about 25 parts per million for a low orbit (about 35 kHz at 1.4 GHz, 55 kHz
at 2.2 GHz) and far less for a geostationary one. Report any match within
that, with the size of the gap.

## Already known

Our table of spectrum use (https://github.com/luizpersechini/cold-case-seti/blob/main/coldcase/allocations.csv; its satellite rows were checked against the FCC table of allocations, the rest were written from memory) puts this frequency in:
- 1780 to 1850 MHz: Federal fixed/mobile; space operations uplink 1761-1842

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
