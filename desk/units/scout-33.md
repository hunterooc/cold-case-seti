# scout-33: 1889.98 and 1890.03 MHz toward IC 342 and NGC 3226 (2020, 2022)

Kind: scout. Status: open. Issue: #52.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-33/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy. 3 lines, strongest first within each observation; lines within 100 kHz of each other in one observation most likely have one source.

- bx8854ba_1889648_h02: galaxy NGC3226, RA 155.8623 deg, Dec +19.8986 deg (file header), elevation 16.4 deg, azimuth 77.5 deg
  frequency 1890.031041 MHz (topocentric, as measured), drift +0.1148 Hz/s, start of scan 2022-11-19 06:13 UTC, Green Bank Telescope, band S
  S/N on the galaxy 94, 2 (not above), 3 (not above); off it, on a star beside it, 4 (not above), 6 (not above), 2 (not above)
  page: https://coldcaseseti.org/b/bx8854ba_1889648_h02/
- bx8854ba_1889648_h09: galaxy NGC3226, RA 155.8623 deg, Dec +19.8986 deg (file header), elevation 16.4 deg, azimuth 77.5 deg
  frequency 1890.031415 MHz (topocentric, as measured), drift -0.0287 Hz/s, start of scan 2022-11-19 06:13 UTC, Green Bank Telescope, band S
  S/N on the galaxy 16 (not above), 14 (not above), 10 (not above); off it, on a star beside it, 2 (not above), 11 (not above), 9 (not above)
  page: https://coldcaseseti.org/b/bx8854ba_1889648_h09/
- bxf38093_1889648_h09: galaxy IC0342, RA 56.7131 deg, Dec +68.0979 deg (file header), elevation 36.2 deg, azimuth 332.6 deg
  frequency 1889.975809 MHz (topocentric, as measured), drift -0.0287 Hz/s, start of scan 2020-08-21 16:55 UTC, Green Bank Telescope, band S
  S/N on the galaxy 18 (not above), 18 (not above), 23 (not above); off it, on a star beside it, 2 (not above), 20 (not above), 20 (not above)
  page: https://coldcaseseti.org/b/bxf38093_1889648_h09/
- bxf38093_1889648_h10: the same line as bxf38093_1889648_h09, found twice by the search

Two lines toward NGC 3226 (2022) and one toward IC 342 (2020, found twice by the search), 55 kHz apart, with almost no drift. The survey's catalogue of signals toward stars (hit tables of Price et al. 2020; Green Bank, January 2016 to November 2018) lists signals within 1 kHz of them toward 38 stars on 15 days of 2016. Three other galaxy observations of our search (Maffei 2, NGC 2403, NGC 4244) hold 29 lines within 10 kHz, the nearest 0.07 kHz away, all closed by rule D1. 1850 to 1915 MHz is a mobile broadband uplink band (PCS).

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
- 1850 to 1915 MHz: Mobile broadband uplink (PCS)

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
