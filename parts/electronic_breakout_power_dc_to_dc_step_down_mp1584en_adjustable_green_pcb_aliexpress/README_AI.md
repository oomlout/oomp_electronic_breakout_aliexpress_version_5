<!-- oomp:readme:start -->
# MP1584EN adjustable mini buck converter · AI notes

Part ID `electronic_breakout_power_dc_to_dc_step_down_mp1584en_adjustable_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/b6d46c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_down_mp1584en_adjustable_green_pcb_aliexpress) · BIP39 **replace pet cousin mass** · MD5-6 `B6D46C`

[Exact item](https://www.aliexpress.com/item/1005009628453769.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_dc_to_dc_step_down_mp1584en_adjustable_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_dc_to_dc_step_down_mp1584en_adjustable_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 22 × 17 mm

[Taxonomy record](../../navigation/electronic/breakout/power/dc_to_dc/step_down/mp1584en/adjustable/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_dc_to_dc_step_down_mp1584en_adjustable_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_dc_to_dc_step_down_mp1584en_adjustable_green_pcb_aliexpress`.

## Evidence and checks

Seller identifies MP1584EN adjustable buck module; adjustable option image and diagram show green board, inductor, trimmer and four corner connection pads.

**Seller** · Selected adjustable gallery dimension image states PCB 22 x 17 mm; sample verification needed. Nominal thickness 1.6 mm and square corners assumed.

**Photo estimate** · Face-on gallery 2: approximate PCB bounds x166..362, y212..358 pixels; contacts at x181 and 348, y223, 245, 317, 341. Separate scales 22/196 and 17/146 mm per pixel yield centres &#91;1.7,1.3&#93;, &#91;1.7,3.8&#93;, &#91;1.7,12.2&#93;, &#91;1.7,15.0&#93;, &#91;20.4,1.3&#93;, &#91;20.4,3.8&#93;, &#91;20.4,12.2&#93;, &#91;20.4,15.0&#93;. Approximately 1 pixel reading error excludes image distortion and seller tolerances.

**Limits** · Hole diameters and copper shapes are not established; all eight marks are drawing-only. Pair continuity and dimensions need a sample.

Component face up, input at left, output at right, trimmer at bottom; X right and Y down from PCB upper left, mm.

### Connector study · 2026-12-23 · Color: 3A adjustable

- Gallery 2 shows seller 22 x 17 mm face-on carrier with eight visible circular centres, two in each corner.
- Gallery 5 identifies upper left input minus, lower left input plus, upper right output minus, lower right output plus. Two holes per region are recorded separately, with no assumed internal continuity.
- Adjustable option selected; currently sold out. Electrical ranges and controller marking are seller claims.

Measure all eight centres, copper and drills and test pair continuity and operating limits.

### Physical checks

- Measure the four corner pad positions and board envelope, verify controller marking, voltage range and thermal limits, and compare with rank 082.
- Confirm whether both holes at each of the four corner contact regions are connected and measure their positions and sizes.

One local reference per visible hole; numbers 1 then 2 progress top to bottom within each pair. Component face up; input left, output right, trimmer lower right. Left upper IN-, left lower IN+; right upper OUT-, right lower OUT+. Eight centres estimated from face-on seller dimension image, subject to pixel and seller uncertainty.

Component face with input left, output right and trimmer lower right. Eight positions remain electrically distinct. Eight exposed through-hole-like positions; copper shape and drill sizes not established. No fitted connector body or accepted OOMP match inferred. Contact copper, drills, pair continuity, controller marking, thermal limits and PCB thickness.

### Seller gallery

- Seller diagram places input minus and plus at the left corners and output minus and plus at the right corners.
- Adjustable option is currently sold out; images remain visible.
- Mini-360 at rank 082 also has four corner pads; precise envelope comparison remains open.
- Expanded seller description claims 4.5–28 V input, 0.8–20 V output and 3 A maximum, unverified.
- Dimensioned image shows two adjacent holes at each of the four corner connection regions, rather than one hole per corner; continuity of each pair is not confirmed.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
