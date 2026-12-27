<!-- oomp:readme:start -->
# MT3608 adjustable boost converter · AI notes

Part ID `electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/de3448](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress) · BIP39 **taste pelican column casino** · MD5-6 `DE3448`

[Exact item](https://www.aliexpress.com/item/1005008598209388.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 35.44 × 16 mm

[Taxonomy record](../../navigation/electronic/breakout/power/dc_to_dc/step_up/mt3608/adjustable/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress`.

## Evidence and checks

Seller title identifies adjustable MT3608 boost and selected image shows the compact four-pad layout.

**Note** · Panel 16 puts a 16 mm line across the bare short end excluding the screw. The long 37 mm line starts at the far top surface and ends at the bottom of the exposed near sidewall, roughly 35 pixels beyond the upper face. The detached 5 mm line does not isolate laminate thickness. Do not treat this angled image as a scale drawing. The generic 1 to 2 cm disclaimer is unusable as a PCB tolerance. Both front and rear fail a 37 by 16 mm bare aspect check with four pixels of picking error.

**Scale** · Apply only the seller short edge to two square-pixel, near-normal views. Straight sides and near-circular holes support this estimate. Four pixels cover fuzzy cut edges and small side drift. Front spans 951 by 431 px and rear 954 by 429 px, giving 35.304 and 35.580 mm. Use mean 35.44 mm. Endpoint propagation gives about 1 mm length reading error plus unknown systematic and seller errors. Using 37 mm instead would imply 16.77 and 16.64 mm short edges and shift the front VIN- centre about 1.7 mm. Check actual size before fitting.

**Edges** · Small rounded transitions about 20 to 27 px give a provisional common radius of 0.9 mm. No dedicated mounting holes on either face. Laminate thickness 1.6 mm is illustrative. Actual material and tolerances unknown.

**Contacts** · Average front and reflected rear centres. The input pair sits about 0.37 mm lower than the output pair. Keep the offset. Shared centres differ by at most 0.23 mm. Bright openings about 51 px across suggest 1.9 mm diameter. Visible rectangles about 130 by 80 px suggest 4.8 by 3 mm. Edge gaps at the input may approach zero. Plating, drills, copper bounds and polarity require verification.

**Access** · Three filled rear joints below the trimmer form a triangle. Mark visible solder extents around 50 px. No terminal numbering or wiper assignment proven. The screw projects below the long edge, with roughly 16 px visible beyond the edge in panel 8. Verify tool access, height, heat clearance and projection.

Component face with VOUT+ upper left, VIN+ upper right. Origin upper left, X right, Y down in mm. Reflect rear X once.

### Connector study · 2026-12-26 · 1 pcs

- Cityking Store. Confirmed 1 pcs under a title advertising ten. Gallery 1 is a montage, 2 to 5 are angled views and 6 to 13 are quantity illustrations. The selected photo is gallery 6. No other connector variant pictured.
- Expanded specifications list 2 to 24 V. Description claims over 93 percent efficiency, output above 5 V to 28 V and 2 A peak. The micro-USB paragraph does not match any pictured input. No manual displayed.
- The visible embedded seller table has two banners followed by fourteen photos. Panels 3 to 7 show the board against backgrounds, 8 is face-on, 9 to 13 angled, 14 rear, 15 handheld, 16 dimensioned. Input and output legends and trimmer match the selected option.
- Partial local capture 20261226T225031488314Z. Original panels 8, 14 and 16 and gallery 2 to 5 saved. Quantity thumbnails establish selection only. Other panels checked on screen.

Seller ratings untested. Verify operating limits, polarity, actual components and wiring before use.

### Physical checks

- Verify PCB dimensions, pad pitch and polarity, chip marking and usable electrical limits.

Output pair then input pair, each top down. Rear joints left to right as projected. Output left, input right. Positive contacts at top. Output, input and three trimmer joints. Trimmer on front. Three filled joints on rear.

Component side up with adjustment screw facing down. Rear joints projected to the front. Four exposed contacts have no fitted connector. Local catalogue returned no MT3608 or three-pad 3296 match. electronic_diode_schottky_sma_mdd_microdiode_semiconductor_ss34 has a symbol, two-pad 4 mm pattern and model. The faint SS34-like marking alone cannot confirm maker, package or orientation. No accepted match. Check chip code, trimmer value, output limits, current, thermal performance and internal connections.

### Seller gallery

- Blue PCB has a trimmer, inductor and two pads at each short end labeled input and output.
- Seller claims 2–24 V input, output above 5 V up to 28 V and 2 A peak; these claims require verification.

### Discrepancies

- Expanded description specifies 37 x 16 x 5 mm and mentions micro-USB input, while selected photo shows four end pads and no USB socket; applicability of dimensions and ratings to selected option is unclear.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
