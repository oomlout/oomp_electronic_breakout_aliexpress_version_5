<!-- oomp:readme:start -->
# INMP441 I2S MEMS microphone module, black PCB · AI notes

Part ID `electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/8142ac](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress) · BIP39 **life betray derive afford** · MD5-6 `8142AC`

[Exact item](https://www.aliexpress.com/item/1005004862555297.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 13.56 × 13.66 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/sensor/sound/microphone/inmp441/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress`.

## Evidence and checks

Exact seller listing identifies INMP441 and I2S; images show a circular black PCB with a central acoustic opening on the reverse.

**Scale** · Provisional 2.54 mm pitch. Both faces fit separately using four end holes, circular rim samples and two interior holes as checks. Reading bounds exclude pitch error, departures from circularity, lens distortion and board thickness. Front 13.41 x 13.77 and rear 13.68 x 13.68 mm with about 0.8 mm reading allowance in each axis. Largest disagreement across 17 points is 0.329 mm at the bottom notch depth point. Both middle holes are within 0.03 mm of the predicted centres on each face.

**Outline** · Parent radii 6.90 and 6.92 mm. Use a symmetric 13.56 x 13.66 mm profile with short side flats, notch lips 2.1 mm apart and depths about 0.8 mm. Ignore panel tabs and laminate shadows. Approximated arc joins and flat lengths require measurement. Rear port outer gold ring spans 41 px. Inner rim about 31 px at 24 px/mm suggests a 1.25 mm opening near the centre. Keep the sound path clear. Bore and clearance unknown.

**Contacts** · Row spacing 7.71 and 7.75 mm. Use 7.74 mm with a small common right and upper offset. Ring widths 34 to 37 px suggest 1.45 mm illustration diameters. Contact locations only. Copper, drills, tolerances, actual thickness, material and hardware fit remain unknown. Display thickness assumed 1.6 mm. No component height envelope.

**Orientation** · The older review mirrored X with the rear top edge held fixed. Here the 441 mark is upright with the metal can on the right. Match the triangular pattern of dots by reflecting Y once. Rear left dot above L/R matches the lower left front dot, inner left dot matches the upper one, and the right dot stays right. Check registration and each signal on a sample before use.

Component face, 441 upright. All coordinates in mm from top left with Y down.

### Connector study · 2026-12-27 · Single item, no selector

- Fresh inspection confirms gallery and seller panels. Use 441 upright and reflect Y from the rear for this drawing.
- The older X reflection below used a frame rotated 180 degrees. Arc and cutout support now exists.
- Gallery 1, 2 and 4 show a black round module, microphone package, two opposing edge notches, two rows of three contacts and a separate straight header strip.
- Gallery 3 shows the reverse: with notch at top, top row reads GND VDD SD left to right and bottom row reads L/R WS SCK. Mirror horizontally once when referring to the microphone face with the same top edge. A central acoustic opening is visible.
- Expanded description describes SCK, WS, L/R and SD and claims 1.8 to 3.3 V input; the listing does not supply a board diameter, notch dimensions or acoustic opening dimensions. The linked manual opens as a 100 by 100 placeholder and supplied no readable geometry.

Measure diameter, notches, central acoustic bore and clearance, header locations and copper/drill pattern; verify legends, wiring and safe voltage on the selected unit.

### Physical checks

- Measure board diameter, edge notches, thickness, hole pitch and acoustic port position.
- Confirm microphone identity, pinout, electrical limits and whether the pictured header is included.
- Confirm acoustic-port clearance and usable mounting arrangement on a physical module.

Independent contact markers. Pad numbers unknown. Component face, 441 upright and metal can at right. Top L/R WS SCK and bottom GND VDD SD from left to right. Provisional 2.54 mm pitch from a straight header candidate. Rear reflected vertically.

Component face with 441 upright, passives to left. Six location markers only. Loose strip and fitted parts omitted. Confirm actual microphone, supply limits, L/R behaviour, pin order and acoustic clearance.

### Seller gallery

- Gallery shows microphone package, round board, six holes and loose straight header.
- Reverse image shows central acoustic port and labels GND, VDD, SD, L/R, WS and SCK.
- Seller describes a bottom-port microphone and claims 1.8 to 3.3 V input.

### Discrepancies

- Generic AI overview package dimensions are not credible PCB dimensions; do not use for geometry.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
