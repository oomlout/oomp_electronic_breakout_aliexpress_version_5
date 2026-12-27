<!-- oomp:readme:start -->
# WS2812 addressable RGB LED ring, 16 LEDs · AI notes

Part ID `electronic_breakout_output_display_led_ring_addressable_rgb_ws2812_16_led_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/293af2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_led_ring_addressable_rgb_ws2812_16_led_black_pcb_aliexpress) · BIP39 **circle stuff must icon** · MD5-6 `293AF2`

[Exact item](https://www.aliexpress.com/item/1005009175897882.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_led_ring_addressable_rgb_ws2812_16_led_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_led_ring_addressable_rgb_ws2812_16_led_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 68 × 68 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/led_ring/addressable_rgb/ws2812/16_led/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_led_ring_addressable_rgb_ws2812_16_led_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_led_ring_addressable_rgb_ws2812_16_led_black_pcb_aliexpress`.

## Evidence and checks

Seller title identifies WS2812 and selected option says 16LED; selected image shows a black ring with sixteen LED packages.

**Basis** · Reference photos under web_aliexpress/20261227_supplementary. In LED_RGB_ring_dettaglio-anello.jpg (640 by 360, +/-2 px), opening centres clockwise from top left &#91;&#91;207,104&#93;,&#91;435,102&#93;,&#91;444,259&#93;,&#91;199,258&#93;&#93;. Treat as corners of a centred rectangle. Map to (+/-1,+/-1) by homography. Fit squared half-spans a,b by least squares on a*x*x + b*y*y = 34^2 at outer rim &#91;&#91;173,185&#93;,&#91;320,42&#93;,&#91;471,185&#93;,&#91;322,333&#93;&#93;. Gives half-spans 27.01 and 18.22 mm. Independent inner rim &#91;&#91;203,185&#93;,&#91;320,69&#93;,&#91;440,185&#93;,&#91;322,302&#93;&#93; yields radii 27.00 to 27.53 mm. Rear image same calculation gives 18.11 and 27.00 mm. Selected front image independently gives 18.13 and 27.04 mm using apparent extrema &#91;&#91;363,630&#93;,&#91;624,423&#93;,&#91;889,630&#93;,&#91;620,859&#93;&#93; for radial fit only.

**Registration** · Use rear frame half-spans 18.1 and 27 mm. Opening offsets approximately (+/-18.1,+/-27) mm. Four centres are controls, not independent checks. Compare actual rim points along rectified axes, not the extrema of a rotated ellipse (those underestimate spans at about 65 mm). Hold out the interior horizontal chord through the centre. Allow 1 mm reference tolerance and 0.5 mm for edge reading. Primary projects 67.88 by 68.00 mm, rear 67.82 by 67.80. Estimated positions only. Front orientation defined by seeing through to the rear pads. A half turn is ambiguous without the back inscription.

**Limits** · Rear projected row gaps 2.57, 2.57 and 2.55 mm. About 12 by 5 px per rectangle with local scale around 0.23 mm/px. No exact copper or drill specification. Four openings are close to the outer edge. Omit drilling and edge tab remnants. Assume 1.6 mm laminate for illustration. Confirm thickness, material, LED orientation, envelope, tolerances, solder and edge clearance on sample.

LED face, model text behind bottom. Millimetres from upper left of bounding square, right and down.

### Connector study · 2026-12-27 · 16LED

- Cityking Store item 1005009175897882. Selected 16LED, ten gallery images, eight description panels, specifications and two-page generic consumer manual.
- Gallery 10 shows sixteen LEDs, four openings at alternating three and five intervals and outer passives. Gallery 2 lower right instead shows six contacts including IN and OUT. Exclude that artwork.
- Gallery 4 and panel 3 show WCMCU-2812B-8. Panel 8 only shows part of a reverse with four pads. Neither establishes the selected rear. Description mentions 5 V and chaining.
- Matching WCMCU-2812B-16 comparison supplies the conditional pad map and diameter estimates. Current outline generator supports annuli.

Reference match by geometry only. Confirm rear revision and all sizes on the delivered ring.

### Physical checks

- Measure outside and inside diameters, thickness, connection pad labels and LED orientation on the selected 16 LED ring; neither diameter was established in visible listing evidence.
- Confirm the exact WS2812 subvariant and electrical limits.

Down the rear pads as seen through the LED face. LED face. Rear model text at bottom. DI to DO on the left. Rear lands shown through the front.

LED side up. Read through to the rear, with the rear model inscription at bottom. OOMP 5050 candidate has VDD, DOUT, VSS and DIN on four SMD pads at x +/-2.45 and y +/-1.65 mm. No local STEP found or proof of exact LED revision or orientation. These device pads do not describe the wire lands. Driver revision, chain direction, power limits, bypass values and continuity.

### Seller gallery

- Seller distinguishes 8, 12, 16 and 24 LED options.
- Seller describes 5 V supply and data input and output for chaining.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
