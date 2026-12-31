<!-- oomp:readme:start -->
# PCM5102A I²S stereo DAC · AI notes

Part ID `electronic_breakout_output_audio_dac_i2s_pcm5102a_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/c26a5d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_dac_i2s_pcm5102a_purple_pcb_aliexpress) · BIP39 **second fancy language upon** · MD5-6 `C26A5D`

[Exact item](https://www.aliexpress.com/item/1005013419686940.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_audio_dac_i2s_pcm5102a_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_audio_dac_i2s_pcm5102a_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 31.9 × 16.9 mm

[Taxonomy record](../../navigation/electronic/breakout/output/audio/dac/i2s/pcm5102a/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_audio_dac_i2s_pcm5102a_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_audio_dac_i2s_pcm5102a_purple_pcb_aliexpress`.

## Evidence and checks

Only option. Gallery 5 IC marked PCM5102A. Purple board has line jack, six input holes and nine auxiliary holes. Distinct from MAX98357A speaker amplifier.

Seller drawing gives 31.9 x 16.9 mm excluding jack projection, versus 32 x 17 mm text rounding. Header pitch 2.54 mm per seller. Gallery 5 photo estimates left row first centre x 1.4 y 2 mm, top row first x 7.8 y 1.4 mm; jack body about 7 x 12 mm and extends beyond edge. Thickness, corner radius and height illustrative; confirm fit.

Component face, six contacts left, jack right. X right Y down from upper-left.

### Connector study · 2026-12-29 · GY-PCM5102 stereo DAC module

Study-Stationery single GY-PCM5102 module; front gallery 5 shows purple board, six-pin left row, nine-pin top row, stereo jack and 31.9 x 16.9 mm PCB. Reverse shows jumper labels.

### Physical checks

- Verify pad offsets and pitch, jack seating and support holes, link defaults, I²S clock roles and analogue return.

Left row top to bottom; top row left to right. Component face, digital row left, stereo jack right. Digital six, control/audio nine. Contact markers only; loose strips omitted.

PCM5102A marking visible; shared reverse legend includes PCM5100/5101/5102. Clock configuration, link defaults, jack contact topology, supply and output limits and actual connector dimensions.

### Seller gallery

- Gallery 3 reverse has four high/low solder links and shared PCM5100/5101/5102 markings. Seller lists 5 V, 2.54 mm 15-pin strip and six leads.
- Gallery 5 drawing excludes jack projection. No dedicated mounting holes apparent.

### Discrepancies

- Seller PHAT wording does not establish mechanical Pi compatibility. Description 10 and 11 round size to 32 × 17 mm.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
