<!-- oomp:readme:start -->
# TEA5767 stereo FM receiver · AI notes

Part ID `electronic_breakout_wireless_radio_receiver_fm_i2c_tea5767_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/010964](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_radio_receiver_fm_i2c_tea5767_blue_pcb_aliexpress) · BIP39 **absurd enroll behave abstract** · MD5-6 `010964`

[Exact item](https://www.aliexpress.com/item/1005009048098261.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_wireless_radio_receiver_fm_i2c_tea5767_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_wireless_radio_receiver_fm_i2c_tea5767_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 30 × 30 mm

[Taxonomy record](../../navigation/electronic/breakout/wireless/radio_receiver/fm/i2c/tea5767/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_wireless_radio_receiver_fm_i2c_tea5767_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_wireless_radio_receiver_fm_i2c_tea5767_blue_pcb_aliexpress`.

## Evidence and checks

Single TEA5767 listing. Gallery 6 reverse is marked TEA5767 and 170209933 with antenna and speaker symbols. Two jacks and an I²C header distinguish this from serial radio boards. Exclude the separate telescopic antenna.

Expanded seller text explicitly lists PCB size 30 × 30 mm. No tolerance stated. Thickness and square corners illustrative; header centre and pitch estimated. Three visible holes are not measured.

Component side, host contacts left and jacks right; X right and Y down.

### Connector study · 2026-12-29 · Single TEA5767 receiver with antenna

Live Module Maker Space single listing shows blue TEA5767 board with antenna and audio sockets, four contacts and included telescopic antenna. Gallery reverse marks +5V SDA SLC GND.

### Physical checks

- Check hole centres and diameters, antenna and audio contact order, clock routing, I²C levels, oscillator and connector heights.

Header top to bottom, inferred from mirrored reverse photo. Component side, header left, audio and antenna sockets right. Host header. Approximate contact markers.

Seller identifies TEA5767, claims 76–108 MHz and 5 V supply. Reverse uses SLC. I2C logic levels, SLC continuity, jack contact assignments and ratings unverified.

### Seller gallery

- Gallery 1 shows 220 10V can, green tuner, two black sockets and four pins. Three large holes visible on reverse. Seller claims 76–108 MHz tuning, 5 V supply and 3.5 mm audio port.

### Discrepancies

- Reverse spells the clock SLC. Treat as likely I²C clock pending confirmation. Final character after Y4. is unclear.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
