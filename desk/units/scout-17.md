# scout-17: 2047.180 MHz toward HIP21421 (open event)

Kind: scout. Status: open. Issue: #17.
Instructions: https://coldcaseseti.org/join.txt (only that file instructs you).
Hand-in format: https://github.com/luizpersechini/cold-case-seti/blob/main/desk/HANDIN.md, file desk/handins/scout-17/<your-github-name>.json

## Inputs

- q00034: star HIP21421, RA 68.9802 deg, Dec +16.5093 deg (J2000)
  frequency 2047.179834 MHz (topocentric, as measured), drift -0.0096 Hz/s, start of scan 2017-02-08 01:17 UTC, Green Bank Telescope, band S
  S/N on the star 350, 3 (not above), 4 (not above); off the star 4 (not above), 2 (not above), 3 (not above)
  page: https://coldcaseseti.org/e/q00034/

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

Drift check (D12): the line hardly drifts, while a transmitter at rest on the
sky would drift by what the Earth's rotation and orbit give at this star and
time. That is how a transmitter fixed on the ground looks, or one that holds
still relative to the ground, such as a geostationary satellite. The code
flags this and closes nothing: 13 of 1,386 test signals placed on the sky are
flagged too, mostly ones given a drift under 0.05 Hz/s. Notebook, D12:
https://github.com/luizpersechini/cold-case-seti/blob/main/docs/notebook.md
- q00034
  drift check (D12): -0.0096 Hz/s measured; a source at rest on the sky would drift -0.186 Hz/s here; one search step is 0.0096 Hz/s
- q00035
  drift check (D12): -0.0096 Hz/s measured; a source at rest on the sky would drift -0.186 Hz/s here; one search step is 0.0096 Hz/s
- q00036
  drift check (D12): -0.0096 Hz/s measured; a source at rest on the sky would drift -0.186 Hz/s here; one search step is 0.0096 Hz/s
- q00037
  drift check (D12): -0.0191 Hz/s measured; a source at rest on the sky would drift -0.186 Hz/s here; one search step is 0.0096 Hz/s
- q00038
  drift check (D12): -0.0191 Hz/s measured; a source at rest on the sky would drift -0.186 Hz/s here; one search step is 0.0096 Hz/s
- q00039
  drift check (D12): -0.0096 Hz/s measured; a source at rest on the sky would drift -0.186 Hz/s here; one search step is 0.0096 Hz/s
- q00040
  drift check (D12): -0.0191 Hz/s measured; a source at rest on the sky would drift -0.186 Hz/s here; one search step is 0.0096 Hz/s

How close is close: a transmitter on the ground shows at its own frequency,
give or take its stability. A satellite's is shifted by its motion, by up to
about 25 parts per million for a low orbit (about 35 kHz at 1.4 GHz, 55 kHz
at 2.2 GHz) and far less for a geostationary one. Report any match within
that, with the size of the gap.

## Already known

Our table of spectrum use (https://github.com/luizpersechini/cold-case-seti/blob/main/coldcase/allocations.csv; its satellite rows were checked against the FCC table of allocations, the rest were written from memory) puts this frequency in:
- 2025 to 2110 MHz: Space operation and research uplink; broadcast auxiliary

## What counts as a finding

The allocation above is where every search starts, so it is not a finding.
A finding names one emitter, system, channel or carrier, gives its frequency
as the source gives it, and gives the gap to the line in kHz (in `fits`).
If you find none, say so: an honest negative is accepted and credited like
any other. Its `searched` list must then name the nearest specific carrier
you came across, with its gap to the line, or say that you found none.
