<!-- oomp:readme:start -->
# MAX3232 RS232 to TTL female DB9 adapter · AI notes

Part ID `electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/3e3093](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress) · BIP39 **dilemma loyal world banner** · MD5-6 `3E3093`

[Exact item](https://www.aliexpress.com/item/1005008264187706.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 31.1 × 26.7 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/interface/serial/rs232_ttl/max3232/db9_female/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress`.

## Evidence and checks

Seller title identifies MAX3232 and option identifies female RS232; image shows blue PCB with right-angle D-sub connector facing outward and a header on the opposite edge.

**Prior** · Seller image labels 31.3 by 28.0 mm. Arrows detached on assembly photo. Supersede old unconfirmed PCB values.

**Scale** · Rotate gallery 5 rear to TTL up and mirror X once. At three assumed 2.54 mm steps in 84.4 px, laminate estimates 31.05 x 26.71 mm. Reading allowances 2.96 and 2.63 mm. Gallery 6 gives 31.19 x 27.26 mm with 3.56 and 3.20 mm uncertainty. Use larger gallery 5 and retain the other as a consistency check. Both may share artwork. Material unknown, square corners and 1.6 mm thickness assumed.

**Bores** · White apertures at both upper corners in gallery 5, bright cores equivalent to 26.2 and 25.5 px above 218 on all RGB channels, approximately 2.36 and 2.30 mm. Gallery 6 right aperture 19.4 px or about 2.5 mm. Estimate 2.4 mm for display, excluding silver surrounds. Verify plating and use. Projected centres rounded to &#91;1.7,1.9&#93; and &#91;28.8,1.6&#93; from upper left. Minimum nominal web 0.4 mm. All X and Y webs, host and lug edge margins are within photo uncertainty. No screw, drill or clearance recommendation.

**Serial** · Five-tail span 11.06 and 11.11 mm, four-tail span 8.45 and 8.47 mm. Estimate 3.05 mm between row axes. Two distinct retention joints about 48 by 23 px in gallery 5, 25.08 mm between centres. No grounding assumed. Front header legends viewed directly. A and B indices describe solder positions left to right, not numbered sockets or signal assignments.

**Projection** · In gallery 5, shell lip endpoints near &#91;495,596&#93; and &#91;604,506&#93; project near Y 35 to 36 mm in the PCB frame, posts by &#91;414,638&#93; and &#91;656,431&#93; near Y 33 to 34 mm. Allow roughly 9 mm beyond bottom in this view. Gallery 6 suggests less, about 7 mm. Off-plane parallax and height unknown. Socket faces outward parallel to board. Plug approaches from +Y. Verify complete envelope, jackscrews, TTL post length and cable clearance on a specimen.

Chip face, TTL above, socket below. Millimetres right and down from upper left except bore offsets right and up from centre.

### Connector study · 2026-12-27 · RS232 Female

- Re-selected HONGWEIWEI Factory Store item 1005008264187706. Seven gallery positions and six description images, no further face views or manual.
- Gallery 1 shows MAX3232 on U1, VCC RXD TXD GND with header above chip. Seller title also mentions MAX232. Verify fitted part and suffix.
- The seller lists TX RX VCC GND as functions. Use physical silk order and keep RXD and TXD direction unresolved. Seller supply and output wording differs.
- Images 5 and 6 show the four host joints, nine socket tails and two separate elongated shell fixings. All rear markers shown through the component side.

Assumed scale. Verify both corner holes, header edge, lugs, mating contact mapping, voltage and signal direction on hardware.

### Physical checks

- Confirm DB9 socket contacts and pin numbering, connector dimensions, hole centres, header signals and exact PCB dimensions on a physical sample.
- Obtain a clear selected-board pin map or physically trace all four TTL pins and the nine D-sub contacts; resolve the buyer-reported TX/RX direction ambiguity.

Left to right by row, then left and right shell joints. Chip face. TTL above, socket below. TTL, five tails, four tails, then lugs. J2 and J3 share one DB9 socket. Rear joints through front.

TTL row along top, female connector opening out of bottom edge. View solder side through PCB. Local OOMP straight four-way header has symbol, four pads, 2.54 mm grid and model. Right angle alternatives disagree with upright strip. No matching OOMP D-sub found. No transfer of footprint, drill, or tail numbers. Trace both serial directions, socket contacts, shell grounding, D1 function and logic levels. Verify actual IC.

### Seller gallery

- DB9 is on one edge, projects outward parallel to the board, and the opposite edge carries the logic header.
- Seller specifies 3.3 to 5 V supply.
- Expanded seller description lists TTL signals TX RX VCC GND but does not establish their physical order; reverse image shows four header solder joints and nine D-sub solder joints.
- A buyer review reports TX/RX labels may describe what to connect rather than signal direction; this is an unverified report.

### Discrepancies

- Title also mentions MAX232; verify the fitted chip marking.
- Physical header signal order and DB9 contact mapping are not legible in the selected listing photos; TX/RX direction is disputed by a buyer.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
