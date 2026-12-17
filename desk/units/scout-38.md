# scout-38: 1133.01 MHz toward DW1 (2022)

Kind: scout. Status: open. Issue: #66.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-38/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy. 1 line, strongest first within each observation; lines within 100 kHz of each other in one observation most likely have one source.

- bx96efee_1133789_h14: galaxy DW1, RA 44.2161 deg, Dec +58.9118 deg (file header), elevation 58.6 deg, azimuth 36.9 deg
  frequency 1133.005617 MHz (topocentric, as measured), drift -0.0957 Hz/s, start of scan 2022-10-08 04:41 UTC, Green Bank Telescope, band L
  S/N on the galaxy 19, 3 (not above), 3 (not above); off it, on a star beside it, 3 (not above), 3 (not above), 2 (not above)
  page: https://coldcaseseti.org/b/bx96efee_1133789_h14/

One line, drifting -0.10 Hz/s. Green Bank's own RFI scan TRFI_101922_L1, taken 10.8 days later, shows a line 0.3 kHz from it (NRAO DRIFT); the code flags this and closes nothing. The survey's catalogue of signals toward stars (hit tables of Price et al. 2020; Green Bank, January 2016 to November 2018) lists no signal within 1 kHz, and within 10 kHz toward 27 stars on 8 days of 2016; the nearest is 1.2 kHz away. No other galaxy observation of our search holds a line within 10 kHz. 960 to 1164 MHz is aeronautical radionavigation (DME and TACAN pulses).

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
- 960 to 1164 MHz: Aeronautical radionavigation

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
