<!-- oomp:readme:start -->
# A4988 StepStick stepper driver carrier · AI notes

Part ID `electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/9ce8b3](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress) · BIP39 **ostrich easily test wall** · MD5-6 `9CE8B3`

[Exact item](https://www.aliexpress.com/item/1005003985501966.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.0 × 19.8 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/output/motor/stepper/driver/a4988/stepstick/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress`.

## Evidence and checks

Seller offers red and green variants; selected A4988 Red option shows red plug-in carriers and separate silver heatsinks.

**Reference** · NZ top photo displayed in the 655 by 720 browser crop with EN at top left. At seven assumed 2.54 mm steps in 363 px, 306 by 404 px implies 14.99 by 19.79 mm. Other row also spans 363 px. Row separation about 264 px or 12.9 mm. Archived 144 px copy has about 104 px between first and last joints, and 88 by 116 px outline. These observations are not independent.

**Transfer** · Panel 6 in original 1000 by 1000 coordinates. Map four bare edge fits onto unrounded provisional rectangle. Reserve all sixteen observed joints. Limit 0.50 mm from +/-4 px at 0.049 mm/px plus +/-3 px near 0.08 mm/px and edge reading. Largest difference about 0.48 mm at EN. Upper left solder centre projected at &#91;1.38,0.82&#93;, lower left &#91;1.26,18.67&#93;, upper right &#91;14.01,0.92&#93;, lower right &#91;14.09,18.80&#93;. Use rounded primary row positions, not reference board offsets. No sample or tolerance data. The 1.91 mm horizontal reading error exceeds the edge distance on both rows. The 2.02 mm vertical error also exceeds the end margins at positions 1 and 8 on each side. Verify all sixteen centres.

**Check** · Independent of the bare edge fit, map four end joints in panel 6 to the assumed 17.78 by 12.91 mm header rectangle. Projected intermediate centres deviate under 0.2 mm. Approximate outer corners in local clockwise order &#91;&#91;344,644&#93;,&#91;211,514&#93;,&#91;409,347&#93;,&#91;546,470&#93;&#93; give widths around 15.16 and 14.89 mm, sides 19.6 to 20.0 mm. Shares assumed grid. No fit claim.

**Limits** · Thickness 1.6 mm and square corners illustrative. Check material, radius, laminate edge, drills, pin length, socket clearance, heat flow and all component heights. No confirmed mounting holes. Do not use thermal vias as mechanical holes.

Component face, trimmer down. Millimetres from upper left, +X right and +Y down.

### Connector study · 2026-12-27 · A4988 Red

- Power Adapter Specialty Store 1005003985501966. Changed green default to A4988 Red. Seven gallery positions including repeated video cover and nine description panels. Linked PDF describes heat shrink tubing and is unrelated.
- Gallery 1 and 2 show five red boards with separate sinks. Gallery 5 and 6 show before and after sink fitting. Gallery 7 and panel 5 show the underside with DIRECTION and GND at top. Rotate 180 degrees and reflect X once to align EN and VMOT at top on chip side.
- Left row ENABLE MS1 MS2 MS3 RESET SLEEP STEP DIRECTION. Right VMOT GND 2B 2A 1A 1B VDD GND. MW or MH text near central vias unclear. No additional connector there.
- Panel 6 shows HR4988 series marking despite A4988 title. Treat as mechanical comparison within red listing. Exclude green gallery 3 and 4 and panels 7 to 9.

Assumed pitch and marker positions only. Edge margins comparable to reading uncertainty. Verify silicon, orientation, power and actual fit.

### Physical checks

- Compare both eight-pin rows and pin functions against the existing breakout and confirm chip marking, dimensions, heatsink, pitch and current settings on a sample.

Down the left side from EN, then down the right from VMOT. Chip face. Trimmer down, large capacitor upper right. J1 control and J2 motor side. Solder joints above rear strips.

Trimmer at bottom. Large capacitor at upper right. Pins behind. Local straight eight-position symbol, machine solder pads at 0 to 17.78 mm and upright model support testing 2.54 mm spacing. Neither 1.7 mm pads nor 1 mm drills verified. Long post version possible. Elbow versions disagree with photos. Confirm actual silicon and pin functions, current limit, sense values, ground continuity, supply ranges and cooling.

### Seller gallery

- Selected offer is a five-piece pack with separate heatsinks.
- Similar dual-row plug-in form to rank 041 TMC2209 V2.0, but component and pin compatibility remain unverified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
