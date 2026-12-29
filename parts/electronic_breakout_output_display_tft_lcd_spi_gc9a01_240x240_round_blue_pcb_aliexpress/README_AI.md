<!-- oomp:readme:start -->
# GC9A01 round 1.28 inch SPI display · AI notes

Part ID `electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/d9184e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress) · BIP39 **suit second nuclear news** · MD5-6 `D9184E`

[Exact item](https://www.aliexpress.com/item/1005012726166144.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 38 × 45.5 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/tft_lcd/spi/gc9a01/240x240/round/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress`.

## Evidence and checks

Selected 1PCS in gallery 1 and 7. Gallery 4 rear reads 240x240 and IC GC9A01. Seller specifications and panel 7 independently name that model within the listing.

**Registration** · Panel 8 PCB arrows give 38 x 45.5 mm and 1.60 PCB thickness. Tongue 22.92 mm wide. Two 2 mm bores spaced 19.26 mm symmetrically about X zero, 5.83 mm up from bottom. X = +/-19.26/2, Y = 5.83 - 45.5/2. Connector Y = 1.76 - 22.75 = -20.99 mm. Seven 1 mm holes at 2.54 mm pitch spanning 15.24 mm. Header pins 0.64 mm square. Backlight 35.6 +/-0.1 by 38.1 +/-0.1 mm, rear SMD max 1.2 mm. Board tolerance unknown.

**Outline** · D8 38 diameter body, 45.5 overall bare PCB, thickness 1.60. Tab 22.92 across, 11.32 high. R19 circle from (19,19) at X7.54 and 30.46 meets tab at Y34.155 vs dimension 34.18, a 0.025 mm rounding difference. Prefer analytic intersection. D2 corners turn within about 22 px or 1.02 mm. Use provisional R1. D7 overall 45.5 × 48 × 11.5 inconsistent, includes no clear PCB endpoints. Material and production tolerance unknown.

**Calibration** · D8 allow 1 px for centreline width. D2 allow 3 px, film covers east point. Least squares circle on blue rim Y210 to 909 every five pixels, B minus R &gt;32, G minus R &gt;16, R&lt;145. Skip right edge Y485–690. Centre (640.18,594.75), R409.09. Largest radial error 2.91 px. Right estimate 1049. D2 top and bottom are PCB edge, excluding substrate shadow. Nominal D8 centres adopted over D2 pin Y about 0.18 mm lower.

**Mounting** · D8 bores Ø2, spacing 19.26, 5.83 above base, 0.83 nominal web to straight side. G1 and D2 holes about 45 px in D2 or 2.09 mm inside about 66 px ring. Ring copper omitted. Check fastener head clearance at flex. No independent tolerance.

**Header** · PZ254-1-07-Z-8.5 per D9. D8 pitch 2.54, through Ø1, square posts 0.64. D2 VCC square right with six round lands. Local straight OOMP 7 pin machine footprint 1 mm drill and 1.7 lands. D2 roughly 37 px = 1.72. Minimum nominal bottom gap 1.76−0.85=0.91 mm. No fitted posts in 1PCS. D8 rear posts represent one assembly possibility. Verify plating and shoulder. Reject right angle and elongated variants.

**Internal** · D9 U2 bonded flex 12 positions. Under screen in D2. No external terminals on this flex established. D9 U3 candidate XC6206P332MR internal 3.3 rail. Five 1k series positions per diagram and apparent 102 on D4. R6 marked ambiguously, R11 reset pull-up, R8 option. No continuous wiring inferred.

**Rear estimate** · {&#x27;image&#x27;: &#x27;D4 1360 square, subtract 200 from X and 269 from Y for crop coordinates below.&#x27;, &#x27;method&#x27;: &#x27;Affine estimate for envelopes only. Map projected disc centre (415,342) and bores (843,458),(545,640) to (19,19), (9.37,39.67), (28.63,39.67). Check unused row ends (870,519) and (634,665) give (11.33,43.91) and (26.67,44.02). Shoulder pixels (444,597),(793,386) project to (30.16,33.94),(7.70,34.05). Allow about 0.5 mm for perspective and raised bodies.&#x27;, &#x27;upper_px&#x27;: &#91;&#91;355, 417&#93;, &#91;381, 398&#93;, &#91;432, 374&#93;, &#91;462, 349&#93;, &#91;492, 331&#93;, &#91;517, 314&#93;, &#91;543, 302&#93;, &#91;568, 287&#93;&#93;, &#x27;lower_px&#x27;: &#91;&#91;560, 521&#93;, &#91;582, 508&#93;, &#91;606, 494&#93;, &#91;628, 477&#93;, &#91;651, 465&#93;, &#91;676, 450&#93;&#93;}

Front LCD up, connector below. Positions in mm from virtual upper left with X right and Y down. Bores from bounding centre with Y up. Rear reflected once.

### Connector study · 2026-12-29 · 1PCS

Shop1103942526 Store 1005012726166144, selected 1PCS. G1 magnified, G1 to G8, expanded seller description and D1 to D9 rechecked. Archive 20261229T144852727396Z includes improved G4 and G6. D1 repeats D3. G1 and G7 single with loose strip. D2 bare row. D4 1.28” TFT VER1.0, 240×240, IC:GC9A01. D4 lower resistors marked like 102, R6 less clear. No linked manual.

### Physical checks

- Confirm curved outline to tongue transitions, tab corner radii, rear part heights, voltage limits and fitted header orientation.

Front left to right, physical pad 7 to 1. Screen up. Loose strip omitted. J1 maps H1 on D9. VCC is square pad 1. Loose straight strip. No header fitted.

LCD front and regulator rear. Seven bare lands. Inspected straight seven-way OOMP pads. Possible U3 electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_torex_xc6206p332mr. Three leads match but no readable part code. Population, voltage, stack, glass, pin fit, passives, flex and cable clearance.

### Seller gallery

- Gallery 2-3 and 8 show multipacks. Gallery 5 and 6 show the front, folded flex and empty pads. Rear carries a small regulator and passives. Panel 7 gives 0.135 mm dot pitch, 32.4 mm active diameter, two parallel white LEDs, typical 400 cd/m2 and operating -20 to +70 degrees C.
- Panel 9 shows XC6206P332MR regulator U3, H1 PZ254-1-07-Z-8.5, 3.3 V internal rail and reset network. Confirm markings and population.

### Discrepancies

- Panel 7 module dimensions 45.5 x 48 x 11.5 mm differ from panel 8 explicit PCB dimensions. Panel 8 shows a fitted header and both 11.3 and 11.50 depth references, but selected pins are loose.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
