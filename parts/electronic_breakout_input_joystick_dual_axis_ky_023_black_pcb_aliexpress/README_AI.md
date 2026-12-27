<!-- oomp:readme:start -->
# KY-023 dual-axis joystick, black PCB · AI notes

Part ID `electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/50187c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress) · BIP39 **exotic sentence aware music** · MD5-6 `50187C`

[Exact item](https://www.aliexpress.com/item/1005008086523681.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 33.1 × 26.1 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/input/joystick/dual_axis/ky_023/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress`.

## Evidence and checks

Selected 1pcs option and gallery show a black joystick PCB with black thumb cap, four corner holes and five-pin side header; listing identifies KY-023.

**Scale** · Estimate only. Use square pixels on the face-on front. Bare aspect 461/363 with the same four round inner openings, each 48 to 49 px on both axes. Rear corners projected onto this aspect and Y reflected give a 141.46 px equivalent length over four proposed 2.54 mm intervals. Factor 0.07182 mm per front pixel gives 33.11 by 26.07 mm. Rear gaps 2.74, 2.62, 2.41, 2.39 mm. Cross-axis spread 0.36 mm. A 2 mm pitch rescales every dimension by 2/2.54. The 35 by 32 and 34 by 26 mm pairs remain rejected. Allow about 5.8 mm in width and 4.9 mm in height from the conservative image readings alone. Sample required.

**Holes** · Use the front inner opening centres clockwise from top left. Subtract (385.5,256.5) px and reverse Y for centre offsets. Round to tenths, giving X -11.8 and 14.1 mm, Y 9.9 and -9.6 mm. The four unused rear centres agree within 0.30 mm. Inner spans 3.45 to 3.52 mm give a provisional 3.5 mm diameter. Outer silk circles excluded. Nominal webs left 3.0, right 0.7, top 1.4 and bottom 1.7 mm are all within reading uncertainty. Verify diameters, centres and screw clearance before drilling. Model square corners, tiny corner relief unresolved. Nominal 1.6 mm display thickness only. Material and tolerances unknown.

**Connectors** · J1 on the left. Five joints in the rear view give provisional X about 2.1 mm and Y 7.3 to 17.46 mm. All X margins are below the reading uncertainty. The first and last pins have no verified land or drill. The projecting posts extend about 5 mm beyond the left edge in the face-on panel. Check lead bend and plug clearance.

**Mechanism** · The front cap silhouette is roughly 370 px across near (390,234) px, about 27 mm across on the nominal plane. It is raised and no valid height or sweep is available. The switch and metal frame are internal. R5 on the reverse appears to be an unpopulated component position. Check switch bias, travel, cap fit, stem height and mounting head access.

Front with header left. Contacts from top left right and down, bores from centre right and up in mm.

### Connector study · 2026-12-27 · 1pcs

- YX Electronic Components Store. Verified 1pcs before and after the ten thumbnails. The video cover and gallery 2 show a group.
- Gallery 3, 4, 6 and selected 8 show HW-504, green mechanism, switch and the five bent pins. Gallery 7 has rear R5 and five joints. Remaining options show packs.
- Checked the four seller panels. Original first dimension panel and gallery 6 and 7 match the earlier 20261226T202348023563Z files byte for byte.
- Seller claims 3.3 to 5 V and two 10K axes. Specifications give n/a. Partial legends in 4 and 6 support the likely ground to switch order only.

All lengths depend on inferred 2.54 mm pitch and front aspect. Check the bore margins, pin map, voltage and mechanism on a sample.

### Physical checks

- Measure PCB dimensions and hole centres, header pitch and overhang.
- Measure joystick height and full stick travel and cap clearance.
- Verify signal order and potentiometer and switch details on the actual board.

Top to bottom from the ground end to the switch. Cap side. Bent pins left and push switch at bottom. One five-position row at the left. Solder joint centres from the reverse. Pin tips protrude to the left.

Header left and switch below the thumb cap. Reverse has the same header edge but switch joints at top. OOMP short and long horizontal five-pin headers are candidates. Short version uses the horizontal 1x05 model, five pads across 10.16 mm, 1.7 mm copper and 1 mm holes. The package length, header seating, drill sizes and pitch are unconfirmed. Use markers only. Check the 5V legend, actual supply, axis polarity, resistance, switch behaviour and R5 before wiring.

### Seller gallery

- Gallery shows black PCB, four corner mounting holes, side-facing five-pin header, joystick mechanism and cap.
- Seller describes two analog axes and a digital push switch and claims 3.3 to 5 V supply.
- Selected image has partial pin legends; exact signal order requires confirmation.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
