<!-- oomp:readme:start -->
# MPR121 V12 capacitive touch controller · AI notes

Part ID `electronic_breakout_input_touch_capacitive_controller_mpr121_v12_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/2bf551](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_touch_capacitive_controller_mpr121_v12_black_pcb_aliexpress) · BIP39 **cloud pride jar diesel** · MD5-6 `2BF551`

[Exact item](https://www.aliexpress.com/item/32821362153.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_input_touch_capacitive_controller_mpr121_v12_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_input_touch_capacitive_controller_mpr121_v12_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 30 × 20 mm

[Taxonomy record](../../navigation/electronic/breakout/input/touch/capacitive/controller/mpr121/v12/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_input_touch_capacitive_controller_mpr121_v12_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_input_touch_capacitive_controller_mpr121_v12_black_pcb_aliexpress`.

## Evidence and checks

Seller title identifies MPR121 Breakout V12; image shows black board with electrode pads numbered 0 through 11 along one edge and a separate interface row.

**Seller dimensions** · Seller description states 3 cm x 2 cm for the module.

**Estimate** · Seller photo shows twelve contacts along one long edge, six opposite, no mounting holes and loose headers. Assuming 2.54 mm pitch, centre the 12-contact row on the 30 mm edge (x1.03..28.97) and estimate its y at 18.8 mm. Six-contact row is image-estimated x8.65..21.35, y1.4 mm.

**Limits** · No image is exactly normal to the PCB; all contact positions and pitch are provisional image-based estimates. PCB thickness 1.6 mm is assumed; 1 mm location markers are illustrative, not copper or drill measurements.

Labelled face up; interface row above, electrode row below. Contacts from upper left (+Y down); holes from board centre (+Y up), mm.

### Connector study · 2026-12-23 · MPR121 V12 black PCB

- Seller states 30 x 20 mm and labels twelve electrode contacts and six interface contacts in photo.
- Seller says no regulator, 2.5-3.6 V, default address 0x5A, and four closed jumpers; specification field conflicts.

Verify footprint geometry, two row positions, supply, jumper wiring and IC marking on specimen.

### Physical checks

- Verify board supply range and conflict between specification and expanded description, chip marking and jumper wiring.
- Measure PCB and two contact rows, pitch and drills; verify absence of mounting holes on a sample.

Independent locations, numbering used only by this guide. Labelled face up; interface row above, electrode row below. Upper GND ADD SDA SCL IRQ 3V3; lower E0 through E11, left to right. Seller dimensions, assumed pitch and image-estimated rows.

Labelled face up, electrodes along lower edge ascending left to right; interface along upper edge GND to 3.3V left to right. Headers shown loose; all 18 contact locations drawn individually without copper or drill assumptions. Check chip identity, voltage, jumper wiring and contact dimensions on sample.

### Seller gallery

- Twelve electrode connections form a long row, while power and I2C interface pads are grouped on the opposite side.
- Loose header strips are shown; sensor chip and board supply need physical confirmation.
- Expanded description gives 30 x 20 mm, unregulated 2.5-3.6 V board supply, default address 0x5A and default-closed jumpers.
- Gallery photo labels the long edge electrodes 0 through 11 and the other edge GND ADD SDA SCL IRQ 3.3V; headers are shown loose, and no dedicated mounting holes are visible.

### Discrepancies

- Listing specification and AI overview say 1.71-2.75 V; expanded description states unmodified board requires 2.5-3.6 V and cannot use the lower-voltage mode. Confirm actual circuit on specimen.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
