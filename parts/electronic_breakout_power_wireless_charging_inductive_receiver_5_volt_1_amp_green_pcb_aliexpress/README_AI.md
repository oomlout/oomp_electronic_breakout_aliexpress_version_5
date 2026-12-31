<!-- oomp:readme:start -->
# 5 V 1 A inductive receiver board · AI notes

Part ID `electronic_breakout_power_wireless_charging_inductive_receiver_5_volt_1_amp_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/b70db7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_wireless_charging_inductive_receiver_5_volt_1_amp_green_pcb_aliexpress) · BIP39 **require horror survey figure** · MD5-6 `B70DB7`

[Exact item](https://www.aliexpress.com/item/1005013056953212.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_wireless_charging_inductive_receiver_5_volt_1_amp_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_wireless_charging_inductive_receiver_5_volt_1_amp_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23.5 × 10 mm

[Taxonomy record](../../navigation/electronic/breakout/power/wireless_charging/inductive_receiver/5_volt/1_amp/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_wireless_charging_inductive_receiver_5_volt_1_amp_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_wireless_charging_inductive_receiver_5_volt_1_amp_green_pcb_aliexpress`.

## Evidence and checks

5V1A selected. Gallery 8 explicitly identifies the lower PCB as the 5V1A receiver, distinct from the shorter transmitter above and the 2 A boards in gallery 9. No matching inductive receiver in catalogue.

**Basis** · Selected receiver image gives 23.5 x 10 mm; description rounds length to 24 mm, use image value. Listing describes 1 A coil 38 mm outside, 28 mm inside, 1.3 mm thickness. Four solder connection centres are visual estimates; PCB thickness and chip height illustrative.

**Uncertainty** · Coil offset and lead path are flexible; actual pad copper, board thickness and output polarity require sample measurement.

Receiver component face, coil left and output wires right; X right Y down from upper left.

### Connector study · 2026-12-30 · 5V1A

5V1A selected. Seller option photograph identifies lower PCB as receiver, 2.35 x 1 cm, with coil on left and red/black output leads on right; upper shorter PCB is transmitter.

### Physical checks

- Resolve receiver length and check PCB thickness, winding and lead clearances, IC identity, polarity, pad centres and mounting provisions.

Each end top to bottom; study numbering only. Receiver component face, coil left, output wires right. Coil A/B; red/black output leads. Connection centres estimated; flexible wires and coil not positioned rigidly.

Polarity, current rating, coil connection net, IC marking and thermal limits unverified.

### Seller gallery

- Component side with coil to left has coil leads on left and red over black output leads on right. Eight-lead IC and an inductor visible.
- Description quotes 38 mm OD, 28 mm ID and 1.3 mm thickness for the 1 A coils. Seller rates receiver for 1 A.

### Discrepancies

- Receiver length 23.5 mm on selected photo vs 24 mm in description. Text gives 5.5 mm module height, not PCB thickness. Numbered connections in description include transmitter, do not infer receiver mapping.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
