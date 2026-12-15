# scout-34: 1661.955 MHz toward Andromeda I (2018)

Kind: scout. Status: open. Issue: #53.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-34/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy. 2 lines, strongest first within each observation; lines within 100 kHz of each other in one observation most likely have one source.

- bx55656c_1661719_h13: galaxy AND I, RA 11.4157 deg, Dec +38.0370 deg (file header), elevation 66.1 deg, azimuth 278.9 deg
  frequency 1661.957244 MHz (topocentric, as measured), drift -0.2105 Hz/s, start of scan 2018-12-15 02:33 UTC, Green Bank Telescope, band L
  S/N on the galaxy 30, 2 (not above), 3 (not above); off it, on a star beside it, 8 (not above), 3 (not above), 3 (not above)
  page: https://coldcaseseti.org/b/bx55656c_1661719_h13/
- bx55656c_1661719_h24: galaxy AND I, RA 11.4157 deg, Dec +38.0370 deg (file header), elevation 66.1 deg, azimuth 278.9 deg
  frequency 1661.954627 MHz (topocentric, as measured), drift -0.0574 Hz/s, start of scan 2018-12-15 02:33 UTC, Green Bank Telescope, band L
  S/N on the galaxy 16 (not above), 16 (not above), 16 (not above); off it, on a star beside it, 12 (not above), 13 (not above), 12 (not above)
  page: https://coldcaseseti.org/b/bx55656c_1661719_h24/
- bx55656c_1661719_h23: the same line as bx55656c_1661719_h24, found twice by the search

Two lines 2.6 kHz apart in one observation, with almost no drift (the search found one of them twice). The survey's catalogue of signals toward stars (hit tables of Price et al. 2020; Green Bank, January 2016 to November 2018) has nothing within 1 kHz and one star within 10 kHz. The observation of Messier 59 a year later, on the same recorder node, holds 4 lines 1.2 to 2.3 kHz away, closed by rule D1. 1660 to 1670 MHz is reserved for radio astronomy: nothing should transmit there.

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
- 1660 to 1670 MHz: Radio astronomy (OH 1665/1667)

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
