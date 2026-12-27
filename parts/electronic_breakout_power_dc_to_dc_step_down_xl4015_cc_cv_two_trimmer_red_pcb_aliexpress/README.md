<!-- oomp:readme:start -->
# XL4015 adjustable CC/CV buck converter

AI-generated CAD images and instructions. Errors possible.

## Summary

XL4015 Red 2PCS option, two trimmers

Six drawing positions and estimated envelopes. No verified drill, copper or wiring.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/power/dc_to_dc/step_down/xl4015/cc_cv/two_trimmer/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005008646958482.html)

## Details

[oom.lt/add5ae](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress) · BIP39 **punch pulp pair ridge** · MD5-6 `ADD5AE`

PCB outline · 52 × 26.5 mm<br>
[Part folder](./) · `electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: power
taxonomy_4: dc_to_dc
taxonomy_5: step_down
taxonomy_6: xl4015
taxonomy_7: cc_cv
taxonomy_8: two_trimmer
taxonomy_9: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 85
webpage_aliexpress: https://www.aliexpress.com/item/1005008646958482.html
part_number_aliexpress: '1005008646958482'
sources:
  listing: https://www.aliexpress.com/item/1005008646958482.html
title: XL4015 adjustable CC/CV buck converter
description: Red step-down converter with separate current and voltage adjustments.
variant: XL4015 Red 2PCS option, two trimmers
identity_evidence: Seller title identifies XL4015 CC/CV board; selected red option
  image shows two blue trimmers and terminal blocks at opposite ends.
listing_review:
  checked: '2026-12-22'
  item: '1005008646958482'
  store: AITEXM ROBOT Choice Store
  selected_variant: XL4015 Red 2PCS
  source: Exact AliExpress listing in visible in-app browser and selected option image.
  observations:
  - Red board has two adjustment trimmers, a toroidal inductor and two screw terminals
    at opposite short ends.
  - Seller describes 5 A; thermal and charging limits require confirmation.
  conflicts:
  - On 2026-12-26 description panel 3 gave 61.7 x 26.2 x 15 mm without distinguishing the assembled envelope from the PCB. Keep gallery 4's red board drawing (52 x 26.5 mm) as the provisional PCB reference.
  - Description panel 3 claims 6–38 V input and 1.25–36 V output. Panel 4 labels the input 4–38 V and shows 35 V capacitors. No validated ratings or safe operating limits.
  - A buyer of the red option reports delivered capacitors and diode differed from
    the listing photos; component substitution and ratings require specimen verification.
open_questions:
- Verify trimmer functions, chip marking, terminal polarity, board dimensions, mounting
  holes and safe electrical limits.
breakout_pcb_width: 52
breakout_pcb_height: 26.5
initial_geometry_note: 'Exact listing red-board dimension image labels 52 x 26.5 mm; verify on a specimen. Terminal bodies overhang and hide PCB joints.'
recovery_attempts:
  - checked: '2026-12-26'
    option: XL4015 Red 2PCS
    images: Exact listing gallery 4 red plan, gallery 5 selected red pair, description panels 3 and 4. Gallery 3 and 6 show the black alternative.
    observations: >-
      Panel 4 shows HW-083 with the inductor below two trimmers. Left terminal top to bottom is IN+ then IN-.
      The lower right terminal is OUT- and the upper is labelled with the output voltage only.
      The left trimmer is marked for current and the right for voltage.
    limits: Seller annotations only. No underside or exposed terminal joint centres. Extra holes remain unresolved. Verify assembly, polarity, dimensions and limits on the actual board.
  - checked: '2026-12-23'
    option: XL4015 Red 2PCS
    images: 'Exact configured listing enlarged red-board dimensioned gallery image.'
    observations: 'Seller labels 52 x 26.5 mm for the red PCB; front shows four corner bores, two small additional holes near one terminal, and two two-position fitted terminals. Terminal bodies obscure their solder centres; a red-option buyer reports component substitutions.'
    limits: 'A preliminary photo_measure worksheet build/xl4015_preliminary_fit.yaml agrees in aspect and estimates corner bores, but has no independent reference check and cannot expose four terminal joint centres or identify the extra holes. Estimates are not accepted geometry.'
    needed: 'Measured bare board and all four terminal joint centres and polarities, bore diameters and extra-hole functions; verify actual supplied component assembly.'
study_review:
  checked: '2026-12-27'
  option: XL4015 Red 2PCS
  evidence: >-
    AITEXM ROBOT Choice Store 1005008646958482. Selected red two-pack,
    verified position 7. Gallery 1 and 2 show both variants. 3, 6, 8
    black excluded. 4 red dimensions, 5 and 7 red pair with 470 35V,
    SS56, two blue trimmers, offset terminals and upright winding.
    Expanded description panels 1 and 2 seller usage claims, 3 parameters,
    4 HW-083 diagram with flat winding, 5 and 6 chip sheets and 7 comparison.
    No primary underside or manual. Red assembly varies even within listing.
    Left terminal IN+ above IN-, right lower OUT-. Upper right voltage callout
    on front and OUT+ on both matched reverse views. Check actual polarity.
  uncertainty: >-
    Verify rear against sample. Trimmer assignments conflict. Check shunt,
    chip, indicator functions, capacitor voltage and polarity, thermal limits
    and insulation. No current, charging or safety rating validated.
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005008646958482.html
  option: XL4015 Red 2PCS
  question: Where are the terminal joints and two smaller openings relative to the four corner holes?
  sources:
  - url: https://othoba.com/xl4015-5a-dc-dc-cc-cv-lithium-battery-step-down-charging-board-led-power-converter-charger-step-down-modulered-toolbox-bangladesh-852141
    status: matched
    match: >-
      Red two-trimmer carrier, image 2056956. Four square corner lands,
      square then round auxiliary pair, adjacent two vias by input IC,
      diagonal terminals, three LED locations and vertical pair of inductor
      joints. Same 470 35V marking, toroid laid flat like panel 4.
    finding: >-
      Rear IN+ then IN- and OUT+ then OUT- after reflection. R050 at
      output edge. Seller size 52 x 26.5 x 14 mm. Lower photo used for
      four joint estimates. Smaller input pair has no clear legend.
    use: Terminal order and projected centres only. No transfer of shunt, height, winding orientation or rating.
  - url: https://make.net.za/product/dc-dc-buck-converter-xl4015-type2/
    status: matched
    match: >-
      Make Electronics 8ME0424 C has same red laminate, offset blocks,
      plated pair, adjacent vias, four corners, two trimmer triplets and
      vertically separated winding joints. R050 on rear. Front A has flat winding.
    finding: >-
      Both polarity pairs legible. Approximate 51 x 27 size differs.
      Independent perspective check agrees to 0.29 mm on terminal centres.
    use: Check order and landmarks only. Preserve primary dimensions.
  - url: https://www.mikroelectron.com/product/buck-converter-step-down-xl4015-red-5a-dc-dc-lithium-charger
    status: conflict
    match: Red version with upright winding but 220 50V capacitors and different rear inductor lands.
    finding: Annotated picture places voltage on left and current on right, opposite to primary panel 4.
    use: Do not transfer controls, component values or rear geometry.
  - url: https://powershell.one/doneland_test/components/power/dc-dc-converters/xl4015/
    status: conflict
    match: Black Tenstar alternative. Different input corner and via pattern.
    finding: Rear shows terminals but lacks auxiliary pair.
    use: Exclude.
  next_check: Confirm red PCB revision, two auxiliary connections and terminal pitch. Check control functions on sample.
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 2.2
mounting_holes: [[-24.16,11.47],[23.97,11.53],[-24.09,-11.34],[24.03,-11.28]]
coordinate_system: Components up with trimmers above inductor. X right and Y down from top left in mm. Hole offsets X right and Y up from centre.
geometry_evidence:
  scale: >-
    Red gallery 4 bare rectangle, not blue housings. Arrow ends at
    x79 to 925 and y310 to 741. Aspect 1.963 vs 1.962. Ignore 61.7 x
    26.2 x 15 from panel 3. At 61.7 mm the far terminal would shift 9 mm.
    Assumed square corners and 1.6 mm stock. Material and tolerances unknown.
  holes: >-
    Use only front centres. White openings about 36 px across under square
    rings giving 2.2 mm nominal. Top webs about 0.62 to 0.68 mm. Very little
    space for heads beside terminal plastic and capacitors. Check screw
    access, fastener insulation, diameter and board edge before fit.
  check: >-
    Rear planes use bare corners, reflected once. Hold out front upper bore
    span 48.13 mm with 1.1 mm screen for two readings at 3 to 4 px per
    end plus front allowance. Othoba gives 48.71 mm, Make about 48.42.
    Othoba square and round ends agree within 0.08 mm with primary,
    neighbouring V1 and V2 within 0.1 mm, winding L1 and L2 within 0.43.
    Labels L1 and L2 here identify two ends of one inductor. No independent
    metric calibration. Reading allowances 0.38 mm front and up to 2.08 mm
    rear include registration error but exclude manufacturing tolerance.
    All corner webs and J3 edge offsets are within the rear reading error.
    Use front centres for these six points. Verify edge clearances.
  joints: >-
    Use Othoba upper and lower solder joints down each side with x from
    first. Make crosses both pairs independently. Front screw heads at
    [110,401],[110,486],[848,545],[848,630] px follow this order but
    are above the board plane and offset. Never calibrate from the screws.
    J3 adjacent openings have a square and a round surround and separate
    rear lands. Unidentified connections, not mounting holes.
photo_metrology:
  views:
  - image: Primary gallery 4 front, 1000 x 1000
    option: XL4015 Red 2PCS
    source: 52 and 26.5 mm arrows at bare board edges. Use the red board only. Input at left.
    face: front
    straight_on: true
    size_mm: [52,26.5]
    bounds_px: [79,310,925,741]
    error_px: 3
    points_px:
      H1: [109,339]
      H2: [892,338]
      H3: [110,710]
      H4: [893,709]
      J3.1: [172,334]
      J3.2: [216,334]
      V1: [231,374]
      V2: [251,374]
      L1: [528,557]
      L2: [532,714]
    rows:
      J3: {axis: x, points: [J3.1,J3.2]}
  - image: Othoba 2056956 lower rear, 1000 x 1000
    option: XL4015 Red 2PCS
    source: Supplementary red rear. Use primary dimensions, hold out top bore spacing. Input at right before reflection.
    face: rear
    error_px: 4
    plane:
      px: [[260,714],[777,309],[979,571],[465,973]]
      mm: [[0,0],[52,0],[52,26.5],[0,26.5]]
      check_span_px: [[289,721],[774,343]]
      check_span_mm: 48.13
      max_error_mm: 1.1
    bounds_px: [[260,714],[777,309],[979,571],[465,973]]
    points_px:
      H1: [774,343]
      H2: [289,721]
      H3: [949,567]
      H4: [466,943]
      J1.1: [795,396]
      J1.2: [834,447]
      J2.1: [412,830]
      J2.2: [452,881]
      J3.1: [731,369]
      J3.2: [705,390]
      V1: [714,422]
      V2: [702,431]
      L1: [619,679]
      L2: [691,770]
      SHUNT: [528,887]
    rows:
      J1: {axis: y, points: [J1.1,J1.2]}
      J2: {axis: y, points: [J2.1,J2.2]}
      J3: {axis: x, points: [J3.1,J3.2]}
  - image: Make Electronics 8ME0424 C rear, 800 x 800
    option: XL4015 Red 2PCS
    source: Supplementary red rear. Top edge from rightmost to bottom corner. Check top bore separation. Use joint bases.
    face: rear
    error_px: 3
    plane:
      px: [[660,314],[296,564],[145,412],[501,195]]
      mm: [[0,0],[52,0],[52,26.5],[0,26.5]]
      check_span_px: [[639,314],[299,543]]
      check_span_mm: 48.13
      max_error_mm: 1.1
    bounds_px: [[660,314],[296,564],[145,412],[501,195]]
    points_px:
      H1: [299,543]
      H2: [639,314]
      H3: [166,413]
      H4: [497,208]
      J1.1: [283,511]
      J1.2: [253,481]
      J2.1: [544,262]
      J2.2: [514,238]
      J3.1: [332,525]
      J3.2: [351,511]
      V1: [344,492]
      V2: [353,485]
      L1: [407,344]
      L2: [353,300]
    rows:
      J1: {axis: y, points: [J1.1,J1.2]}
      J2: {axis: y, points: [J2.1,J2.2]}
      J3: {axis: x, points: [J3.1,J3.2]}
electronics:
  function: Adjustable step-down module. Verify controls and limits before use.
  placement_assumption: Input wires enter from left and output from right. Terminal solder joints on reverse.
  matching_notes: >-
    OOMP 5 mm blue terminal candidate has symbol, footprint and STEP.
    Two rear views suggest spans about 5.14 and 5.21 mm or 5.15 and 5.26 mm.
    Cannot distinguish 5 from 5.08 or establish wire entry offset, pins,
    slot, pad or drill. J3 spans 2.70 on front and 2.64 on first rear.
    No mating strip shown. No accepted footprint.
  unknowns: Auxiliary function, terminal and trimmer variants, input and output limits, thermal performance and shunt.
components:
- {item: Screw blocks, quantity: 2, marking: Two ways each, status: unmatched}
- {item: Block candidate, marking: 5 mm pitch only, status: candidate, oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_blue_4ucon_technology_19866}
- {item: Auxiliary pair, marking: Square then round, status: unmatched}
- {item: Converter, marking: XL4015 seller claim, status: unmatched}
- {item: Capacitors, quantity: 2, marking: 470 35V, status: unmatched}
- {item: Trimmers, quantity: 2, marking: Blue top adjust, status: unmatched}
- {item: Toroid, marking: Upright winding, status: unmatched}
- {item: Diode, marking: SS56, status: unmatched}
- {item: Indicators, quantity: 3, marking: One top and two below, status: unmatched}
- {item: Control parts, marking: Eight leads and small IC, status: unmatched}
- {item: Possible rear shunt, marking: R050 on comparisons, status: unmatched}
interface:
  kind: mixed
  mask: Red
  orientation: Trimmers up. Input left. Rear joints projected.
  numbering: Input down then output down, auxiliary pair to right.
  row_order: Upper to lower on both blocks. Square then round on J3.
  placement: Both terminals face out. J3 above input block.
  mounting_note: Four estimated bores. Check webs and screw head room.
  model_note: Six drawing positions and estimated envelopes. No verified drill, copper or wiring.
  pinout_note: Rear estimates. Check polarity, J3, trimmers and limits on sample. No copper or contact drills.
  survey:
  - [Input, IN+ above IN-.]
  - [Output, Verify OUT+ and OUT-.]
  - [Extra pair, Both functions unknown.]
  - [Controls, Conflicting assignments.]
  pin_names: {IN_P: 'IN+', IN_N: 'IN-', OUT_P: 'OUT+', OUT_N: 'OUT-'}
  pin_descriptions:
    IN_P: Positive input mark.
    IN_N: Negative input mark.
    OUT_P: Positive on comparison rear.
    OUT_N: Negative output mark.
    A1: Square land. Unknown.
    A2: Round land. Unknown.
  connectors:
  - {ref: J1, family: contact_row, id: study_contact_row_2, inventory_item: Screw blocks, location_only: true, face: rear, location_basis: Matched red rear views. Input solder joints., pad1_mm: [3.08,6.34], pitch_mm: 5.14, marker_mm: 1.3, angle: 0, direction: 1, pads: [1,2], signals: [IN_P,IN_N], label_edge: left}
  - {ref: J2, family: contact_row, id: study_contact_row_2, inventory_item: Screw blocks, location_only: true, face: rear, location_basis: Matched red rear views. Output solder joints., pad1_mm: [48.24,14.8], pitch_mm: 5.21, marker_mm: 1.3, angle: 0, direction: 1, pads: [1,2], signals: [OUT_P,OUT_N], label_edge: right}
  - {ref: J3, family: contact_row, id: study_contact_row_2, inventory_item: Auxiliary pair, location_only: true, face: front, location_basis: Primary red photo. Two unassigned metal surrounds., pad1_mm: [5.72,1.48], pitch_mm: 2.7, marker_mm: 1, angle: 90, direction: 1, pads: [1,2], signals: [A1,A2], label_edge: top}
study_geometry:
  basis: >-
    Primary gallery 4 approximate component envelopes. Heights assumed
    for illustration. Winding shown edge-on as box. No legs, terminal
    screws, actual wire openings, passives or rear shunt. Check clearance
    at all four corners and terminal overhang. Marker diameters and thin
    relief illustrative only.
  contact_relief_mm: 0.05
  boxes:
  - [Input, blue, 3.1, 8.42, 0, 8.6, 10.7, 10.5]
  - [Output, blue, 47.1, 17.12, 0, 8.4, 10.6, 10.5]
  - [Buck, charcoal, 18.9, 8.55, 0, 10, 10.2, 4.5]
  - [TrimA, blue, 28.33, 4.45, 0, 4.9, 10.2, 10]
  - [TrimB, blue, 33.78, 4.45, 0, 4.9, 10.2, 10]
  - [Winding, amber, 27.86, 21.21, 0, 15, 6.9, 13]
  - [Diode, charcoal, 17.7, 20.76, 0, 4.5, 6.6, 2.4]
  - [Control, charcoal, 37.1, 19.58, 0, 3.2, 4.9, 1.7]
  cylinders:
  - [Cin, silver, 8.36, 20.3, 0, 5.15, 10]
  - [Cout, silver, 42.3, 5.36, 0, 5.1, 10]
  - [AdjustA, yellow, 26.94, 7.98, 10, 1.12, 1.1]
  - [AdjustB, yellow, 32.47, 8.03, 10, 1.12, 1.1]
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
| Screw blocks · Two ways each | unmatched |
| [Block candidate · 5 mm pitch only](https://oom.lt/electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_blue_4ucon_technology_19866) | Candidate — unverified |
| Auxiliary pair · Square then round | unmatched |
| Converter · XL4015 seller claim | unmatched |
| Capacitors · 470 35V | unmatched |
| Trimmers · Blue top adjust | unmatched |
| Toroid · Upright winding | unmatched |
| Diode · SS56 | unmatched |
| Indicators · One top and two below | unmatched |
| Control parts · Eight leads and small IC | unmatched |
| Possible rear shunt · R050 on comparisons | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
