<!-- oomp:readme:start -->
# TJA1050 standalone CAN transceiver · AI notes

Part ID `electronic_breakout_interface_can_bus_transceiver_tja1050_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d70996](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_can_bus_transceiver_tja1050_green_pcb_aliexpress) · BIP39 **strike erosion near eager** · MD5-6 `D70996`

[Exact item](https://www.aliexpress.com/item/1005012979326190.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_can_bus_transceiver_tja1050_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_can_bus_transceiver_tja1050_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 29.1 × 11.1 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/can_bus/transceiver/tja1050/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_can_bus_transceiver_tja1050_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_can_bus_transceiver_tja1050_green_pcb_aliexpress`.

## Evidence and checks

Xinchengbei Store single module. G5 shows one NXP device with a 1050-family marking. No crystal, MCP2515 or SPI connector. G6 has only six solder joints. The blue VP230 module has additional bus pins.

G3 arrows. G6 rear solder spans about 7.76 for host and 5.24 for terminal support stated 2.54 and likely 5.08 pitches. G5 pin projection about 6.6 and terminal overhang about 1.2 mm. Assume thickness 1.6. No tolerance.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Single pictured module

- Xinchengbei Store sole green module. G3 S2fac8f86410 arrows. G5 S02a1bd82545 NXP 1050 family and 121 resistor. G6 Sd96f08771e1 rear CHAN literal label and TXD square. D1 S4c3b06edc1a. Supply 4.75-5.25 stated, regulator classification inconsistent.

### Physical checks

- Verify CHAN, terminal pitch and offsets, termination and logic levels. Confirm dimensions, thickness and drills on a sample.

Local positions in physical order. G5 rotated clockwise. Host left, blue block right. Host down then terminal down. G5 rotated clockwise. Host left, blue block right.

G5 rotated clockwise. Host left, blue block right. 301 type body estimate, terminal could be 5.0. CHAN likely CANH only. R1 may terminate bus. Check CHAN, R1 and logic compatibility.

### Seller gallery

- G6 reverse with terminal at left reads CHAN and CANL down the left, TXD, GND, VCC, RXD down the right. TXD has a square pad. No mounting bores. G5 R1 reads 121.
- Description specifies fitted 2.54 mm logic pins, a 301 terminal block and 4.75–5.25 V supply. Treat claimed 3.3 V compatibility as unverified.

### Discrepancies

- CHAN is the actual first terminal legend. CANH is a plausible interpretation pending continuity. Generic regulator category conflicts with chip and connector markings.
- Description rounds the module to 29 × 11 mm. Use the more precise G3 dimension lines provisionally.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
