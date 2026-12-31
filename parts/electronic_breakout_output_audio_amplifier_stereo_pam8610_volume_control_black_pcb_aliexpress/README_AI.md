<!-- oomp:readme:start -->
# PAM8610 stereo amplifier with volume control · AI notes

Part ID `electronic_breakout_output_audio_amplifier_stereo_pam8610_volume_control_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/970d73](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_audio_amplifier_stereo_pam8610_volume_control_black_pcb_aliexpress) · BIP39 **novel high tape sign** · MD5-6 `970D73`

[Exact item](https://www.aliexpress.com/item/1005013550211445.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_audio_amplifier_stereo_pam8610_volume_control_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_audio_amplifier_stereo_pam8610_volume_control_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 44.15 × 48 mm

[Taxonomy record](../../navigation/electronic/breakout/output/audio/amplifier/stereo/pam8610/volume_control/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_audio_amplifier_stereo_pam8610_volume_control_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_audio_amplifier_stereo_pam8610_volume_control_black_pcb_aliexpress`.

## Evidence and checks

Single PAM8610 item. Gallery 6 shows PAM branding, rotary shaft opposite four green terminals. Distinct from blue XY-502 six-terminal and green PAM8403 layouts.

**Outline** · Gallery 6 manual dimensions in mm, speaker terminals along upper edge, shaft below excluded. Unspecified measurement error. Use as a provisional envelope for the D1 / D4 HW-634 pictured on this single listing. D4 front spans about 329 by 361 px. Interpret D1 rear rectangular interruption at the audio inlet as a clearance notch, about 5 x 3 mm. Depth and edge finish need sample confirmation. Square corners and 1.6 mm thickness assumed.

**Placement** · D4 front face-on rotated in plane. D1 reverse projected from corners with X mirrored. H4 at &#91;490,318&#93; in the raw D1 rear crop next to the shaft is a held-out check against D4 in rear coordinates. Allow 0.95 mm from about 3 px at 0.13 mm/px plus 2.5 px at 0.18 mm/px and corner uncertainty. D4 holes approximately 26 px inner diameters or 3.5 mm. Prefer D1 solder joints to raised screw and mute contacts. Audio tab locations estimated on D4. Confirm drill sizes and all edge distances.

**Other features** · Two small white discs, near IN and V5, unclassified. D1 shows dark spots behind the audio port, not counted as external signals. Stereo pot joints and capacitor leads are internal. No continuity inferred from their positions.

Component side facing viewer, speaker block upper left, shaft down. Mounting centres in mm from centre with Y up. Contacts from upper left with Y down.

### Connector study · 2026-12-31 · Single listed PAM8610 two-channel amplifier

- Flora&#x27;s Automotive Supplies Store. Single PAM8610 listing. Six live gallery and fourteen description image identifiers match the saved capture. Specifications give no outline. Seller says FR-4, 3.5 mm input, stereo amplifier with loose knob, washer and nut.
- D1 and D4 HW-634 front show -OUTR+ +OUTL-, IN, V5, Short Mute and four holes. Use D1 HW-634 rear with this front. G6 and D12 give matching overall outline and port arrangement. G5 V0.0.3 and D5 different notch or via pattern retained as comparisons only. Check the shipped revision.
- Capacitor C3 and PAM-marked IC visible. The 2200 uF 25 V print is on G5 and cannot establish the fitted rating on HW-634. Power, polarity, jack switching and speaker wiring unverified.

### Physical checks

- Resolve PCB revision and exact IC, hole and terminal centres, board thickness, jack polarity, audio contacts, shaft and connector projections. Verify output limits.

Local positions, not plug numbers. Component side, shaft down. Speaker and mute left to right. DC and IN by joint. Rear joints mirrored to front. Speaker block at upper left.

HW-634 photographed example, no knob or loose fasteners fitted. OOMP electronic_connector_terminal_block_5_mm_pitch_through_hole_4_pin_screw_terminal_1x04_p5_mm is close to the estimated 5.14 mm row, but 5 vs 5.08 mm, housing and drills unresolved. White mute shroud near 2.67 mm estimated contact spacing, exact series unknown. Use surveyed locations only. Confirm delivered revision, audio and DC pin functions, output order, amplifier code, isolation, ratings and clearance.

### Seller gallery

- Gallery 5 shows 2200 uF 25 V capacitor and Short Mute near two-pin socket. Seller claims 12 V, 15 W per channel, FR-4 and 3.5 mm input. Description 5 shows four mounting holes.

### Discrepancies

- Gallery 5 reads V0.0.3, description 1 shows HW-634. Revision and terminal mapping on dimensioned example require confirmation.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
