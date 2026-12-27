<!-- oomp:readme:start -->
# LM2596 adjustable step-down converter · AI notes

Part ID `electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/3d2ea7](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress) · BIP39 **diamond inside switch garage** · MD5-6 `3D2EA7` · [OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_power_dc_to_dc_step_down_lm2596_48_mm_width_25_mm_height_blue_pcb_aliexpress)

[Exact item](https://www.aliexpress.com/item/1005010001439374.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 43.3 × 21.2 mm

[Taxonomy record](../../navigation/electronic/breakout/power/dc_to_dc/step_down/lm2596/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress`.

## Evidence and checks

Selected LM2596 option is described as an adjustable buck module and photographed as a blue PCB with a trimmer and input/output contacts.

**Front reference** · {&#x27;image&#x27;: &#x27;Gallery 3 at 800 square. Use input-side bore for registration.&#x27;, &#x27;corners_px&#x27;: &#91;&#91;252, 239&#93;, &#91;702, 424&#93;, &#91;595, 612&#93;, &#91;144, 421&#93;&#93;, &#x27;corners_mm&#x27;: &#91;&#91;0, 0&#93;, &#91;43.3, 0&#93;, &#91;43.3, 21.2&#93;, &#91;0, 21.2&#93;&#93;, &#x27;via_px&#x27;: &#91;307, 285&#93;, &#x27;via_mm&#x27;: &#91;6.49, 2.2&#93;, &#x27;error_px&#x27;: 4}

**Scale** · Gallery 3 arrows run parallel to the two outside laminate edges below and at right. The light grey corner lands end at board edges. Exclude laminate thickness. Four pixels on front and three on rear. Allow 0.55 mm for registration, about one diagonal reading in the less clear front view. Rear reading uncertainty about 1.03 mm excludes seller tolerance and lens errors. Stack assumed 1.6 mm, square corners. Material and actual tolerances unknown.

**Check** · Mirror rear X only. Held-out H1 residual 0.071 mm. Front H2 &#91;541,564&#93; maps to &#91;37.13,18.93&#93;, 0.53 mm from reverse. Front input minus &#91;167,413&#93;, output plus &#91;679,431&#93; and minus &#91;591,593&#93; give &#91;1.43,19.56&#93;, &#91;41.85,1.52&#93;, &#91;42.18,19.64&#93;, within 0.36 mm of rear. Input plus obscured on front in 3 but named in 5. Use all rear centres. Both views use the same scale. Reproduce with kicad_agents.photo_measure and --via-reflection x.

**Holes** · Rear near-plane widths 35 and 36 px give 3.30 and 3.32 mm. Front at y285 x288 to 326 and y564 x522 to 561 give 3.33 and 3.32 mm. Estimated upper and lower webs 0.57 and 0.85 mm within uncertainty. Verify both and screw head clearance by capacitors.

**Contacts** · Four light corner patches about 30 px wide or 3 mm. Centres measured on bright openings. Illustrate with inset 2.6 mm squares, actual edge gaps unresolved. Rear open pairs by cans about 15 px across and three filled joints about 17 px. Use 1.5 and 1.6 mm discs. Trimmer joints span 5.09 mm. Keep nets and drills unknown. Tiny regular via arrays excluded. No connector pitch assumed.

**Clearance** · Approximate centres from solder bases. Capacitors over rear pairs, trimmer over three rear joints, IC and inductor near front printed boxes. Inductor frame from about &#91;371,506&#93; to &#91;499,566&#93; on lower edge and &#91;560,460&#93; at right in gallery 3. Check component heights, underside solder, brass screw access and thermal clearance.

Component side, input left and positives up. Millimetres right and down from upper left. Mounting offsets right and up from centre.

### Connector study · 2026-12-27 · 1PCS LM2596

Shenzhen Yuxinxin Electronic Technology Co., Ltd Store 1005010001439374. Read back Color 1PCS and Model Number LM2596. Gallery 1 shows two faces. Gallery 2, 3 and 4 show the component side with input at left. Gallery 3 and description 2 have 43.3 by 21.2 mm PCB arrows and 11.20 g, resolving the earlier scale gap. Gallery 5 has input at right with polarity, light and screw labels. Gallery 6 reverse has LM2596 DC-DC text, arrow, four corner lands, two large bores, two smaller pairs near the ends, trimmer joints and via arrays. Expanded Description 1 shows the front, 2 to 4 repeat gallery 3, 4 and 6. Panel 5 shows the 100 50V and 220 35V cans, 470 inductor, five-lead IC with apparent LM2596S, trimmer, indicator and 102. Panel 6 repeats gallery 5. No manual seen.

Title and description say 3 to 40 V, 1.5 to 35 V, description claims 2.5 A continuous, 3 A peak and no short protection. Adjustment guide says 4 to 35 V. Specification fields give 3.2 to 40 V, 1.25 to 35 V and 2 A continuous. Graphics claim 96 percent versus 92 in text. Verify all ratings, polarity, isolation, thermal design, trimmer direction and IC before use. Check land sizes, drill and fit.

### Physical checks

- Measure board outline and four contact locations and dimensions; verify polarity, component marking, mounting and safe current.

Input and output pairs then rear pairs top down and rear triplet left to right. Input left, output right. Both positives up. Rear shown through PCB. IN pair, OUT pair, A pair, B pair, T triplet. All centres from underside reflected to component view.

Component side up. Input at left, adjuster toward upper edge. No fitted headers. No LM2596 or 3296 local match. OOMP SS34 has a two-pad 4 mm footprint, symbol and model but diode code and package not verified. Do not substitute based on function alone. Chip identity, diode type, ratings, feedback circuit, rear connections and thermal limits.

### Seller gallery

- Seller describes IN+, IN−, OUT+, OUT− direct-solder contacts and an adjustable trimmer.
- Seller claims 3–40 V input, 1.5–35 V output and recommends up to 2.5 A continuous with cooling above about 10 W; electrical limits are not verified.

### Discrepancies

- Title and description give different voltage endpoints and instructions; confirm device and actual operating limits.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
