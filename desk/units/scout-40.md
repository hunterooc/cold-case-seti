# scout-40: 1116.66 and 1116.68 MHz toward NGC 185 and UGC 4879 (2019, 2021)

Kind: scout. Status: open. Issue: #68.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-40/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy. 2 lines, strongest first within each observation; lines within 100 kHz of each other in one observation most likely have one source.

- bx385974_1116211_h14: galaxy UGC04879, RA 139.0034 deg, Dec +52.8314 deg (file header), elevation 48.7 deg, azimuth 50.5 deg
  frequency 1116.676452 MHz (topocentric, as measured), drift +0.0765 Hz/s, start of scan 2021-02-02 01:58 UTC, Green Bank Telescope, band L
  S/N on the galaxy 3 (not above), 9 (not above), 15 (not above); off it, on a star beside it, 5 (not above), 14 (not above), 13 (not above)
  page: https://coldcaseseti.org/b/bx385974_1116211_h14/
- bx53f298_1116211_h13: galaxy NGC0185, RA 9.7040 deg, Dec +48.3662 deg (file header), elevation 58.1 deg, azimuth 302.3 deg
  frequency 1116.655683 MHz (topocentric, as measured), drift +0.0096 Hz/s, start of scan 2019-12-15 03:14 UTC, Green Bank Telescope, band L
  S/N on the galaxy 14 (not above), 4 (not above), 15; off it, on a star beside it, 11 (not above), 9 (not above), 12 (not above)
  page: https://coldcaseseti.org/b/bx53f298_1116211_h13/

One line toward each galaxy, 21 kHz apart, both with little drift (+0.01 and +0.08 Hz/s); the code says the NGC 185 line drifts like a transmitter on the ground. The same two galaxies hold the 1121.98 MHz lines of scout-32, 5.3 MHz higher. The survey's catalogue of signals toward stars (hit tables of Price et al. 2020; Green Bank, January 2016 to November 2018) lists signals within 1 kHz of the UGC 4879 line toward 142 stars on 11 days (2016 and 2017), and none within 1 kHz of the NGC 185 line. Three other galaxy observations of our search (Messier 86, NGC 1052, NGC 6503) hold 30 lines within 10 kHz, the nearest 0.11 kHz away, all closed by rule D1. 960 to 1164 MHz is aeronautical radionavigation (DME and TACAN pulses).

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
