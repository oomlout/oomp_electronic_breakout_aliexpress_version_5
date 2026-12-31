<!-- oomp:readme:start -->
# CH376S USB host module · AI notes

Part ID `electronic_breakout_interface_storage_usb_host_ch376s_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/886681](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_storage_usb_host_ch376s_blue_pcb_aliexpress) · BIP39 **mask cross evidence awesome** · MD5-6 `886681`

[Exact item](https://www.aliexpress.com/item/1005007582284920.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_storage_usb_host_ch376s_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_storage_usb_host_ch376s_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 47 × 30 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/storage/usb_host/ch376s/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_storage_usb_host_ch376s_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_storage_usb_host_ch376s_blue_pcb_aliexpress`.

## Evidence and checks

Single pictured module. G2 and G3 caption CH376S and match G6 with USB-A opposite a 2 by 8 header. Distinct from microSD and SPI flash boards.

Roboyol PCB arrows. G5 rectified outer header 17.57 mm vs 17.78 for seven 2.54 spaces. Inner 17.59. Bore projection about 2.4 to 2.5. G6 top left bore partly shadowed. Mount offsets estimated individually. Round corners R2 and 1.6 thickness assumed. Socket overhang about 1.5 mm.

Component side in mm from upper left, Y down. Mounting centres relative to centre, Y up.

### Connector study · 2026-12-31 · Single pictured module

- Shop5596144 Store single pictured CH376S. G5 Scd2dd6128c9 and G6 Sc25704a0b71, G7 Sd22d5e4c49f, all three panels match. D2 2x8 bus, serial or parallel by jumper, 12 MHz and 1117 type 3.3 V regulator. Generic SOP specification and RF sheet do not establish variant.
- G5 rear rotate 180 then mirror X to G6. Four USB tails have wider end gaps. Two shell posts flank them. G7 yellow shunt covers two pins near crystal, RX at free end.

### Physical checks

- Confirm device marking, header pitch, USB overhang, shunt positions, supply limits and mounting dimensions.

Local positions in physical order. Header left, crystal above, USB opens right. Two columns down then shunt across. USB joints and shell from top. Header left, crystal above, USB opens right.

Header left, crystal above, USB opens right. No verified USB footprint. Lead labels follow solder order only. Three-pin group likely shared UART and mode pins. Check USB tail order, supply and jumper before use.

### Seller gallery

- G5 underside confirms 16 header joints, four corner bores, three jumper joints, four USB contacts and shell tabs. G6 shows yellow shunt and D1.
- D2 claims serial or parallel selection, 12 MHz oscillator and 3.3 V 1117 regulator. G6, G7 and D3 resolve header labels.

### Discrepancies

- Chip top code too faint for independent suffix confirmation. Seller PDF concerns RF connectors.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
