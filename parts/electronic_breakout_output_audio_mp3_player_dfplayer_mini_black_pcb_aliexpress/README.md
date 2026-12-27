<!-- oomp:readme:start -->
# DFPlayer Mini MP3 player module, black PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

DFPlayer Mini V3.0, black PCB, 1PCS listing option; board image marked MP3-TF-16P.

Sixteen drawing-only positions; fitted header bodies omitted. Socket is an estimated clearance box; rear ICs, passives, card insertion path and board notch omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/audio/mp3_player/dfplayer_mini/black_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006166800318.html)

## Details

[oom.lt/b808df](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_mp3_player_dfplayer_mini_black_pcb_aliexpress) · BIP39 **retreat eight slam marble** · MD5-6 `B808DF`

PCB outline · 20.6 × 20.2 mm<br>
[Part folder](./) · `electronic_breakout_output_audio_mp3_player_dfplayer_mini_black_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: audio
taxonomy_5: mp3_player
taxonomy_6: dfplayer_mini
taxonomy_7: black_pcb
taxonomy_14: aliexpress
shortlist_rank: 17
webpage_aliexpress: https://www.aliexpress.com/item/1005006166800318.html
part_number_aliexpress: '1005006166800318'
sources:
  listing: https://www.aliexpress.com/item/1005006166800318.html
title: DFPlayer Mini MP3 player module, black PCB
description: Compact 16-pin audio player module with a TF card socket and two eight-pin
  rows.
variant: DFPlayer Mini V3.0, black PCB, 1PCS listing option; board image marked MP3-TF-16P.
identity_evidence: Seller listing identifies DFPlayer Mini V3.0 and shows a black
  PCB marked MP3-TF-16P with TF card socket.
listing_review:
  checked: '2026-12-22'
  item: '1005006166800318'
  store: KaiHang Electron Store
  selected_variant: 1PCS
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Four gallery images show both sides, TF card socket and two rows of eight pins.
  - Gallery diagram labels board dimensions 20.6 by 20.2 mm; seller claim awaiting
    physical confirmation.
  - Seller title calls it DFPlayer Mini V3.0 and 16P; board marking is MP3-TF-16P.
  conflicts: []
open_questions:
- Confirm actual PCB dimensions, pin spacing, pinout, component heights and socket
  clearance on the selected board.
- Identify the fitted audio controller and confirm its capabilities and electrical
  ratings.
- Confirm whether V3.0 identifies the board revision or is only a seller description.
breakout_pcb_width: 20.6
breakout_pcb_height: 20.2
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Socket face up, card opening at bottom; connector and solids measured
  from upper left, +Y down, mm.
geometry_evidence:
  note: Gallery 2 labels 20.6 x 20.2 mm; assume dimensions refer to PCB. Thickness
    and square corners assumed. No mounting bores visible.
  estimate: Gallery 2 front approximately x205..393 y187..375 pixels. Header centres
    x214 and 382, upper centre y195, lower y365. Scale separately by 20.6/188 and
    20.2/188 mm per pixel; estimated row centres x 1.0 and 19.4 mm. Eight contacts
    span about 18.3 mm visually. Use 2.54 mm candidate pitch (17.78 mm span), centred
    at y1.21..18.99.
  limits: PCB outline, header pin and copper centres, pitch, solder shape, solder
    mask, socket overhang and reverse component heights need physical measurements.
  recovery_estimate: 'From the previously recorded gallery 2 frame, board y187..375
    and row endpoints y195..365: 170/188 * 20.2 = 18.27 mm over seven intervals, or
    about 2.61 mm; upper centre about 0.86 mm from top. These are image estimates,
    not a verified 2.54 mm pitch or copper pattern.'
study_review:
  checked: '2026-12-23'
  option: 'Color: 1PCS'
  evidence:
  - Gallery 1 and 3 show the card-socket face and fitted pin strips; gallery 2 labels
    20.6 by 20.2 mm and shows eight contacts along each side. Gallery 4 shows rear
    ICs, passives and fitted pins.
  - Expanded description repeats photographs; no pin assignment or electrical specifications
    located. Buyer question also reports no pin assignment, but this is not independent
    identification of signals.
  - Gallery 2 marks MP3-TF-16P. Seller title calls it DFPlayer Mini V3.0; actual IC
    identity and compatibility are unverified.
  - 'Geometry recovery: rechecked 1PCS gallery 2; the straight-on labelled 20.6 x
    20.2 mm image shows both eight-position rows and no readable signal labels. The
    line from the seller may include the fitted assembly boundary; confirm the bare
    PCB on a sample.'
  uncertainty: All sixteen signal names are unknown for this selected board. Verify
    order and electrical function on an identified sample; measure outline, contact
    centres, edge clearance, socket fit and reverse component heights.
  build_failure: '2026-12-23: candidate 2.54 mm header footprints at photo-estimated
    centres produced 16 copper_edge_clearance DRC errors: actual 0.15 to 0.36 mm versus
    0.50 mm required. The selected listing does not establish actual copper or drill
    geometry; fitted headers cannot be replaced with drawing-only solder-land markers.
    Measure PCB edges, contact centres and actual pad/drill patterns; establish pin
    assignment.'
electronics:
  function: Audio player module with TF socket and two fitted eight-contact rows.
  placement_assumption: Socket face up, opening down, eight pins on each side, top
    to bottom. Each contact treated independently.
  matching_notes: Local 8-pin 2.54 mm header is an inventory candidate only; its footprint
    generated 0.15–0.36 mm edge gaps against the 0.50 mm rule at the photo-estimated
    centres. Actual copper and drill patterns are not established. Surveyed locations
    are drawing-only, and the fitted header bodies are omitted.
  unknowns: Verify all pin functions, IC markings, electrical limits, pitch, copper
    and drill sizes.
components:
- item: Fitted eight-contact header strips
  quantity: 2
  marking: Eight pins each; actual copper and drill geometry unknown
  status: unmatched
- item: Alternative candidate for fitted headers
  marking: Candidate for the two fitted strips above; footprint and pitch unverified
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_8_pin
- item: TF card socket
  quantity: 1
  marking: Metal socket
  status: unmatched
- item: Rear ICs
  quantity: 2
  marking: Markings not legible
  status: unmatched
- item: Chip passives
  marking: Several on both sides
  status: unmatched
interface:
  kind: mixed
  mask: Black
  orientation: Socket face up, card opening down; rows read top to bottom.
  numbering: Independent position numbers, not confirmed electrical pin numbers; local
    pad 1 assigned at each top contact.
  row_order: Left L1 to L8; right R1 to R8. All functions unknown.
  placement: Centres and 2.61 mm pitch estimated from the dimensioned front photo;
    fitted header copper and drills unknown.
  mounting_note: No separate mounting bores visible.
  model_note: Sixteen drawing-only positions; fitted header bodies omitted. Socket
    is an estimated clearance box; rear ICs, passives, card insertion path and board
    notch omitted.
  pinout_note: All sixteen positions are drawing only; no signal assignments, copper
    clearances or drill geometry established. Verify on the selected module.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_8
    pitch_mm: 2.61
    angle: 0
    direction: 1
    pad1_mm:
    - 1.0
    - 0.86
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
    - L1
    - L2
    - L3
    - L4
    - L5
    - L6
    - L7
    - L8
    inventory_item: Fitted eight-contact header strips
    location_only: true
    location_basis: Eight visible fitted-header centres estimated from gallery 2 and
      seller outline dimensions; copper and drills unknown.
    marker_mm: 0.8
  - ref: J2
    family: contact_row
    id: study_contact_row_8
    pitch_mm: 2.61
    angle: 0
    direction: 1
    pad1_mm:
    - 19.4
    - 0.86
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
    - R1
    - R2
    - R3
    - R4
    - R5
    - R6
    - R7
    - R8
    inventory_item: Fitted eight-contact header strips
    location_only: true
    location_basis: Eight visible fitted-header centres estimated from gallery 2 and
      seller outline dimensions; copper and drills unknown.
    marker_mm: 0.8
  pin_descriptions:
    L1: L1 position in left row; electrical function unknown.
    L2: L2 position in left row; electrical function unknown.
    L3: L3 position in left row; electrical function unknown.
    L4: L4 position in left row; electrical function unknown.
    L5: L5 position in left row; electrical function unknown.
    L6: L6 position in left row; electrical function unknown.
    L7: L7 position in left row; electrical function unknown.
    L8: L8 position in left row; electrical function unknown.
    R1: R1 position in right row; electrical function unknown.
    R2: R2 position in right row; electrical function unknown.
    R3: R3 position in right row; electrical function unknown.
    R4: R4 position in right row; electrical function unknown.
    R5: R5 position in right row; electrical function unknown.
    R6: R6 position in right row; electrical function unknown.
    R7: R7 position in right row; electrical function unknown.
    R8: R8 position in right row; electrical function unknown.
  survey:
  - - Left row
    - Eight contacts; signals unknown
  - - Right row
    - Eight contacts; signals unknown
  - - Socket
    - TF socket; check insertion clearance
  - - Outline
    - Seller 20.6 x 20.2 mm
study_geometry:
  basis: Socket envelope estimated from image; fitted card, socket internals, rear
    components and PCB notch omitted. Dimensions unverified. Contact circles and 0.05
    mm STEP relief indicate estimated positions only, not actual solder geometry.
  boxes:
  - - Socket
    - silver
    - 10.3
    - 11.8
    - 0
    - 14.8
    - 16
    - 2.2
  contact_relief_mm: 0.05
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
| Fitted eight-contact header strips · Eight pins each; actual copper and drill geometry unknown | unmatched |
| [Alternative candidate for fitted headers · Candidate for the two fitted strips above; footprint and pitch unverified](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Candidate — unverified |
| TF card socket · Metal socket | unmatched |
| Rear ICs · Markings not legible | unmatched |
| Chip passives · Several on both sides | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
