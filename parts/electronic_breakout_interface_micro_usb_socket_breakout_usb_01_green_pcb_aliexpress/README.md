<!-- oomp:readme:start -->
# USB-01 Micro-USB socket breakout

AI-generated CAD images and instructions. Errors possible.

## Summary

1pcs USB-01 micro

Socket envelope, shield tabs, notch and through-hole geometry are not yet modelled.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/micro_usb/socket_breakout/usb_01/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012459018419.html)

## Details

[oom.lt/372edf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_micro_usb_socket_breakout_usb_01_green_pcb_aliexpress) · BIP39 **damp ivory wait promote** · MD5-6 `372EDF`

PCB outline · 13.5 × 15 mm<br>
[Part folder](./) · `electronic_breakout_interface_micro_usb_socket_breakout_usb_01_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: micro_usb
taxonomy_5: socket_breakout
taxonomy_6: usb_01
taxonomy_7: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N065
webpage_aliexpress: https://www.aliexpress.com/item/1005012459018419.html
part_number_aliexpress: '1005012459018419'
sources:
  listing: https://www.aliexpress.com/item/1005012459018419.html
title: USB-01 Micro-USB socket breakout
description: Micro-USB socket on a green board with two large holes and five labelled breakout contacts.
variant: 1pcs USB-01 micro
identity_evidence: 1pcs USB-01 micro in gallery 7 matches gallery 5 and panels 17–18. Five positions,
  Micro socket and green PCB distinguish it from the registered USB-C breakout and nine-pin USB-30 cover.
listing_review:
  checked: '2026-12-29'
  item: '1005012459018419'
  store: Great BOBOT Store
  selected_variant: 1pcs USB-01 micro
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
    Partial browser export. Recheck missing images and linked documents before using for CAD.
  observations:
  - Selected photograph shows both faces, two large holes, shell tabs and 0.76 g label. Seller title and
    panel 15 indicate 2.54 mm contact pitch.
  conflicts:
  - Panels 14–16 show a B33 drawing at 13.30 × 15.60 mm, not the photographed USB-01 at 13.5 × 15 mm.
    Drawing uses ID while photo looks like IO.
breakout_pcb_width: 13.5
breakout_pcb_height: 15
geometry_evidence: Selected gallery 7 component view with socket up. Nominal photo labels with no tolerance.
  Separate B33 drawing shows 3 mm bores 9 mm apart, 9.30 mm to axis and 4.81 mm from axis to header. Treat
  these as unconfirmed for USB-01. PCB thickness and square corners are illustrative. Header pitch is
  seller-stated 2.54 mm; estimated row centre and socket envelope need checking.
observed_interface:
  reference: Gallery 7, component face with USB above row.
  left_to_right: GND IO D+ D- VBUS
  pitch_mm: 2.54
seller_manual:
  url: https://ae-pic-a1.aliexpress-media.com/kf/S3f7563e5dc0f4f429dad40d1d63b8259w.pdf
  status: Unverified listing link.
open_questions:
- Verify socket ID net, actual outline, notch, shell projection and mounting pattern. Reconcile B33 evidence
  before adopting its hole geometry.
study_review:
  checked: '2026-12-29'
  option: 1pcs USB-01 micro
  evidence: Live Great BOBOT listing has 1pcs USB-01 micro selected. Selected image shows green 13.5 ×
    15 mm board, two large holes and GND IO D+ D- VBUS contacts, with Micro-USB socket.
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component side, socket at top; X right and Y down.
electronics:
  function: Micro-USB socket to five individual through contacts.
  matching_notes: USB-01 micro chosen; separate B33 dimensional drawing is not confirmed for this carrier.
  unknowns: IO label likely denotes ID but continuity to socket ID is unverified; shield routing and ratings
    unknown.
components:
- item: Breakout contacts
  quantity: 5
  marking: GND IO D+ D- VBUS
  status: unmatched
- item: Micro-USB receptacle
  quantity: 1
  marking: Unverified connector part
  status: unmatched
interface:
  kind: mixed
  mask: Green
  orientation: Socket above contact row.
  numbering: Breakout row left to right.
  row_order: Five-pin row.
  placement: Contact markers only.
  mounting_note: Two large through-holes visible; diameters and centres not verified for USB-01 and omitted.
  model_note: Socket envelope, shield tabs, notch and through-hole geometry are not yet modelled.
  pinout_note: IO label resembles ID on a related drawing; verify continuity to socket before assigning
    the USB ID role.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_5
    inventory_item: Breakout contacts
    location_only: true
    location_basis: Seller states 2.54 mm pitch; row position estimated from selected photograph.
    face: front
    pad1_mm:
    - 1.67
    - 13.6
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
    signals:
    - GND
    - IO
    - DP
    - DM
    - VBUS
    label_edge: bottom
  pin_names:
    GND: GND
    IO: IO
    DP: D+
    DM: D−
    VBUS: VBUS
  pin_descriptions:
    GND: USB ground return.
    IO: Photographed IO marking; likely USB ID, continuity unverified.
    DP: USB differential data plus.
    DM: USB differential data minus.
    VBUS: USB bus power; verify connection and voltage.
  survey:
  - - Socket
    - Micro-USB receptacle
  - - Header
    - 5 contacts, 2.54 mm pitch
  - - Holes
    - Two, unmeasured
  - - IO
    - ID continuity unverified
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
| Breakout contacts · GND IO D+ D- VBUS | unmatched |
| Micro-USB receptacle · Unverified connector part | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
