<!-- oomp:readme:start -->
# AS5600 magnetic angle encoder breakout · AI notes

Part ID `electronic_breakout_sensor_rotary_position_magnetic_encoder_as5600_white_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/999558](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_rotary_position_magnetic_encoder_as5600_white_pcb_aliexpress) · BIP39 **office print cigar fame** · MD5-6 `999558`

[Exact item](https://www.aliexpress.com/item/1005009599844485.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_rotary_position_magnetic_encoder_as5600_white_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_rotary_position_magnetic_encoder_as5600_white_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23.5 × 23.1 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/rotary_position/magnetic_encoder/as5600/white_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_rotary_position_magnetic_encoder_as5600_white_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_rotary_position_magnetic_encoder_as5600_white_pcb_aliexpress`.

## Evidence and checks

Seller title identifies AS5600 12-bit magnetic encoder; selected images show white square board with centrally mounted sensor and four corner holes.

**Estimate** · Straight-on seller image shows right contact centres y421,467,512,557 px, span 136 px over three intervals. Assuming 2.54 mm pitch gives 17.85 px/mm. Image outline approximately x112..531 and y298..710 px gives 23.5 x 23.1 mm; four bore centres about (176,359), (465,359), (176,648), (465,648), corresponding to x3.6/19.8 and y3.4/19.6 mm. Left row x201 y454,500,547; right x441 y421,467,512,557; rounded positions listed.

**Limits** · Pitch, outline and bore diameter 3.6 mm are image-derived estimates, not measured. Rounded corners approximated square; 1.6 mm thickness assumed. Contact marker diameter 1.2 mm is illustrative, not a drill or copper specification.

Component face up, VCC OUT GND at left, DIR SCL SDA GPO at right. Contacts from upper left (+Y down); holes from centre (+Y up), mm.

### Connector study · 2026-12-23 · 1PCS white board

- Straight-on gallery and expanded description picture show four corner holes, central sensor, loose header and small magnet. Left row reads VCC OUT GND; right row DIR SCL SDA GPO top to bottom.
- Seller describes 3.3 V VCC, OUT as PWM/analog, DIR as direction selection, SCL and SDA as I2C; listing specification field says 5 V.
- Board size and hole locations are derived solely from photo assuming 2.54 mm contact pitch.

Measure board and all hole centres relative to sensor, contact and drill geometry, actual IC marking, magnet spacing, and resolve operating voltage.

### Physical checks

- Measure sensor centre relative to all mounting holes, board outline, header pitch and magnet spacing; verify fitted device and safe supply voltage.
- Verify seller&#x27;s 3.3 V and 5 V conflict, GPO function, hole centres relative to sensor, board outline and magnet stand-off.

Each displayed contact is independent; physical pad numbering unverified. Component face up; VCC OUT GND left, DIR SCL SDA GPO right, top to bottom. Left VCC OUT GND; right DIR SCL SDA GPO. Outline and positions estimated by scaling image against assumed 2.54 mm pitch.

Component face up, three-contact row left, four-contact row right. Loose header is an accessory; individual contact locations only, no assumed copper or installed header. GPO function, supply range, magnetic alignment, copper geometry and fitted components require verification.

### Seller gallery

- Image labels VCC, OUT and GND on one side and DIR, SCL, SDA and GPO on the other.
- The sensor lies near the board centre; the centre-to-hole geometry is not dimensioned.

### Discrepancies

- Seller title states 3.3 V while specification field says 5 V; confirm board supply and logic limits.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
