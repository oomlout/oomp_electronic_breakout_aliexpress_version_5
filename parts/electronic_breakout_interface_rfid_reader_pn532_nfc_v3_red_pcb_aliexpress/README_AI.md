<!-- oomp:readme:start -->
# PN532 V3 NFC RFID module, red PCB · AI notes

Part ID `electronic_breakout_interface_rfid_reader_pn532_nfc_v3_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/6d6c95](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_rfid_reader_pn532_nfc_v3_red_pcb_aliexpress) · BIP39 **hope gorilla educate sick** · MD5-6 `6D6C95`

[Exact item](https://www.aliexpress.com/item/1005008333343115.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_rfid_reader_pn532_nfc_v3_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_rfid_reader_pn532_nfc_v3_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 41 × 43 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/rfid/reader/pn532/nfc/v3/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_rfid_reader_pn532_nfc_v3_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_rfid_reader_pn532_nfc_v3_red_pcb_aliexpress`.

## Evidence and checks

Selected PN532 listing option and gallery show a red ELECHOUSE NFC MODULE V3 PCB with perimeter antenna and two-switch selector.

**Note** · Seller gallery 6 marks a 41 x 43 mm board. Approximate square outline omits visible corner chamfers; 1.6 mm thickness assumed. No hole diameter is specified.

**Estimate** · Enlarged description image: board spans x302..718 and y201..638 px. Separate scales 41/416 and 43/437 mm/px. Upper right bore centre (640,276) gives &#91;33.3,7.4&#93; mm; lower left (378,563) gives &#91;7.5,35.6&#93;. Visible openings roughly 31 px suggest 3.1 mm diameter. Eight-contact row x369, y298..481; four-contact row y571, x468..545. Fine row x615, y337..454, approximately 13 px spacing (1.28 mm). Candidate header pitch 2.54 mm.

**Limits** · Physical PCB size, chamfers, bore and pad centres, drill and copper sizes, fine contact construction, antenna keepout and component heights require sample measurements.

Component face up, eight-hole row at left and four-hole row at bottom. Bore coordinates from centre, +Y up; pads and solids from upper left, +Y down, mm.

### Connector study · 2026-12-23 · Color: PN532

- Gallery 1 and 5 show red board, separate 8-pin and 4-pin strips, cable, card and key fob. Gallery 2 shows the fob; 3 and 4 show board faces; 6 marks 41 x 43 mm.
- Expanded front image with eight-hole row left reads RSTO IRQ GND VCC SS MOSI MISO SCK from top to bottom; four-hole row at bottom reads GND VCC SDA SCL left to right. Two diagonal mounting holes are visible.
- The front also shows a vertical fine-pitch row of ten exposed positions to the right of the chip. Their identities and physical land construction are not legible in this listing. The two-position selector and printed mode table are visible.
- Seller claims level shifting and different interface logic levels; verify on actual board. The perimeter antenna geometry and keepout are not established by the simplified model.

Measure all locations and contact construction, verify labels, mode settings, exact IC, logic levels, PCB chamfers, antenna clearance and accessory fit.

### Physical checks

- Measure PCB, hole centres, connector pitch, antenna perimeter and keepout.
- Verify selector positions and pin assignments for each interface, component identity and voltage compatibility.
- Confirm which loose headers and cable are supplied and their installed heights.

Eight-row top to bottom and four-row left to right, local pad 1 at first position; fine contacts assigned individual J references top to bottom. Component face up, eight-position row left and four-position row bottom. RSTO IRQ GND VCC SS MOSI MISO SCK; bottom GND VCC SDA SCL; fine AUX1 to AUX10. Photo-estimated positions. Header pitch assumed 2.54 mm; fine contact centres follow approximately 1.27 mm photo spacing.

Component side up, eight-hole row left and four-hole row at bottom. Repeated supply legends and unlabelled fine positions are kept electrically independent. Local 2.54 mm 8-pin and 4-pin header patterns are candidates, pads-only because strips are supplied loose. Ten fine contacts are drawing locations only: actual copper/drills and function are unknown. Confirm fine row labels, actual pin geometry, mode switch settings, antenna keepout and voltage compatibility.

### Seller gallery

- Gallery shows a red board with perimeter antenna, two diagonally positioned mounting holes and a two-position DIP switch bank.
- Seller dimensioned front image labels 41 by 43 mm; verify physically.
- Front image shows SPI-labelled pads and a separate GND VCC SDA SCL group; selector table is visible but settings need confirmation.
- Seller describes I2C, SPI and HSU interfaces and claims an onboard level shifter; confirm with hardware.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
