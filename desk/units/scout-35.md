# scout-35: 1856.43 MHz toward Andromeda XI (6 lines, 2018)

Kind: scout. Status: open. Issue: #63.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-35/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy. 6 lines, strongest first within each observation; lines within 100 kHz of each other in one observation most likely have one source.

- bxc5ea69_1855078_h02: galaxy AND XI, RA 11.5826 deg, Dec +33.8011 deg (file header), elevation 69.6 deg, azimuth 264.8 deg
  frequency 1856.447984 MHz (topocentric, as measured), drift +0.0096 Hz/s, start of scan 2018-12-15 02:10 UTC, Green Bank Telescope, band S
  S/N on the galaxy 9 (not above), 27, 11 (not above); off it, on a star beside it, 3 (not above), 38 (not above), 17 (not above)
  page: https://coldcaseseti.org/b/bxc5ea69_1855078_h02/
- bxc5ea69_1855078_h03: galaxy AND XI, RA 11.5829 deg, Dec +33.8007 deg (file header), elevation 67.4 deg, azimuth 267.0 deg
  frequency 1856.441675 MHz (topocentric, as measured), drift +0.0000 Hz/s, start of scan 2018-12-15 02:22 UTC, Green Bank Telescope, band S
  S/N on the galaxy 4 (not above), 2 (not above), 38 (not above); off it, on a star beside it, 15 (not above), 5 (not above), 4 (not above)
  page: https://coldcaseseti.org/b/bxc5ea69_1855078_h03/
- bxc5ea69_1855078_h04: galaxy AND XI, RA 11.5829 deg, Dec +33.8007 deg (file header), elevation 67.4 deg, azimuth 267.0 deg
  frequency 1856.429488 MHz (topocentric, as measured), drift +0.0000 Hz/s, start of scan 2018-12-15 02:22 UTC, Green Bank Telescope, band S
  S/N on the galaxy 16 (not above), 9 (not above), 80; off it, on a star beside it, 11 (not above), 16 (not above), 3 (not above)
  page: https://coldcaseseti.org/b/bxc5ea69_1855078_h04/
- bxc5ea69_1855078_h07: galaxy AND XI, RA 11.5829 deg, Dec +33.8007 deg (file header), elevation 67.4 deg, azimuth 267.0 deg
  frequency 1856.435738 MHz (topocentric, as measured), drift +0.0000 Hz/s, start of scan 2018-12-15 02:22 UTC, Green Bank Telescope, band S
  S/N on the galaxy 10 (not above), 24 (not above), 34 (not above); off it, on a star beside it, 21 (not above), 11 (not above), 16 (not above)
  page: https://coldcaseseti.org/b/bxc5ea69_1855078_h07/
- bxc5ea69_1855078_h08: galaxy AND XI, RA 11.5829 deg, Dec +33.8007 deg (file header), elevation 67.4 deg, azimuth 267.0 deg
  frequency 1856.433363 MHz (topocentric, as measured), drift +0.0000 Hz/s, start of scan 2018-12-15 02:22 UTC, Green Bank Telescope, band S
  S/N on the galaxy 3 (not above), 12 (not above), 28 (not above); off it, on a star beside it, 10 (not above), 7 (not above), 6 (not above)
  page: https://coldcaseseti.org/b/bxc5ea69_1855078_h08/
- bxc5ea69_1855078_h10: galaxy AND XI, RA 11.5829 deg, Dec +33.8007 deg (file header), elevation 67.4 deg, azimuth 267.0 deg
  frequency 1856.428862 MHz (topocentric, as measured), drift +0.0000 Hz/s, start of scan 2018-12-15 02:22 UTC, Green Bank Telescope, band S
  S/N on the galaxy 3 (not above), 15 (not above), 24 (not above); off it, on a star beside it, 20 (not above), 9 (not above), 5 (not above)
  page: https://coldcaseseti.org/b/bxc5ea69_1855078_h10/

Six lines within 20 kHz in one observation, with almost no drift. The survey's catalogue of signals toward stars (hit tables of Price et al. 2020; Green Bank, January 2016 to November 2018) lists signals within 1 kHz of them toward 1,005 stars on 111 days (2016 to 2018): the frequency was in common use then. No other galaxy observation of our search holds a line within 10 kHz. 1850 to 1915 MHz is a mobile broadband uplink band (PCS).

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
