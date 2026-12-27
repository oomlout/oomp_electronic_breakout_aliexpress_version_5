<!-- oomp:readme:start -->
# PM1B purple servo tester

AI-generated CAD images and instructions. Errors possible.

## Summary

Checker option, soldered potentiometer and pins

Listing only. Board dimensions, pin assignments and component matches are still open.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/input/remote_control/servo_tester/purple_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005009566745868.html)

## Details

[oom.lt/8651c0](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_remote_control_servo_tester_purple_pcb_aliexpress) · BIP39 **main mix crime film** · MD5-6 `8651C0` · [OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_input_remote_control_servo_tester_18_mm_width_14_mm_height_purple_pcb_aliexpress)

PCB outline · Size unknown<br>
[Part folder](./) · `electronic_breakout_input_remote_control_servo_tester_purple_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: input
taxonomy_4: remote_control
taxonomy_5: servo_tester
taxonomy_6: purple_pcb
taxonomy_14: aliexpress
webpage_aliexpress: https://www.aliexpress.com/item/1005009566745868.html
title: PM1B purple servo tester
description: Purple PM1B servo tester board with rotary potentiometer and three-pin
  connection.
variant: Checker option, soldered potentiometer and pins
sources:
  listing: https://www.aliexpress.com/item/1005009566745868.html
listing_review:
  checked: '2026-12-23'
  store: MI YU KOUNG Store
  selected_variant: checker
  source: Exact AliExpress listing in visible in-app browser.
  observations:
  - Seller distinguishes checker (servo tester with soldered potentiometer and pins)
    from resolver/converter without potentiometer.
  - Seller title claims 4.5–26 V operation, unverified.
  conflicts:
  - Default resolver is a distinct variant from the named servo tester.
  item: '1005009566745868'
open_questions:
- Measure the checker PCB, mounting holes, potentiometer and header; identify three
  physical signals and confirm voltage range.
part_number_aliexpress: '1005009566745868'
identity_evidence: Seller identifies PM1B servo tester; checker option photograph
  shows purple board with a fitted rotary potentiometer and pins.
recovery_attempts:
  - checked: '2026-12-23'
    option: checker
    images: 'Exact configured listing selected checker and reverse gallery photographs.'
    observations: 'Checker is the fitted-knob version, distinct from the default resolver. It has a three-contact side header and small purple PCB; the rear reveals component soldering but no measured board or contact scale.'
    limits: 'Oblique views and potentiometer body hide bare edge and exact centres; the three physical signals and claimed operating range are not fully established.'
    needed: 'Measured checker PCB, hole and header centres, knob and potentiometer envelope, physical pin map and verified supply range.'
study_review:
  checked: '2026-12-27'
  option: checker
  evidence: >-
    MI YU KOUNG Store 1005009566745868. Changed resolver to checker
    and confirmed selection. Gallery 1 comparison shows PM1B on purple
    board, minus plus S below knob from left. Gallery 2 repeated in
    selected 7 has one yellow bent three-pin row and a metal-bodied
    control with black and yellow knob. Gallery 3 fitted underside shows
    PM1B, D1, OUT, S, minus, 202 and 100 markings, eight-lead IC, three
    header joints, three control joints, two tabs, two open bores and
    two small vias by IC. Gallery 4 repeated in 6 and opposite face 5
    show bare converter with four extra edge contacts absent in 3.
    Description distinguishes soldered tester from converter. Generic
    type 123 and universal PDF label supply no dimensions. Title claims
    4.5 to 26 V and two pulse widths. Unverified.
  uncertainty: >-
    No unobstructed second face of this revision for bore or scale
    confirmation. Header pitch and polarity, potentiometer clearance,
    mounting and ratings require physical checks.
observed_interface:
  orientation: Knob up, pins toward viewer at lower edge, PM1B at lower left.
  labels: ['-', '+', S]
  descriptions: [Probable return, Probable supply, Probable pulse output]
  note: Opposite three joints are fitted control leads. Verify signals before use.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005009566745868.html
  option: checker
  question: Is there a scaled checker face exposing both bores and the whole header?
  sources:
  - url: https://store.roboticsbd.com/electronics-module/4491-pm1b-servo-tester-high-voltage-pwm-fan-controller-45v26v-robotics-bangladesh.html
    status: candidate
    match: PM1B high voltage knob version with bent three-pin description.
    finding: No dimensioned PCB. Ratings repeated without confirmation of revision.
    use: No transfer.
  - url: https://makerhub.my/shop/actuator/pm1b-pwm-generator-module-signal-generator-pulse-width-modulation-frequency-adjustable-control-board/
    status: candidate
    match: PM1B with matching rear IC, via pair, bores and yellow header. WINGXIN text.
    finding: Front partly hidden by metal case and strip. No visible common via or header bases. Store dimensions 5 by 5 by 3 cm lack PCB endpoints.
    use: Confirms layout family only. Reject scale.
  next_check: Obtain a perpendicular rear against a ruler, or measure PCB, holes and fitted row.
photo_alignment:
  rejected_test: >-
    Diagnostic single-face ring fit assuming OOMP
    electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin
    at 2.54 mm. Local long variant also has 3 pads on same grid.
    Neither reach nor pitch established. A 2 mm part rescales by 2/2.54.
    Before reflection the row gaps project to 2.53 and 2.55 mm and
    control span about 5.11 mm. Conditional size 13.38 by 17.17 mm
    with reading allowances 1.65 and 10.00 mm. Second bore radius
    1.07 versus 1.06 mm to edge, so web unresolved. No opposite
    checker view exposes all three centres, bores and via. Cannot
    use the different bare revision to complete a two-face test.
  rear:
    image: Gallery 3 fitted checker 960 square
    source: Solder bases of fitted right-angle pins. Rotate clockwise then reflect X.
    option: checker
    face: rear
    error_px: 3
    axis: x
    pitch_points: [J1.1,J1.2,J1.3]
    edge_samples_px:
      top: [[280,446],[278,555],[275,703]]
      right: [[301,431],[481,395],[705,345]]
      bottom: [[731,362],[726,493],[720,613]]
      left: [[293,722],[487,681],[704,637]]
    ring_aspect:
      fit: H1
      check: H2
      via: V1
      rims_px:
        H1: [[285,458],[295,442],[314,434],[334,437],[341,453],[333,472],[313,482],[294,479]]
        H2: [[281,696],[290,682],[309,673],[328,677],[335,691],[326,709],[306,719],[288,716]]
    points_px:
      J1.1: [695,443]
      J1.2: [691,499]
      J1.3: [687,555]
      H1: [313,458]
      H2: [308,696]
      V1: [557,612]
      Pot1: [310,526]
      Pot2: [307,582]
      Pot3: [305,637]
specimen_requirements:
  dimensions: [knob_diameter, above_pcb, below_pcb, pin_reach]
  contacts: [J1.1, J1.2, J1.3]
  bores: 2
  form: kicad_agents/specimens/pm1b.yaml
  orientation: Knob up with pins along bottom. Number left to right from knob side.
  capture: >-
    Check the actual checker against gallery and option Sf27fc69ae94a4b958485a43d3fe14f52B.
    Measure width, height, thickness, two bore centres and diameters,
    three solder centres, potentiometer and knob envelope above the PCB,
    rear component depth and bent pin reach. Read each legend before assigning nets.
    Include an orthogonal photo with in-plane scale. Do not populate from the rejected ring fit.
```
</details>

## Parts

No component survey is available yet.

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. No assembly instructions have been verified.
<!-- oomp:readme:end -->
