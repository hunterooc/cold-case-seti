# scout-42: 1680.98 to 1683.34 MHz toward Andromeda I (6 lines, 2018)

Kind: scout. Status: open. Issue: #74.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-42/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy. 5 lines, strongest first within each observation; lines within 100 kHz of each other in one observation most likely have one source.

- bx55656c_1682227_h11: galaxy AND I, RA 11.4161 deg, Dec +38.0371 deg (file header), elevation 61.8 deg, azimuth 280.9 deg
  frequency 1683.344380 MHz (topocentric, as measured), drift +0.1626 Hz/s, start of scan 2018-12-15 02:56 UTC, Green Bank Telescope, band L
  S/N on the galaxy 3 (not above), 2 (not above), 34; off it, on a star beside it, 3 (not above), 17 (not above), 28 (not above)
  page: https://coldcaseseti.org/b/bx55656c_1682227_h11/
- bx55656c_1682227_h14: galaxy AND I, RA 11.4157 deg, Dec +38.0370 deg (file header), elevation 66.1 deg, azimuth 278.9 deg
  frequency 1683.344444 MHz (topocentric, as measured), drift -0.0574 Hz/s, start of scan 2018-12-15 02:33 UTC, Green Bank Telescope, band L
  S/N on the galaxy 33 (not above), 30 (not above), 26 (not above); off it, on a star beside it, 32 (not above), 24 (not above), 26 (not above)
  page: https://coldcaseseti.org/b/bx55656c_1682227_h14/
- bx55656c_1682227_h20: galaxy AND I, RA 11.4161 deg, Dec +38.0371 deg (file header), elevation 61.8 deg, azimuth 280.9 deg
  frequency 1683.299188 MHz (topocentric, as measured), drift -0.5644 Hz/s, start of scan 2018-12-15 02:56 UTC, Green Bank Telescope, band L
  S/N on the galaxy 3 (not above), 3 (not above), 15; off it, on a star beside it, 4 (not above), 3 (not above), 5 (not above)
  page: https://coldcaseseti.org/b/bx55656c_1682227_h20/
- bx55656c_1682227_h10: galaxy AND I, RA 11.4161 deg, Dec +38.0371 deg (file header), elevation 61.8 deg, azimuth 280.9 deg
  frequency 1680.984316 MHz (topocentric, as measured), drift -0.0191 Hz/s, start of scan 2018-12-15 02:56 UTC, Green Bank Telescope, band L
  S/N on the galaxy 26, 17, 36; off it, on a star beside it, 30, 10, 8
  page: https://coldcaseseti.org/b/bx55656c_1682227_h10/
- bx55656c_1682227_h15: the same line as bx55656c_1682227_h10, found twice by the search
- bx55656c_1682227_h19: galaxy AND I, RA 11.4156 deg, Dec +38.0377 deg (file header), elevation 63.9 deg, azimuth 279.9 deg
  frequency 1681.295320 MHz (topocentric, as measured), drift -0.6027 Hz/s, start of scan 2018-12-15 02:44 UTC, Green Bank Telescope, band L
  S/N on the galaxy 3 (not above), 15, 3 (not above); off it, on a star beside it, 4 (not above), 3 (not above), 4 (not above)
  page: https://coldcaseseti.org/b/bx55656c_1682227_h19/

Six lines in three groups 2.4 MHz apart, from one observation block of 15 December 2018, drifts -0.60 to +0.16 Hz/s; the code says the 1680.98 MHz pair drifts like a transmitter on the ground. Other lines toward Andromeda I at 1661.95 and 1712.48 MHz are scout-34 and scout-30. The survey's catalogue of signals toward stars (hit tables of Price et al. 2020; Green Bank, January 2016 to November 2018) lists signals within 1 kHz of 1680.984 MHz toward 391 stars on 91 days, of 1681.295 MHz toward 44 stars on 29 days, and of the 1683.30 MHz group toward 3 stars on 2 days (2016 and 2017). One other galaxy observation of our search (Messier 59) holds 12 lines within 10 kHz of the 1683.30 MHz group, the nearest 0.51 kHz away, all closed. 1675 to 1695 MHz is the meteorological satellite downlink band (GOES); radiosondes use 1675 to 1683 MHz.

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
- 1675 to 1695 MHz: Meteorological satellite downlink

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
