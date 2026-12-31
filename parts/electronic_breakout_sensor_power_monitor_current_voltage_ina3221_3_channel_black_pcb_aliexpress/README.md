<!-- oomp:readme:start -->
# INA3221 three-channel current and voltage monitor

AI-generated CAD images and instructions. Errors possible.

## Summary

INA3221 Black, 1PCS

Approximate contact positions only. No copper, drill, mounting or load rating established.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/power_monitor/current_voltage/ina3221/3_channel/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006386402576.html)

## Details

[oom.lt/b67d49](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_power_monitor_current_voltage_ina3221_3_channel_black_pcb_aliexpress) · BIP39 **reopen tumble fantasy funny** · MD5-6 `B67D49`

PCB outline · 32 × 38 mm<br>
[Part folder](./) · `electronic_breakout_sensor_power_monitor_current_voltage_ina3221_3_channel_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: power_monitor
taxonomy_5: current_voltage
taxonomy_6: ina3221
taxonomy_7: 3_channel
taxonomy_8: black_pcb
taxonomy_14: aliexpress
intake_queue_id: N040
webpage_aliexpress: https://www.aliexpress.com/item/1005006386402576.html
part_number_aliexpress: '1005006386402576'
sources:
  listing: https://www.aliexpress.com/item/1005006386402576.html
title: INA3221 three-channel current and voltage monitor
description: Triple-shunt black I²C monitor with three pairs of load pads, a separate supply group and
  an eight-way header.
variant: INA3221 Black, 1PCS
identity_evidence: INA3221 Black, 1PCS in gallery 7 and 9. Three R100 shunts with CH1–CH3 and three unplated-looking
  holes distinguish this from the INA219 and INA226 boards.
listing_review:
  checked: '2026-12-29'
  item: '1005006386402576'
  store: SZHAD Technology Store
  selected_variant: INA3221 Black, 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Selected face with CH1 through CH3 down left shows GND GND VPU along bottom, eight small pads on right
    and A0 jumper pads labelled GND SDA SCL VS across top. Loose straight header.
  - Seller states 0.1 ohm 1% 2 W shunts, address choices 0x40, 0x41, 0x44, 0x45 and board mass 4.4 g without
    connectors.
  conflicts:
  - Description mentions separate bus voltages but wiring panel 1 depicts a common rail. Confirm traces
    before assuming independence.
breakout_pcb_width: 32
breakout_pcb_height: 38
geometry_evidence:
  registration: Seller PCB size 38 × 32 mm, oriented as gallery 7 with CH1 upper left and header right.
    Shared listing size, aspect matches selected option. Tolerance unknown.
  estimate: Coordinates approximated from the black option photograph using the 32 by 38 mm seller outline
    and candidate 2.54 mm loose header pitch. Connector centres and larger contact pitches are approximate
    and require checking. The 1.6 mm thickness and square corners are illustrative. Visible round openings
    are omitted pending identification and measurement.
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/A45bc0dcd7e31421c835e229351b5d6829.pdf
  status: Unverified listing link.
open_questions:
- Obtain matching reverse for eight-way order, channel polarity and shared nets. Verify hole centres,
  sizes, shunt specifications and manual.
study_review:
  checked: '2026-12-29'
  option: INA3221 Black, 1PCS
  evidence: Live SZHAD listing was set to INA3221 Black and 1PCS. The selected image shows three R100
    shunts, three pairs of channel connections, an eight-position header row and a separate three-position
    group. The header is pictured loose.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side up, CH1 top left and small header at right; +X right, +Y down.
electronics:
  function: Three-channel shunt current and voltage monitoring over I2C.
  placement_assumption: Loose header excluded.
  matching_notes: Three R100 markings visible. Seller identifies INA3221.
  unknowns: Channel polarity, power wiring, header functions and resistor ratings require verification.
components:
- item: Channel contacts
  quantity: 6
  marking: CH1 CH2 CH3
  status: unmatched
- item: Header contacts
  quantity: 8
  marking: Eight positions
  status: unmatched
- item: Supply contacts
  quantity: 3
  marking: GND GND VPU
  status: unmatched
- item: Shunt resistors
  quantity: 3
  marking: R100
  status: unmatched
- item: Monitor IC
  quantity: 1
  marking: INA3221 seller identification
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Component face up, channels left, header right.
  numbering: Each vertical group top to bottom, lower row left to right.
  row_order: CH1, CH2, CH3, header, lower supply.
  placement: Loose header excluded.
  mounting_note: Three large circular openings are visible. Their exact function, dimensions and centres
    are not established and they are omitted.
  model_note: Approximate contact positions only. No copper, drill, mounting or load rating established.
  pinout_note: Channel polarity, header functions, voltage and shared nets are unknown. Verify before
    wiring.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_2
    inventory_item: Channel contacts
    location_only: true
    location_basis: Black selected-option photograph; approximate projected centres. Verify actual pitch
      and drill sizes.
    face: front
    pad1_mm:
    - 2.5
    - 4.3
    pitch_mm: 5.1
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - CH1A
    - CH1B
    label_edge: left
  - ref: J2
    family: contact_row
    id: study_contact_row_2
    inventory_item: Channel contacts
    location_only: true
    location_basis: Black selected-option photograph; approximate projected centres. Verify actual pitch
      and drill sizes.
    face: front
    pad1_mm:
    - 2.5
    - 16.4
    pitch_mm: 5.1
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - CH2A
    - CH2B
    label_edge: left
  - ref: J3
    family: contact_row
    id: study_contact_row_2
    inventory_item: Channel contacts
    location_only: true
    location_basis: Black selected-option photograph; approximate projected centres. Verify actual pitch
      and drill sizes.
    face: front
    pad1_mm:
    - 2.5
    - 28.7
    pitch_mm: 5.1
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    signals:
    - CH3A
    - CH3B
    label_edge: left
  - ref: J4
    family: contact_row
    id: study_contact_row_8
    inventory_item: Header contacts
    location_only: true
    location_basis: Black selected-option photograph; approximate projected centres. Verify actual pitch
      and drill sizes.
    face: front
    pad1_mm:
    - 30
    - 8.3
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    - 8
    signals:
    - H1
    - H2
    - H3
    - H4
    - H5
    - H6
    - H7
    - H8
    label_edge: right
  - ref: J5
    family: contact_row
    id: study_contact_row_3
    inventory_item: Supply contacts
    location_only: true
    location_basis: Black selected-option photograph; approximate projected centres. Verify actual pitch
      and drill sizes.
    face: front
    pad1_mm:
    - 18.2
    - 34.5
    pitch_mm: 5.15
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    signals:
    - GND1
    - GND2
    - VPU
    label_edge: bottom
  pin_names:
    CH1A: CH1A
    CH1B: CH1B
    CH2A: CH2A
    CH2B: CH2B
    CH3A: CH3A
    CH3B: CH3B
    H1: H1
    H2: H2
    H3: H3
    H4: H4
    H5: H5
    H6: H6
    H7: H7
    H8: H8
    GND1: GND
    GND2: GND
    VPU: VPU
  pin_descriptions:
    CH1A: Channel 1 contact position. Polarity and shared nets require verification.
    CH1B: Channel 1 contact position. Polarity and shared nets require verification.
    CH2A: Channel 2 contact position. Polarity and shared nets require verification.
    CH2B: Channel 2 contact position. Polarity and shared nets require verification.
    CH3A: Channel 3 contact position. Polarity and shared nets require verification.
    CH3B: Channel 3 contact position. Polarity and shared nets require verification.
    H1: Header position 1 from top. Function and polarity unverified.
    H2: Header position 2 from top. Function and polarity unverified.
    H3: Header position 3 from top. Function and polarity unverified.
    H4: Header position 4 from top. Function and polarity unverified.
    H5: Header position 5 from top. Function and polarity unverified.
    H6: Header position 6 from top. Function and polarity unverified.
    H7: Header position 7 from top. Function and polarity unverified.
    H8: Header position 8 from top. Function and polarity unverified.
    GND1: Printed GND label; continuity unverified.
    GND2: Printed GND label; continuity unverified.
    VPU: Printed VPU label; voltage and function require verification.
  survey:
  - - Orientation
    - Channels left
  - - Header
    - Eight positions
  - - Shunts
    - Three R100 markings
  - - Scope
    - Provisional contacts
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
| Channel contacts · CH1 CH2 CH3 | unmatched |
| Header contacts · Eight positions | unmatched |
| Supply contacts · GND GND VPU | unmatched |
| Shunt resistors · R100 | unmatched |
| Monitor IC · INA3221 seller identification | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
