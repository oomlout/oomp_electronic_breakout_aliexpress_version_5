<!-- oomp:readme:start -->
# SSD1306 I2C white OLED module

AI-generated CAD images and instructions. Errors possible.

## Summary

White 1pcs, four-pin I2C display on blue PCB

Glass, active area, flex and rear pins are clearance estimates. The bounding rectangle encloses the unmeasured flex recess. Verify the actual connector before use.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/display/oled/ssd1306/i2c/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006141235306.html)

## Details

[oom.lt/c770bb](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress) · BIP39 **shuffle magic welcome foster** · MD5-6 `C770BB`

PCB outline · 27.5 × 27.8 mm<br>
[Part folder](./) · `electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: display
taxonomy_5: oled
taxonomy_6: ssd1306
taxonomy_7: i2c
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 3
webpage_aliexpress: https://www.aliexpress.com/item/1005006141235306.html
part_number_aliexpress: '1005006141235306'
sources:
  listing: https://www.aliexpress.com/item/1005006141235306.html
title: SSD1306 I2C white OLED module
description: Four-pin I2C OLED display module with a 0.96-inch 128 by 64 pixel white
  display.
variant: White 1pcs, four-pin I2C display on blue PCB
identity_evidence: Selected White 1pcs image shows a blue four-hole OLED carrier and
  four pads labelled GND VCC SCL SDA. Seller title and description identify SSD1306
  and 128x64.
breakout_pcb_width: 27.5
breakout_pcb_height: 27.8
geometry_evidence:
  source: Seller gallery dimension drawing; front view with header at top. Width is
    parallel to the header; height is perpendicular.
  note: Drawing claims PCB 27.500 +/- 0.5 mm wide and 27.800 +/- 0.2 mm high. Dimensions
    are seller claims, not physical measurements; confirm selected unit and mounting
    centres.
  mounting: Gallery 6 specifies 23.500 × 23.800 mm centres, 2 mm from edges, four R1.00 openings. Half spans give ±11.75 and ±11.90 mm. The 7.62 mm row is centred horizontally. The header inset is estimated at 1.5 mm by comparison with the 2 mm bore offset.
  panel: Gallery 6 shows 26.700 ±0.2 × 19.260 ±0.2 mm panel, 0.4 mm side inset and 4.27 mm top inset. Active area 21.744 × 10.864 mm starts at (2.878, 6.370) mm.
  limits: Rectangular clearance outline only. The drawing and photo show a bottom ribbon recess whose exact width and depth need measurement. Do not fill that space with a mounting feature. Thickness, square corners, panel depth, rear header and flex fold are assumptions. PCB material and mechanical stack tolerances unknown.
listing_review:
  checked: '2026-12-22'
  item: '1005006141235306'
  store: YouKeyi Store
  selected_variant: 'Color: White 1pcs'
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and seller description.
  observations:
  - The selected option image shows four pads labelled GND VCC SCL SDA from left to
    right with the display facing forward and header at the top.
  - The seller description identifies SSD1306, 128 x 64 pixels and I2C/IIC; the option
    label is White 1pcs.
  - The gallery diagram shows four corner holes, 2.54 mm header pitch, and a nominal
    27.5 by 27.8 mm PCB.
  conflicts:
  - The interface diagram claims 2.2-5.5 V while sample wiring and description state
    3.3-5 V; confirm the selected hardware before using either range.
open_questions:
- Confirm actual PCB outline, hole centres, thickness and selected unit pin order
  by measurement.
- Verify the controller and safe supply and logic voltages for the supplied revision.
study_review:
  checked: '2026-12-22'
  option: White 1pcs
  evidence:
    - Option zoom and gallery 1 show GND VCC SCL SDA above the glass. Three display colours are illustrated. The selected white image has four round corner holes.
    - Gallery 2 shows a rear four-pin header, IIC ADDRESS SELECT, a small three-lead package, passives and a folded copper flex. No readable controller code.
    - Gallery 3 and 4 are wiring examples with elongated mounting slots. Their hole shape differs from the selected unit.
    - Gallery 5 shows GND VCC SCL SDA. Gallery 6 numbers these 1 to 4 left to right. Remaining images illustrate display colours.
    - Expanded description says SSD1306 and I2C. Specifications confirm 128 × 64. The seller voltage ranges still disagree.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2
mounting_holes: [[-11.75, 11.9], [11.75, 11.9], [-11.75, -11.9], [11.75, -11.9]]
coordinate_system: Display facing viewer and J1 at top. Hole centres in mm from PCB centre with +Y up. Connector and panel coordinates in mm from top left with +Y down.
electronics:
  function: Two-wire 128 × 64 monochrome display.
  placement_assumption: Rear header clearance based on gallery 2. Bare pads may be supplied instead.
  matching_notes: Four positions on the seller 2.54 mm pitch match the candidate header land pattern. No verified display assembly or controller package match.
  unknowns: Verify strap setting, address, pull-ups, supply limits, fitted header and mechanical stack.
components:
  - {item: I2C row, quantity: 1, marking: GND VCC SCL SDA, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
  - {item: OLED glass, quantity: 1, marking: White 128 × 64 option, status: unmatched}
  - {item: Flex tail, quantity: 1, marking: Folded beneath display, status: unmatched}
  - {item: Controller, quantity: 1, marking: SSD1306 seller claim only, status: unmatched}
  - {item: Address link, marking: IIC ADDRESS SELECT, status: unmatched}
  - {item: Rear device, quantity: 1, marking: Three leads with unreadable code, status: unmatched}
  - {item: Resistors and capacitors, marking: Rear R and C references, status: unmatched}
interface:
  kind: mixed
  mask: Blue
  orientation: Display facing you, header at top and flex below.
  numbering: Left to right from GND as drawn by the seller.
  row_order: J1 GND VCC SCL SDA.
  placement: Centred 7.62 mm span with provisional 1.5 mm top inset.
  model_note: Glass, active area, flex and rear pins are clearance estimates. The bounding rectangle encloses the unmeasured flex recess. Verify the actual connector before use.
  pinout_note: White 1pcs front view. Do not transfer the supply order to a different carrier.
  connectors:
    - {ref: J1, family: header, id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin, pitch_mm: 2.54, angle: 90, direction: 1, pad1_mm: [9.94, 1.5], pads: [1, 2, 3, 4], signals: [GND, VCC, SCL, SDA], pads_only: true}
  pin_descriptions:
    GND: Supply return and signal reference.
    VCC: Display supply. Confirm the voltage range.
    SCL: I2C serial clock from the host.
    SDA: Bidirectional I2C serial data.
  survey:
    - [Selected panel, White 128 × 64 pixels]
    - [Mounting, Round holes on 23.5 × 23.8 mm centres]
    - [Rear clearance, Check pin length and flex fold]
    - [Address, Inspect IIC ADDRESS SELECT before use]
study_geometry:
  basis: Seller panel and active window in XY. Assumed depths and rear pin lengths. Dark surface denotes the inactive screen.
  boxes:
    - [Glass, charcoal, 13.75, 13.9, 0, 26.7, 19.26, 1.5]
    - [Window, graphite, 13.75, 11.802, 1.5, 21.744, 10.864, 0.1]
    - [Flex, amber, 13.75, 25, 0, 10, 3, 0.2]
    - [Tail, amber, 13.75, 23, -1.8, 10, 7, 0.2]
    - [Header, charcoal, 13.75, 1.5, -4.14, 10.16, 2.54, 2.54]
    - [GND, silver, 9.94, 1.5, -10.14, 0.64, 0.64, 6]
    - [VCC, silver, 12.48, 1.5, -10.14, 0.64, 0.64, 6]
    - [SCL, silver, 15.02, 1.5, -10.14, 0.64, 0.64, 6]
    - [SDA, silver, 17.56, 1.5, -10.14, 0.64, 0.64, 6]
board_revision: null
measurements: null
component_review: null
connections: null
continuity_review: null
pinout_review: null
schematic_review: null
verification: null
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
| [I2C row · GND VCC SCL SDA](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J1) | Candidate — unverified |
| OLED glass · White 128 × 64 option | unmatched |
| Flex tail · Folded beneath display | unmatched |
| Controller · SSD1306 seller claim only | unmatched |
| Address link · IIC ADDRESS SELECT | unmatched |
| Rear device · Three leads with unreadable code | unmatched |
| Resistors and capacitors · Rear R and C references | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
