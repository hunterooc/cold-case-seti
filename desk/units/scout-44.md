# scout-44: 1176.76 and 1177.01 MHz toward DW1 (2022)

Kind: scout. Status: open. Issue: #76.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-44/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy. 2 lines, strongest first within each observation; lines within 100 kHz of each other in one observation most likely have one source.

- bx96efee_1177734_h12: galaxy DW1, RA 44.1484 deg, Dec +58.8807 deg (file header), elevation 59.8 deg, azimuth 35.8 deg
  frequency 1177.010327 MHz (topocentric, as measured), drift -2.2960 Hz/s, start of scan 2022-10-08 04:51 UTC, Green Bank Telescope, band L
  S/N on the galaxy 4 (not above), 13, 5 (not above); off it, on a star beside it, 5 (not above), 7 (not above), 4 (not above)
  page: https://coldcaseseti.org/b/bx96efee_1177734_h12/
- bx96efee_1177734_h23: galaxy DW1, RA 44.1484 deg, Dec +58.8807 deg (file header), elevation 59.8 deg, azimuth 35.8 deg
  frequency 1176.756246 MHz (topocentric, as measured), drift -2.2960 Hz/s, start of scan 2022-10-08 04:51 UTC, Green Bank Telescope, band L
  S/N on the galaxy 3 (not above), 17, 3 (not above); off it, on a star beside it, 6 (not above), 7 (not above), 5 (not above)
  page: https://coldcaseseti.org/b/bx96efee_1177734_h23/

Two lines 254 kHz apart, in one observation of 8 October 2022, both drifting -2.30 Hz/s. Another line of the same observation, 1176.585 MHz, was closed by rule D1; whether that closure holds is refute-07. The survey's catalogue of signals toward stars (hit tables of Price et al. 2020; Green Bank, January 2016 to November 2018) lists signals within 1 kHz of each toward about 1,100 stars on 109 to 114 days (2016 to 2018). Within 10 kHz of 1176.756 MHz one other galaxy observation of our search (NGC 636) holds one line, 8.87 kHz away, closed. 1164 to 1215 MHz is the radionavigation satellite band; GPS L5 and Galileo E5a use 1176.45 MHz.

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
- 1164 to 1215 MHz: Radionavigation satellite

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
