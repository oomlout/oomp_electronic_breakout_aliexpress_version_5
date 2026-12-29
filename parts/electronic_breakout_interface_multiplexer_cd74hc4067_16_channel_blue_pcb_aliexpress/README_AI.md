<!-- oomp:readme:start -->
# CD74HC4067 16-channel multiplexer · AI notes

Part ID `electronic_breakout_interface_multiplexer_cd74hc4067_16_channel_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/520a37](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_multiplexer_cd74hc4067_16_channel_blue_pcb_aliexpress) · BIP39 **faith faculty venture pride** · MD5-6 `520A37`

[Exact item](https://www.aliexpress.com/item/1005013760303966.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_multiplexer_cd74hc4067_16_channel_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_multiplexer_cd74hc4067_16_channel_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 41 × 18 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/multiplexer/cd74hc4067/16_channel/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_multiplexer_cd74hc4067_16_channel_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_multiplexer_cd74hc4067_16_channel_blue_pcb_aliexpress`.

## Evidence and checks

Selected 1pcs. Galleries 2-6 and description panel 1 agree on a blue board, two holes flanking the shorter row, a 24-lead IC and 16-Channel Analog Multiplexer legend.

**Registration** · Gallery 6 and panel 1 give 41 mm along the 16 contacts and 18 mm across the board. Component side up, two bores at top, C15 at lower left. Seller nominal only. Tolerance unknown.

**Scale** · D1 and G6 arrows at bare PCB edges. Use separate projective frames on 1000 × 7798 D1, actual corners excluding edge thickness. Allow ±3 px per pick for edge blur, glare and opening wall. Nominal dimensions, no stated tolerance. Square corners per G3–5, 1.6 mm thickness illustrative. Material unspecified.

**Checks** · G5 detailed D1 view projects 15 channel intervals to 38.45 mm. G3 reverse projects 38.49. Both within 0.6 mm of 38.10 comparison. Controls mean 2.560 front, 2.566 rear. Channel means 2.564 and 2.566. Mirrored square GND at upper right and both corner openings align. Use the clearer front centres and projected pitch rounded to 2.56, with reading allowances 1.13 front and 1.23 mm rear. Row pitch is an estimate, not a revised header standard.

**Mounting** · Front near inner left rim (76,3192)–(156,3192) and (116,3155)–(116,3230) give 3.73 and 3.82. Back same bore (285,7629)–(368,7629) and (327,7593)–(327,7667) give 3.75 and 3.72. Right opening appears same size. Use 3.75 mm tentative diameter. Web at top 0.675 mm and right 0.715 mm within image uncertainty. Check both before mounting.

**Candidate review** · Local electronic_connector_header_2_54_mm_pitch_through_hole_8_pin with square at GND and 16_pin with square at either end both have 1.7 mm lands and 1 mm drills. Top measured centres at 1.09 to 1.11 mm from edge give only 0.24 to 0.26 mm candidate gap versus 0.50 rule. Lower row ends measured 1.25 and 1.30 mm from side edges give 0.40 and 0.45 mm. Both lower endpoints are round. No fitted strips. Contact copper, plating and bores unresolved. Retain observed locations only.

G5 front, two bores at top. Upper left in mm, X right Y down. Mounting offsets from centre Y up. Rotate rear to put short row up then reflect X once.

### Connector study · 2026-12-29 · 1pcs

ZC Technology Store 1005013760303966. Switched 5pcs to 1pcs and checked six photos, magnified cover, G3 rear, G5 front and both expanded sections against capture 20261229T011013445713Z. D1 includes full-resolution front, underside, pin text and 41 × 18 mm arrows as G6. D2 store feedback only. Reject G1 distorted channel legends and four-sided package. G2–6 show a blue board with two bores flanking eight control positions opposite 16 channels. G5 square GND, 103 resistor, small tan component, pin dot toward C6. Reads HC4067 family at best. Use SIG on silk over DIG in D1 list. Voltage regulator category and conflicting temperatures remain unverified.

### Physical checks

- Derive bore centres and diameter, both pitches, row offsets and thickness. Confirm IC suffix, enable polarity, resistor connection and ratings.

Read upper then lower row from left to right. Component side. Bores up, square GND at right. SIG to GND then C15 down to C0. No strips fitted.

Two empty rows, square GND at top right. G5 front with C15 left. No posts installed. Inspected OOMP electronic_connector_header_2_54_mm_pitch_through_hole_8_pin and electronic_connector_header_2_54_mm_pitch_through_hole_16_pin symbols, straight footprints and STEP availability. Land shapes and margins unsupported. No connector bodies. Visible IC lead pitch about 0.65 mm. OOMP 74HCT4067PW118 differs in family and CD4067BM96 is a 1.27 mm SOIC. Neither assigned. Manufacturer, suffix, ratings, resistor connection, capacitor value, through-hole finish, clearances and continuity.

### Seller gallery

- Gallery 3 shows the bare back, galleries 4-5 show unpopulated pads, square GND, a resistor marked 103 and a small component across the supply. IC marking appears HC4067, full suffix uncertain.
- Panel 1 describes bidirectional switching between GND and VCC, 2-6 V operation, 70 ohm on resistance and 6 ns break before make at 4.5 V. Seller claims only.

### Discrepancies

- Gallery 1 has distorted lettering and a different package. Use gallery 5 and panel 1. Pin summary says DIG but photo and prose say SIG.
- Specifications classify as a voltage regulator and give -40 to +85 degrees C. Description says -55 to +125 degrees C. Neither verified.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
