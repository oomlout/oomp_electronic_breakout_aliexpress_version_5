<!-- oomp:readme:start -->
# GY-906 BAA infrared temperature sensor

AI-generated CAD images and instructions. Errors possible.

## Summary

GY-906-BAA

Approximate outline and contact markers only. No contact copper or drill size established.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/sensor/temperature/infrared/i2c/mlx90614esf_baa/gy_906/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005005995826372.html)

## Details

[oom.lt/08a5f5](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_temperature_infrared_i2c_mlx90614esf_baa_gy_906_blue_pcb_aliexpress) · BIP39 **anger cook fresh maple** · MD5-6 `08A5F5`

PCB outline · 11.7 × 16.7 mm<br>
[Part folder](./) · `electronic_breakout_sensor_temperature_infrared_i2c_mlx90614esf_baa_gy_906_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: sensor
taxonomy_4: temperature
taxonomy_5: infrared
taxonomy_6: i2c
taxonomy_7: mlx90614esf_baa
taxonomy_8: gy_906
taxonomy_9: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N038
webpage_aliexpress: https://www.aliexpress.com/item/1005005995826372.html
part_number_aliexpress: '1005005995826372'
sources:
  listing: https://www.aliexpress.com/item/1005005995826372.html
title: GY-906 BAA infrared temperature sensor
description: Contactless temperature breakout with a low-profile metal sensor can, two mounting holes
  and a four-pin I²C connection.
variant: GY-906-BAA
identity_evidence: GY-906-BAA in gallery 7 and description panel 3 shows the bare metal package. BCC and
  DCI in galleries 8 and 9 have tall black optics. Unique in the current temperature range.
listing_review:
  checked: '2026-12-29'
  item: '1005005995826372'
  store: Shenzhen Chip Store
  selected_variant: GY-906-BAA
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Option image labels 16.7 by 11.7 by 5.7 mm and 3 g, loose straight header. Gallery 4 shows reverse
    circuitry and GY-906 on the family boards.
  - Seller associates BAA with MLX90614ESF-BAA and claims 3–5 V regulated input and IIC. Sensor suffix
    not legible on the can.
  conflicts: []
breakout_pcb_width: 11.7
breakout_pcb_height: 16.7
geometry_evidence:
  registration: Selected gallery 7 gives L × W × H. Header along bottom short edge as in panel 3, 5.7
    mm nominal assembly height. Tolerances unknown.
  estimate: The seller gives a nominal 16.7 by 11.7 mm assembly outline, which is used provisionally for
    the PCB. Contact row centres are approximated from the option photograph and a plausible 2.54 mm pitch
    for the loose header. The 1.6 mm thickness and square corners are illustrative. Verify board edges,
    hole positions and pitch on a sample.
observed_interface:
  reference: Description 3, sensor facing viewer with four pads along bottom.
  left_to_right: VIN GND SCL SDA
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S893c74ef7d60415cae7ae88c53e7306fB.pdf
  status: Unverified listing link.
open_questions:
- Confirm package code, hole diameters and offsets, pin pitch, regulator and pull-up circuit, sensor height
  and manual applicability.
study_review:
  checked: '2026-12-29'
  option: GY-906-BAA
  evidence: Live Shenzhen Chip Store listing shows GY-906-BAA selected. The selected option image has
    a bare metal sensor can and loose four-pin header, distinct from the BCC and DCI black optic variants.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Sensor can up, contacts along bottom, +X right and +Y down.
electronics:
  function: Non-contact infrared temperature sensor with I2C interface.
  placement_assumption: Sensor can on front; loose header not modelled.
  matching_notes: Seller identifies MLX90614ESF-BAA; can marking is unreadable.
  unknowns: Exact sensor suffix, regulator, supply and pull-ups require verification.
components:
- item: Sensor
  quantity: 1
  marking: Metal can, seller MLX90614ESF-BAA
  status: unmatched
- item: Header contacts
  quantity: 4
  marking: VIN GND SCL SDA
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Sensor up, contact edge at bottom.
  numbering: Left to right.
  row_order: VIN GND SCL SDA
  placement: Loose header omitted.
  mounting_note: The option image shows at least one opening. Number, location and drill diameters are
    not established, so mounting holes are not modelled.
  model_note: Approximate outline and contact markers only. No contact copper or drill size established.
  pinout_note: Verify supply voltage, pin order and pull-up circuitry on the actual board.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Header contacts
    location_only: true
    location_basis: Option photograph and 2.54 mm candidate loose header; actual dimensions require sample
      verification.
    face: front
    pad1_mm:
    - 2.04
    - 15.25
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - VIN
    - GND
    - SCL
    - SDA
    label_edge: bottom
  pin_descriptions:
    VIN: Supply input label. Voltage limits unverified.
    GND: Ground return label.
    SCL: I2C clock label. Verify voltage and pull-ups.
    SDA: I2C data label. Verify voltage and pull-ups.
  survey:
  - - Orientation
    - Sensor can up
  - - Contact row
    - VIN GND SCL SDA
  - - Scale
    - Seller nominal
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
| Sensor · Metal can, seller MLX90614ESF-BAA | unmatched |
| Header contacts · VIN GND SCL SDA | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
