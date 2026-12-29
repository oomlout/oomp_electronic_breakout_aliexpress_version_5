<!-- oomp:readme:start -->
# ESP32 DevKitC V4 32D with USB-C and CP2102 · AI notes

Part ID `electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/c74916](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress) · BIP39 **shrug emerge matrix glad** · MD5-6 `C74916`

[Exact item](https://www.aliexpress.com/item/1005007820190456.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 27.6 × 47.9 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/esp32/devkitc/v4/32d/usb_c/38_pin/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress`.

## Evidence and checks

Gallery 9 selected 32D Type-C, one board. Black PCB, two 19-way rows, metal shield, integral antenna, USB-C between two switches. Enlarged device reads SILABS CP2102.

**Registration** · Gallery 5 shows Micro-USB sibling in portrait with port down. Its drawing gives 27.94 by 48.26 mm, 25.40 row span, 2.54 pitch, 18.00 antenna width and 6.04 projection. Comparison only. Verify matching Type-C substrate edges and header centres before use.

**Estimate** · D7 left face, carrier only x30–478 y150–928. J1 spans 743 pixels. Assuming 18 × 2.54 mm gives 0.06153 mm/px and 27.57 × 47.87 mm. Three pixel centre and edge allowance for solder highlights and edge blur implies ±0.60 and ±0.76 mm respectively, excluding lens and pitch errors. Use 27.6 × 47.9 as provisional. Black finish, material unknown. R0.8 corner estimate from 12–14 px rounding. Thickness 1.6 mm is a display assumption, verify on hardware.

**Checks** · D7 J1 and J2 gaps 2.46–2.58 mm, lateral drift up to 0.12 mm. Row span 25.41–25.54 mm. Module width 290 px or 17.85 mm. G6 scaled independently from right strip gives 27.52 × 47.85 and 25.39–25.47 row spacing. Same photo artwork, not independent evidence. D7 module projects 100 px or 6.15 mm above substrate. USB projects about 21 px or 1.29 mm below it. Do not average with D4.

**Usb** · D7 left shows 2 wide, 8 narrow and 2 wide solder tails, centre line y816. Inner spacing 0.49 to 0.55 mm. Outer pairs 0.86 and 0.80 mm. Tail designators are locations only. D7 right four shell locks near (666,834), (805,834), (666,902), (805,902) px, antenna up. Mechanical features only. Retain in photo coordinates because post housings hide the rear edges. No footprint, tab bonding or mating pin assignments inferred.

Component side with antenna at top and USB-C at bottom. Origin at upper left carrier edge, +X right and +Y down in mm.

### Connector study · 2026-12-29 · 32D Type-C, 1pcs

Reopened item 1005007820190456 at NEVER GIVE UP Store. Changed Only IPEX Antenna to 32D Type-C, retained 1pcs. Checked 31 gallery positions (G1 video cover repeats G2), enlarged G9 and reviewed expanded specifications plus 17 description panels. Local images in web_aliexpress/20261229T130112545325Z. G1/G2 cover present as D1. G6 left and D6–7 left show the 38-way board with CP2102, 117C marking, EN, Boot, LED, two three-lead devices, double line around spare module lands and integral PCB antenna. D7 right has ESP32, rear posts, matching reversed legends and four USB shell anchors. D10 matches G9 oblique. D2–5, D8–9 and D11 include a Micro connector or generic family material. D12–17 are seller and shipment information. No linked manual seen. Stock, exact module suffix, voltage and flash unverified.

### Physical checks

- Verify substrate length, row offsets, antenna and USB projections, underside and possible bores on this Type-C option.
- Confirm flash, regulator, module marking and contact map including the silicon-specific restrictions on flash pins.

J1 left and J2 right, each top to bottom. J3 to J5 are the twelve USB tails, left to right. Components up. Antenna at top, USB-C below. Left 19, right 19, USB tail groups of 2, 8 and 2. Fitted strips under the board. Board-side joints only. USB opens toward bottom.

Two underside post strips observed. Survey board-side centres from the component face. No header bodies, copper or drilling. USB opens down. electronic_connector_header_2_54_mm_pitch_through_hole_19_pin has local symbol, 19 pads in one column at 2.54 mm and model. This is a scale candidate only. Fitted straight posts exclude right-angle variants, but pin length, drill and actual pitch are unknown. The S3, WROVER and 32E N8 module candidates do not establish 32D. CP2102 GMR candidate has 29 pads including centre and a model but lacks a local symbol. CP2102N is a different type. USB-C 12 and 16 pin candidates lack machine footprints and do not confirm the observed stagger of joint widths. Shield suffix, bridge package and authenticity, voltage limits, regulator type, USB pinout, shell connection, LED polarity, switches, flash and continuity. Verify all before use.

### Seller gallery

- Gallery cover identifies DevKitC V4 with 38 pins, CP2102 and advertised 4 MB flash. Specifications say 5 V supply. Signal levels and fitted memory unverified.
- Gallery 6 shows the Type-C board beside an independent ESP32/V4 terminal adapter. Gallery 8 is the default antenna accessory. Exclude 32U, Micro, adapter, cable and kit options.
- Selected USB end reads EN, Boot, 5V, CMD, D3, D2 opposite CLK, D0, D1, 15, 2, 0. Enlarged bridge reads SILABS CP2102. Check regulator marking and shield suffix.

### Discrepancies

- Gallery 3 to 5 and 7 show or describe Micro USB. Do not assume that layout or all pin assignments transfer to Type-C.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
