<!-- oomp:readme:start -->
# W5500 Ethernet module with RJ45 socket · AI notes

Part ID `electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/669621](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress) · BIP39 **grief rain dream story** · MD5-6 `669621`

[Exact item](https://www.aliexpress.com/item/1005013701038947.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 25 × 23 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/ethernet/spi/w5500/rj45/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress`.

## Evidence and checks

Seller title identifies W5500 Ethernet module compatible with WIZ820io; photograph shows green carrier with large RJ45 socket and two yellow pin rows.

**Note** · Gallery 6 shows 25 mm along header rows and 23 mm across. The description separately states 23 by 25 mm PCB and 28.5 by 23 by 24 mm assembly. About 3.5 mm extra overall length toward the jack opening if the header end stays flush. Do not use this as a plug clearance. Material, thickness, corner finish and tolerances unknown. Draw square corners and 1.6 mm thickness for illustration only.

**Registration** · Gallery 3 has all four controller-side corners. Transfer the small through via beside V455 to each reverse photo, swapping which via is held out. Gallery 6 is rotated relative to gallery 2. Three exposed corners and one via support a local affine fit. Test a different via, all four visible edge segments and the two shared jack feet. The 0.45 mm check threshold allows about six pixels at the photographed PCB scale. Largest edge or held-out residuals 0.129 and 0.160 mm respectively. End pair agrees to 0.21 mm. Gallery 2 shows only a short top edge by the first corner. No contacts inferred by the hidden corner. Approximate reading allowances of 1.37 and 1.32 mm exclude seller error, distortion and part variation. Verify J1, J2 and every jack tail against actual edges and copper. No edge clearance is established.

**Aperture observations** · Gallery 3 controller side. Two dark circles beside Active and Link at pixels (222,310) and (283,507) project to approximately (2.35,5.23) and (2.40,18.27) mm. Possible occupied jack locator holes. Diameter and depth unknown. No confirmed free mounting holes. Omit from cut geometry.

**Contacts** · Six joints each row span 12.72 mm. J1 gaps 2.48 to 2.57 mm, J2 gaps 2.50 to 2.61 mm. Cross-axis spreads under 0.08 mm. Approximate row separation 20.72 mm. Twelve jack feet in one line along the far edge include two wider-spaced ends at each side and eight closer middle positions. Keep middle observations in two groups of four for printing. Tabs are broad silver rectangles estimated at about 4.5 by 2.5 mm each from their visible portions, partially covered by the folded shield. No confirmed copper extent or drill.

Controller side with socket facing left. Top left is zero, X right and Y down in mm.

### Connector study · 2026-12-26 · W5500, 1 Pcs

- Omico Liludin Store. Selected W5500 and 1 Pcs, magnified option and confirmed both after one reload. Specifications say 3.3V, DIP and Liludin. No manual seen.
- Gallery 1 and 4 show two faces. Gallery 2 repeats the selected jack side. Gallery 3 shows W5500 Lite, Active, Link, J1, J2, V455, two 202 markings and a controller marked W5500. Gallery 5 shows the jack mouth. Gallery 6 shows arrows, joints and HR961160C 2449.
- J1 from mouth end reads G G MO SCK CS NT. Last marking looks like NT, possibly part of INT. J2 from mouth end reads G V V NC RST MI. The compact legends are provisional and may omit obscured characters. Square end joint nearest mouth on each.
- Seller describes two single rows, SPI, external 3.3 V and more than 200 mA supply capacity. Five volt I/O tolerance and WIZ820io compatibility are untested claims. Description also uses USR-ES1. Do not assume equivalent pinouts.
- Description panels 1 and 2 give feature text. Panels 3 and 4 show dimensions with an accuracy warning. Panels 5 to 7 show paired views. First two panels and some gallery images viewed on screen only. Gallery 2 and 3 saved separately at 800 pixels despite 960 in the URL.

Check delivered revision, pin names, voltage and signal direction before connecting. No verified mating pin or shield connections.

### Physical checks

- Measure two fitted header rows and establish every physical signal order, jack location and insertion clearance; confirm chip marking and magnetics.
- Verify seller 3.3 V supply and 5 V I/O tolerance claims on actual module.

J1 and J2 left to right. Jack tails top to bottom. Controller up. Jack opens left. Rear contacts projected. Upper header, lower header, twelve rear feet in four groups, upper and lower shield tabs. All positions viewed from the controller side. Match the G end of each header to the jack mouth.

Controller and yellow posts above, HR961160C jack underneath with mouth facing left. Local electronic_connector_header_2_54_mm_pitch_through_hole_6_pin and electronic_connector_header_long_2_54_mm_pitch_through_hole_6_pin each provide a six-pad symbol, footprint and straight model. The photo pitch is compatible with both but neither length, lead drills, land diameters nor edge margins are established. No accepted footprint. No local RJ45 or W5500 candidate found. Do not substitute a generic through-hole jack for the observed bent tail line. Check W5500 identity, HR961160C construction, posts, LEDs, clearances and pin functions. No internal traces inferred.

### Seller gallery

- RJ45 jack is mounted directly on the compact board; two pin rows are on the component side.
- Seller specifies 3.3 V; WIZ820io compatibility is a seller claim requiring verification.
- Expanded description gives PCB size 23 x 25 mm and complete assembly 28.5 x 23 x 24 mm; it claims 3.3 V supply with I/O 5 V tolerance.
- Two fitted pin rows and shielded RJ45 are visible, but the physical labels and jack pin mapping are not readable from selected photographs.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
