<!-- oomp:readme:start -->
# Raspberry Pi GPIO-T Plus V2.4 · AI notes

Part ID `electronic_breakout_interface_expansion_gpio_raspberry_pi_t_cobbler_40_pin_v2_4_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/256878](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_expansion_gpio_raspberry_pi_t_cobbler_40_pin_v2_4_blue_pcb_aliexpress) · BIP39 **century duck august barely** · MD5-6 `256878`

[Exact item](https://www.aliexpress.com/item/1005003222353618.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_expansion_gpio_raspberry_pi_t_cobbler_40_pin_v2_4_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_expansion_gpio_raspberry_pi_t_cobbler_40_pin_v2_4_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 57.8 × 72.8 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/interface/expansion/gpio/raspberry_pi/t_cobbler/40_pin/v2_4/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_expansion_gpio_raspberry_pi_t_cobbler_40_pin_v2_4_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_expansion_gpio_raspberry_pi_t_cobbler_40_pin_v2_4_blue_pcb_aliexpress`.

## Evidence and checks

GPIO Board selected instead of the default cable. Gallery 9 matches the blue T shape, keyed crossbar, J1 and J2 stem rows and four bores. Gallery 8 reads PI GPIO-T Plus V2.4 and rear gallery 4 also says V2.4. Distinct from screw terminal and sensor expansion shields.

J1 first Y is (276 - 179) / 398 x 72.8 = 17.74 mm. Rear G4 437 x 550 bare outline. 365 px across 19 IDC intervals. Shoulders at 122 px, stem about 152 px. G8 stem span 261 px over 19 intervals with 82 px row separation. About 15.16 mm across vs nominal 15.24. G4 openings about 21 to 22 px. Upper edge on G8 is close to housing, use rear for outline. Outer radii about 2.4 mm and inner about 1.3 from rear edge transitions. Assume 1.6 mm laminate.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · GPIO Board

- Caturda Flagship Store Store. Changed GPIO Cable F-F to GPIO Board and confirmed selected H2061fb45336. Ten gallery IDs match. Specifications list a 20 cm cable, not a board size. G8 kit shows upright PI GPIO-T Plus V2.4 legends. G4 V2.4 rear and G9 fitted posts agree.
- 80 drawing-only contacts. G4 square at rear upper left corresponds to front upper right. Key notch at top in G8. Cable orientation and IDC mapping require continuity checks.

### Physical checks

- Measure both widths and lengths of T, inside radii, four bores and row offsets. Confirm keyed pin 1, fitted heights, routing and signal names.

Local positions in physical order. T upright, IDC on front, open key above, posts beneath. J1/J2 downward. J3/J4 upper and lower rows left to right from front. T upright, IDC on front, open key above, posts beneath.

T upright, IDC on front, open key above, posts beneath. 20-pin single row candidate checks the grid only. No verified shroud footprint, post height, copper profile or pad 1 shape. Check IDC numbering, cable orientation and GPIO continuity.

### Seller gallery

- Galleries 3 and 9 show fitted pins extending to the rear. Gallery 4 shows the two rows of twenty joints at the crossbar and rear label Design for RPi 3B+/3B/2B V2.4.
- Gallery 8 shows J1 from +3.3V to GND and J2 from +5V to P21 with the crossbar up. The description lists the board separately as option 2.

### Discrepancies

- 20 cm refers to the cable in other options. Listing compatibility claims span more hosts than the rear marking.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
