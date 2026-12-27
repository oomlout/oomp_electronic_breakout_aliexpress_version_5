<!-- oomp:readme:start -->
# MAX98357AEWL I2S audio amplifier module · AI notes

Part ID `electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/2aa0dd](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress) · BIP39 **click alone fever govern** · MD5-6 `2AA0DD`

[Exact item](https://www.aliexpress.com/item/1005009759175798.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 17.2 × 18.5 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/output/audio/amplifier/i2s/max98357aewl/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress`.

## Evidence and checks

Seller selected MAX98357AEWL and pictures the purple I2S amplifier board.

**Scale** · Provisional geometry for the unsoldered AEWL only. Six intervals across seven observed holes correspond to a candidate OOMP straight header at an assumed 2.54 mm pitch. The loose header does not set the photo scale by its apparent size. No dimension transferred from the TQFN.

**Comparison** · Gallery 7 left and gallery 8 rear yield 17.14 x 18.48 and 17.26 x 18.54 mm. Use 17.2 x 18.5 mm as a working outline. Reading bounds are about 0.74 x 0.77 and 1.09 x 1.13 mm respectively. Maximum difference among eleven projected centres is 0.174 mm at Vin. The two speaker holes span 3.53 and 3.54 mm, plausible for a separate 3.5 mm terminal candidate. Neither footprint confirms the true scale.

**Outline** · Front upper clips run about 15 px along each edge. Lower corners turn over about 16 to 19 px with softened transitions. Approximate all four with 0.9 mm chamfers. Model the two upper openings at about 3 mm from roughly 52 px front and 36 px rear. Verify plating, local edge webs, drill sizes and clip shape before use.

**Contacts** · Use rounded centres from both projections. Seven signal markers at 2.54 mm intervals span the observed row. Apparent rings about 31 px and 36 px suggest marker diameters 1.75 and 2.0 mm for signals and speaker. Individual guide spans use those diameters. Check the outer two signals against the edges. Rear reading error exceeds their margins. No contact copper, drills, hardware or internal connections. Assume 1.6 mm thickness for display. Material, tolerance, clearance and physical fit unknown.

**History** · The older comparison below remains withdrawn. See withdrawn_geometry for its original values.

**Review** · The following older estimates used a different package. Withdrawn from the build on 26 December pending a scale for AEWL. All 11 centres agree between the two photos to within 0.009 of the width and 0.008 of the height. The endpoint span of the seven signal holes is about 89 percent of board width. These ratios from photo_alignment cannot establish millimetres.

**Withdrawn estimate** · Seller dimension image labels adjacent assembled variant 18 x 19 mm; selected unsoldered BGA board has visually matching outline. Estimated positions scaled from image, assuming matching 18 x 19 mm outline; bores approx x2.2/15.8 y2.4, diameter 3.2 mm. Contact centres x1.1 to 16.9 y17.0 at assumed 2.54 mm pitch; outputs approx x7.1/10.8 y3.4 mm.

**Withdrawn limits** · Dimensions are stated for adjacent assembled variant; confirm selected BGA board, clipped corners, hole centres, diameter, copper and drill. 1.6 mm thickness and square outline are assumptions; markers are illustrative.

Component side, speaker pads up. Bores relative to centre with Y up. Contacts from top left with Y down. All lengths in mm.

### Connector study · 2026-12-26 · MAX98357AEWL, 1pc, unsoldered

- Reselected MAX98357AEWL and 1pc on the exact Jessinie item. Gallery 8 shows loose hardware and the BGA-9 rear inset.
- Gallery 7 left matches the BGA face. Description panel 3 repeats gallery 7. The manual and earlier inspection supply no AEWL pitch.
- Conditional scale from a plausible seven-pin strip. Check actual pitch, speaker spacing and both bare edges before fitting.
- Selected BGA board image shows two mounting holes, speaker -/+ pads and seven signal holes LRC BCLK DIN GAIN SD GND Vin.
- Adjacent assembled variant dimensioned 18 x 19 mm; selected outline appears visually similar.

Confirm outline including clipped corners, dimensions, contacts, bores, pin functions, actual device and loose hardware.

### Physical checks

- Verify PCB dimensions, pin labels, chip marking, terminal dimensions and footprint.
- Confirm whether output terminal and pin header are supplied loose for the selected variant.

Independent contact locations; physical pad numbers unverified. Component face up; signal row at bottom, speaker pads at top. Signal row LRC BCLK DIN GAIN SD GND Vin left to right; speaker - then + left to right. Provisional 2.54 mm signal pitch. Both views checked against every centre.

Component face up, seven signal holes along lower edge and speaker pads at top. Loose hardware omitted; nine individual locations, not actual copper or drills. Verify selected BGA device marking, actual supply and output limits, assembly and contact positions.

### Seller gallery

- Purple PCB with two speaker output pads and supplied two-pole screw terminal.
- Listing also offers a distinct MAX98357AETE package and soldered variants.
- Dimension image shows selected unsoldered BGA board next to assembled alternative dimensioned 18 x 19 mm; visual outlines appear alike.
- Visible row LRC BCLK DIN GAIN SD GND Vin and output -/+; seller describes I2S.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
