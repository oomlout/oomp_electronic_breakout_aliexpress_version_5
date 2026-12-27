<!-- oomp:readme:start -->
# HC-05 Bluetooth serial carrier, blue PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

HC-05 selected option, blue carrier with mounted green radio module; HC-06 is a separate listing option.

Six markers only. Bodies, sleeve, copper and drills omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/wireless/bluetooth/serial/hc_05/blue_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006153672271.html)

## Details

[oom.lt/17936b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_bluetooth_serial_hc_05_blue_pcb_aliexpress) · BIP39 **bleak opera shrug strategy** · MD5-6 `17936B`

PCB outline · 37.1 × 15.2 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_wireless_bluetooth_serial_hc_05_blue_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: wireless
taxonomy_4: bluetooth
taxonomy_5: serial
taxonomy_6: hc_05
taxonomy_7: blue_pcb
taxonomy_14: aliexpress
shortlist_rank: 36
webpage_aliexpress: https://www.aliexpress.com/item/1005006153672271.html
part_number_aliexpress: '1005006153672271'
sources:
  listing: https://www.aliexpress.com/item/1005006153672271.html
title: HC-05 Bluetooth serial carrier, blue PCB
description: Bluetooth serial module on a six-pin carrier with a small push button
  and printed antenna.
variant: HC-05 selected option, blue carrier with mounted green radio module; HC-06
  is a separate listing option.
identity_evidence: Selected HC-05 option image shows a six-pin blue carrier, push
  button and green radio board with printed antenna.
listing_review:
  checked: '2026-12-22'
  item: '1005006153672271'
  store: KaiHang Electron Store
  selected_variant: HC-05
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Selected option image shows six-pin header, small push button, blue carrier and
    green radio module with printed antenna.
  - Another gallery image shows a four-pin variant; it must not be substituted for
    the selected six-pin option.
  - Seller description identifies VCC, GND, TXD, RXD, KEY and STATE and claims 3.6
    to 6 V board input with 3.3 V interface.
  - Seller claims overall size 35.7 by 15.2 mm, but packaging and board boundaries
    are unclear; verify dimensions physically.
  conflicts:
  - Listing title mentions RS232 while seller description describes 3.3 V logic and
    excludes an RS232 interface; confirm actual electrical interface.
open_questions:
- Measure carrier PCB, radio-module height, button clearance, header pitch and antenna
  keepout.
- Verify six-pin physical order, button function and actual logic and supply voltage
  limits.
- Confirm module identity and firmware behavior on the selected board.
study_review:
  checked: '2026-12-27'
  option: HC-05
  cache: web_aliexpress/20261227T140330585100Z
  evidence:
  - KaiHang Electron Store item 1005006153672271. Changed HC-06 to HC-05 and verified the selection throughout.
  - Gallery 1 compares both. Gallery 2 to 6 show four populated pins including ZS-040 underside in 5. Gallery 7 shows six posts, switch, blue carrier and green radio with yellow marking.
  - Expanded specs list a module. Description lists KEY, 3.3 V interface, 3.6 to 6 V input and 35.7 by 15.2 mm without bare endpoints. Title mentions RS232.
  - Nine description images. Panel 1 module specs, 2 operating data, 3 BT04-E05 and E06 radio circuits, 4 to 6 commands, 7 to 9 four-pin photos. No six-pin dimension drawing.
  - Two dated HC-05 review pairs show six rear joints and EN silk. Supersedes the earlier missing-view block for provisional study only.
  uncertainty: Check actual pitch, sleeve and button clearance, pin functions, module revision and all ratings.
previous_study_review:
  checked: '2026-12-23'
  option: HC-05
  evidence:
  - Selected HC-05 image shows green radio board on a blue carrier with push button
    and six fitted header pins.
  - Another gallery front and reverse image show a different four-pin populated carrier,
    with six positions and legends STATE RXD TXD GND VCC EN; those labels cannot establish
    the selected six-pin carrier pin order or shape.
  - Description lists VCC, GND, TXD, RXD, KEY, STATE and claims 35.7 x 15.2 mm with
    heat shrink; the selected PCB dimensions are not established. Seller claims 3.6–6
    V carrier input and 3.3 V interface while listing title also says RS232.
  blocker: Obtain straight-on front/rear images and measurements of selected six-pin
    carrier, including board outline, actual six pin order, fitted header and button/antenna
    clearances; verify logic levels and interface.
recovery_attempts:
  - checked: '2026-12-23'
    option: HC-05
    images: 'Exact configured listing selected HC-05 image and reverse gallery image.'
    observations: 'The selected carrier has six projecting contacts and a push button. The legible ZS-040 reverse artwork shows only four fitted pins even though six positions are labelled, so its apparent order and dimensions cannot be attributed to the selected six-pin carrier.'
    limits: 'The quoted 35.7 x 15.2 mm includes heat shrink and does not identify the bare PCB boundary; no selected-variant independent scale or unambiguous six-joint reverse is available.'
    needed: 'Measured bare carrier outline and clear reverse of the selected six-pin version, including six joint centres and physical labels.'
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005006153672271.html
  option: HC-05
  question: Do six populated joints and the bare carrier edges appear together?
  sources:
  - url: https://www.aliexpress.com/item/1005006153672271.html#nav-review
    status: matched
    match: >-
      HC-05 photo review of 29 March 2026. Lower carrier shows the six fitted
      positions, printed antenna, diagonal yellow mark on green daughterboard,
      blue base and switch on the EN side. Upper carrier has only four posts.
      Match lower to lower by fitted count on both faces.
    finding: >-
      Lower rear reads ZS-040, LEVEL 3.3V, Power 3.6 to 6V and STATE RXD TXD GND VCC EN.
      See all six joints in one line. The blue laminate extends past the sleeve at the antenna.
    use: Use lower rear for order and provisional scale only. No electrical validation.
    cache: web_aliexpress/20261227_supplementary
    images:
    - {file: front.avif, asset: A498cb48b1b24402f9dd16f29c4bb39a7G.jpg, sha256: 4669aefa5bf776b795920bb402f86215e11a190ca58373ccd7fae36929e836b2}
    - {file: rear.avif, asset: Ae9643e93c4ac473684f976786126fee3b.jpg, sha256: 34367e24cb4cbf618cb07d78e124a8edf9f5300a10fa6b35d147957705e2c8f4}
  - url: https://www.aliexpress.com/item/1005006153672271.html#nav-review
    status: matched
    match: HC-05 review of 7 July 2026. Six posts, yellow mark, button and ZS-040 rear.
    finding: Matching STATE to EN order. Red background rear photograph has appreciable skew.
    use: Confirm sequence and count only. Exclude from scale after face-on test failed.
    cache: web_aliexpress/20261227_supplementary
    images:
    - {file: redfront.avif, asset: Ab62867f8ce0e462a821f89f7fd16c714r.jpg, sha256: 41a42b8656dd7f10a25d7104d17eccf11ca48078a0432618d8067b102a0e0d46}
    - {file: redrear.avif, asset: A22af921752514fcfa9e7f6791a76ced1k.jpg, sha256: f0303e25687df0e238a9f92cd25f10e696aa4107f2495b414d70c4bfab874298}
    rejected_view:
      frame: 412 by 960 px, reverse with antenna left
      error_px: 3
      corners_px: [[38,337],[334,343],[328,470],[29,457]]
      joint_centres_px: [[322,353],[321,373],[320,394],[320,415],[319,436],[318,456]]
  - url: https://www.hadex.cz/navody/m432a.pdf
    status: candidate
    match: ZS-040 family, switch adjacent to EN and same six names. Radio revision unconfirmed.
    finding: AT mode notes distinguish the EN marking from KEY and flag uncertain behaviour.
    use: Flag EN and switch checks. No size, wiring or firmware transfer.
  - url: https://indianrobostore.com/product/hc-05-zs-040-6pin-bluetooth-module-with-button
    status: candidate
    match: Unverified. Product page inaccessible.
    finding: No verified carrier drawing.
    use: None.
  next_check: Measure the bare carrier and six-way pitch. Check EN continuity, switch behaviour and logic levels.
geometry_evidence:
  scale: >-
    March lower rear. Left and right edges near x120 and 368, top and bottom
    near y215 and 316.5 px. Three px allowance covers soft edges and small perspective.
    Assuming 2.54 mm on the bent header, 12.7 mm over 85 px gives 0.1494 mm/px.
    Estimated 37.05 by 15.17 mm. Use 37.1 by 15.2 mm. Reading allowances 3.78 by
    2.12 mm exclude pitch uncertainty. A 2 mm grid scales all lengths by 2/2.54.
    The seller quotes 35.7 by 15.2 mm beside sleeve details without identifying
    endpoints. This is broadly plausible but cannot calibrate the bare board.
    Panel 1 describes a 27 by 13 by 2 mm module. Exclude from carrier geometry.
    Square corners estimated. 1.6 mm thickness for display. Material and tolerances unknown.
  registration: >-
    Antenna left on raw rear. Reflect horizontally once to show the radio face with
    antenna right and pins left. Printed EN is next to the button end. J1 spans
    16.5, 17, 17.5, 17 and 17 px intervals. Set a regular study row around
    the observed joints. Error exceeds the left, top and bottom edge margins.
    No separate mounting holes identified. Do not infer drill or copper dimensions.
  connectors: >-
    Six bent pins extend about 6 mm beyond the carrier from the March front view
    (roughly 42 px versus a 248 px board). Check actual projection, button access,
    plug insertion, heat shrink, module height and antenna keepout on the selected sample.
electronics:
  function: Bluetooth serial carrier with six external positions and a push button.
  placement_assumption: Radio face with antenna to the right, pins at left and button by EN.
  matching_notes: >-
    OOMP right-angle short and long six-pin headers have six pads on a 2.54 mm grid.
    Upright alternatives conflict with the projecting leads. Pin length, spacing, bend
    offsets, plastic body, drill and copper are unverified. No accepted connector.
  unknowns: >-
    Verify device, firmware, supply and UART levels before wiring. Seller KEY naming
    conflicts with physical EN silk. Check connection to switch, mode input and STATE.
components:
- {item: Bent header, quantity: 1, marking: Six pins from STATE to EN, status: unmatched}
- {item: Radio, quantity: 1, marking: Green module with printed antenna, status: unmatched}
- {item: Push button, quantity: 1, marking: Beside EN, status: unmatched}
- {item: Indicator, marking: LED function claimed by seller, status: unmatched}
- {item: Pitch candidate, marking: Grid comparison only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_6_pin}
breakout_pcb_width: 37.1
breakout_pcb_height: 15.2
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Radio face. Millimetres from top left, positive right and down.
interface:
  kind: mixed
  mask: Blue
  orientation: Radio side. Antenna right, button at lower left.
  numbering: From STATE at the top down to EN by the button.
  row_order: Single six-way row on the left.
  placement: Rear joints reflected into radio view. Pins project left.
  mounting_note: No mounting holes seen. Check all edge margins.
  model_note: Six markers only. Bodies, sleeve, copper and drills omitted.
  pinout_note: Estimated centres. Check EN, logic and supply before wiring.
  survey:
  - [Header, Six joints from STATE to EN.]
  - [Button, Check EN and switch wiring.]
  - [Antenna, Verify keepout on the right.]
  - [Sleeve, Measure bare edges and height.]
  pin_descriptions:
    STATE: Link status output. Verify.
    RXD: Serial data input.
    TXD: Serial data output.
    GND: Ground marking.
    VCC: Supply input. Check limits.
    EN: Marked EN. Check KEY claim.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_6
    inventory_item: Bent header
    location_only: true
    location_basis: Six joints on the six-pin ZS-040 reverse. Copper and drills unknown.
    pad1_mm: [1.55, 1.27]
    pitch_mm: 2.54
    marker_mm: 1.2
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6]
    signals: [STATE, RXD, TXD, GND, VCC, EN]
study_geometry:
  basis: Six 1.2 mm location markers with relief for display only.
  contact_relief_mm: 0.05
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_6_pin
    pitch_mm: 2.54
    basis: Fitted six-way bent strip. Compare all five gaps on the March ZS-040 underside with the local six-pad grid.
    limits: Pitch unmeasured. A 2 mm strip would scale all estimates by 2/2.54. Verify pitch, bare size and clearance on a sample.
  views:
  - image: March HC-05 review rear 510 by 383 px
    source: Lower six-joint PCB. Mid-edge blue boundaries excluding sleeve and leads. Antenna left before reflection.
    option: HC-05
    face: rear
    straight_on: true
    error_px: 3
    bounds_px: [120,215,368,316.5]
    axis: y
    pitch_points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6]
    points_px:
      J1.1: [357,223.5]
      J1.2: [357.5,240]
      J1.3: [357.5,257]
      J1.4: [358,274.5]
      J1.5: [358,291.5]
      J1.6: [358,308.5]
    rows:
      J1: {axis: y, points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6]}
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
| Bent header · Six pins from STATE to EN | unmatched |
| Radio · Green module with printed antenna | unmatched |
| Push button · Beside EN | unmatched |
| Indicator · LED function claimed by seller | unmatched |
| [Pitch candidate · Grid comparison only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_6_pin) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
