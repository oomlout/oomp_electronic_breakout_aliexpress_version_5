<!-- oomp:readme:start -->
# DR21A01 single DPDT relay module

AI-generated CAD images and instructions. Errors possible.

## Summary

Single pictured module

Listing only. Board dimensions, pin assignments and component matches are still open.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/output/relay/1_channel/dpdt/dr21a01/5_volt/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005012761154644.html)

## Details

[oom.lt/0c1678](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_relay_1_channel_dpdt_dr21a01_5_volt_green_pcb_aliexpress) · BIP39 **army record crater jelly** · MD5-6 `0C1678`

PCB outline · 22.86 × 18 mm<br>
[Part folder](./) · `electronic_breakout_output_relay_1_channel_dpdt_dr21a01_5_volt_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: output
taxonomy_4: relay
taxonomy_5: 1_channel
taxonomy_6: dpdt
taxonomy_7: dr21a01
taxonomy_8: 5_volt
taxonomy_9: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N211
webpage_aliexpress: https://www.aliexpress.com/item/1005012761154644.html
part_number_aliexpress: '1005012761154644'
sources:
  listing: https://www.aliexpress.com/item/1005012761154644.html
title: DR21A01 single DPDT relay module
description: Green controller with one orange relay and a single nine-position header for two changeover groups,
  trigger and supply.
variant: Single pictured module
identity_evidence: Single pictured DR21A01. G3 rear DPDT text, two COM labels and 5V mark. Unlike the EARU
  one-way module this has a single row of nine pins and no screw terminals.
listing_review:
  checked: '2026-12-29'
  item: '1005012761154644'
  store: HESUI GLOBAL Store
  selected_variant: Single pictured module
  source: Visible AliExpress item, option and gallery review, expanded specifications and description.
  observations:
  - G1 G2 show nine straight pins, one orange case, partly hidden components and a 472 marking. G3 confirms
    nine solder joints and all legends.
  - Description identifies DC 5 V, high-level actuation and module dimensions. D1 to D3 repeat gallery views.
  conflicts:
  - Title refers to polarity reversal. No wiring, continuity, isolation or safe load confirmed.
open_questions:
- Check bare dimensions, pitch, switching, case and control on a sample. Prior request for a perpendicular
  view remains useful for confirmation.
relay_count: 1
listing_selection:
  single: Single pictured module
selector_evidence: After verification, the complete item had no Size, Current Range or other SKU controls.
  Title DR21A01, specifications Relay and seller DC 5V text agree with a single pictured module. Three gallery
  photos, three repeated panels, no video.
coil_evidence: G1 orange HUI KE case appears HK19F-DC 5V-SHG, suffix tentative. G2 partially watermarked. G3
  black mark at 5V and empty box by 12V. One coil, two contact groups. Delivered voltage unverified.
observed_interface:
  reference: Component side, header along top, relay below. Mirror G3 once from the rear row with GND on left.
    No established local pad numbering.
  row: &id001
  - NO2
  - NO1
  - NC2
  - NC1
  - COM2
  - COM1
  - IN
  - VCC
  - GND
  pin_descriptions: &id002
    NO2: Printed normally open contact, pole 2. Verify closure to COM2 when energised.
    NO1: Printed normally open contact, pole 1. Verify closure to COM1 when energised.
    NC2: Printed normally closed contact, pole 2. Verify connection to COM2 at rest.
    NC1: Printed normally closed contact, pole 1. Verify connection to COM1 at rest.
    COM2: Moving common for pole 2. Confirm transfer between NC2 and NO2.
    COM1: Moving common for pole 1. Confirm transfer between NC1 and NO1.
    IN: Control input, high trigger per seller. Verify thresholds.
    VCC: Supply for module, seller states DC 5 V.
    GND: Control supply return. Do not infer a tie to either common.
components:
- item: Relay
  quantity: 1
  marking: G1 HUI KE HK19F, DC 5V. G3 DPDT legend.
  status: unmatched
- item: Straight male header
  quantity: 1
  marking: G1 G2 nine upright positions. Pitch unconfirmed.
  status: candidate
  oomp: electronic_connector_header_2_54_mm_pitch_through_hole_9_pin
- item: Chip resistors
  marking: G2 472 visible. Count, package and other codes uncertain.
  status: unmatched
- item: Red glass package
  marking: G1 between case and header, partly hidden. Function and band unclear.
  status: unmatched
electronics:
  function: Green controller with one orange relay and a single nine-position header for two changeover groups,
    trigger and supply.
  placement_assumption: Component face, header along top and orange relay below. Reflect G3 across X.
  matching_notes: Local nine-pin straight 2.54 mm symbol, footprint and model exist. Right-angle excluded,
    long pins unsupported. No local HK19F 5 V DPDT. Local 12 V HFD23 SPDT incompatible. 472 suggests 4700 ohm,
    electronic_resistor_0805_4700_ohm and other packages not confirmed. Locations only, no pad or drill. Relay
    around centre from G2 body and G3 rear joints in two banks near y8.7 and y16.5.
  unknowns: No screw terminals. No jumper, shunt, indicator function, optocoupler or Q and D references confirmed.
    Verify other hidden parts, isolation, contact ratings and switching on a sample.
geometry_evidence: 'Earlier attempt: Only module size 22.86 x 18 x 14 mm given, no bare-board arrows or tolerance.
  All views oblique. G3 shows nine solder bases, no visible mounting bores. G1 and G2 obscure board corners
  and the control strip. No shared through features for independent alignment or ring pair to recover aspect.
  No independent in-plane span. D1–3 repeat G1–3. Recovery: 22.86 is nine 2.54 positions. G3 full bare edge
  fits avoid the clipped corner near GND. Projected first to last 20.76 versus 20.32 nominal. About 0.44 difference
  across eight intervals within image uncertainty. Y about 1.04 to 1.46. Keep nominal centred header, row depth
  1.2. Thickness assumed 1.6. Confirm pitch, edges and depth before fit.'
photo_alignment:
  image: G3 original 800 x 800 rear. Tentative corners from top clockwise, joints GND through NO2. About ±5
    px due to solder, watermark and edge ambiguity.
  corners_px:
  - - 366
    - 169
  - - 644
    - 332
  - - 418
    - 477
  - - 142
    - 297
  joint_estimates_px:
  - - 362
    - 184
  - - 392
    - 201
  - - 422
    - 222
  - - 453
    - 238
  - - 486
    - 255
  - - 518
    - 274
  - - 552
    - 293
  - - 585
    - 313
  - - 619
    - 333
  check: Conditional projection to seller module size 22.86 x 18 gives 20.96 mm across eight intervals versus
    20.32 mm for proposed 2.54 mm header. Pitch assumption cannot establish perpendicular extent. No scale
    accepted.
study_review:
  checked: '2026-12-31'
  option: Single pictured module
  evidence:
  - HESUI GLOBAL Store single DR21A01. No SKU controls or video. G1 orange HUI KE case and 5V text. G2 472
    chip row immediately inside header. G3 S4150746bb92 5V mark, DPDT and nine joints read from GND to NO2.
    D1 to D3 same views. Original conflict retained in photo_alignment.
  - G1 and G2 show upright pins within edge and case inset with visible green margin. No lateral sockets, tabs
    or wires. This supports using the 22.86 by 18 module footprint as a nominal PCB estimate. 14 is overall
    height only. No precision fit or coil claim.
breakout_pcb_width: 22.86
breakout_pcb_height: 18
corner_radius_mm: 0
thickness_mm: 1.6
mounting_holes: []
coordinate_system: Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.
interface:
  kind: mixed
  mask: Green
  orientation: Component face, header along top and orange relay below. Reflect G3 across X.
  numbering: Local positions in physical order.
  row_order: Left to right, NO2 to GND.
  placement: Component face, header along top and orange relay below. Reflect G3 across X.
  mounting_note: No mounting holes visible. G3 solder joints belong to header and relay.
  model_note: Drawing only. Verify footprint, drills and clearance on a sample.
  pinout_note: Estimated positions. Check both poles, pitch, coil and ratings.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_9
    inventory_item: Straight male header
    location_only: true
    location_basis: G3 nine bases. Candidate OOMP pitch only.
    face: front
    pad1_mm:
    - 1.27
    - 1.2
    pitch_mm: 2.54
    marker_mm: 1.35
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
    - 8
    - 9
    signals: *id001
    label_edge: top
  pin_descriptions: *id002
  survey:
  - - Module
    - DR21A01
  - - Relay
    - Single DPDT
  - - Option
    - 5V mark
  - - Pitch
    - Assumed 2.54
study_geometry:
  contact_relief_mm: 0.04
  basis: Approximate component centres and envelopes from the cited views. Heights and contact markers illustrative
    only.
  boxes:
  - - Relay
    - amber
    - 11.5
    - 12.1
    - 0
    - 21.3
    - 10.8
    - 11
  - - R bank
    - charcoal
    - 6.2
    - 4.27
    - 0
    - 10.4
    - 1.7
    - 0.65
  - - Glass
    - amber
    - 18.6
    - 4.3
    - 0
    - 3.4
    - 1.65
    - 1.45
contact_map:
  order: *id001
  basis: G3 mirrored to component view, both COM labels visible. No color coding or continuity assumed.
photo_metrology:
  views:
  - image: G3 800 square
    source: Four fitted PCB-plane edges. Upright header and inset components. Nominal module footprint and
      separate candidate header check. Allow 0.50 mm across span for blurred solder bases.
    face: rear
    option: Single pictured module
    error_px: 4
    points_px:
      J1.1:
      - 619
      - 334
      J1.2:
      - 586
      - 313
      J1.3:
      - 553
      - 294
      J1.4:
      - 518
      - 274
      J1.5:
      - 486
      - 255
      J1.6:
      - 454
      - 238
      J1.7:
      - 421
      - 222
      J1.8:
      - 392
      - 203
      J1.9:
      - 362
      - 186
    plane:
      mm:
      - - 0
        - 0
      - - 22.86
        - 0
      - - 22.86
        - 18
      - - 0
        - 18
      edge_samples_px:
        top:
        - - 380
          - 178
        - - 410
          - 195
        - - 441
          - 213
        - - 476
          - 233
        - - 508
          - 252
        - - 541
          - 271
        - - 575
          - 291
        - - 608
          - 311
        - - 640
          - 330
        right:
        - - 635
          - 337
        - - 609
          - 354
        - - 516
          - 415
        - - 459
          - 451
        - - 420
          - 477
        bottom:
        - - 153
          - 305
        - - 193
          - 331
        - - 225
          - 351
        - - 300
          - 401
        - - 363
          - 442
        - - 404
          - 469
        left:
        - - 157
          - 289
        - - 204
          - 261
        - - 251
          - 233
        - - 290
          - 211
        - - 342
          - 181
      check_span_px:
      - - 362
        - 186
      - - 619
        - 334
      check_span_mm: 20.32
      max_error_mm: 0.5
```
</details>

## Parts

No component survey is available yet.

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. No assembly instructions have been verified.
<!-- oomp:readme:end -->
