<!-- oomp:readme:start -->
# RC522 SPI RFID reader module · AI notes

Part ID `electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/a1231d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress) · BIP39 **patrol body dose bundle** · MD5-6 `A1231D`

[Exact item](https://www.aliexpress.com/item/1005006144976719.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 40 × 60 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/rfid/reader/mfrc522/spi/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress`.

## Evidence and checks

Selected RC522 option shows a blue rectangular RFID-RC522 board marked HW-126, an eight-position header row and PCB antenna, alongside a card and key fob.

**Note** · Seller description claims 40 x 60 mm for standard RC522. Width is assigned parallel to the short header edge and height along the long board edge based on the selected image; verify on the actual PCB.

**Estimate** · Gallery 2 near-normal component face: PCB spans approximately x=95..249 and y=165..401 pixels. Applying seller 40/154 and 60/236 mm per pixel separately, estimated hole centres at (107,227), (237,227), (122,373), (223,373) correspond to roughly (3.1,15.8), (36.9,15.8), (7.0,52.9), (33.2,52.9) mm from upper left. Bores about 12 pixels suggest approximately 3 mm; all estimates are low confidence. Header spans roughly 68 pixels between outer pad centres, consistent with assumed 7 x 2.54 mm.

**Limits** · Seller gives module size, not a dimensioned bare PCB drawing; thickness 1.6 mm and square corners are study assumptions. Photo estimates are not measured, and backside is not shown.

Component face up, connector along top. Mounting hole coordinates from board centre with +Y up; connector and clearance coordinates from upper left with +Y down, in mm.

### Connector study · 2026-12-22 · Color: RC522

- Gallery 1 and 5 show the separate black MINI variant, excluded. Gallery 2 and selected option show blue HW-126 with antenna, four apparent bores, straight and bent loose headers, separate card and fob.
- Gallery 3 shows component face; gallery 4 shows it obliquely. No clear reverse face is provided.
- Zoomed gallery 2, left to right on component side: 3.3V, RST, GND, IRQ, MISO, MOSI, SCK, SDA; SDA pad is square. PCB has HW-126 and RFID-RC522 markings.
- Seller description claims 40 x 60 mm and SPI; dimensions and electrical characteristics not physically verified.

Header is loose; no fitted orientation is established. IC top marking and rear routing are unreadable. Confirm hole count, diameters, centres and pin identities on a sample.

### Physical checks

- Measure the antenna board outline, mounting-hole centres and header position and check actual pin labels and orientation.
- Verify the fitted controller and electrical interface on the supplied revision.

Board positions left to right; square SDA pad is local pad 1 at right. Component side up; host row at top; antenna below. 3.3V RST GND IRQ MISO MOSI SCK SDA, left to right. Assume 2.54 mm pitch and estimate square pad centre at &#91;30, 2.3&#93; mm. Header provided loose.

Photo component face with header at top; pad 1 assigned to square SDA pad. Local 1x08 straight header has eight numbered 2.54 mm through-hole pads and symbol; model and orientation are candidates only, so only pads are represented. No IC, resonator or passive is identified by an exact supported package. Actual IC marking, fitted header direction, reverse side, component heights, conductor continuity and mounting dimensions require verification.

### Seller gallery

- The selected RC522 image shows the blue HW-126 reader board, PCB antenna, header pads, separate card and fob; the listing also offers a distinct MINI RC522.
- The seller description identifies SPI host communication and 13.56 MHz operation for the standard reader, and claims dimensions 40 x 60 mm.
- The blue standard reader image has mounting holes near the middle of the long sides; exact centres and all visible circular features need confirmation.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
