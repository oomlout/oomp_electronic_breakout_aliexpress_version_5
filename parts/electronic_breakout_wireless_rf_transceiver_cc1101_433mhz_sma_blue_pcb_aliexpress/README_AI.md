<!-- oomp:readme:start -->
# CC1101 433 MHz SMA radio module, blue PCB · AI notes

Part ID `electronic_breakout_wireless_rf_transceiver_cc1101_433mhz_sma_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/ac41ce](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_rf_transceiver_cc1101_433mhz_sma_blue_pcb_aliexpress) · BIP39 **proof attack plunge pupil** · MD5-6 `AC41CE`

[Exact item](https://www.aliexpress.com/item/1005009014782065.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_wireless_rf_transceiver_cc1101_433mhz_sma_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_wireless_rf_transceiver_cc1101_433mhz_sma_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15 × 28 mm

[Taxonomy record](../../navigation/electronic/breakout/wireless/rf_transceiver/cc1101/433mhz/sma/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_wireless_rf_transceiver_cc1101_433mhz_sma_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_wireless_rf_transceiver_cc1101_433mhz_sma_blue_pcb_aliexpress`.

## Evidence and checks

Selected type-1 option and gallery show blue board with edge SMA connector, two holes and dual-row pins; listing identifies CC1101 433 MHz.

**Scale** · Seller panel 4 and SMA family size give 15 x 28 mm. Gallery 9 corners exclude board thickness. The control-free horizontal solder spans are 7.70 and 7.84 mm for three inferred 2.54 mm intervals. Column spacing down the board is about 2.5 to 2.6 mm. Both axes agree within the 3 px reads. Front plane residual 0.084 mm. Rear H2 transfer checks two exposed vias on its edge side at 0.23 and 0.21 mm and four edge segments within 0.24 mm. Mirror rear X once. Tolerances, material and lens error unknown. Square corners and 1.6 mm thickness for display only.

**Holes** · Front H1 (2.48,20.22) and H2 (12.42,20.27) mm give centre offsets (-5.02,-6.22) and (4.92,-6.27) mm. Use tenths. The near inner rim of H1 spans 3.24 mm from innerL to innerR. Use 3.2 mm for the two visually equal openings provisionally. The outer plated rings are larger. About 0.9 and 1.0 mm nominal edge webs. Check both bores, purpose, isolation, head space and actual edge gaps. H1 front reading allowance 0.92 mm and H2 rear allowance 1.77 mm each exceed the respective web. These estimates cannot establish clearance. Measure both edges on a sample before drilling.

**Connectors** · Rear header housing with two banks of front solder feet. J1 is 7,5,3,1 and J2 is 8,6,4,2. Interior numbers inferred from end legends. Use a provisional 2.54 mm grid starting at (3.5,1.5). J3 represents three front SMA joints at about 3 mm intervals. J4 represents two rear tabs at 5.4 mm spacing. J5 is the round gold spot near the crystal. J6 is a rear solder spot between the tabs, possibly the centre termination. Preserve each separately pending continuity tests. Nominal 1.2 to 2 mm symbols indicate locations only. Threaded jack exits downwards. Check barrel projection, board thickness, pin length and detachable antenna sweep on hardware.

Component view, header up. Contacts from upper left right and down. Bores from centre right and up in mm.

### Connector study · 2026-12-27 · type-1

- HNX DIY Electronic Store, item 1005009014782065. Changed type-2 to type-1. Rechecked after manual failed to load.
- Gallery 1 comparison, 2 short SMA, 3 and 7 spring, 4 and 8 long hinged, 5 short, 6 E07-M1101D reverse, 9 selected short antenna.
- Description 1 compares variants, 2 shows the chosen board, 3 spring, 4 matching SMA board with different antenna. Blue mask, 433M, 1/2 and 7/8 end legends.
- Generic voltage regulator and DIP fields conflict with radio identity. No verified supply, pin function or chip marking.

Check all dimensions, pin functions and radio limits on a sample. Earlier gallery order differs.

### Physical checks

- Measure PCB size, hole centres, connector overhang and antenna clearance.
- Confirm header pitch and pinout, CC1101 marking and operating voltage on the selected board.
- Verify antenna type and frequency suitability and whether it is supplied as pictured.

Guide numbers are local. P labels follow the PCB numbering. Chip side, header at top, SMA at bottom. Outer header, inner header, front SMA, rear tabs and two spots. Rear posts shown through front. The P1 corner is upper right.

Chip side up, header at top and SMA at bottom. The local OOMP four and eight pin straight symbols and machine footprints use single rows, 2.54 mm pitch, 1 mm drills and vertical 1x04 or 1x08 bodies. Neither matches one 2x4 housing. The edge SMA machine folder has no verified master. Preserve all locations as drawing markers. Verify chip code, polarity, pin map, crystal frequency, supply and antenna match.

### Seller gallery

- Selected type-1 image shows a blue PCB, edge SMA connector, removable antenna, two holes and dual-row header.
- Seller description claims a 387 to 464 MHz module and 1.8 to 3.6 V working voltage; verify on actual hardware.
- Other listing options show a spring antenna or alternate antenna and must not be treated as the selected option.

### Discrepancies

- Seller also lists broader 315/433/868/915 MHz family bands; do not infer all bands for this 433 MHz board.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
