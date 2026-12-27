<!-- oomp:readme:start -->
# TP4056 USB-C lithium charger with protection · AI notes

Part ID `electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/a023f5](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress) · BIP39 **parent cabbage field much** · MD5-6 `A023F5`

[Exact item](https://www.aliexpress.com/item/1005012528599442.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15 × 20 mm

[Taxonomy record](../../navigation/electronic/breakout/power/battery_charger/lithium/tp4056/usb_c/protected/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress`.

## Evidence and checks

Selected image shows a black USB-C board with OUT- and B- pads, two positive pads and a small device; listing title identifies TP4056 with protection.

**Note** · Seller gallery 4 states 2 x 1.5 x 0.5 cm for module. With USB-C at top use provisional 15 mm width and 20 mm height for bare PCB; whether the 20 mm includes port overhang is unconfirmed.

**Estimate** · Gallery 6 selected option near normal: apparent PCB spans x=172..329 and y=189..390 pixels. Separate X and Y scaling 15/157 and 20/201 mm per pixel: input lands near (183,221) and (320,221) give &#91;1.05,3.18&#93; and &#91;14.14,3.18&#93; mm; lower lands near (183,380),(212,380),(292,380),(320,380) give &#91;1.05,19.00&#93;,&#91;3.82,19.00&#93;,&#91;11.46,19.00&#93;,&#91;14.14,19.00&#93; mm. Rough contact shape and size estimated at 1.5 mm square. Rounded values are not measurements.

**Limits** · Module dimensions may include port overhang; PCB thickness 1.6 mm, square corners, land size and component heights are assumptions. Photographs do not conclusively establish land drill or positive-pad continuity.

**Contact review** · Rechecked the configured NovaLink 1PCS listing in the visible browser on 2026-12-23. Gallery 3 and 5 show round input contacts and four square contacts at the opposite edge. Gallery 4 and expanded seller description give the module dimensions only. The zoomed option shows the six bright centres. No copper dimensions or drill schedule are supplied. Retain the prior 1.5 mm illustrative extents and centre estimates in the drawing. Treating those extents as copper would give 0.11 to 0.30 mm edge gaps versus the 0.50 mm rule. Verify actual land dimensions, drilling and edge clearance before footprint design.

Component side up, USB-C at top; PCB X right and Y down from upper left, mm. There are no inferred mounting holes.

### Connector study · 2026-12-23 · Color: 1PCS

- Gallery 1 compatibility illustration; 2 staged power-bank scene; 3 oblique board image; 4 states 2 x 1.5 x 0.5 cm; 5 shows component and reverse faces; 6 and selected 1PCS image show the black board.
- Component side with USB-C at top has IN− at upper left and IN+ at upper right. Opposite edge left to right is OUT−, B−, and two contacts adjacent to a plus sign; the two positive contacts are not distinguished or assumed connected.
- Reverse image has Voltage 4.2V and Current 1A text. Seller title says TP4056 with protection; the IC markings and circuit are not legible enough to confirm either.
- Seller description says Type-C, 5–6 V supply, 3.7 V lithium battery, and module size 2 x 0.5 x 1.5 cm. These are claims, not verified electrical limits.

Bare PCB versus module overall size, solder land diameters and whether the visible white centres are drilled, USB-C contacts, two positive contacts, chip marking and charge/protection behaviour require a physical sample. Model does not reproduce USB opening, internal contacts, copper traces, LED or small passives.

### Physical checks

- Verify the positive pad connections, controller and protection components and the actual charge current on the selected board.
- Measure bare PCB dimensions, port overhang and pad centres, and check the protection behaviour before use.

Input contacts left and right, then four opposite-edge lands left to right. Board numbers are study positions. Component side up, USB-C at top and four lands below. IN−, IN+; OUT−, B−, positive-side A, positive-side B. Contact centres estimated against provisional 15 x 20 mm outline. Single-land pitch values set the printed symbol span only.

Component face up, USB-C upper edge, four battery/output lands at lower edge. Every observed external land is kept electrically separate. No local solder-land match. Six independent schematic contacts correspond to labelled F.Fab outlines at photo-estimated centres. Drills and copper patterns are unknown. USB-C is an estimated clearance solid with no confirmed connector match. Verify actual outline, USB port and land geometry, polarity and continuity, fitted components, safe charging and protection behaviour.

### Seller gallery

- Selected photograph shows USB-C, separate OUT- and B- pads, two pads on the positive side and a plus marking.
- Listing title claims TP4056 charging and discharge protection; component markings and protection behaviour are not verified from the photograph.
- Gallery claims overall dimensions 2 x 1.5 x 0.5 cm; whether those dimensions include USB-C overhang is not clear.
- Seller description lists Type-C and 3.7 V lithium batteries.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
