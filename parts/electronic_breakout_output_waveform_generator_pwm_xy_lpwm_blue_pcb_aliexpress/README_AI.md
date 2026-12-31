<!-- oomp:readme:start -->
# XY-LPWM LCD pulse generator · AI notes

Part ID `electronic_breakout_output_waveform_generator_pwm_xy_lpwm_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d31b9c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_waveform_generator_pwm_xy_lpwm_blue_pcb_aliexpress) · BIP39 **spread table dentist thought** · MD5-6 `D31B9C`

[Exact item](https://www.aliexpress.com/item/1005009718608121.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_waveform_generator_pwm_xy_lpwm_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_waveform_generator_pwm_xy_lpwm_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 52 × 32 mm

[Taxonomy record](../../navigation/electronic/breakout/output/waveform_generator/pwm/xy_lpwm/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_waveform_generator_pwm_xy_lpwm_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_waveform_generator_pwm_xy_lpwm_blue_pcb_aliexpress`.

## Evidence and checks

Single XY-LPWM module. Gallery 3 FREQ and DUTY key pairs, power and output banks on opposite sides. Separate from AD9833 DDS and MOSFET switches.

**Basis** · Seller gallery 4 specifies 52 x 32 mm. Hole centres approximately 2 mm inset and bores 2 mm estimated from photos. Contact groups and pitch (assumed 2.54 mm) are provisional photo estimates. Thickness, display, button heights and corner radius illustrative.

**Uncertainty** · Verify locations, pitch, hole diameters and component heights on a sample.

Front, LCD upper centre and buttons lower; contacts top-left X right Y down; holes centred X right Y up.

### Connector study · 2026-12-30 · XY-LPWM LCD generator module

Single XY-LPWM option. Gallery 4 gives 52 x 32 mm PCB, LCD and four buttons. Front has four-position power and output groups, rear J3 serial contacts and four corner holes.

### Physical checks

- Verify bore geometry, pad pitch and offsets, LCD and button heights, IC identities, duplicated terminals and serial voltage.

Each group top to bottom. Front, display above and buttons below. Power VIN+ ? ? VIN−; output PWM PWM GND GND; serial GND TXD RXD. Locations estimated; serial group projected from reverse, verify on hardware.

Power input inner pad functions, serial levels, output continuity and operating voltage limits require independent verification.

### Seller gallery

- Gallery 2 shows four corner holes, two unmarked ICs, inner pad groups, J3 and a 1001 resistor. Seller specifies 1 Hz–150 kHz and serial 9600 8N1.

### Discrepancies

- Two PWM pads do not establish two independent outputs. Power bank inner positions lack individual labels.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
