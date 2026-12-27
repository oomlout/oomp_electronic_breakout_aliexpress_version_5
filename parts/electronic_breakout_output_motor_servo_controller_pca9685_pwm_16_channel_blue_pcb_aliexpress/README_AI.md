<!-- oomp:readme:start -->
# PCA9685 16-channel servo driver, blue PCB · AI notes

Part ID `electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/2f72dd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress) · BIP39 **control notice leisure behind** · MD5-6 `2F72DD`

[Exact item](https://www.aliexpress.com/item/1005010267049791.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 62.18 × 25.17 mm

[Taxonomy record](../../navigation/electronic/breakout/output/motor/servo/controller/pca9685/pwm/16_channel/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress`.

## Evidence and checks

Selected 1 PCS image shows blue PCA9685-marked board with 16 grouped servo headers and a green two-screw terminal.

**Note** · Seller gallery dimension diagram labels 62.18 mm along the servo header bank and 25.17 mm across it. Verify PCB outline and connector overhang on hardware.

**Calibration** · In gallery 5 fit the four straight portions of the rear outline. Start at the rightmost virtual corner and follow the terminal edge down to the left. Reflect X once to put the bent header at left. Seller states 0.1 inch pitch within each servo bank. J4 first to fourth tails span 7.65 mm against 7.62 mm expected. Allow 0.65 mm for two 3 px endpoint readings at about 0.12 mm per pixel. End rows measure 13.04 and 13.11 mm over five intervals against the stated nominal 12.70 mm. Use mean observed spacing within each row. Never extend the pitch across the unequal bank gaps.

**Registration** · Both panels share a photo frame. Match four mounting centres H1 to H4 clockwise from the terminal edge at the header end. Hold out all six contacts at the open end, never the holes used to fit the map. Maximum discrepancy 0.204 mm against a 0.5 mm allowance for centre selection on both images. The check tests local alignment, not absolute dimensions. Estimated reading allowances 1.16 mm rear and 2.08 mm front exclude optical distortion, control fit error and unknown seller tolerances.

**Contacts** · Gallery 4 corroborates the four groups of twelve solder joints, angled header tails and two terminal joints. The other two large joints near the end belong to the capacitor position. The paired front panel resolves six side-by-side split lands at the upper right. Each has two silver areas separated by a darker gap. Use independent E and I labels for edge and inner halves in left to right order. Check actual bit order. The open end row on the front, servo edge rows and outer link halves are within reading uncertainty of the outline. No edge clearance, drill fit or solder bridge dimensions can be certified.

**Mounting** · The four circular apertures have inner horizontal spans around 27 to 28 px in the rear panel, about 3.2 to 3.4 mm. Model 3.3 mm provisionally. The front annular outlines are larger. Use centres rounded to 0.1 mm before origin conversion. Edge margins around 1 mm need measurement. Four short rounded transitions appear within about 2 mm of the edge intersections. Illustrate 2 mm arcs explicitly in the outline. Confirm actual radii, 1.6 mm illustrative thickness and unknown material.

Component face, terminal on top. Contacts from top left in mm with Y down. Bores relative to centre with Y up.

### Connector study · 2026-12-26 · 1 PCS

- HongWeiWei Store. Selected and zoomed 1 PCS and confirmed again after reload. Gallery 1 shows a montage. Gallery 2 and 6 show the single board. Gallery 7 to 9 show quantities 2, 10 and 6.
- Gallery 3 marks 62.18 mm along the servo banks and 25.17 mm across. The projecting right-angle posts are outside these dimensions. Gallery 4 shows rear solder tails. Gallery 5 contains both faces with the same layout.
- Blue board shows HW-170, PCA9685, 16 x 12-bit, POWER, PWM, V+, GND, I2C Address and Open=0/Closed=1. Each end reads GND, OE, SCL, SDA, VCC and V+ from the terminal edge. Servo positions run from 0 at the fitted header end to 15 at the open end.
- Specifications say Drive IC and SMD. Seller panels 1 and 4 repeat the dimension view. Panel 2 gives the address diagram. Panels 3, 5 and 6 show component, reverse and paired views. No manual seen.
- The diagram and text give a 0x40 default, while other text says 0x60 to 0x80. Seller claims 3 to 5 V logic, maximum 6 V servo power, 220 ohm output resistors and reverse protection. Rear text appears to state 3 to 5 V logic, 6 V max V+ and 40 to 1000 Hz. Seller text also mentions 1.6 kHz.

Verify bus address, link order, rating conflicts, polarity, actual parts and isolation on hardware. No internal wiring inferred.

### Physical checks

- Measure PCB outline, hole centres, terminal and capacitor envelope, header heights and plug clearances.
- Verify connector pin order, servo supply distribution, polarity and actual driver marking.
- Confirm address selection and voltage limits on the selected board.

End rows top to bottom. Other rows left to right. Terminal up. Angled header left. Servo banks below. Ends, terminal, four banks in order from signal to ground, then both halves of six address links. Solder locations and open end from rear. Link halves from registered front.

Terminal edge up. Bent header projects left, exposed row on right. Address links above the right two banks. The local electronic_connector_header_2_54_mm_pitch_through_hole_6_pin and electronic_connector_header_2_54_mm_pitch_through_hole_4_pin include straight models and footprints. Neither establishes a bent six-way, open plated row or 3 by 4 multicolour assembly. No matching triple bank found. electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_green_4ucon_technology_19696 has a two-pad footprint and symbol but no installed model. The estimated 3.49 mm terminal spacing cannot establish this part or its drill and clamp orientation. No accepted matches or copper patterns. Confirm IC, address bits, servo numbering, OE polarity, voltage domains, terminal polarity and actual current limits.

### Seller gallery

- Gallery shows blue PCB, four mounting holes, 16 servo connector positions in four groups, input header, green two-screw terminal and electrolytic capacitor.
- Dimensioned gallery photo labels 62.18 by 25.17 mm; verify on the exact PCB.
- Seller describes I2C, 12-bit PWM, separate logic and servo supplies and address selection pads.

### Discrepancies

- Seller gives inconsistent I2C address descriptions; confirm address range and physical address straps.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
