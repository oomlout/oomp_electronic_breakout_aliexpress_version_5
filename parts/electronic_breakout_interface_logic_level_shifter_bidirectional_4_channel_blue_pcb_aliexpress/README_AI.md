<!-- oomp:readme:start -->
# Four-channel bidirectional logic level shifter · AI notes

Part ID `electronic_breakout_interface_logic_level_shifter_bidirectional_4_channel_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/5b9e1f](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_logic_level_shifter_bidirectional_4_channel_blue_pcb_aliexpress) · BIP39 **fortune valley shove bachelor** · MD5-6 `5B9E1F`

[Exact item](https://www.aliexpress.com/item/1005012826711321.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_logic_level_shifter_bidirectional_4_channel_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_logic_level_shifter_bidirectional_4_channel_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15 × 12.8 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/logic_level_shifter/bidirectional/4_channel/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_logic_level_shifter_bidirectional_4_channel_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_logic_level_shifter_bidirectional_4_channel_blue_pcb_aliexpress`.

## Evidence and checks

Seller identifies four-channel bidirectional converter and pictures a blue dual-row board.

**Seller** · Gallery 1 labels selected blue board 15 x 12.8 mm; thickness 1.6 mm and square outline assumed.

**Photo estimate** · Gallery 2 near-face-on rear board bounds approximately x198..295, y234..312 pixels. Six centres span x207..288 and row centres y239 and 304; 15/97 and 12.8/78 mm per pixel give pitch approximately 2.50 mm, row centres y0.8 and y11.5, and first centre x1.1 after reversing rear X. Estimation uncertainty is at least one pixel plus seller/image distortion. Board edges require specimen measurement.

**Limits** · Rows are exposed holes with loose header strip. Actual copper, drill sizes, electrical mapping, local axes and pair wiring need sample verification. Regulator and LED claims are disputed.

Component side up, row 1 at top and row 2 at bottom; X right, Y down from board upper left, mm.

### Connector study · 2026-12-23 · Color: 1PCS

- Gallery 1 states 15 x 12.8 mm on the blue board, shows two six-position rows and a separate header strip.
- Gallery 2 shows both rear rows, each six centres. Labels are left positional because the low-resolution images and conflicting seller description do not establish every physical signal.

Verify all row labels, centres, copper and drills, loose header fit and whether separate supplies are required.

### Physical checks

- Verify pin pitch, row separation, signal order, component markings and seller dimensions.
- Resolve whether the selected board has an onboard regulator or needs both low- and high-voltage supplies.

Each row numbers locations left to right, component-side view. Component face up, two rows at top and bottom; rear mirrored once. J1 and J2 are positional aliases, not verified signal names. Seller dimension and rear image give approximate 2.50 mm contact pitch and 10.7 mm row separation.

Component face up, two six-position rows at top and bottom. Rear view mirrored once. The header strip is loose. The contact holes have no established copper or drill geometry; each row is represented by six surveyed locations only. Actual row functions, continuity, supply requirements and claimed regulator and LED.

### Seller gallery

- Blue PCB has two rows of six holes and a separate strip of header pins.
- Seller image labels the PCB 15 by 12.8 mm.

### Discrepancies

- Seller description claims an onboard 3.3 V LDO, LED and reverse protection, whereas selected image appears to show four MOSFETs and resistors; fitted regulation and required supply connections are unconfirmed.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
