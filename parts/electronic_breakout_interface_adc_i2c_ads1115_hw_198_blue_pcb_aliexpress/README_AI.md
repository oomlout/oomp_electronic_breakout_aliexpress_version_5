<!-- oomp:readme:start -->
# ADS1115 HW-198 I2C ADC carrier, blue PCB · AI notes

Part ID `electronic_breakout_interface_adc_i2c_ads1115_hw_198_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/4b252b](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_adc_i2c_ads1115_hw_198_blue_pcb_aliexpress) · BIP39 **enroll citizen stool photo** · MD5-6 `4B252B`

[Exact item](https://www.aliexpress.com/item/1005007729494779.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_adc_i2c_ads1115_hw_198_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_adc_i2c_ads1115_hw_198_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 17.9 × 28.2 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/adc/i2c/ads1115/hw_198/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_adc_i2c_ads1115_hw_198_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_adc_i2c_ads1115_hw_198_blue_pcb_aliexpress`.

## Evidence and checks

Selected ADS1115 module option shows the blue HW-198 carrier, single row of labelled pins and separate straight header.

**Seller** · Selected option image claims 17.9 mm wide by 28.2 mm tall.

**Estimate** · Dimensioned photograph shows ten equally spaced contacts along the left and two right-side mounting holes. Using the stated outline, estimate contacts x=2.6, y=2.67 through 25.53 on an assumed 2.54 mm pitch; right hole centers x=15.1, y=3.0 and 25.2; hole diameter about 3.0 mm. Actual edge locations and drilling need measurement.

**Assumptions** · Board 1.6 mm thick and corners square assumed. Contact circles 1.5 mm diameter are graphical location markers, not measured copper or drill sizes.

Component face up, row at left, VDD uppermost. Hole coordinates from board centre (+Y up); contacts and bodies from upper left (+Y down), millimetres.

### Connector study · 2026-12-23 · ADS1115 module

- Selected blue HW-198 option image states 28.2 x 17.9 mm and shows loose header.
- Component-side image labels the ten left-hand contacts top to bottom VDD GND SCL SDA ADDR ALRT A0 A1 A2 A3; two mounting holes are on the right.
- Seller claims 16-bit ADS1115, four analog inputs and I2C. The chip marking and electrical limits require verification.

Check the outline, mounting holes, exact positions and dimensions of each contact, header pitch, fitted part marking and analog voltage limits on the actual board.

### Physical checks

- Verify board dimensions, mounting-hole centres, header pitch and installed height.
- Confirm actual converter marking and pin order and electrical limits on the physical selected carrier.
- Confirm whether header arrives loose and clearances for wired analog inputs.

Ten independent contact drawings numbered from top to bottom; physical pad numbers not established. Component face up; contact row at left, VDD uppermost. VDD GND SCL SDA ADDR ALRT A0 A1 A2 A3 Seller outline with approximate photo-estimated contacts and hole centers; 2.54 mm pitch assumed.

Blue component face up, VDD contact upper left, mounting holes at right. Loose ten-pin 2.54 mm header is a candidate accessory, not a fitted connector. Contact copper and drill sizes cannot be established from the photo. Actual chip marking, individual solder land and drill geometry, and all operating limits require verification.

### Seller gallery

- Blue carrier has two mounting holes and a single row of ten labelled pads with a loose straight header.
- Seller selected image labels HW-198 and dimensions 28.2 by 17.9 mm.
- Gallery legends show VDD, GND, SCL, SDA, ADDR, ALRT and A0 through A3; seller claims ADS1115 and I2C operation.
- Purple carrier is a different listing option and is excluded.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
