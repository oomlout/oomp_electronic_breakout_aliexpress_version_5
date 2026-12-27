<!-- oomp:readme:start -->
# microSD SPI reader with level conversion · AI notes

Part ID `electronic_breakout_interface_storage_microsd_spi_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/b13f5e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_storage_microsd_spi_blue_pcb_aliexpress) · BIP39 **raise wife perfect media** · MD5-6 `B13F5E`

[Exact item](https://www.aliexpress.com/item/1005006248599786.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_storage_microsd_spi_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_storage_microsd_spi_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 24.2 × 42 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/storage/microsd/spi/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_storage_microsd_spi_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_storage_microsd_spi_blue_pcb_aliexpress`.

## Evidence and checks

Selected TF Card image shows the 42 x 24.2 mm blue microSD reader with six-pin header, socket, two IC packages and four corner holes.

**Note** · Selected TF Card option and gallery 2/6 show 24.2 mm across the header and 42 mm perpendicular. Seller text claims four 2.2 mm mounting holes. These are unverified seller claims.

**Estimate** · Expanded seller description shows an approximately face-on rotated component-side board, roughly 207 px across the header edge and 360 px along the side. Four holes appear near the corners. Their rough offsets are about 2 mm on each axis, giving an approximate symmetric 20.2 by 38 mm centre grid. Six visible pins span five assumed 2.54 mm pitches; centre the row at X 12.1 mm with Y about 2.6 mm. Perspective, housing occlusion and image resolution limit these estimates.

**Limits** · 1.6 mm thickness and square corners assumed; the visible small notch on the card edge is omitted from the rectangular outline. Hole positions, pitch, exact copper geometry, socket dimensions and insertion clearance require physical measurement.

Component face towards viewer, six-pin row at top, socket at bottom. Hole centres relative to board centre with +Y up; connectors and solids from upper left with +Y down, mm.

### Connector study · 2026-12-23 · Color: TF Card

- Gallery 1 shows the separate full-size SD variant; gallery 2 and 6 show the selected larger TF reader with 42 by 24.2 mm label; gallery 3 and 5 show the smaller Mini SD variant; gallery 4 compares all three.
- Expanded description front photo has six fitted pins, metal card socket, four corner bores, one multi-lead package and a three-lead tabbed package. With the header edge up, silkscreen left to right reads CS SCK MOSI MISO VCC GND; the reverse photograph is mirrored with the same edge up.
- Seller description claims four 2.2 mm M2 holes, level conversion, 3.3 V regulator and 4.5 to 5.5 V supply. These claims and IC markings are unverified.

Confirm board and hole geometry, header pin 1 shape and pitch, socket overhang and insertion path, regulator and logic parts, voltage limits and wiring. Model omits card-edge notch, socket opening, card, traces and passives.

### Physical checks

- Measure PCB, card-edge notch and hole centres, socket overhang and clearance needed for card insertion.
- Verify the actual level-conversion circuit and safe supply and logic voltages for the selected board.

Board positions left to right; local pad 1 assigned to CS. Square pad position is unverified. Component face up, header at top, card socket at bottom. CS SCK MOSI MISO VCC GND left to right. Candidate 2.54 mm pitch, centred at the top with approximately 2.6 mm inset.

Component face up, six-pin header at top, socket opening towards bottom. Six-pin 2.54 mm OOMP header is a candidate for the visible fitted strip; square local pad assigned to CS for convenience because photo solder obscures the pad shape. No exact local card socket or IC match established; clearance boxes are not matched components. Physical connector pitch and pad shape, regulator and logic markings, socket profile, supply limits and level conversion require verification.

### Seller gallery

- TF Card option shows a blue six-pin reader with a microSD socket; Mini SD Card and SD Card options depict different boards.
- Selected photograph labels GND VCC MISO MOSI SCK CS and shows the card socket at the opposite end from the header.
- Seller description claims level conversion, 4.5-5.5 V supply and four 2.2 mm mounting holes; selected image labels 42 x 24.2 mm.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
