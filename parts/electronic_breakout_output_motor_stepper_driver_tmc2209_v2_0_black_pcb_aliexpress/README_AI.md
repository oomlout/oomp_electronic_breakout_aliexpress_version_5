<!-- oomp:readme:start -->
# TMC2209 V2.0 stepper motor driver carrier · AI notes

Part ID `electronic_breakout_output_motor_stepper_driver_tmc2209_v2_0_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/e8ac09](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_stepper_driver_tmc2209_v2_0_black_pcb_aliexpress) · BIP39 **trim gate lazy exhibit** · MD5-6 `E8AC09`

[Exact item](https://www.aliexpress.com/item/1005010646278731.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_stepper_driver_tmc2209_v2_0_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_stepper_driver_tmc2209_v2_0_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.2 × 19.8 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/output/motor/stepper/driver/tmc2209/v2_0/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_stepper_driver_tmc2209_v2_0_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_stepper_driver_tmc2209_v2_0_black_pcb_aliexpress`.

## Evidence and checks

Seller option and title identify TMC2209 V2.0; selected image shows black carrier, two rows of pins and blue heatsink. Chip marking is not readable.

**Scale** · V2.0 only. Description panel 2 shows the unobscured laminate around the rear solder joints. Assume seven 2.54 mm steps over 260 px for J1. Bare 222 by 290 px yields 15.18 by 19.83 mm, rounded to 15.2 by 19.8. Black strip also spans 260 px. In the larger TwoTrees image, seven steps span 690 px, giving 15.23 by 19.84 mm. Row separation 12.82 and 12.81 mm respectively. Keep 12.8 mm. Neither image verifies pitch. A 2 mm pitch rescales lengths by 2/2.54. Reading errors about 0.52 by 0.59 mm exclude systematic scale error. Assume a 1.6 mm rectangular carrier for display. Verify actual thickness, substrate, edge margins, corner finish and tolerances. No mounting pattern seen.

**Registration** · Orient the TMC2209 chip face with pink strip left and auxiliary triangle below. Gallery 3 requires 180 degrees, the upper panel 2 inset one X reflection. The asymmetric triangle is near EN. DIR and VM have the square rear joints. The previous alignment used the opposite top edge. Inspecting the solder face avoids scaling from plastic and pin tips. Use the two rear views as consistency checks only, not two independent measurements.

**Contacts** · Three open positions immediately beside RP1. Unlabelled auxiliary holes A1 to A3 in increasing X. The middle sits above the outer pair. Outer annuli appear about 60 px across in the 1000 px photo, about 1.5 mm. Unknown plating, drill, net and jumper function. Use location circles only. J6 THM marks the rear thermal area for inspection before fitting the sink. The panel 2 rectangle spans about &#91;480,166,620,311&#93; px. TwoTrees rear about &#91;300,855,687,1227&#93; px before rotation. Approximate rectangular envelope 9.6 by 9.9 mm. Omit notches, internal vias and any electrical connection. This area is not a header or a verified ground terminal.

**Clearances** · RP1 near the VM end is visible against the lower edge. On panel 2 the adjustment centre is about &#91;511,364&#93; px, approximately &#91;10.3,18.3&#93; mm from the chip-face upper left. Verify tool access. Keep the finned blue sink, adhesive thickness, exposed tab, driver clearance, mating depth and overhang unmodelled until measured.

Chip face. Millimetres from upper left, positive right and down.

### Connector study · 2026-12-27 · TMC2209 V2.0 Module

- Aitver Electronics Store item 1005010646278731. Changed default to V2.0, verified after checking all seven entries and both description images.
- Gallery 1 comparison, 2 and 6 yellow, 3 and 7 V2.0 chip and pink row, 4 yellow with sink, 5 pink with sink. Chip code not independently verified.
- Description panel 1 other version, 2 V2.0 trimmer side pin map plus chip face and sink views. V2.0 top-down on rear left GND VIO M2B M2A M1A M1B GND VM. Rear right DIR STEP CLK USART PDN MS2 MS1 EN.
- No metric drawing or manual. Specifications give -30+50 without test conditions. Seller mentions UART and STEP-DIR jumpers. No actual strap setting inferred.
- Bare rear edges and 16 joints support provisional scale. Keep three auxiliary positions and the rear heat area separate.

Check pitch, drills, strip orientation, three unknown holes, sink clearance, current settings and voltage limits.

### Physical checks

- Verify physical board dimensions, pin order, strap settings, underside pads, heatsink fit and driver chip marking before CAD or electrical use.

Down left then right, three holes by X, then rear heat area. Chip side. Pink row left, auxiliary holes below. Pink strip, black strip, A1 to A3, rear heat area. THM viewed through front. RP1 behind lower right.

Chip facing viewer, pink strip at left, trimmer behind lower right. Local eight-pin straight and long headers have the assumed grid. Bent versions disagree with the observed normal posts. No verified pin length, housing depth, pad or drill. Keep each fitted strip separate. RP1 and sink package unknown. Confirm chip, oscillator, strap positions, UART, auxiliary routing, thermal isolation and supply limits.

### Seller gallery

- Selected V2.0 photo has black PCB, pink header insulator on one edge and blue finned heatsink.
- Seller describes UART and STEP-DIR jumper design; layout and fitted settings require verification.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
