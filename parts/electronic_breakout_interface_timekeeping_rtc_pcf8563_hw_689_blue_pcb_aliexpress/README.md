<!-- oomp:readme:start -->
# HW-689 PCF8563 real-time clock

AI-generated CAD images and instructions. Errors possible.

## Summary

RTC module / 1pcs

Drawing only. Verify footprint, drills and clearance on a sample.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/timekeeping/rtc/pcf8563/hw_689/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005013725741002.html)

## Details

[oom.lt/ba2588](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_timekeeping_rtc_pcf8563_hw_689_blue_pcb_aliexpress) · BIP39 **riot clump auto uniform** · MD5-6 `BA2588`

PCB outline · 43 × 17.4 mm<br>
[Part folder](./) · `electronic_breakout_interface_timekeeping_rtc_pcf8563_hw_689_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: timekeeping
taxonomy_5: rtc
taxonomy_6: pcf8563
taxonomy_7: hw_689
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N220
webpage_aliexpress: https://www.aliexpress.com/item/1005013725741002.html
part_number_aliexpress: '1005013725741002'
sources:
  listing: https://www.aliexpress.com/item/1005013725741002.html
title: HW-689 PCF8563 real-time clock
description: Blue I²C clock module with an empty coin-cell holder, crystal, interrupt and clock output pads.
variant: RTC module / 1pcs
identity_evidence: Selected RTC module and 1pcs, both confirmed. G7 shows HW-689 silk and PCF8563 with an unsoldered
  yellow strip. Layout differs from the DS3231 and AT24C32 carrier.
listing_review:
  checked: '2026-12-29'
  item: '1005013725741002'
  store: Omico Liludin Store
  selected_variant: RTC module / 1pcs
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G2 gives dimensions and six labels. G6 confirms rear six-hole row with square end and two larger bores
    opposite. G7 shows D7, D8, C23, Y1 and empty B1 holder.
  - D1 identifies COT as clock output and INT as interrupt output. Header supplied loose.
  conflicts:
  - D1 cites 1.0–5.5 V in feature list and 3.3–5 V external supply in use notes. Verify actual module requirements.
open_questions:
- Verify battery type and polarity, oscillator and supply limits, header spacing and bore centres.
breakout_pcb_width: 43
breakout_pcb_height: 17.4
geometry_evidence: G2 arrows. In 700 px square 559 by 228 board, two 33 px bores. Row 167 px across five gaps
  near nominal 2.54. Estimate B1 apertures in G6 700 wide by reflecting X at y342, edges 39 to 660. Three widths
  about 25, 42, 19 px. No tolerance, 1.6 thickness assumed.
observed_interface:
  reference: G2 J1 down left edge. VCC is square.
  row:
  - INT
  - COT
  - SCL
  - SDA
  - GND
  - VCC
study_review:
  checked: '2026-12-31'
  option: RTC module / 1pcs
  evidence:
  - Omico Liludin Store, RTC module / 1pcs selected. G7 S3193ebb57a0 HW-689, loose yellow strip. G2 Se9bea1c3e57
    dimensions and PCF8563. G6 S4b72772e6f7 mirrored rear and B1 openings. D1 S396b90e085c COT and INT. Specification
    1 to 5.5 V conflicts with narrower use range. No supply guarantee.
components:
- item: Header
  marking: J1 loose six pins
  quantity: 1
  status: unmatched
- item: RTC
  marking: U4 PCF8563
  quantity: 1
  status: unmatched
- item: Crystal
  marking: Y1 metal cylinder
  quantity: 1
  status: unmatched
- item: Holder
  marking: B1 empty
  quantity: 1
  status: unmatched
- item: Diodes
  marking: D7 D8
  quantity: 2
  status: unmatched
- item: Capacitors
  marking: C10 C16 C22 and axial placement C23
  quantity: 4
  status: unmatched
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes:
- - 19.4
  - 6.4
- - 19.4
  - -6.6
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
hole_diameter_mm: 2.55
electronics:
  function: Blue I²C clock module with an empty coin-cell holder, crystal, interrupt and clock output pads.
  placement_assumption: B1 to right on front. J1 loose.
  matching_notes: VCC square at bottom. J1 drawn as holes. Check B1 fit and polarity on sample.
  unknowns: Check cell, supply limits and crystal frequency.
interface:
  kind: mixed
  mask: Blue
  orientation: B1 to right on front. J1 loose.
  numbering: Local positions in physical order.
  row_order: Down J1 from INT to square VCC.
  placement: B1 to right on front. J1 loose.
  mounting_note: Two bores at right. Hidden apertures under B1 not mounts.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Check cell, supply limits and crystal frequency.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Header
    location_only: true
    location_basis: G2 printed J1 and G7 loose strip
    face: front
    pad1_mm:
    - 1.35
    - 2.57
    pitch_mm: 2.54
    marker_mm: 1.25
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    signals:
    - INT
    - COT
    - SCL
    - SDA
    - GND
    - VCC
    label_edge: left
  pin_descriptions:
    INT: Interrupt output
    COT: Clock output
    SCL: I2C clock
    SDA: I2C data
    GND: Ground
    VCC: External supply
  survey:
  - - Clock
    - PCF8563
  - - Backup
    - Empty B1
  - - Header
    - Loose
  - - Bus
    - I2C
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - U4
    - charcoal
    - 12.6
    - 5.7
    - 0
    - 5
    - 4
    - 1.5
  - - C23
    - charcoal
    - 10.5
    - 13.8
    - 0
    - 8.3
    - 4
    - 4
  - - Y1
    - silver
    - 18.1
    - 11
    - 0
    - 3
    - 8
    - 3
  - - D7
    - charcoal
    - 22.2
    - 2.7
    - 0
    - 1.4
    - 3.5
    - 1.4
  - - D8
    - charcoal
    - 22.2
    - 14.1
    - 0
    - 1.4
    - 3.5
    - 1.4
  - - C22
    - amber
    - 7.4
    - 2.65
    - 0
    - 2
    - 1.2
    - 0.9
  - - C16
    - amber
    - 7.4
    - 6.37
    - 0
    - 2
    - 1.2
    - 0.9
  - - C10
    - amber
    - 7.4
    - 10.2
    - 0
    - 2
    - 1.2
    - 0.9
  cylinders:
  - - B1
    - charcoal
    - 31.8
    - 9
    - 0
    - 7.7
    - 4
breakout_outline:
  outer:
  - - 0
    - 0
  - - 43
    - 0
  - - 43
    - 17.4
  - - 0
    - 17.4
  cutouts:
  - center:
    - 28.1
    - 8.85
    diameter: 1.7
  - center:
    - 31.9
    - 8.85
    diameter: 2.9
  - center:
    - 35.7
    - 8.85
    diameter: 1.3
photo_metrology:
  views:
  - image: G2 scaled 700
    source: Seller G2 arrows. B1 in front.
    option: RTC module / 1pcs
    face: front
    straight_on: true
    bounds_px:
    - 86
    - 243
    - 645
    - 471
    error_px: 4
    points_px:
      H1:
      - 618
      - 273
      H2:
      - 618
      - 444
      J1.1:
      - 104
      - 277
      J1.2:
      - 104
      - 310
      J1.3:
      - 104
      - 344
      J1.4:
      - 104
      - 378
      J1.5:
      - 104
      - 412
      J1.6:
      - 104
      - 444
    size_mm:
    - 43
    - 17.4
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
| Header · J1 loose six pins | unmatched |
| RTC · U4 PCF8563 | unmatched |
| Crystal · Y1 metal cylinder | unmatched |
| Holder · B1 empty | unmatched |
| Diodes · D7 D8 | unmatched |
| Capacitors · C10 C16 C22 and axial placement C23 | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
