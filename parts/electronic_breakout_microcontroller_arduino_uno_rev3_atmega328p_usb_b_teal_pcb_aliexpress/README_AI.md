<!-- oomp:readme:start -->
# Uno Rev3 A000066 with socketed ATmega328P · AI notes

Part ID `electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/159098](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress) · BIP39 **better luggage clip raise** · MD5-6 `159098`

[Exact item](https://www.aliexpress.com/item/1005008698494258.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 68.58 × 53.34 mm

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/arduino/uno/rev3/atmega328p/usb_b/teal_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress`.

## Evidence and checks

Red is the standalone R3 package with clear base in gallery 8. Blue selects a sensor kit in 4 and 9. Gallery 2 names A000066. Panels 3-4 show UNO R3 and panel 3 reads ATMEGA328P U.

**Registration** · Gallery 6 gives 68.4 x 53.2 mm with USB left, USB width 12 mm and jack width 8.9 mm. Comparison only as artwork differs. Exclude removable base and port overhangs from bare board dimensions.

**Attribution** · Arduino UNO R3 A000066 Rev3e, Arduino, CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/ . Adapted perimeter and positions for this simplified, unrouted study. Adapted geometry under the same licence.

**Outline** · Layer 20 converted as X,53.34−Y in mm with R1 on three corners and chamfers on the right. D3 and D4 outer limits exclude USB, DC and removable clear base. G6 old 68.4 × 53.2 would shift far limits 0.18 and 0.14 mm. Use Rev3e, supported by D4 silk. Nominal 1.6 illustrative stack. Material and tolerance unknown.

**Mounting** · CAD nominal 3.2. D3 upper left rim about 33 pixels or 3.26 mm. Minimum web by straight right side 0.94 mm. H3 lower right near shoulder. Verify clearance.

**Checks** · D3 and D4 allow 3 pixels for joint glare, shadow, edge chamfer and raised solder. Reading bounds ±0.61 and ±0.59 mm. D4 mean pitches on each shield row 2.547, 2.543, 2.543, 2.554. Gap IO8 to IO7 4.16 versus drawing 4.064. JP2 and four mounting holes compared across faces. D3 raised socket openings excluded as controls. PCB-side joints on D4 set the comparison.

**Connectors** · G6 width 12 USB and 8.9 jack close to reference packages. D3 USB extends about 78 px or 7.71 mm, DC extends about 31 px or 3.06 mm. Package silk estimates 6.34 and 1.80. D4 USB projects 66 px (6.38) and DC 21 px (2.03). Use larger front projection for clearance. Post height and connector depths uncertain.

**Candidate review** · Inspected OOMP electronic_connector_header_2_54_mm_pitch_through_hole_6_pin, 8_pin and 10_pin. Male strips with 1.70 round and square lands on 1.00 drill disagree with 8.5 high sockets with long pads and 0.85 drill in CAD. Dual_row_6_pin 2 × 3 header pitch matches but 1.7 mm mixed round and square on 1.00 drills differs from octagonal 1.55 on 0.95. No dual_row_4_pin local machine footprint. Retain markers only, not seller copper.

D3 front. USB at left, digital sockets above. X right and Y down from virtual upper left, mm. Mirror D4 X. Mounting offsets from centre, Y up.

### Connector study · 2026-12-29 · Red

Shop1104340325 Store 1005008698494258. Red selected, SKU G8 matches D2 single package. Blue G9 repeats G4 kit and remains outside study. Rechecked nine gallery entries, enlarged selection, expanded specifications and D1–4. Capture 20261229T142630082579Z missing duplicate G9 reviewed live. Video sampled at 1 s to 10 s shows generic chip promotion. D3 ATMEGA328P U, D4 enlarged UNO TH Rev3e. G5–7 older finish for comparison only. No claim of authenticity or actual manufacturing location. Arduino UNO R3 A000066 Rev3e, Arduino, CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/ . Adapted perimeter and positions for this simplified, unrouted study. Adapted geometry under the same licence.

### Physical checks

- Obtain matching revision mechanical outline, overhangs and offsets for staggered sockets and two 2x3 headers. Check USB controller and unused power contact.

Horizontal rows read rightward, vertical rows downward. USB left. Rear contacts projected through front. Digital, power and analog, USB ICSP, JP2, main ICSP, USB-B, jack and links. Rear markers except front reset link. Base omitted.

Front sockets and fitted ICSP pairs, empty JP2. Rear joints drawn as projected reference markers. No matching local 6/8/10-way upright socket, type B USB or barrel jack. OOMP dual row 6 pin copper mismatch. Available ATmega328P MU and AU are QFN and TQFP, not DIP. No 16U2 match. Reference design codes are leads only. Origin, suffixes, land shapes and drills, posts, actual supply path, reset and USB links, polarity, programming pin order and continuity.

### Seller gallery

- Gallery 3 and panel 1 show the clear support as a separate part. Panel 3 with USB left shows reset over USB, jack below, JP2 footprint, TX, RX, L and ON LEDs and four mounting bores. Right edge is stepped. Panel 4 reads UNO TH Rev3e and Designed and assembled in Italy, check small revision text.
- Gallery 6 depicts a socketed ATMEGA328P U. Seller claims Italian origin in title. Authenticity unverified.

### Discrepancies

- Specifications state Mainland China. Galleries 5-7 show older UNO artwork and different printing from UNO R3 in panels 3-4. Verify dimensional equivalence before CAD.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
