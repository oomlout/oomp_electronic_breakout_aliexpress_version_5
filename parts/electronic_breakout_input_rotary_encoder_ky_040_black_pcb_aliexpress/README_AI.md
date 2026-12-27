<!-- oomp:readme:start -->
# KY-040 rotary encoder module · AI notes

Part ID `electronic_breakout_input_rotary_encoder_ky_040_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/8dfcaf](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_rotary_encoder_ky_040_black_pcb_aliexpress) · BIP39 **mistake tornado upper else** · MD5-6 `8DFCAF`

[Exact item](https://www.aliexpress.com/item/1005008796691020.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_input_rotary_encoder_ky_040_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_input_rotary_encoder_ky_040_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 18.4 × 21 mm

[Taxonomy record](../../navigation/electronic/breakout/input/rotary_encoder/ky_040/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_input_rotary_encoder_ky_040_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_input_rotary_encoder_ky_040_black_pcb_aliexpress`.

## Evidence and checks

Selected 1 PCS photograph shows a black PCB with rotary shaft, separate black knob, two mounting holes and a five-pin header marked CLK DT SW + GND.

**Note** · No board, bore or shaft measurements supplied in the selected listing. Estimates are based on assumed header pitch.

**Estimate** · Gallery 1 near-normal front: board spans x approximately 213 to 394 and y 184 to 391 pixels. Five header centres span approximately 100 px; assuming four 2.54 mm intervals gives 10.16/100 = 0.1016 mm/px. Outline estimates 181 by 207 px, or about 18.4 by 21 mm. Hole centres near (239,214) and (239,349) give approximately &#91;2.6,3.1&#93; and &#91;2.6,16.8&#93; mm from upper left; visible openings roughly 27 px suggest 2.7 mm diameter. Header at about x 6.5 through 16.66 mm, y 18.4 mm. Optical perspective and uncertain pixel positions limit accuracy.

**Limits** · Dimensions, assumed 2.54 mm pitch, 1.6 mm thickness, square corners, hole diameter and shaft and knob geometry require physical verification.

Encoder face up, five-pin row along bottom, left pair of mounting holes. Bore coordinates from centre with +Y up; connector and solids from upper left with +Y down, mm.

### Connector study · 2026-12-23 · Color: 1 PCS

- Gallery 1 shows the shaft and component face with two holes at the left and a five-pin row at the bottom; with that orientation the visible legends read GND + SW DT CLK from left to right.
- Gallery 2 shows the black knob fitted; gallery 3 and the selected option show the knob separate and a flat-sided shaft. Remaining gallery images show multiple packs. The rear face is not shown clearly.
- Seller title calls the module KY-040 and advertises 5 V. Push-switch continuity, phase direction, fitted knob and electrical limits are unverified.

Verify the PCB and hole geometry, header pitch and actual pad 1, bent pin projection, shaft height, encoder centre, knob fit and switch contacts. The rear illustration is generated and is not evidence.

### Physical checks

- Measure PCB outline, hole centres, shaft height and panel offset on the selected unit.
- Verify the encoder phase pinout and push-switch connections and check the supplied knob fits the shaft.

Board positions left to right; local pad 1 assigned to GND, actual pad shape unverified. Encoder face up, mounting holes left, five-pin row at bottom. GND + SW DT CLK left to right. Candidate 2.54 mm pitch with photo-estimated row position. Header tail geometry is illustrative.

Component face up, holes left, header at bottom; legends GND + SW DT CLK left to right. Local 2.54 mm five-pin straight footprint is a pitch candidate only and is pads-only because the photo shows bent projecting tails. The encoder and separate knob have no confirmed OOMP match; clearance envelopes are not matched components. Measure bore positions, shaft and housing, header orientation and pitch; verify phase behaviour and switch connections.

### Seller gallery

- Selected option shows one black board with rotary encoder and separate knob cap. The gallery shows two mounting holes and a five-pin header.
- Gallery photograph labels the header CLK, DT, SW, + and GND; the push-switch contact wiring and encoder phase behaviour are not tested.
- Seller title identifies KY-040 and advertises a 5 V rotary switch module; no reliable PCB or shaft dimensions are supplied.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
