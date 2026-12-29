<!-- oomp:readme:start -->
# XH-M203 V3 water level controller

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Probe sockets use plain clearance boxes. Bare pads have no fitted header. No internal wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/relay/1_channel/water_level/xh_m203/v3/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013108772817.html)

## Details

[oom.lt/d80186](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_1_channel_water_level_xh_m203_v3_blue_pcb_aliexpress) · BIP39 **submit around nominee forward** · MD5-6 `D80186`

PCB outline · 38 × 60 mm<br>
[Part folder](./) · `electronic_breakout_output_relay_1_channel_water_level_xh_m203_v3_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: relay
taxonomy_5: 1_channel
taxonomy_6: water_level
taxonomy_7: xh_m203
taxonomy_8: v3
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N200
webpage_aliexpress: https://www.aliexpress.com/item/1005013108772817.html
part_number_aliexpress: '1005013108772817'
sources:
  listing: https://www.aliexpress.com/item/1005013108772817.html
title: XH-M203 V3 water level controller
description: Single-relay controller with separate high and low probe inputs, screw
  terminals for supply and output, and three status indicators.
variant: Single pictured module
identity_evidence: Single pictured XH-M203 V3. G2 and G3 show one blue Songle case
  beside two shrouded probe sockets. Distinct from the general purpose relay boards
  and N170 display timer.
listing_review:
  checked: '2026-12-29'
  item: '1005013108772817'
  store: Shop1105406148 Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications
    and description. Linked PDF saved separately through the listing.
  observations:
  - G2 and G6 show upper and lower water-level legends, output and AC/DC12V silk.
    Four screw positions total across two blocks.
  - G3 and G5 show SRD-12VDC-SL-A, D1, BD1 and U2. G4 and D7 show rear lands. Two
    loose red and black probe leads pictured.
  conflicts:
  - G1 says 12V/DC and also AC/DC. Board silk and prose say AC/DC 12 V. Relay case
    markings do not establish safe board ratings.
open_questions:
- Confirm terminal functions, probe and spare-pad pinout, controller code, supply,
  bores and isolation on a sample.
relay_count: 1
listing_selection:
  single: Single pictured module
selector_evidence: One fully loaded product, no SKU selector. Six gallery images,
  specifications and seven expanded description panels reviewed. No video. One controller
  listed.
coil_evidence: One blue Songle SRD-12VDC-SL-A, G2 G3 G5. The marking concerns the
  coil. Seller states AC/DC 12 V board supply separately.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S374910d85673419c99547e73f5b9fe163.pdf
  status: Generic electronics sheet, model None. Excluded.
study_review:
  checked: '2026-12-29'
  option: Single pictured module
  evidence:
  - G2 and G3 show XH-M203 V3, four bores, two two-position level sockets, two screw
    blocks and a four-pad row. G5 and G6 resolve the legends and case.
  - G4 underside confirms all four bores. Description 7 shows the XH-M203 reverse,
    square pad and terminal joints. Top right rear obscured by logo. G2 front defines
    H1.
  - No contact symbol distinguishes the two switched positions. Keep output, supply,
    probes and spare pads separate. No visible jumper, shunt or optocoupler confirmed.
breakout_pcb_width: 38
breakout_pcb_height: 60
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 3.3
mounting_holes:
- - -16.15
  - 26.85
- - 16.1
  - 27.05
- - 16.1
  - -27
- - -16.15
  - -26.95
coordinate_system: Output screws at top right on component face. Connector centres
  and solids from top left in mm, Y down. Mounting offsets from centre, Y up.
geometry_evidence: "Seller 6 \xD7 3.8 cm with M3 mounting, 1\u20133 mm measurement\
  \ caveat. Portrait 38 \xD7 60 mm supported by both face ratios. No production tolerances.\
  \ G2 front CCW 90 and D7 rear CW 90 then reflect X. Raw photo bounds exclude cables.\
  \ G2 38/362 and 60/568 mm per px. D7 38/512 and 60/796. Shared three bores and four\
  \ pads differ by at most 0.25 mm. Reading estimates about 0.64 mm exclude seller\
  \ and lens errors. Approximate 3.3 mm bores from 43\u201344 px on rear and 31\u2013\
  32 px on front, consistent with M3 description. Square corners and 1.6 mm thickness\
  \ assumed. Unknown material and clearances."
photo_metrology:
  views:
  - image: "Gallery 2 front, 960 \xD7 960, rotate CCW 90\xB0"
    option: Single pictured module
    source: "Seller 6 \xD7 3.8 cm with M3 mounting, 1\u20133 mm measurement caveat.\
      \ Portrait 38 \xD7 60 mm supported by both face ratios. No production tolerances."
    face: front
    straight_on: true
    rotate_cw: 270
    size_mm:
    - 38
    - 60
    bounds_px:
    - 220
    - 352
    - 788
    - 714
    error_px: 3
    points_px:
      H1:
      - 758
      - 379
      H2:
      - 760
      - 686
      H3:
      - 249
      - 686
      H4:
      - 249
      - 379
      J4.1:
      - 561
      - 379
      J4.2:
      - 537
      - 379
      J4.3:
      - 512
      - 379
      J4.4:
      - 488
      - 379
    rows:
      J4:
        axis: y
        points:
        - J4.1
        - J4.2
        - J4.3
        - J4.4
  - image: "Description 7 rear, 1000 \xD7 1000, rotate CW 90\xB0"
    option: Single pictured module
    source: "Seller 6 \xD7 3.8 cm with M3 mounting, 1\u20133 mm measurement caveat.\
      \ Portrait 38 \xD7 60 mm supported by both face ratios. No production tolerances.\
      \ Upper right rear bore hidden in logo. Scale from exposed edges."
    face: rear
    straight_on: true
    rotate_cw: 90
    size_mm:
    - 38
    - 60
    bounds_px:
    - 110
    - 97
    - 906
    - 609
    error_px: 4
    points_px:
      H2:
      - 149
      - 571
      H3:
      - 866
      - 571
      H4:
      - 865
      - 135
      J1.1:
      - 167
      - 216
      J1.2:
      - 167
      - 250
      J2.1:
      - 167
      - 321
      J2.2:
      - 167
      - 354
      J3.2:
      - 187
      - 425
      J3.1:
      - 187
      - 490
      J4.1:
      - 426
      - 137
      J4.2:
      - 461
      - 137
      J4.3:
      - 494
      - 137
      J4.4:
      - 528
      - 137
      J5.1:
      - 830
      - 214
      J5.2:
      - 830
      - 279
    rows:
      J1:
        axis: x
        points:
        - J1.1
        - J1.2
      J2:
        axis: x
        points:
        - J2.1
        - J2.2
      J3:
        axis: x
        points:
        - J3.2
        - J3.1
      J4:
        axis: y
        points:
        - J4.1
        - J4.2
        - J4.3
        - J4.4
      J5:
        axis: x
        points:
        - J5.1
        - J5.2
interface:
  kind: mixed
  mask: Blue
  orientation: Component face, white probe sockets at top left, output top right and
    supply below.
  numbering: Top edge left to right, left pads down, bottom pair left to right.
  row_order: J1 upper probe, J2 lower probe, J3 output, J4 bare pads, J5 supply.
  placement: Estimated from reverse joints. Nominal 2.54 and 5 mm candidate pitches.
  model_note: Probe sockets use plain clearance boxes. Bare pads have no fitted header.
    No internal wiring.
  pinout_note: Check all roles on a sample. Output screws lack individual legends.
  connectors:
  - ref: J1
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 8.82
    - 4.3
    pads:
    - 1
    - 2
    signals:
    - HIGH1
    - HIGH2
    pads_only: true
  - ref: J2
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin
    pitch_mm: 2.54
    angle: 90
    direction: 1
    pad1_mm:
    - 16.58
    - 4.3
    pads:
    - 1
    - 2
    signals:
    - LOW1
    - LOW2
    pads_only: true
  - ref: J3
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm
    pitch_mm: 5
    angle: 180
    direction: -1
    pad1_mm:
    - 29.26
    - 5.8
    pads:
    - 2
    - 1
    signals:
    - OUT1
    - OUT2
  - ref: J4
    family: header
    id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
    pitch_mm: 2.54
    angle: 0
    direction: 1
    pad1_mm:
    - 2.9
    - 23.95
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - P_PLUS
    - P2
    - P3
    - P4
    pads_only: true
  - ref: J5
    family: terminal_block
    id: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm
    pitch_mm: 5
    angle: 0
    direction: 1
    pad1_mm:
    - 8.6
    - 54.27
    pads:
    - 1
    - 2
    signals:
    - SUP1
    - SUP2
  pin_names:
    P_PLUS: P+
  pin_descriptions:
    HIGH1: Upper level probe, left contact. Polarity unknown.
    HIGH2: Upper level probe, right contact. Check probe wiring.
    LOW1: Lower level probe, left contact. Polarity unknown.
    LOW2: Lower level probe, right contact. Check probe wiring.
    OUT1: Left relay output. Contact assignment unverified.
    OUT2: Right relay output. Verify switching to OUT1.
    P_PLUS: Square pad marked +. Voltage and purpose unknown.
    P2: Second bare pad from top. Function unknown.
    P3: Third bare pad from top. Function unknown.
    P4: Bottom bare pad. Function unknown.
    SUP1: Left supply screw. AC/DC 12V silk, polarity unstated.
    SUP2: Right supply screw. Check supply before use.
  survey:
  - - Controller
    - "XH-M203 V3 \xB7 single relay"
  - - Supply
    - AC/DC 12V on board
  - - Probes
    - Upper and lower pairs
  - - Check
    - Contact roles and mechanical fit
components:
- item: Relay
  quantity: 1
  marking: Songle SRD-12VDC-SL-A, G2 G5
  status: unmatched
- item: Two-pole screw blocks
  quantity: 2
  marking: Blue, two screws each. G2 G3. 5 mm candidate.
  status: candidate
  oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm
- item: Probe sockets
  quantity: 2
  marking: White shrouded two-pin. G5 G6. Header pads only.
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_2_pin
- item: Bare pad row
  quantity: 1
  marking: G2 plus at square end. Empty four-position row.
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
- item: Loose probe leads
  quantity: 2
  marking: Red and black pairs with white plugs, G2 G3. Not installed.
  status: unmatched
- item: Controller
  quantity: 1
  marking: U2 ST logo, 20 leads. G3 appears 8S003F3P6, verify.
  status: unmatched
- item: Regulator
  quantity: 1
  marking: U1 tabbed package, G2. Code unclear.
  status: unmatched
- item: Bridge package
  quantity: 1
  marking: BD1 near AC/DC block, G3. Four leads, suffix unclear.
  status: unmatched
- item: Small transistors
  quantity: 5
  marking: Q3 Q2 Q5 Q4 Q1, G2. Three terminals each.
  status: unmatched
- item: Diode
  quantity: 1
  marking: D1 marked M7, G5. Band visible.
  status: unmatched
- item: Electrolytics
  quantity: 2
  marking: C1 C2 upright, G2. Check polarity and values.
  status: unmatched
- item: Chip capacitors
  marking: C4, C6 to C9, C11 to C14 visible in G2. Values unknown.
  status: unmatched
- item: Chip resistors
  marking: R1 through R13 positions in G2. Values partly obscured.
  status: unmatched
- item: Level LEDs
  quantity: 2
  marking: G2 green, G silk
  status: unmatched
- item: Power LED
  quantity: 1
  marking: Red, G2 power indicator legend
  status: unmatched
electronics:
  function: Seller describes automatic water tank filling control from two level inputs.
    One relay output, no inferred circuit or verified safety rating.
  placement_assumption: "G2 clearance envelopes estimated in plan. G5\u20136 establish\
    \ relative heights only. No fabricated housing details, traces or underside parts."
  matching_notes: Local 5 mm two-pad screw model versus about 4.82 mm from rear photo.
    Reversed J3 pad numbers put its mouth at the top. J5 faces down. Header grids
    2.54 mm versus probe spans 2.52 and 2.45 mm, bare row average 2.56 mm. Candidate
    pads only for J1, J2, J4. No exact local SRD relay. Hongfa HF32F 12 V SPDT has
    the wrong contact form. JQC-3FF 12 V SPST-NO package not established. No exact
    local STM8 confirmed. Axial 1N4007 incompatible with M7 package.
  unknowns: Verify delivered coil and controller, supply type, output contact state,
    voltage and current limits, probe pin functions, spare row, material and all mechanical
    fits.
study_geometry:
  basis: Photo estimates in mm for clearance only. Heights illustrative. Small passives,
    leads, J4 plating details and loose accessories omitted. Installed probe housings
    represented by ivory blocks.
  boxes:
  - - UpperProbe
    - ivory
    - 10.09
    - 4.35
    - 0
    - 7
    - 7.3
    - 7
  - - LowerProbe
    - ivory
    - 17.85
    - 4.35
    - 0
    - 7
    - 7.3
    - 7
  - - RelayBody
    - blue
    - 29.3
    - 22.65
    - 0
    - 15.4
    - 19.2
    - 15.5
  - - Controller
    - charcoal
    - 11
    - 27.6
    - 0
    - 5.8
    - 6
    - 1.4
  - - Regulator
    - charcoal
    - 15.5
    - 45.6
    - 0
    - 6.4
    - 4.7
    - 2
  - - Rectifier
    - graphite
    - 4.5
    - 46
    - 0
    - 4.7
    - 5.4
    - 2.3
  - - Diode
    - charcoal
    - 29.8
    - 36
    - 0
    - 5
    - 2.7
    - 2.2
  - - Q1
    - graphite
    - 19.3
    - 22.8
    - 0
    - 2
    - 2.7
    - 1.2
  - - Q4
    - graphite
    - 19.3
    - 26.5
    - 0
    - 2
    - 2.7
    - 1.2
  - - Q5
    - graphite
    - 19.3
    - 30.200000000000003
    - 0
    - 2
    - 2.7
    - 1.2
  - - Q2
    - graphite
    - 19.3
    - 33.900000000000006
    - 0
    - 2
    - 2.7
    - 1.2
  - - Q3
    - graphite
    - 19.3
    - 37.6
    - 0
    - 2
    - 2.7
    - 1.2
  cylinders:
  - - HighLED
    - green
    - 8.9
    - 14.25
    - 0
    - 1.6
    - 5
  - - LowLED
    - green
    - 17
    - 14.6
    - 0
    - 1.6
    - 5
  - - PowerLED
    - red
    - 33
    - 49.5
    - 0
    - 1.65
    - 5
  - - Cap1
    - graphite
    - 20.2
    - 55.2
    - 0
    - 3.3
    - 11
  - - Cap2
    - graphite
    - 27.2
    - 55.2
    - 0
    - 3.3
    - 11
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
| Relay · Songle SRD-12VDC-SL-A, G2 G5 | unmatched |
| [Two-pole screw blocks · Blue, two screws each. G2 G3. 5 mm candidate.](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_screw_terminal_1x02_p5_mm) (J3, J5) | Candidate — unverified |
| [Probe sockets · White shrouded two-pin. G5 G6. Header pads only.](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) (J1, J2) | Candidate — unverified |
| [Bare pad row · G2 plus at square end. Empty four-position row.](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J4) | Candidate — unverified |
| Loose probe leads · Red and black pairs with white plugs, G2 G3. Not installed. | unmatched |
| Controller · U2 ST logo, 20 leads. G3 appears 8S003F3P6, verify. | unmatched |
| Regulator · U1 tabbed package, G2. Code unclear. | unmatched |
| Bridge package · BD1 near AC/DC block, G3. Four leads, suffix unclear. | unmatched |
| Small transistors · Q3 Q2 Q5 Q4 Q1, G2. Three terminals each. | unmatched |
| Diode · D1 marked M7, G5. Band visible. | unmatched |
| Electrolytics · C1 C2 upright, G2. Check polarity and values. | unmatched |
| Chip capacitors · C4, C6 to C9, C11 to C14 visible in G2. Values unknown. | unmatched |
| Chip resistors · R1 through R13 positions in G2. Values partly obscured. | unmatched |
| Level LEDs · G2 green, G silk | unmatched |
| Power LED · Red, G2 power indicator legend | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
