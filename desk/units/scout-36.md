# scout-36: 1658.84 MHz toward Leo A (2021)

Kind: scout. Status: open. Issue: #64.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-36/<your-github-name>.json

## Inputs

Found by our own blind search of Breakthrough Listen's observations of nearby galaxies (https://coldcaseseti.org/blind/), not taken from the survey's catalogue. The three off scans point at stars beside the galaxy. 1 line, strongest first within each observation; lines within 100 kHz of each other in one observation most likely have one source.

- bx38f502_1658203_h01: galaxy LEOA, RA 149.8621 deg, Dec +30.7385 deg (file header), elevation 72.0 deg, azimuth 109.6 deg
  frequency 1658.842044 MHz (topocentric, as measured), drift +0.0096 Hz/s, start of scan 2021-07-10 18:45 UTC, Green Bank Telescope, band L
  S/N on the galaxy 10, 3 (not above), 270; off it, on a star beside it, 6, 34, 25
  page: https://coldcaseseti.org/b/bx38f502_1658203_h01/

One line, the strongest open line of the search (S/N 274), with almost no drift (+0.01 Hz/s). Each off scan holds a stronger line of another drift beside the predicted place, so those scans are not counted. The survey's catalogue of signals toward stars (hit tables of Price et al. 2020; Green Bank, January 2016 to November 2018) lists signals within 1 kHz toward 2 stars on 2 days of 2016, and within 10 kHz toward 124 stars on 22 days (2016 and 2017); the nearest is 0.42 kHz away. No other galaxy observation of our search holds a line within 10 kHz. 1626.5 to 1660.5 MHz is a mobile satellite uplink band (Inmarsat user terminals, including aircraft and ships).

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
- 1626.5 to 1660.5 MHz: Mobile satellite uplink

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
