<!-- oomp:readme:start -->
# GY-9833 AD9833 waveform generator

AI-generated CAD images and instructions. Errors possible.

## Summary

1PCS

Physical dimensions and hole diameters need measurement.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/waveform_generator/dds/ad9833/gy_9833/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006690938965.html)

## Details

[oom.lt/5b58c3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_waveform_generator_dds_ad9833_gy_9833_blue_pcb_aliexpress) · BIP39 **forget ship tissue update** · MD5-6 `5B58C3`

PCB outline · 18.2 × 13.2 mm<br>
[Part folder](./) · `electronic_breakout_output_waveform_generator_dds_ad9833_gy_9833_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: waveform_generator
taxonomy_5: dds
taxonomy_6: ad9833
taxonomy_7: gy_9833
taxonomy_8: blue_pcb
taxonomy_14: aliexpress
intake_queue_id: N092
webpage_aliexpress: https://www.aliexpress.com/item/1005006690938965.html
part_number_aliexpress: '1005006690938965'
sources:
  listing: https://www.aliexpress.com/item/1005006690938965.html
title: GY-9833 AD9833 waveform generator
description: Serially programmable waveform source with a seven-pin interface and onboard oscillator.
variant: 1PCS
identity_evidence: 1PCS selected. Gallery 7 shows a blue ten-lead IC board with metal oscillator, two
  large holes and loose header. AD9833 in title, shared AD 9833/9837 silkscreen on front and GY-9833/GY-9837
  on reverse.
listing_review:
  checked: '2026-12-29'
  item: '1005006690938965'
  store: Sincere Company Store
  selected_variant: 1PCS
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - Gallery 6 and description 2 show matching front and reverse layouts. Digital and analogue grounds
    have separate pins.
  conflicts:
  - Plain text gives 18.3 × 12.5 mm, conflicting with the labelled 18.2 × 13.2 drawing. Supply attribute
    1.7–2.8 V also appears as input high voltage in text which gives 2.3–5.5 V supply.
breakout_pcb_width: 18.2
breakout_pcb_height: 13.2
geometry_evidence: Seller dimensioned drawing gives 18.2 x 13.2 mm; text says 18.3 x 12.5 mm. Use dimensioned
  view as more specific. Photo estimates header x 1.5 mm and y 1.3 mm, 2.54 mm assumed pitch; hole centres
  x 2.9 and 15.5 mm and y 10.4 mm, bores about 3.4 mm. Thickness and corner radius illustrative; verify
  fit on sample.
observed_interface:
  reference: Description 2 reverse, header at top left to right
  row: VCC DGND SDATA SCLK FSYNC AGND OUT
open_questions:
- Confirm fitted DDS and oscillator, board dimensions, hole centres and diameters, pin offsets and supply
  limits.
study_review:
  checked: '2026-12-29'
  option: 1PCS
  evidence: Sincere Company Store selected 1PCS, gallery dimensioned front and reverse show matching GY-9833/9837
    carrier, seven contact holes and two large mounting holes.
thickness_mm: 1.6
corner_radius_mm: 0.2
mounting_holes:
- - -6.2
  - -3.8
- - 6.4
  - -3.8
hole_diameter_mm: 3.4
coordinate_system: Front component face, header along top. X right, Y down for contacts; hole coordinates
  centre-origin X right, Y up.
electronics:
  function: Programmable serial DDS waveform generator, AD9833 per seller.
  matching_notes: Front marked AD 9833/9837, reverse GY-9833/GY-9837; oscillator metal can marked T250.
  unknowns: Actual chip suffix and supply limits require confirmation; seller attributes conflict with
    description.
components:
- item: Header contacts
  quantity: 7
  marking: VCC DGND SDATA SCLK FSYNC AGND OUT on reverse
  status: unmatched
- item: DDS generator IC
  quantity: 1
  marking: AD9833 per listing
  status: unmatched
- item: Oscillator
  quantity: 1
  marking: T250
  status: unmatched
- item: Loose header strip
  quantity: 1
  marking: Seven contacts
  status: unmatched
- item: Mounting holes
  quantity: 2
  marking: Unthreaded
  status: unmatched
interface:
  kind: mixed
  mask: Blue
  orientation: Front component side with contact row at top.
  numbering: Header left to right viewed from front; reverse-side labels are mirrored to this view.
  row_order: OUT to VCC.
  placement: Location markers only; loose header omitted.
  mounting_note: Two lower corner holes estimated from dimensioned image.
  model_note: Physical dimensions and hole diameters need measurement.
  pinout_note: Verify supply limits and analogue and digital grounds before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_7
    inventory_item: Header contacts
    location_only: true
    location_basis: Seven contacts estimated from dimensioned front photo, assumed 2.54 mm pitch.
    face: front
    pad1_mm:
    - 1.5
    - 1.3
    pitch_mm: 2.54
    marker_mm: 0.8
    angle: 90
    direction: 1
    pads:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    - 7
    signals:
    - OUT
    - AGND
    - FSYNC
    - SCLK
    - SDATA
    - DGND
    - VCC
    label_edge: top
  pin_names:
    OUT: OUT
    AGND: AGND
    FSYNC: FSYNC
    SCLK: SCLK
    SDATA: SDATA
    DGND: DGND
    VCC: VCC
  pin_descriptions:
    OUT: Waveform output; amplitude and load limits unverified.
    AGND: Analogue ground label; verify relation to digital ground.
    FSYNC: Serial frame synchronisation input.
    SCLK: Serial clock input.
    SDATA: Serial data input.
    DGND: Digital ground label; verify relation to analogue ground.
    VCC: Supply label; allowable voltage is disputed by seller.
  survey:
  - - DDS
    - AD9833 per listing
  - - Clock
    - T250 marking
  - - Header
    - Seven contacts
  - - Geometry
    - Seller diagram; estimated holes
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
| Header contacts · VCC DGND SDATA SCLK FSYNC AGND OUT on reverse | unmatched |
| DDS generator IC · AD9833 per listing | unmatched |
| Oscillator · T250 | unmatched |
| Loose header strip · Seven contacts | unmatched |
| Mounting holes · Unthreaded | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
