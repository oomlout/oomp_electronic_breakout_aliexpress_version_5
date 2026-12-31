<!-- oomp:readme:start -->
# GUVA-S12SD UV sensor · AI notes

Part ID `electronic_breakout_sensor_ultraviolet_analog_guva_s12sd_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/a11679](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_ultraviolet_analog_guva_s12sd_purple_pcb_aliexpress) · BIP39 **patient record dust dog** · MD5-6 `A11679`

[Exact item](https://www.aliexpress.com/item/1005010022028049.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_ultraviolet_analog_guva_s12sd_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_ultraviolet_analog_guva_s12sd_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 27 × 11 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/ultraviolet/analog/guva_s12sd/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_ultraviolet_analog_guva_s12sd_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_ultraviolet_analog_guva_s12sd_purple_pcb_aliexpress`.

## Evidence and checks

Sole GUVA-S12SD listing. Gallery 1 shows white optical package between two mounting holes and eight-lead amplifier, with a loose header. Different carrier and optical package from TEMT6000.

Seller states 27 x 11 mm. Approximate hole centres x=2.5 y=2.5 and 8.5 mm, hole diameter 3 mm, and contact row x=25 y=2.96 mm against listing photographs; 2.54 mm pitch assumed. Optical package near x=7 y=5.5 mm. Thickness, hole dimensions, locations and package height estimated; measure actual item.

Component face, detector and holes left, contacts right. Contacts use upper-left origin X right Y down; holes use board-centre origin X right Y up.

### Connector study · 2026-12-29 · GUVA-S12SD module and three-pin strip

Single GUVA-S12SD listing; gallery shows purple rectangular board, white optical detector between two holes, LM358 amplifier and loose three-pin strip. Seller states 27 x 11 mm and 240–370 nm.

### Physical checks

- Verify sensor identity, amplifier suffix and scaling. Measure holes, contacts, sensor window location and optical clearance.

Header top to bottom. Component face, detector left and header right. VCC GND SIG. Contact locations only; loose header omitted.

GUVA-S12SD seller identification; amplifier appears marked LM358. Spectral response, calibration, exact amplifier suffix and safe supply range need independent verification.

### Seller gallery

- Gallery 1 amplifier marking appears LM358. Gallery 3 reverse shows CJMCU. Seller specifies 240–370 nm and 2.5–5 V.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
