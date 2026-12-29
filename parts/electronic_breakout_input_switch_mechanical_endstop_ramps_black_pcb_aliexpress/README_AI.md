<!-- oomp:readme:start -->
# RAMPS horizontal mechanical endstop · AI notes

Part ID `electronic_breakout_input_switch_mechanical_endstop_ramps_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/cd434c](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_input_switch_mechanical_endstop_ramps_black_pcb_aliexpress) · BIP39 **snap bounce chief wild** · MD5-6 `CD434C`

[Exact item](https://www.aliexpress.com/item/1005007505331720.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_input_switch_mechanical_endstop_ramps_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_input_switch_mechanical_endstop_ramps_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 27 × 13 mm

[Taxonomy record](../../navigation/electronic/breakout/input/switch/mechanical_endstop/ramps/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_input_switch_mechanical_endstop_ramps_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_input_switch_mechanical_endstop_ramps_black_pcb_aliexpress`.

## Evidence and checks

Single listing. Gallery 1, 2 and 4 show the S1 lever switch fitted to the black board. Gallery 5 matches description panel 3 with J2 and two ears.

**Registration** · Gallery 5 and panel 3, switch up and J2 down. Overall 27 x 13 mm, 20 mm bore spacing, central tongue 13 mm wide and 6 mm long. Assuming centred ears, bar height 13 - 6 = 7 mm and radius 3.5 mm give tentative hole centres (-10,3) and (10,3) mm from outline centre with Y up. Large drawn rings appear to be annuli, not drill diameters. Tolerance unknown.

**Outline** · D3 bar height 13−6=7. Equal semicircular ends R3.5 inferred from 27−20 and symmetry. Tongue from X7 to 20. Width scale 27/606 and height scale 13/291 agree within 0.3 percent. Lower corners appear square. Thickness 1.6 illustrative. Substrate, plating, tolerances and underside unknown.

**Mounting** · D3 grey circles about 135 px = 6.02 mm represent rings. D4 near-rim transects suggest 3.25 to 3.49 mm openings. G1 about 48 to 49 pixels across opening vs 89 across metal, about 3.3. Use provisional 3.3 ±0.4 reading allowance, not an inferred tolerance or fastener guarantee. Web about 1.85 nominal, ring to edge about 0.5.

**Contact review** · D3 observed centred J2 pad boxes about 1.8 × 3.0 with square on S at right. J2 V to S span 4.99. Measured mean 2.495. Cannot rule out 2.54. electronic_connector_jst_xh_2_5_mm_pitch_through_hole_right_angle_3_pin_jst_s3b_xh_a has 0.95 drill, 1.7 × 1.95 lands, first roundrect on left, then two ovals when shroud points down. Does not match the right hand square on D3. Candidate pad bottom gap about 1.43 mm vs drawn 0.87. No copper or drilling. S1 appears oblong, no slot sizes known. Small circle at D3 (263,295) also seen G1 near C. Possible via, no indication of terminal or mount.

**Switch** · G1 and D4 C, NO, NC on body left to right with actuator above. Three joints line up with S1. Roles inferred at switch only, not cable output logic or voltage. Black package marking appears 1A 125V AC. No verified switch identity or module rating. Local switch search found no verified lever model.

**D4 comparison** · {&#x27;image&#x27;: &#x27;description-04.avif 800 square&#x27;, &#x27;controls_px&#x27;: &#91;&#91;536, 556&#93;, &#91;262, 348&#93;, &#91;414, 274&#93;, &#91;590, 407&#93;&#93;, &#x27;controls_mm&#x27;: &#91;&#91;3.5, 3.5&#93;, &#91;23.5, 3.5&#93;, &#91;20, 13&#93;, &#91;7, 13&#93;&#93;, &#x27;method&#x27;: &#x27;plane_projector using metal ring centres and two lower tongue corners. Error about 4 px for solder and edge readings. Held out S1 span within 0.65 mm (two reading errors plus extrapolation). Not independent of D3 scale.&#x27;, &#x27;S1&#x27;: &#x27;455,508 to 320,405 gives 9.87 vs 10.0.&#x27;, &#x27;J2&#x27;: &#x27;510,398 to 441,346 gives 5.07 vs 5.0.&#x27;, &#x27;H1&#x27;: &#x27;X504–565 at Y556 and Y530–583 at X536 gives 3.49 and 3.33.&#x27;, &#x27;H2&#x27;: &#x27;X232–292 at Y348 and Y324–375 at X262 gives 3.41 and 3.26. Dark rim to exposed upper bore, ignore displaced white background.&#x27;}

Component face as D3. Lever up. X right and Y down in mm from projected top left corner. Bore offsets centre based with Y up.

### Connector study · 2026-12-29 · Single pictured module

SANMaker 3DFactory Store, item 1005007505331720, no selector. G1 enlarged, G1–5 and expanded specifications and D1–6 rechecked against 20261229T011855391751Z. No manual. G1 enlarged body C, NO, NC consistent with D4. G5 repeats D3. D4 S1 and J2 match G1. G3 black cable ends differ from G1. Optical wording in registration conflicts with the physical actuator.

### Physical checks

- Verify actual hole diameters, ear profile, J2 pitch and key, switch travel envelope and normally open or closed wiring. Do not infer polarity from cable colours.

Left to right across S1 then J2. Lever above, cable exits below. Front view. J1 denotes S1 body leads. J2 is the cable connector. Front. Raised bodies extend past both PCB edges.

S1 over upper edge, J2 mouth points down and projects off tongue. JST S3B-XH-A lead only. J2 drawing disagrees with OOMP pads. Lever type unknown. Pin logic, supply, wiring, passives, diode type, action, lead slot sizes and shroud fit.

### Seller gallery

- Gallery 3 is the cable. Title claims one metre. Panel 4 shows three soldered switch leads, a metal lever and red actuator. Switch legend appears 1A 125V AC, not a verified board rating.
- Panel 3 identifies R4, D2, R5 and C2. Panel 4 appears to show 0 on R4 and 101 on R5. J2 has three right-angle pins.

### Discrepancies

- Description names a Lerdge Optical Endstop, but title, limit switch specification, photos and mechanical drawing show a lever-operated switch. Cable end colours differ.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
