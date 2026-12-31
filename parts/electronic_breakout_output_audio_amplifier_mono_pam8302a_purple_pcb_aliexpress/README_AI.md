<!-- oomp:readme:start -->
# PAM8302A mono Class D amplifier · AI notes

Part ID `electronic_breakout_output_audio_amplifier_mono_pam8302a_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/09fc84](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_amplifier_mono_pam8302a_purple_pcb_aliexpress) · BIP39 **antique tomorrow digital lucky** · MD5-6 `09FC84`

[Exact item](https://www.aliexpress.com/item/1005012652875661.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_audio_amplifier_mono_pam8302a_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_audio_amplifier_mono_pam8302a_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.1 × 23.8 mm

[Taxonomy record](../../navigation/electronic/breakout/output/audio/amplifier/mono/pam8302a/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_audio_amplifier_mono_pam8302a_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_audio_amplifier_mono_pam8302a_purple_pcb_aliexpress`.

## Evidence and checks

Only board offered. Purple PCB marked PAM8302A and 2.5W ClassD Amp, with five loose header pins, two mounting bores flanking speaker pads and a trim control. Distinct from the stereo PAM8403, LM386 and I²S MAX98357A carriers.

G4 and D1 seller arrows 15.1 mm across output edge and 23.8 mm along board. Nominal, no tolerances. G1 tangent intersections, about 54 to 58 px bore at approximately 20 px/mm. Estimate 2.8, G3 supports larger openings than 2.2 reference. Rounded corners about 1.2 mm. Thickness assumed 1.6. Dots at 394,269 and 222,537 consistent with reference fiducials.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Single pictured module

- JIE XIN Co.,LTD single pictured PAM8302A. G1 S37e43328883 and G2 S3710e75fa72, G4 S11523dadecf, all seven description IDs and manual match. G2 square ground, SD shutdown. Description 1 uF differential input, bridged output 4 to 8 ohm, 24 dB nominal. Rear 2-5 V vs seller 2.0-5.5 V, limits unverified.
- G3 both faces corroborate paired holes and two unfilled speaker positions. Vol trimmer, IC suffix unclear, two 101, one 103 and two series chips.

### Physical checks

- Verify chip marking, terminal pitch, mounting centres and bore sizes, SD polarity, input and output limits, board thickness and corner radii.

Local positions in physical order. Speaker edge above, Vol left, square Gnd lower right. Speaker + then - above. Five inputs and supply below. Speaker edge above, Vol left, square Gnd lower right.

Speaker edge above, Vol left, square Gnd lower right. Loose strip and empty speaker pads surveyed only. Do not assume exact Adafruit revision. Check supply and SD logic. Both speaker terminals driven.

### Seller gallery

- G1, G3 and G5 show the 8-lead package and Vol trimmer. G2 rear reads 8302, Adafruit and Mono Class D Amp. These markings do not verify manufacturer.
- Gallery 4 and description 1 give dimensions. Rear labels identify differential input, shutdown and supply. Seller describes bridge output, volume adjustment and nominal 24 dB gain.

### Discrepancies

- G2 supply silk reads 2–5VDC while seller text states 2.0–5.5 V and quotes performance at 5.5 V. Limits unverified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
