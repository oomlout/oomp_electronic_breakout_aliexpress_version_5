<!-- oomp:readme:start -->
# ULN2003 stepper motor driver board · AI notes

Part ID `electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/68062c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress) · BIP39 **gym cousin copper main** · MD5-6 `68062C`

[Exact item](https://www.aliexpress.com/item/1005008557661871.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 20 × 40 mm

[Taxonomy record](../../navigation/electronic/breakout/output/motor/stepper/driver/uln2003/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress`.

## Evidence and checks

Selected 1set image shows a rectangular blue driver board with white motor connector, input header, LEDs and 16-pin IC next to the motor.

**Note** · Seller description illustration marks the driver board 20 mm across the input header and 40 mm along its length. Confirm the bare board and connector overhangs on the actual item.

**Orientation** · Component side up, white P3 socket end at top, IN1 to IN7 left to right along bottom. Right side power row runs from capped pair down to VCC then GND. Same socket edge at top in rear view, mirror X once.

**Registration** · Gallery 5 shows all four bare corners. Gallery 4 has a hidden upper left corner. Use the left via near R2 in the front view (right of the pair on the reverse) as a fourth control with three visible front corners. Hold out the other via near R3 on both faces. The raw reverse prediction is (6.74,11.36) mm against (6.77,11.35) mm observed. A 0.65 mm registration allowance covers roughly four pixels on each face at about 0.08 mm/px. The residual checks alignment locally. It cannot validate seller scale or the hidden corner. Rear reading allowance about 0.93 mm excludes systematic error, lens distortion and uncertainty propagated through the front controls. Never use this for drilling.

**Contacts** · Four distinct rear fillet groups with 7, 7, 5 and 4 joints. Read the weighted centre of each solder base, excluding protruding tips. P3 has five joints between the end bank and paired vias. The side row corresponds to two linked posts and two exposed supply posts. No assertion about socket mating order, termination, link function or common nets. Use observed mean intervals for each row.

**Limits** · Estimates for a position drawing only. Unknown lens and seller tolerances. Check all centres, bores, body clearances and board size on a sample. Square corners and 1.6 mm thickness are illustrative. Material unknown.

Component face, top-left origin in mm, X right and Y down. Bore offsets would use centre origin and Y up.

### Connector study · 2026-12-26 · Color: 1set

- Realpoy Electronic Components Wholesale Store. Selected 1set instead of ULN2003 Board, rechecked after reload. Gallery 1 and 7 show the kit. The motor in 2 and 8 is separate.
- Gallery 3 and 6 show the opposite angle. Gallery 4 and seller panel 2 show ULN2003A, IN1 through IN7, D1 to D4, R1 to R4, P3, GND and VCC. Resistors appear marked 102. The rear in 5 shows all 23 tails.
- Four positions run along the power edge. The cap spans the pair nearest P3. Only the exposed pair has clear power legends. The opposite seven-way row has a partly visible G near one end. Keep local aliases for the whole row.
- Seller panel 2 labels the driver dimensions. The specifications instead contain Step Down Module and Voltage Regulator, inconsistent with the pictured driver. Image panels inspected on screen. Local capture lacks those two panels.

Confirm header and socket mapping, voltage, chip, link state and function, clearances and dimensions on a sample. No electrical test.

### Physical checks

- Confirm the supplied driver revision, actual connector and header pinout, mounting provisions and board dimensions.
- Verify the ULN2003 marking, jumper function and motor connection on a physical board.

Horizontal rows left to right. Side row top to bottom. Component face up. P3 at top and inputs at bottom. Bottom input, top header, motor socket tails, right power and link row. Rear solder centres projected to seller outline and mirrored once.

Component face with socket above the input row. Local electronic_connector_header_2_54_mm_pitch_through_hole_7_pin, electronic_connector_header_2_54_mm_pitch_through_hole_4_pin and electronic_connector_jst_xh_2_5_mm_pitch_through_hole_5_pin_jst_b5b_xh_a have symbols, machine solder footprints and models. The measured photo intervals cannot establish nominal pitch, housing family, mating order, drill sizes or copper. No candidate fitted. Confirm jumper function, power polarity, lead order and driver ratings before connection.

### Seller gallery

- Selected kit image shows a blue driver board and separate motor; only the driver PCB is registered here.
- Board gallery and description illustration show a white motor socket, LEDs, a 16-pin IC and a header labelled IN1 through IN7; no mounting holes are apparent in those views.
- Seller description illustration labels the driver PCB 20 x 40 mm and names ULN2003; a user manual PDF is linked on the item page but has not been reviewed.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
