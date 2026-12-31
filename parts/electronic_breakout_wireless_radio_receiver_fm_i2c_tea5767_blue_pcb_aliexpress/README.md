<!-- oomp:readme:start -->
# TEA5767 stereo FM receiver

AI-generated CAD images and instructions. Errors possible.

## Summary

Single TEA5767 receiver with antenna

Jack contact and socket geometry not modelled. Header location and pitch estimated.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/radio_receiver/fm/i2c/tea5767/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009048098261.html)

## Details

[oom.lt/010964](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_radio_receiver_fm_i2c_tea5767_blue_pcb_aliexpress) · BIP39 **absurd enroll behave abstract** · MD5-6 `010964`

PCB outline · 30 × 30 mm<br>
[Part folder](./) · `electronic_breakout_wireless_radio_receiver_fm_i2c_tea5767_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: radio_receiver
taxonomy_5: fm
taxonomy_6: i2c
taxonomy_7: tea5767
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N066
webpage_aliexpress: https://www.aliexpress.com/item/1005009048098261.html
part_number_aliexpress: '1005009048098261'
sources:
  listing: https://www.aliexpress.com/item/1005009048098261.html
title: TEA5767 stereo FM receiver
description: Blue FM tuner breakout with separate sockets for an antenna and audio, a radio daughterboard
  and four host contacts.
variant: Single TEA5767 receiver with antenna
identity_evidence: Single TEA5767 listing. Gallery 6 reverse is marked TEA5767 and 170209933 with antenna
  and speaker symbols. Two jacks and an I²C header distinguish this from serial radio boards. Exclude
  the separate telescopic antenna.
listing_review:
  checked: '2026-12-29'
  item: '1005009048098261'
  store: Module Maker Space Co., Ltd Store
  selected_variant: Single TEA5767 receiver with antenna
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Gallery 1 shows 220 10V can, green tuner, two black sockets and four pins. Three large holes visible
    on reverse. Seller claims 76–108 MHz tuning, 5 V supply and 3.5 mm audio port.
  conflicts:
  - Reverse spells the clock SLC. Treat as likely I²C clock pending confirmation. Final character after
    Y4. is unclear.
breakout_pcb_width: 30
breakout_pcb_height: 30
geometry_evidence: Expanded seller text explicitly lists PCB size 30 × 30 mm. No tolerance stated. Thickness
  and square corners illustrative; header centre and pitch estimated. Three visible holes are not measured.
observed_interface:
  reference: Gallery 6 reverse with pins right, antenna symbol upper left.
  top_down: +5V SDA SLC GND
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/Sd52e1e4e7c1c408eb1072bc739f2ecb1W.pdf
  status: Unverified listing link.
open_questions:
- Check hole centres and diameters, antenna and audio contact order, clock routing, I²C levels, oscillator
  and connector heights.
study_review:
  checked: '2026-12-29'
  option: Single TEA5767 receiver with antenna
  evidence: Live Module Maker Space single listing shows blue TEA5767 board with antenna and audio sockets,
    four contacts and included telescopic antenna. Gallery reverse marks +5V SDA SLC GND.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, host contacts left and jacks right; X right and Y down.
electronics:
  function: I2C-controlled stereo FM tuner with separate antenna and audio sockets.
  matching_notes: Seller identifies TEA5767, claims 76–108 MHz and 5 V supply. Reverse uses SLC.
  unknowns: I2C logic levels, SLC continuity, jack contact assignments and ratings unverified.
components:
- item: Host contacts
  quantity: 4
  marking: +5V SDA SLC GND
  status: unmatched
- item: Antenna socket
  quantity: 1
  marking: Antenna symbol
  status: unmatched
- item: Audio socket
  quantity: 1
  marking: Speaker symbol
  status: unmatched
- item: Tuner daughterboard
  quantity: 1
  marking: TEA5767 per seller
  status: unmatched
- item: Electrolytic capacitor
  quantity: 1
  marking: 220 10V
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Component side, header left, audio and antenna sockets right.
  numbering: Header top to bottom, inferred from mirrored reverse photo.
  row_order: Host header.
  placement: Approximate contact markers.
  mounting_note: Three holes visible on reverse, positions and diameters unmeasured and omitted.
  model_note: Jack contact and socket geometry not modelled. Header location and pitch estimated.
  pinout_note: SLC is printed; likely clock SCL but trace and logic levels need verification.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_4
    inventory_item: Host contacts
    location_only: true
    location_basis: Assumed 2.54 mm pitch, position estimated from selected listing image.
    face: front
    pad1_mm:
    - 2
    - 11
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 0
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    signals:
    - V5
    - SDA
    - SLC
    - GND
    label_edge: left
  pin_names:
    V5: +5V
    SDA: SDA
    SLC: SLC
    GND: GND
  pin_descriptions:
    V5: Supply marked +5V; verify range.
    SDA: I2C data label; verify logic level.
    SLC: Printed SLC, likely I2C clock; verify routing.
    GND: Ground return.
  survey:
  - - Radio
    - FM stereo receiver
  - - Control
    - SDA and SLC labels
  - - Sockets
    - Separate antenna and audio
  - - Supply
    - 5 V per seller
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
| Host contacts · +5V SDA SLC GND | unmatched |
| Antenna socket · Antenna symbol | unmatched |
| Audio socket · Speaker symbol | unmatched |
| Tuner daughterboard · TEA5767 per seller | unmatched |
| Electrolytic capacitor · 220 10V | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
