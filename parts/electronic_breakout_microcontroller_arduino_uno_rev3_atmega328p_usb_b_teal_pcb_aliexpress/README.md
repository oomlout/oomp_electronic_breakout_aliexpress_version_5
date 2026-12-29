<!-- oomp:readme:start -->
# Uno Rev3 A000066 with socketed ATmega328P

AI-generated CAD images and instructions. Errors possible.

## Summary

Red

61 markers, no copper or drills on contacts.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/arduino/uno/rev3/atmega328p/usb_b/teal_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008698494258.html)

## Details

[oom.lt/159098](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress) · BIP39 **better luggage clip raise** · MD5-6 `159098`

PCB outline · 68.58 × 53.34 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: arduino
taxonomy_5: uno
taxonomy_6: rev3
taxonomy_7: atmega328p
taxonomy_8: usb_b
taxonomy_9: teal_pcb
taxonomy_14: aliexpress
intake_queue_id: N009
webpage_aliexpress: https://www.aliexpress.com/item/1005008698494258.html
part_number_aliexpress: '1005008698494258'
sources: {listing: 'https://www.aliexpress.com/item/1005008698494258.html'}
title: Uno Rev3 A000066 with socketed ATmega328P
description: Teal development board with USB-B, barrel jack, four shield sockets, two programming headers and
  a socketed DIP controller.
variant: Red
identity_evidence: Red is the standalone R3 package with clear base in gallery 8. Blue selects a sensor kit
  in 4 and 9. Gallery 2 names A000066. Panels 3-4 show UNO R3 and panel 3 reads ATMEGA328P U.
listing_review:
  checked: '2026-12-29'
  item: '1005008698494258'
  store: Shop1104340325 Store
  selected_variant: Red
  source: Visible AliExpress item, option and gallery review, expanded specifications and description. Partial
    browser export. Recheck missing images and linked documents before using for CAD.
  observations: ['Gallery 3 and panel 1 show the clear support as a separate part. Panel 3 with USB left shows
      reset over USB, jack below, JP2 footprint, TX, RX, L and ON LEDs and four mounting bores. Right edge is
      stepped. Panel 4 reads UNO TH Rev3e and Designed and assembled in Italy, check small revision text.',
    Gallery 6 depicts a socketed ATMEGA328P U. Seller claims Italian origin in title. Authenticity unverified.]
  conflicts: [Specifications state Mainland China. Galleries 5-7 show older UNO artwork and different printing
      from UNO R3 in panels 3-4. Verify dimensional equivalence before CAD.]
geometry_evidence: {registration: 'Gallery 6 gives 68.4 x 53.2 mm with USB left, USB width 12 mm and jack width
    8.9 mm. Comparison only as artwork differs. Exclude removable base and port overhangs from bare board dimensions.',
  attribution: 'Arduino UNO R3 A000066 Rev3e, Arduino, CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/
    . Adapted perimeter and positions for this simplified, unrouted study. Adapted geometry under the same licence.',
  outline: 'Layer 20 converted as X,53.34−Y in mm with R1 on three corners and chamfers on the right. D3 and
    D4 outer limits exclude USB, DC and removable clear base. G6 old 68.4 × 53.2 would shift far limits 0.18
    and 0.14 mm. Use Rev3e, supported by D4 silk. Nominal 1.6 illustrative stack. Material and tolerance unknown.',
  mounting: CAD nominal 3.2. D3 upper left rim about 33 pixels or 3.26 mm. Minimum web by straight right side
    0.94 mm. H3 lower right near shoulder. Verify clearance., checks: 'D3 and D4 allow 3 pixels for joint glare,
    shadow, edge chamfer and raised solder. Reading bounds ±0.61 and ±0.59 mm. D4 mean pitches on each shield
    row 2.547, 2.543, 2.543, 2.554. Gap IO8 to IO7 4.16 versus drawing 4.064. JP2 and four mounting holes compared
    across faces. D3 raised socket openings excluded as controls. PCB-side joints on D4 set the comparison.',
  connectors: 'G6 width 12 USB and 8.9 jack close to reference packages. D3 USB extends about 78 px or 7.71
    mm, DC extends about 31 px or 3.06 mm. Package silk estimates 6.34 and 1.80. D4 USB projects 66 px (6.38)
    and DC 21 px (2.03). Use larger front projection for clearance. Post height and connector depths uncertain.',
  candidate_review: 'Inspected OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin, 8_pin and
    10_pin. Male strips with 1.70 round and square lands on 1.00 drill disagree with 8.5 high sockets with long
    pads and 0.85 drill in CAD. Dual_row_6_pin 2 × 3 header pitch matches but 1.7 mm mixed round and square
    on 1.00 drills differs from octagonal 1.55 on 0.95. No dual_row_4_pin local machine footprint. Retain markers
    only, not seller copper.'}
observed_interface: {reference: Panel 3 component side with USB left. Left to right. First two digital labels
    from reverse panel 4 mirrored once., top: SCL SDA AREF GND 13 12 11 10 9 8 | 7 6 5 4 3 2 TX1 RX0, bottom: unmarked
    IOREF RESET 3.3V 5V GND GND Vin | A0 A1 A2 A3 A4 A5, other: 2x3 by USB and 2x3 marked ICSP on right. Verify
    numbering.}
open_questions: ['Obtain matching revision mechanical outline, overhangs and offsets for staggered sockets and
    two 2x3 headers. Check USB controller and unused power contact.']
study_review: {checked: '2026-12-29', option: Red, evidence: 'Shop1104340325 Store 1005008698494258. Red selected,
    SKU G8 matches D2 single package. Blue G9 repeats G4 kit and remains outside study. Rechecked nine gallery
    entries, enlarged selection, expanded specifications and D1–4. Capture 20261229T142630082579Z missing duplicate
    G9 reviewed live. Video sampled at 1 s to 10 s shows generic chip promotion. D3 ATMEGA328P U, D4 enlarged
    UNO TH Rev3e. G5–7 older finish for comparison only. No claim of authenticity or actual manufacturing location.
    Arduino UNO R3 A000066 Rev3e, Arduino, CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/ . Adapted
    perimeter and positions for this simplified, unrouted study. Adapted geometry under the same licence.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005008698494258.html
  option: Red
  question: Do the visible Rev3e edge steps, shield sockets and both programming ports match Arduino A000066?
  sources:
  - {url: 'https://docs.arduino.cc/static/6bb7a3ca51ebee82a252f60c0b418787/A000066-cad-files.zip', status: matched,
    match: 'UNO-TH_Rev3e.brd, matching D4 revision, 4 unequal bore offsets, right steps, JP2, RESET-EN, rear
      GROUND link, socketed DIP and both ICSP sites.', finding: 'Eagle layer 20, four plain holes, package positions
      and contactref mapping. 68.58 × 53.34 with three rounded corners and upper right chamfer. Layer pair 1
      and 16 with 1.5 dielectric, 35 µm copper nominal each.', use: 'Adopt reference outline and interface centres
      after D3 and D4 checks. Physical fabrication and electrical equivalence unverified. Arduino UNO R3 A000066
      Rev3e, Arduino, CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/ . Adapted perimeter and positions
      for this simplified, unrouted study. Adapted geometry under the same licence.'}
  - {url: 'https://docs.arduino.cc/resources/schematics/A000066-schematics.pdf', status: matched, match: 'UNO
      TH schematic with U3, ICSP1, ICSP, JP2, X1 and X2.', finding: 'ATmega16U2 bridge, socketed 328P, double
      ground on power strip, four port B points on JP2.', use: Reference functions only. No internal wiring
      imported.}
  - {url: 'https://docs.arduino.cc/resources/pinouts/A000066-full-pinout.pdf', status: matched, match: A000066
      port order and socket arrangement., finding: 'Separate SCL/SDA positions, digital pin functions and analog
      inputs.', use: Cross-check silk and logical roles. No rating transfer.}
  next_check: Measure header staggers, bores, two connector projections and contact lands. Check part codes,
    programming orientation, solder bridges, test vias and continuity against the actual unit.
breakout_pcb_width: 68.58
breakout_pcb_height: 53.34
thickness_mm: 1.6
corner_radius_mm: 0
coordinate_system: D3 front. USB at left, digital sockets above. X right and Y down from virtual upper left,
  mm. Mirror D4 X. Mounting offsets from centre, Y up.
photo_metrology:
  views:
  - image: D3 description-03.avif 800 square
    option: Red
    source: A000066 Eagle UNO-TH_Rev3e.brd layer 20 nominal extents. Compare D3 and D4 bare perimeter without
      sockets or base.
    face: front
    size_mm: [68.58, 53.34]
    bounds_px: [89, 110, 783, 649]
    error_px: 3
    straight_on: true
    points_px:
      J7.1: [272, 217]
      J7.2: [298, 217]
      J8.1: [272, 243]
      J8.2: [298, 243]
      J17.1: [364, 374]
      J17.2: [379, 374]
      H1: [242, 134]
      H2: [758, 288]
      H3: [758, 572]
      H4: [229, 624]
    rows:
      J7:
        axis: x
        points: [J7.1, J7.2]
      J8:
        axis: x
        points: [J8.1, J8.2]
      J17:
        axis: x
        points: [J17.1, J17.2]
  - image: D4 description-04.avif 800 square
    option: Red
    source: A000066 Eagle UNO-TH_Rev3e.brd layer 20 nominal extents. Compare D3 and D4 bare perimeter without
      sockets or base.
    face: rear
    size_mm: [68.58, 53.34]
    bounds_px: [14, 127, 723, 677]
    error_px: 3
    straight_on: true
    points_px:
      J1.1: [529, 151]
      J1.2: [503, 151]
      J1.3: [476, 151]
      J1.4: [450, 151]
      J1.5: [423, 151]
      J1.6: [397, 151]
      J1.7: [370, 151]
      J1.8: [344, 151]
      J1.9: [318, 151]
      J1.10: [292, 151]
      J2.1: [249, 151]
      J2.2: [223, 151]
      J2.3: [197, 151]
      J2.4: [170, 151]
      J2.5: [144, 151]
      J2.6: [118, 151]
      J2.7: [91, 151]
      J2.8: [65, 151]
      J3.1: [434, 651]
      J3.2: [408, 651]
      J3.3: [382, 651]
      J3.4: [355, 651]
      J3.5: [329, 651]
      J3.6: [303, 651]
      J3.7: [276, 651]
      J3.8: [250, 651]
      J4.1: [197, 651]
      J4.2: [170, 651]
      J4.3: [144, 651]
      J4.4: [118, 651]
      J4.5: [92, 651]
      J4.6: [65, 651]
      J5.1: [560, 185]
      J5.2: [534, 185]
      J5.3: [508, 185]
      J6.1: [560, 212]
      J6.2: [534, 212]
      J6.3: [508, 212]
      J7.1: [534, 238]
      J7.2: [508, 238]
      J8.1: [534, 264]
      J8.2: [508, 264]
      J9.1: [64, 361]
      J9.2: [64, 388]
      J9.3: [64, 415]
      J10.1: [37, 361]
      J10.2: [37, 388]
      J10.3: [37, 415]
      J11.1: [655, 270]
      J11.2: [635, 270]
      J12.1: [655, 296]
      J12.2: [635, 296]
      J13.1: [684, 220]
      J13.2: [684, 345]
      J14.1: [664, 592]
      J14.2: [602, 592]
      J15.1: [634, 643]
      J16.1: [612, 257]
      J16.2: [598, 257]
      H1: [566, 151]
      H2: [39, 309]
      H3: [39, 598]
      H4: [579, 650]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10]
      J2:
        axis: x
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8]
      J3:
        axis: x
        points: [J3.1, J3.2, J3.3, J3.4, J3.5, J3.6, J3.7, J3.8]
      J4:
        axis: x
        points: [J4.1, J4.2, J4.3, J4.4, J4.5, J4.6]
      J5:
        axis: x
        points: [J5.1, J5.2, J5.3]
      J6:
        axis: x
        points: [J6.1, J6.2, J6.3]
      J7:
        axis: x
        points: [J7.1, J7.2]
      J8:
        axis: x
        points: [J8.1, J8.2]
      J9:
        axis: y
        points: [J9.1, J9.2, J9.3]
      J10:
        axis: y
        points: [J10.1, J10.2, J10.3]
      J11:
        axis: x
        points: [J11.1, J11.2]
      J12:
        axis: x
        points: [J12.1, J12.2]
      J13:
        axis: y
        points: [J13.1, J13.2]
      J14:
        axis: x
        points: [J14.1, J14.2]
      J16:
        axis: x
        points: [J16.1, J16.2]
mounting_holes:
- [-19.05, 24.13]
- [31.75, 8.89]
- [31.75, -19.05]
- [-20.32, -24.13]
hole_diameter_mm: 3.2
breakout_outline:
  outer:
  - [1, 0]
  - [64.516, 0]
  - [66.04, 1.524]
  - [66.04, 12.954]
  - [68.58, 15.494]
  - [68.58, 48.26]
  - [66.04, 50.8]
  - [66.04, 52.34]
  - via: [65.747107, 53.047107]
    to: [65.04, 53.34]
  - [1, 53.34]
  - via: [0.292893, 53.047107]
    to: [0, 52.34]
  - [0, 1]
  - via: [0.292893, 0.292893]
    to: [1, 0]
reference_probe_sites:
  basis: Eagle TP-SP features on layer 16. Omit ORIGIN construction reference. These overlay existing leads,
    pads and vias or are near them. No additional independent test connector evident on D4. Record probe targets
    separately. Do not infer exposed copper, connectivity or probe access on the seller unit.
  diameter_mm: 0.8
  sites:
  - ref: GND_TP
    xy_mm: [43.18, 50.8]
    near: POWER.7
  - ref: TP_PWRIN
    xy_mm: [13.208, 45.085]
    near: X1.2
  - ref: TP_VIN
    xy_mm: [45.72, 50.8]
    near: POWER.8
  - ref: TP_5V
    xy_mm: [38.1, 50.8]
    near: POWER.5
  - ref: TP_3V3
    xy_mm: [35.56, 50.8]
    near: POWER.4
  - ref: TP_RESET
    xy_mm: [33.02, 50.8]
    near: POWER.3
  - ref: TP_A0
    xy_mm: [50.8, 50.8]
    near: AD.1
  - ref: TP_A1
    xy_mm: [53.34, 50.8]
    near: AD.2
  - ref: TP_A2
    xy_mm: [55.88, 50.8]
    near: AD.3
  - ref: TP_A3
    xy_mm: [58.42, 50.8]
    near: AD.4
  - ref: TP_A4
    xy_mm: [60.96, 50.8]
    near: AD.5
  - ref: TP_A5
    xy_mm: [63.5, 50.8]
    near: AD.6
  - ref: TP_0
    xy_mm: [63.5, 2.54]
    near: IOL.1
  - ref: TP_1
    xy_mm: [60.96, 2.54]
    near: IOL.2
  - ref: TP_2
    xy_mm: [58.42, 2.54]
    near: IOL.3
  - ref: TP_3
    xy_mm: [55.88, 2.54]
    near: IOL.4
  - ref: TP_4
    xy_mm: [53.34, 2.54]
    near: IOL.5
  - ref: TP_5
    xy_mm: [50.8, 2.54]
    near: IOL.6
  - ref: TP_6
    xy_mm: [48.26, 2.54]
    near: IOL.7
  - ref: TP_7
    xy_mm: [45.72, 2.54]
    near: IOL.8
  - ref: TP_8
    xy_mm: [41.656, 2.54]
    near: IOH.1
  - ref: TP_9
    xy_mm: [39.116, 2.54]
    near: IOH.2
  - ref: TP_10
    xy_mm: [36.576, 2.54]
    near: IOH.3
  - ref: TP_11
    xy_mm: [34.036, 2.54]
    near: IOH.4
  - ref: TP_12
    xy_mm: [31.496, 2.54]
    near: IOH.5
  - ref: TP_13
    xy_mm: [28.956, 2.54]
    near: IOH.6
  - ref: TP_AREF
    xy_mm: [23.876, 2.54]
    near: IOH.8
  - ref: TP_SDA
    xy_mm: [21.336, 2.54]
    near: IOH.9
  - ref: TP_SCL
    xy_mm: [18.796, 2.54]
    near: IOH.10
  - ref: TP_XT1
    xy_mm: [42.545, 33.147]
    near: ZU4.9
  - ref: TP_XT2
    xy_mm: [40.005, 33.147]
    near: ZU4.10
  - ref: TP_ONL
    xy_mm: [56.642, 18.288]
    near: via
  - ref: TP_RX
    xy_mm: [52.451, 19.177]
    near: via
  - ref: TP_TX
    xy_mm: [51.054, 21.336]
    near: via
  - ref: TP_TXL
    xy_mm: [31.369, 14.605]
    near: via
  - ref: TP_RXL
    xy_mm: [31.369, 17.653]
    near: via
  - ref: TP_DTR
    xy_mm: [25.908, 23.495]
    near: via
  - ref: TP_USBVCC
    xy_mm: [9.906, 22.479]
    near: via
  - ref: TP_VUCAP
    xy_mm: [14.986, 11.43]
    near: via
  - ref: TP_XT3
    xy_mm: [16.383, 27.178]
    near: Y1.2
  - ref: TP_XT4
    xy_mm: [21.463, 27.178]
    near: Y1.1
  - ref: TP_PB4
    xy_mm: [20.828, 13.462]
    near: JP2.1
  - ref: TP_PB5
    xy_mm: [20.828, 10.922]
    near: JP2.3
  - ref: TP_PB6
    xy_mm: [18.288, 13.462]
    near: JP2.2
  - ref: TP_PB7
    xy_mm: [18.288, 10.922]
    near: JP2.4
  - ref: TP_MISO2
    xy_mm: [20.828, 5.842]
    near: ICSP1.1
  - ref: TP_RESET2
    xy_mm: [15.748, 5.842]
    near: ICSP1.5
  - ref: TP_MOSI2
    xy_mm: [18.288, 8.382]
    near: ICSP1.4
  - ref: TP_SCK2
    xy_mm: [18.288, 5.842]
    near: ICSP1.3
  - ref: TP_XUSB
    xy_mm: [8.509, 16.51]
    near: X2.1
  - ref: TP_D-
    xy_mm: [8.509, 13.97]
    near: X2.2
  - ref: TP_D+
    xy_mm: [5.969, 13.97]
    near: X2.3
  - ref: TP_USH
    xy_mm: [9.017, 10.541]
    near: via
  - ref: TP_UGND
    xy_mm: [5.969, 16.51]
    near: X2.4
  - ref: TP_GATE
    xy_mm: [12.065, 31.877]
    near: via
  - ref: TP_LCMD
    xy_mm: [18.923, 32.258]
    near: via
  - ref: TP_LL
    xy_mm: [25.527, 10.16]
    near: via
  - ref: TP_CMP
    xy_mm: [29.972, 29.972]
    near: via
  - ref: GND_TP1
    xy_mm: [26.416, 2.54]
    near: IOH.7
  - ref: TP_5V1
    xy_mm: [66.167, 22.86]
    near: ICSP.2
electronics: {function: 'Socketed AVR controller with shield sockets, two programming interfaces, USB bridge
    and DC input.', placement_assumption: 'Front sockets and fitted ICSP pairs, empty JP2. Rear joints drawn
    as projected reference markers.', matching_notes: 'No matching local 6/8/10-way upright socket, type B USB
    or barrel jack. OOMP dual row 6 pin copper mismatch. Available ATmega328P MU and AU are QFN and TQFP, not
    DIP. No 16U2 match. Reference design codes are leads only.', unknowns: 'Origin, suffixes, land shapes and
    drills, posts, actual supply path, reset and USB links, polarity, programming pin order and continuity.'}
components:
- {item: Shield sockets, marking: '10, 8, 8 and 6 way', status: unmatched, quantity: 4}
- {item: Programming strips, marking: ICSP and ICSP1, status: unmatched, quantity: 2}
- {item: Expansion pads, marking: JP2 unfitted, status: unmatched, quantity: 1}
- {item: USB-B socket, marking: '4 pins, two anchors', status: unmatched, quantity: 1}
- {item: DC jack, marking: 'Three tabs, side entry', status: unmatched, quantity: 1}
- {item: Solder lands, marking: Jack side tab, status: unmatched, quantity: 1}
- {item: Solder links, marking: RESET-EN and GROUND, status: unmatched, quantity: 2}
- {item: DIP controller, marking: 'ATMEGA328P U, 28 pins', status: unmatched, quantity: 1}
- {item: Bridge candidate, marking: 'U3, possible 16U2', status: unmatched, quantity: 1}
- {item: Reset switch, marking: Above USB, status: unmatched, quantity: 1}
- {item: Other parts, marking: See reference inventory, status: unmatched}
reference_inventory:
  ZU4:
    marking: ATMEGA328P-PU
    package: DIL28-3
    centre_mm: [46.355, 36.957]
  ICSP:
    marking: 3x2 M
    package: 2X03
    centre_mm: [64.897, 25.4]
  IOL:
    marking: 8x1F-H8.5
    package: 1X08
    centre_mm: [54.61, 2.54]
  IOH:
    marking: 10x1F-H8.5
    package: 1X10
    centre_mm: [30.226, 2.54]
  AD:
    marking: 6x1F-H8.5
    package: 1X06
    centre_mm: [57.15, 50.8]
  C2:
    marking: 100n
    package: C0603-ROUND
    centre_mm: [12.065, 23.495]
  PC1:
    marking: 47u
    package: PANASONIC_D
    centre_mm: [25.527, 44.196]
  PC2:
    marking: 47u
    package: PANASONIC_D
    centre_mm: [18.415, 44.196]
  'ON':
    marking: GREEN
    package: CHIP-LED0805
    centre_mm: [58.42, 16.764]
  RX:
    marking: YELLOW
    package: CHIP-LED0805
    centre_mm: [27.94, 19.05]
  TX:
    marking: YELLOW
    package: CHIP-LED0805
    centre_mm: [27.94, 16.764]
  D1:
    marking: M7
    package: SMB
    centre_mm: [21.59, 50.546]
  X1:
    marking: POWERSUPPLY_DC21MMX
    package: POWERSUPPLY_DC-21MM
    centre_mm: [5.334, 44.958]
  X2:
    marking: USB-B_TH
    package: PN61729
    centre_mm: [3.81, 15.24]
  U1:
    marking: NCP1117ST50T3G
    package: SOT223
    centre_mm: [7.747, 35.941]
  C4:
    marking: 100n
    package: C0603-ROUND
    centre_mm: [27.94, 8.89]
  F1:
    marking: MF-MSMF050-2 500mA
    package: L1812
    centre_mm: [4.064, 26.797]
  C7:
    marking: 100n
    package: C0603-ROUND
    centre_mm: [27.94, 21.844]
  L:
    marking: YELLOW
    package: CHIP-LED0805
    centre_mm: [27.94, 11.176]
  T1:
    marking: FDN340P
    package: SOT-23
    centre_mm: [8.128, 26.797]
  C1:
    marking: 100n
    package: C0603-ROUND
    centre_mm: [18.415, 37.973]
  U3:
    marking: ATMEGA16U2-MU(R)
    package: MLF32
    centre_mm: [19.939, 18.669]
  C5:
    marking: 100n
    package: C0603-ROUND
    centre_mm: [27.94, 23.495]
  ICSP1:
    marking: 3x2 M
    package: 2X03
    centre_mm: [18.288, 7.112]
  Z1:
    marking: CG0603MLC-05E
    package: CT/CN0603
    centre_mm: [12.7, 13.97]
  Z2:
    marking: CG0603MLC-05E
    package: CT/CN0603
    centre_mm: [12.7, 19.685]
  GROUND:
    marking: ''
    package: SJ
    centre_mm: [11.43, 12.7]
  L1:
    marking: BLM21
    package: 0805
    centre_mm: [7.62, 8.255]
  RESET-EN:
    marking: ''
    package: SJ
    centre_mm: [27.94, 26.035]
  R2:
    marking: 1M
    package: R0603-ROUND
    centre_mm: [41.275, 30.607]
  RN2:
    marking: 1K
    package: CAY16
    centre_mm: [27.94, 13.97]
  RN1:
    marking: 10K
    package: CAY16
    centre_mm: [27.94, 29.464]
  C6:
    marking: 100n
    package: C0603-ROUND
    centre_mm: [45.72, 30.48]
  C8:
    marking: 1u
    package: C0603-ROUND
    centre_mm: [12.7, 11.43]
  RN4:
    marking: 1K
    package: CAY16
    centre_mm: [58.42, 19.558]
  RN3:
    marking: 22R
    package: CAY16
    centre_mm: [12.827, 16.51]
  C3:
    marking: 1u
    package: C0603-ROUND
    centre_mm: [25.527, 37.973]
  R1:
    marking: 1M
    package: R0603-ROUND
    centre_mm: [19.05, 23.749]
  C9:
    marking: 22p
    package: C0603-ROUND
    centre_mm: [16.002, 23.749]
  C11:
    marking: 22p
    package: C0603-ROUND
    centre_mm: [22.225, 23.749]
  JP2:
    marking: 2x2 M - NM
    package: 2X02
    centre_mm: [19.558, 12.192]
  U5:
    marking: LMV358IDGKR
    package: MSOP08
    centre_mm: [19.05, 33.02]
  RESET:
    marking: TS42031-160R-TR-7260
    package: TS42
    centre_mm: [6.35, 3.937]
  Y2:
    marking: CSTCE16M0V53-R0 16MHZ
    package: RESONATOR
    centre_mm: [41.275, 28.448]
  U2:
    marking: LP2985-33DBVR
    package: SOT23-DBV
    centre_mm: [21.971, 38.1]
  POWER:
    marking: 8x1F-H8.5
    package: 1X08
    centre_mm: [36.83, 50.8]
  D2:
    marking: CD1206-S01575
    package: MINIMELF
    centre_mm: [59.436, 25.4]
  D3:
    marking: CD1206-S01575
    package: MINIMELF
    centre_mm: [13.081, 7.112]
  Y1:
    marking: 16MHz
    package: QS
    centre_mm: [18.923, 27.178]
  L2:
    marking: 10uH
    package: 0805
    centre_mm: [39.116, 45.212]
  C10:
    marking: 100n
    package: C0603-ROUND
    centre_mm: [44.323, 42.799]
reference_mapping:
  basis: Arduino Eagle contactref comparison in study order. X1 auxiliary drill pairs 4/5, 6/7 and 8/9 are part
    of the three jack slots. Local slot centres only. DIP and switch joints are internal components. No test
    of actual signals.
  groups:
    J1:
      reference: IOH
      pads: ['10', '9', '8', '7', '6', '5', '4', '3', '2', '1']
      reference_nets: [AD5/SCL, AD4/SDA, AREF, GND, SCK, MISO, MOSI, SS, IO9, IO8]
    J2:
      reference: IOL
      pads: ['8', '7', '6', '5', '4', '3', '2', '1']
      reference_nets: [IO7, IO6, IO5, IO4, IO3, IO2, IO1, IO0]
    J3:
      reference: POWER
      pads: ['1', '2', '3', '4', '5', '6', '7', '8']
      reference_nets: [null, +5V, RESET, +3V3, +5V, GND, GND, VIN]
    J4:
      reference: AD
      pads: ['1', '2', '3', '4', '5', '6']
      reference_nets: [AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL]
    J5:
      reference: ICSP1
      pads: ['5', '3', '1']
      reference_nets: [RESET2, SCK2, MISO2]
    J6:
      reference: ICSP1
      pads: ['6', '4', '2']
      reference_nets: [GND, MOSI2, +5V]
    J7:
      reference: JP2
      pads: ['4', '3']
      reference_nets: [PB7, PB5]
    J8:
      reference: JP2
      pads: ['2', '1']
      reference_nets: [PB6, PB4]
    J9:
      reference: ICSP
      pads: ['1', '3', '5']
      reference_nets: [MISO, SCK, RESET]
    J10:
      reference: ICSP
      pads: ['2', '4', '6']
      reference_nets: [+5V, MOSI, GND]
    J11:
      reference: X2
      pads: ['3', '2']
      reference_nets: [D+, D-]
    J12:
      reference: X2
      pads: ['4', '1']
      reference_nets: [UGND, XUSB]
    J13:
      reference: X2
      pads: [P$1, P$2]
      reference_nets: [USHIELD, USHIELD]
    J14:
      reference: X1
      pads: ['3', '2']
      reference_nets: [GND, PWRIN]
    J15:
      reference: X1
      pads: ['1']
      reference_nets: [GND]
    J16:
      reference: GROUND
      pads: ['2', '1']
      reference_nets: [UGND, GND]
    J17:
      reference: RESET-EN
      pads: ['1', '2']
      reference_nets: [RESET, RESET]
interface:
  kind: mixed
  mask: Green
  orientation: USB left. Rear contacts projected through front.
  numbering: Horizontal rows read rightward, vertical rows downward.
  row_order: Digital, power and analog, USB ICSP, JP2, main ICSP, USB-B, jack and links.
  placement: Rear markers except front reset link. Base omitted.
  mounting_note: Four 3.2 mm nominal bores. Check shoulder webs, shield spacing and port clearance.
  model_note: 61 markers, no copper or drills on contacts.
  pinout_note: 61 positions only. J5–6 USB ICSP, J7–8 JP2, J9–10 main ICSP. Check pin order and links.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_10
    inventory_item: Shield sockets
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e IOH centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [18.796, 2.54]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    signals: [SCL, SDA, AREF, G1, D13, D12, D11, D10, D9, D8]
    label_edge: top
  - ref: J2
    family: contact_row
    id: study_contact_row_8
    inventory_item: Shield sockets
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e IOL centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [45.72, 2.54]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [D7, D6, D5, D4, D3, D2, TX1, RX0]
    label_edge: top
  - ref: J3
    family: contact_row
    id: study_contact_row_8
    inventory_item: Shield sockets
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e POWER centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [27.94, 50.8]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8]
    signals: [NC, REF, RST, V33, V5, G2, G3, VIN]
    label_edge: top
  - ref: J4
    family: contact_row
    id: study_contact_row_6
    inventory_item: Shield sockets
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e AD centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [50.8, 50.8]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6]
    signals: [A0, A1, A2, A3, A4, A5]
    label_edge: top
  - ref: J5
    family: contact_row
    id: study_contact_row_3
    inventory_item: Programming strips
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e ICSP1 centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [15.748, 5.842]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [URST, USCK, UMI]
    label_edge: top
  - ref: J6
    family: contact_row
    id: study_contact_row_3
    inventory_item: Programming strips
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e ICSP1 centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [15.748, 8.382]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [UG, UMO, U5V]
    label_edge: top
  - ref: J7
    family: contact_row
    id: study_contact_row_2
    inventory_item: Expansion pads
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e JP2 centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [18.288, 10.922]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [PB7, PB5]
    label_edge: top
  - ref: J8
    family: contact_row
    id: study_contact_row_2
    inventory_item: Expansion pads
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e JP2 centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [18.288, 13.462]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [PB6, PB4]
    label_edge: top
  - ref: J9
    family: contact_row
    id: study_contact_row_3
    inventory_item: Programming strips
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e ICSP centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [63.627, 22.86]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [MI, CLK, RES]
    label_edge: left
  - ref: J10
    family: contact_row
    id: study_contact_row_3
    inventory_item: Programming strips
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e ICSP centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [66.167, 22.86]
    pitch_mm: 2.54
    marker_mm: 1.35
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [P5, MO, PG]
    label_edge: left
  - ref: J11
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-B socket
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e X2 centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [6.52, 13.99]
    pitch_mm: 2.0
    marker_mm: 0.95
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [DP, DM]
    label_edge: top
  - ref: J12
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-B socket
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e X2 centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [6.52, 16.49]
    pitch_mm: 2.0
    marker_mm: 0.95
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [USB0, VBUS]
    label_edge: top
  - ref: J13
    family: contact_row
    id: study_contact_row_2
    inventory_item: USB-B socket
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e X2 centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [3.81, 9.24]
    pitch_mm: 12.0
    marker_mm: 2.4
    angle: 0
    direction: 1
    pads: [1, 2]
    signals: [SH1, SH2]
    label_edge: left
  - ref: J14
    family: contact_row
    id: study_contact_row_2
    inventory_item: DC jack
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e X1 centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [5.6896, 45.0342]
    pitch_mm: 5.9944
    marker_mm: 2.4
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [JG, PWR]
    label_edge: top
  - ref: J15
    family: solder_land
    id: study_solder_land
    location_only: true
    outline: circle
    size_mm: [2.4, 2.4]
    angle: 0
    direction: 1
    pads: [1]
    pitch_mm: 1
    pad1_mm: [8.6868, 50.038]
    signals: [JS]
    face: rear
    label_edge: bottom
  - ref: J16
    family: contact_row
    id: study_contact_row_2
    inventory_item: Solder links
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e GROUND centres. No seller-specific copper or drill confirmation.
    face: rear
    pad1_mm: [10.668, 12.7]
    pitch_mm: 1.524
    marker_mm: 0.95
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [GU, GG]
    label_edge: top
  - ref: J17
    family: contact_row
    id: study_contact_row_2
    inventory_item: Solder links
    location_only: true
    location_basis: D3/D4 with corresponding Rev3e RESET-EN centres. No seller-specific copper or drill confirmation.
    face: front
    pad1_mm: [27.178, 26.035]
    pitch_mm: 1.524
    marker_mm: 0.95
    angle: 90
    direction: 1
    pads: [1, 2]
    signals: [RE1, RE2]
    label_edge: top
  pin_descriptions: {SCL: 'I2C clock, A5', SDA: 'I2C data, A4', AREF: ADC reference, G1: Logic ground, G2: Power
      ground 1, G3: Power ground 2, NC: Reserved position, REF: Logic reference, RST: 'Reset, active low', V33: 3.3
      V rail, V5: 5 V rail, VIN: Input rail, TX1: D1 UART transmit, RX0: D0 UART receive, URST: 16U2 reset,
    USCK: 16U2 SPI clock, UMI: 16U2 SPI MISO, UG: 16U2 ground, UMO: 16U2 SPI MOSI, U5V: 16U2 supply, MI: 328P
      SPI MISO, CLK: 328P SPI clock, RES: 328P reset, P5: 328P supply, MO: 328P SPI MOSI, PG: 328P ground, DP: USB
      data positive, DM: USB data negative, USB0: USB return, VBUS: USB bus supply, SH1: Upper shell tab, SH2: Lower
      shell tab, JG: DC return tab, PWR: DC input contact, JS: DC side return, GU: 'Link, USB return', GG: 'Link,
      logic return', RE1: Reset link left, RE2: Reset link right, D2: D2 interrupt, D3: 'D3 IRQ, PWM', D4: Digital
      I/O 4, D5: D5 PWM, D6: D6 PWM, D7: Digital I/O 7, D8: Digital I/O 8, D9: D9 PWM, D10: 'D10 SS, PWM', D11: 'D11
      MOSI, PWM', D12: D12 MISO, D13: 'D13 SCK, L', A0: ADC input 0, A1: ADC input 1, A2: ADC input 2, A3: ADC
      input 3, A4: ADC input 4, A5: ADC input 5, PB4: 16U2 port B bit 4, PB5: 16U2 port B bit 5, PB6: 16U2 port
      B bit 6, PB7: 16U2 port B bit 7}
  survey:
  - [Sockets, '10, 8, 8 and 6 ways']
  - [Ports, USB-B and DC left]
  - [JP2, Four empty positions]
  - [Scope, 61 markers only]
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 12
  wide_outline: true
  compact_key: true
  pin_names: {G1: GND, G2: GND, G3: GND, REF: IOREF, V33: 3V3, V5: 5V, DP: D+, DM: D-}
  land_location_note: J15 position on X1 side tab. Three holes in one reference slot, actual copper and drilling
    unknown.
study_geometry:
  contact_relief_mm: 0.04
  basis: Clearance envelopes and simplified post and socket tops only. Arduino reference XY checked on D3. Heights
    illustrative except reference female 8.5. Green mask approximates teal. Silver discs are 0.04 mm markers
    only. Verify jack bore, USB insertion and removable base clearance.
  boxes:
  - [USB, silver, 0.85, 15.24, 0, 17.1, 12, 10.7]
  - [USBFace, charcoal, -7.72, 15.24, 5.25, 0.04, 10, 8]
  - [USBBlock, ivory, -7.76, 15.24, 5, 0.04, 5, 2.8]
  - [Jack, charcoal, 4.35, 45.35, 0, 14.9, 9, 10.7]
  - [Socket, graphite, 46.355, 36.957, 0, 35.6, 10.1, 3.5]
  - [DIP, charcoal, 46.355, 36.957, 3.5, 35.3, 7, 3.7]
  - [Bridge, charcoal, 19.939, 18.669, 0, 5, 5, 0.9]
  - [Reset, silver, 6.35, 3.937, 0, 6.1, 6.1, 2.4]
  - [Y1, silver, 18.923, 27.178, 0, 10, 4.5, 3.5]
  - [Y2, ivory, 41.275, 28.448, 0, 3.4, 1.4, 0.95]
  - [U1, charcoal, 7.747, 35.941, 0, 3.5, 6.4, 1.7]
  - [U2, charcoal, 21.971, 38.1, 0, 2.9, 1.65, 1.1]
  - [U5, charcoal, 19.05, 33.02, 0, 3, 3, 1]
  - [Fuse, ivory, 4.064, 26.797, 0, 3.2, 4.5, 0.85]
  - [D1, graphite, 21.59, 50.546, 0, 5, 2.65, 1.8]
  - [Strip0, charcoal, 30.226, 2.54, 0, 25.4, 2.54, 8.3]
  - [Slot0_0, graphite, 18.796, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot0_1, graphite, 21.336, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot0_2, graphite, 23.876, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot0_3, graphite, 26.416, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot0_4, graphite, 28.956, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot0_5, graphite, 31.496, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot0_6, graphite, 34.036, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot0_7, graphite, 36.576, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot0_8, graphite, 39.116, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot0_9, graphite, 41.656, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Strip1, charcoal, 54.61, 2.54, 0, 20.32, 2.54, 8.3]
  - [Slot1_0, graphite, 45.72, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot1_1, graphite, 48.26, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot1_2, graphite, 50.8, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot1_3, graphite, 53.34, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot1_4, graphite, 55.88, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot1_5, graphite, 58.42, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot1_6, graphite, 60.96, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Slot1_7, graphite, 63.5, 2.54, 8.3, 1.45, 1.45, 0.2]
  - [Strip2, charcoal, 36.83, 50.8, 0, 20.32, 2.54, 8.3]
  - [Slot2_0, graphite, 27.94, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot2_1, graphite, 30.48, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot2_2, graphite, 33.02, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot2_3, graphite, 35.56, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot2_4, graphite, 38.1, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot2_5, graphite, 40.64, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot2_6, graphite, 43.18, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot2_7, graphite, 45.72, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Strip3, charcoal, 57.15, 50.8, 0, 15.24, 2.54, 8.3]
  - [Slot3_0, graphite, 50.8, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot3_1, graphite, 53.34, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot3_2, graphite, 55.88, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot3_3, graphite, 58.42, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot3_4, graphite, 60.96, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [Slot3_5, graphite, 63.5, 50.8, 8.3, 1.45, 1.45, 0.2]
  - [ICSP0, charcoal, 18.288, 7.112, 0, 7.62, 5.08, 2.54]
  - [ICSP1, charcoal, 64.897, 25.4, 0, 5.08, 7.62, 2.54]
  - [Pin5_0, silver, 15.748, 5.842, 2.54, 0.64, 0.64, 5.9]
  - [Pin5_1, silver, 18.288, 5.842, 2.54, 0.64, 0.64, 5.9]
  - [Pin5_2, silver, 20.828, 5.842, 2.54, 0.64, 0.64, 5.9]
  - [Pin6_0, silver, 15.748, 8.382, 2.54, 0.64, 0.64, 5.9]
  - [Pin6_1, silver, 18.288, 8.382, 2.54, 0.64, 0.64, 5.9]
  - [Pin6_2, silver, 20.828, 8.382, 2.54, 0.64, 0.64, 5.9]
  - [Pin9_0, silver, 63.627, 22.86, 2.54, 0.64, 0.64, 5.9]
  - [Pin9_1, silver, 63.627, 25.4, 2.54, 0.64, 0.64, 5.9]
  - [Pin9_2, silver, 63.627, 27.94, 2.54, 0.64, 0.64, 5.9]
  - [Pin10_0, silver, 66.167, 22.86, 2.54, 0.64, 0.64, 5.9]
  - [Pin10_1, silver, 66.167, 25.4, 2.54, 0.64, 0.64, 5.9]
  - [Pin10_2, silver, 66.167, 27.94, 2.54, 0.64, 0.64, 5.9]
  - [Leg0_-1, silver, 29.845, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg0_1, silver, 29.845, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg1_-1, silver, 32.385, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg1_1, silver, 32.385, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg2_-1, silver, 34.925, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg2_1, silver, 34.925, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg3_-1, silver, 37.465, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg3_1, silver, 37.465, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg4_-1, silver, 40.005, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg4_1, silver, 40.005, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg5_-1, silver, 42.545, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg5_1, silver, 42.545, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg6_-1, silver, 45.085, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg6_1, silver, 45.085, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg7_-1, silver, 47.625, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg7_1, silver, 47.625, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg8_-1, silver, 50.165, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg8_1, silver, 50.165, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg9_-1, silver, 52.705, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg9_1, silver, 52.705, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg10_-1, silver, 55.245, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg10_1, silver, 55.245, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg11_-1, silver, 57.785, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg11_1, silver, 57.785, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg12_-1, silver, 60.325, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg12_1, silver, 60.325, 40.767, 3.5, 0.69, 0.61, 1.5]
  - [Leg13_-1, silver, 62.865, 33.147, 3.5, 0.69, 0.61, 1.5]
  - [Leg13_1, silver, 62.865, 40.767, 3.5, 0.69, 0.61, 1.5]
  - ['ON', ivory, 58.42, 16.764, 0, 2.5, 1.25, 0.7]
  - [L, ivory, 27.94, 11.176, 0, 2.5, 1.25, 0.7]
  - [RX, ivory, 27.94, 19.05, 0, 2.5, 1.25, 0.7]
  - [TX, ivory, 27.94, 16.764, 0, 2.5, 1.25, 0.7]
  cylinders:
  - [Button, ivory, 6.35, 3.937, 2.4, 1.54, 1.3]
  - [PC1, silver, 25.527, 44.196, 0, 3.18, 5.4]
  - [PC2, silver, 18.415, 44.196, 0, 3.18, 5.4]
  - [Index, graphite, 62.25, 36.957, 7.2, 0.65, 0.02]
```
</details>

## Parts

| Board reference | Two-page survey | Pin names and functions |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/contact_sheet.png"><img src="oomp_normalized/presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](oomp_normalized/presentation/contact_sheet.png) · [Print A4](oomp_normalized/presentation/board_reference.pdf) | <a href="oomp_normalized/presentation/contact_sheet.pdf"><img src="oomp_normalized/presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](oomp_normalized/presentation/contact_sheet.pdf) · [Full image](oomp_normalized/presentation/survey.png) | <a href="oomp_normalized/presentation/images/pinout.png"><img src="oomp_normalized/presentation/previews/pinout.webp" width="245" alt="Pin names and functions"></a><br>[PNG](oomp_normalized/presentation/images/pinout.png) · [PDF](oomp_normalized/presentation/images/pinout.pdf) · [SVG](oomp_normalized/presentation/images/pinout.svg) · [CSV](oomp_normalized/presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/pcb_isometric.png"><img src="oomp_normalized/presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](oomp_normalized/presentation/images/pcb_isometric.png) · [STEP](oomp_normalized/oomp/interface.step) | <a href="oomp_normalized/presentation/images/pcb_front.png"><img src="oomp_normalized/presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](oomp_normalized/presentation/images/pcb_front.png) · [PCB](oomp_normalized/oomp/working.kicad_pcb) | <a href="oomp_normalized/presentation/images/pcb_back.png"><img src="oomp_normalized/presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](oomp_normalized/presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/dimensions.png"><img src="oomp_normalized/presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](oomp_normalized/presentation/images/dimensions.png) · [SVG](oomp_normalized/presentation/images/dimensions.svg) · [Bare STEP](oomp_normalized/oomp/bare.step) | <a href="oomp_normalized/presentation/images/dimensions_a4.png"><img src="oomp_normalized/presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](oomp_normalized/presentation/images/dimensions_a4.png) · [SVG](oomp_normalized/presentation/images/dimensions_a4.svg) · [PDF](oomp_normalized/presentation/images/dimensions_a4.pdf) | <a href="oomp_normalized/presentation/images/schematic.png"><img src="oomp_normalized/presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](oomp_normalized/presentation/images/schematic.png) · [SVG](oomp_normalized/presentation/images/schematic.svg) · [KiCad](oomp_normalized/oomp/working.kicad_sch) |

[Component CSV](oomp_normalized/presentation/bom.csv) · [KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [DRC](oomp_normalized/oomp/working.kicad.drc) · [ERC](oomp_normalized/oomp/working.kicad.erc)

| Component | Identification |
| --- | --- |
| Shield sockets · 10, 8, 8 and 6 way | unmatched |
| Programming strips · ICSP and ICSP1 | unmatched |
| Expansion pads · JP2 unfitted | unmatched |
| USB-B socket · 4 pins, two anchors | unmatched |
| DC jack · Three tabs, side entry | unmatched |
| Solder lands · Jack side tab | unmatched |
| Solder links · RESET-EN and GROUND | unmatched |
| DIP controller · ATMEGA328P U, 28 pins | unmatched |
| Bridge candidate · U3, possible 16U2 | unmatched |
| Reset switch · Above USB | unmatched |
| Other parts · See reference inventory | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
