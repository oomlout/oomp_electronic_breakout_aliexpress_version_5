<!-- oomp:readme:start -->
# DRV8833 dual H-bridge motor driver · AI notes

Part ID `electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/c9847d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress) · BIP39 **sister catalog hurry spray** · MD5-6 `C9847D`

[Exact item](https://www.aliexpress.com/item/1005012665166822.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 18.5 × 16 mm

[Taxonomy record](../../navigation/electronic/breakout/output/motor/dc/driver/drv8833/dual_channel/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress`.

## Evidence and checks

Seller identifies DRV8833 dual H-bridge; selected image shows black carrier with two pad rows and loose headers.

**Initial** · Seller image labels 18.5 by 16 mm; confirm orientation and physical dimensions before modelling.

**Estimate** · Gallery 2, rotation removed from measured top edge. X scales at 0.0872 and Y at 0.0884 mm/px. Approximate reading uncertainty 0.36 mm plus lens and edge effects. Left gaps 2.47 to 2.56 and right 2.56 to 2.65 mm, drift 0.18 and 0.07 mm. Mean intervals 2.55 and 2.58. Use 18.5 mm arrows over 18.4 mm prose, a 0.09 mm difference at right row. Assume square corners.

**Limits** · Check actual pitch, corner finish, row orientation, J1 link, ULT and EEP functions, component rating and copper on a sample. Material, stack and tolerances unknown.

Component face, white D1 at top, yellow capacitor below. Origin upper left, mm, X right, Y down. Bore offsets from centre, Y up.

### Connector study · 2026-12-23 · Color: 1PCS

- Nextronics Store, selected 1PCS, gallery 1-6 and expanded description and specifications. Gallery 1 puts arrows on bare PCB edges. Gallery 2 shows twelve contacts and two loose strips, gallery 4 rotates the board. No distinct mounting holes.
- Rear photos 3 and 6, DRV8833 V1.0 reading upright. Left top to bottom IN4 IN3 GND VCC IN2 IN1. Right EEP OUT1 OUT2 OUT3 OUT4 ULT. The J1 link is beside EEP. No secure asymmetric feature matches this top edge to the front. Study J1 and J2 are local row references.
- Seller alternately calls ULT and EEP sleep and alarm. Do not wire by this guide.

Check actual pitch, corner finish, row orientation, J1 link, ULT and EEP functions, component rating and copper on a sample.

### Physical checks

- Verify sleep and fault pad exposure, both row pin orders, chip marking, dimensions and practical current limits.
- Resolve the contradictory seller descriptions for ULT and EEP and determine physical pin positions.
- Check actual pitch, corner finish, row orientation, J1 link, ULT and EEP functions, component rating and copper on a sample.

Horizontal rows left to right, vertical rows top to bottom. Component face, white D1 at top, yellow capacitor below. Local L and R positions only. Verify rear orientation and ULT / EEP before wiring. Gallery 2, rotation removed from measured top edge. X scales at 0.0872 and Y at 0.0884 mm/px. Approximate reading uncertainty 0.36 mm plus lens and edge effects. Left gaps 2.47 to 2.56 and right 2.56 to 2.65 mm, drift 0.18 and 0.07 mm. Mean intervals 2.55 and 2.58. Use 18.5 mm arrows over 18.4 mm prose, a 0.09 mm difference at right row. Assume square corners.

Component face, white D1 at top, yellow capacitor below. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin has a symbol, footprint and model but loose strips do not establish drill or pitch. Show observed positions only. Check actual pitch, corner finish, row orientation, J1 link, ULT and EEP functions, component rating and copper on a sample.

### Seller gallery

- Board has two parallel pad rows and a central driver IC; seller illustrates 18.5 by 16 mm.
- Sleep and fault signal access cannot be read from the available images.
- Expanded seller description gives 18.4 x 16 mm, compared with 18.5 x 16 mm image; 3–10 V and 1.5 A per H-bridge are seller claims only.

### Discrepancies

- Seller feature text calls ULT sleep and EEP protection; later instructions reverse those functions. Physical row signal order is not clear.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
