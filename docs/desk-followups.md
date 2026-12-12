# Desk follow-ups

Leads from accepted hand-ins that we checked ourselves.

## scout-08 (s3r236, HIP93805, 2178.812373 MHz, 2016-04-26): the AT&T AWS-3 lead

Checked 2026-12-12. Result: weak lead, the case stays open.

- The licence area covers Green Bank. The FCC county table (FCCCNTY2K.txt, column
  EA) puts Pocahontas County, WV in EA 16, Staunton VA-WV. That is where AT&T
  holds Block J (2170-2180 MHz downlink) from Auction 97 (DA 15-432, granted by
  8 April 2015). EA 16 has 16 counties, among them Pocahontas, Pendleton and
  Greenbrier in WV, and Augusta, Bath and Highland in VA.
  https://transition.fcc.gov/oet/info/maps/areas/data/2000/FCCCNTY2K.txt
- AWS-3 was most likely not on air in April 2016:
  - In May 2016 AT&T planned to add AWS-3 support in late 2017, with volume
    deployments in 2018 (RCR Wireless, 13 May 2016).
  - In October 2016 T-Mobile called itself the first US carrier to launch
    commercial service in AWS-3, with the LG V20 as the first device that could
    use it. The same piece says AT&T planned to start in 2017 (RCR Wireless,
    17 Oct 2016).
  - Those are the carriers' own statements, not site records.
    https://www.rcrwireless.com/20160513/carriers/at-plans-for-iot-tag2
    https://www.rcrwireless.com/20161017/carriers/t-mobile-lte-network-beats-att-verizon-aws-3-spectrum-support-tag2
- Any base station inside the Quiet Zone needs coordination with NRAO.
  Geographic-area licences are not exempt (47 CFR 1.924(a); NRAO NRQZ page).
- The signal shape does not fit. This is our reasoning, not a source: an LTE
  downlink fills its whole block with OFDM. It does not appear as one narrow
  line drifting at +0.02 Hz/s.
- The better open lead is the one from the hand-in itself. NRAO lists
  2178-2195 MHz as "Satellite Downlink, Very Strong" without naming the
  satellites. Next step: find which satellites transmitted in 2178-2180 MHz
  in 2016.

## scout-08, part 2: the satellite lead (checked 2026-12-12)

Result: the line is most likely the lower edge of a wideband emission from a
geostationary MSS satellite in 2180-2190 MHz. We read it as local. No rule
closes it, so the case stays open.

- In our own hit tables (Price et al. 2020, all S-band scans), the line is
  not alone. Between 2178.809 and about 2179.0 MHz there is a dense block of
  lines, toward about 700 stars on about 27 days. A second, stronger block
  lies at 2180.9-2182.2 MHz, toward 700-990 stars.
- Every scan that has the 2178.8 block also has the 2180.9 block: 2,232 of
  2,232 scans. Both blocks are in all six HIP93805 scans of 26 April 2016,
  with 55-63 and 410-425 hits per scan. They are one emission.
- The 2180.9 block appears on 95 of the 157 S-band days, and in 41% of the
  scans on those days. It is more often present when the telescope points
  near the geostationary arc: 54-60% within 5 degrees of it, against 27-35%
  beyond 20 degrees, counting days with the block only. By arc longitude,
  near the arc it is present in 58-68% of scans between 70 and 98 W, and in
  0-41% elsewhere. That points to a geostationary emitter in that part of the
  arc, seen strongly enough to show in the sidelobes too.
- ICO G1 (later EchoStar G1, DISH) sits at 92.85 W. Its selected MSS
  downlink is 2180-2190 MHz (FCC DA 09-38: "the 2180-2190 MHz band for MSS
  downlinks"). TerreStar's is 2190-2200 MHz. So the 2180.9 block falls in
  ICO G1's downlink, and 92.85 W is inside the longitudes where the block
  is most common. The hand-in's finding 4 was right that 2180-2200 is the US
  MSS downlink. The split between the two operators is in DA 09-38.
- Not shown: that ICO G1 was transmitting in 2016-2017, or why the emission
  reaches 1.2 MHz below the band edge. That could be out-of-band emission
  from the satellite, or a product of the receiver. The link between the
  blocks and ICO G1 is a match in frequency and direction, not an
  identification.
- Not checked: the GBO RFI monitoring archive (DRIFT), for scans of
  2178-2190 MHz in 2016-2017.
  https://docs.fcc.gov/public/attachments/DA-09-38A1.pdf

## scout-08, part 3: the Green Bank RFI archive (DRIFT), checked 2026-12-12

Result: what DRIFT shows agrees with the hit tables, on the two days where
both have data. It does not identify the emitter.

- DRIFT (https://drift.nrao.edu, NRAO) holds GBT S-band (Rcvr2_3) RFI scans
  for 2009-2015, for 2017-01-11, 2017-04-03 and 2017-07-04, and for 2019
  onward. It has none in 2016. Readings were taken from the public API
  (`/api/readings/?plot_type=spectral&scan_id=...`) at about 92 kHz
  resolution. We looked at the peak in each 1 MHz bin from 2170 to 2200 MHz.
- 2017-01-11 and 2017-04-03: DRIFT shows nothing at 2178-2184 MHz (0.07 Jy
  or less) and strong emission at 2185-2199 MHz (up to 150-250 Jy, with peaks
  near 2188, 2193 and 2197 MHz). Breakthrough Listen observed in S-band on
  both days (38 and 26 scans). In those scans neither the 2178.8 block nor
  the 2180.9 block appears, but 2185-2199 MHz has hits in every scan. The
  two instruments agree on which parts were on and which were off.
- 2015-04-03 (no BL data): DRIFT shows 5-7 Jy at 2180-2183 MHz and 1.3 Jy at
  2179 MHz. So the 2180-2183 MHz emission was present before the survey too.
- 2017-07-04: like January and April, plus 2185-2186 MHz (127 Jy). BL did not
  observe that day.
- Reading: 2180-2200 MHz at Green Bank is crowded with emissions that come and
  go, in the band the US allocates to MSS downlinks. The part at 2180-2183
  MHz, where our block sits, is intermittent. No DRIFT scan falls on a day
  when the BL block was present, so DRIFT neither confirms nor rules out the
  2178.8 line itself. The two days of agreement are weak, independent support
  that the block is local RFI.
