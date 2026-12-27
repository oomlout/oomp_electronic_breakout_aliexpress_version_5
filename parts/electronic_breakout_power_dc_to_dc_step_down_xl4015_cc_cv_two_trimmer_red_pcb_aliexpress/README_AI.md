<!-- oomp:readme:start -->
# XL4015 adjustable CC/CV buck converter · AI notes

Part ID `electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/add5ae](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress) · BIP39 **punch pulp pair ridge** · MD5-6 `ADD5AE`

[Exact item](https://www.aliexpress.com/item/1005008646958482.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 52 × 26.5 mm

[Taxonomy record](../../navigation/electronic/breakout/power/dc_to_dc/step_down/xl4015/cc_cv/two_trimmer/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress`.

## Evidence and checks

Seller title identifies XL4015 CC/CV board; selected red option image shows two blue trimmers and terminal blocks at opposite ends.

**Scale** · Red gallery 4 bare rectangle, not blue housings. Arrow ends at x79 to 925 and y310 to 741. Aspect 1.963 vs 1.962. Ignore 61.7 x 26.2 x 15 from panel 3. At 61.7 mm the far terminal would shift 9 mm. Assumed square corners and 1.6 mm stock. Material and tolerances unknown.

**Holes** · Use only front centres. White openings about 36 px across under square rings giving 2.2 mm nominal. Top webs about 0.62 to 0.68 mm. Very little space for heads beside terminal plastic and capacitors. Check screw access, fastener insulation, diameter and board edge before fit.

**Check** · Rear planes use bare corners, reflected once. Hold out front upper bore span 48.13 mm with 1.1 mm screen for two readings at 3 to 4 px per end plus front allowance. Othoba gives 48.71 mm, Make about 48.42. Othoba square and round ends agree within 0.08 mm with primary, neighbouring V1 and V2 within 0.1 mm, winding L1 and L2 within 0.43. Labels L1 and L2 here identify two ends of one inductor. No independent metric calibration. Reading allowances 0.38 mm front and up to 2.08 mm rear include registration error but exclude manufacturing tolerance. All corner webs and J3 edge offsets are within the rear reading error. Use front centres for these six points. Verify edge clearances.

**Joints** · Use Othoba upper and lower solder joints down each side with x from first. Make crosses both pairs independently. Front screw heads at &#91;110,401&#93;,&#91;110,486&#93;,&#91;848,545&#93;,&#91;848,630&#93; px follow this order but are above the board plane and offset. Never calibrate from the screws. J3 adjacent openings have a square and a round surround and separate rear lands. Unidentified connections, not mounting holes.

Components up with trimmers above inductor. X right and Y down from top left in mm. Hole offsets X right and Y up from centre.

### Connector study · 2026-12-27 · XL4015 Red 2PCS

AITEXM ROBOT Choice Store 1005008646958482. Selected red two-pack, verified position 7. Gallery 1 and 2 show both variants. 3, 6, 8 black excluded. 4 red dimensions, 5 and 7 red pair with 470 35V, SS56, two blue trimmers, offset terminals and upright winding. Expanded description panels 1 and 2 seller usage claims, 3 parameters, 4 HW-083 diagram with flat winding, 5 and 6 chip sheets and 7 comparison. No primary underside or manual. Red assembly varies even within listing. Left terminal IN+ above IN-, right lower OUT-. Upper right voltage callout on front and OUT+ on both matched reverse views. Check actual polarity.

Verify rear against sample. Trimmer assignments conflict. Check shunt, chip, indicator functions, capacitor voltage and polarity, thermal limits and insulation. No current, charging or safety rating validated.

### Physical checks

- Verify trimmer functions, chip marking, terminal polarity, board dimensions, mounting holes and safe electrical limits.

Input down then output down, auxiliary pair to right. Trimmers up. Input left. Rear joints projected. Upper to lower on both blocks. Square then round on J3. Both terminals face out. J3 above input block.

Input wires enter from left and output from right. Terminal solder joints on reverse. OOMP 5 mm blue terminal candidate has symbol, footprint and STEP. Two rear views suggest spans about 5.14 and 5.21 mm or 5.15 and 5.26 mm. Cannot distinguish 5 from 5.08 or establish wire entry offset, pins, slot, pad or drill. J3 spans 2.70 on front and 2.64 on first rear. No mating strip shown. No accepted footprint. Auxiliary function, terminal and trimmer variants, input and output limits, thermal performance and shunt.

### Seller gallery

- Red board has two adjustment trimmers, a toroidal inductor and two screw terminals at opposite short ends.
- Seller describes 5 A; thermal and charging limits require confirmation.

### Discrepancies

- On 2026-12-26 description panel 3 gave 61.7 x 26.2 x 15 mm without distinguishing the assembled envelope from the PCB. Keep gallery 4&#x27;s red board drawing (52 x 26.5 mm) as the provisional PCB reference.
- Description panel 3 claims 6–38 V input and 1.25–36 V output. Panel 4 labels the input 4–38 V and shows 35 V capacitors. No validated ratings or safe operating limits.
- A buyer of the red option reports delivered capacitors and diode differed from the listing photos; component substitution and ratings require specimen verification.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
