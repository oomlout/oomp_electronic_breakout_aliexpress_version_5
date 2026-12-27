<!-- oomp:readme:start -->
# MAX9814 automatic gain microphone amplifier · AI notes

Part ID `electronic_breakout_sensor_sound_microphone_amplifier_agc_max9814_purple_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/ff16e2](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_sound_microphone_amplifier_agc_max9814_purple_pcb_aliexpress) · BIP39 **yellow require rose turtle** · MD5-6 `FF16E2`

[Exact item](https://www.aliexpress.com/item/1005006468621971.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_sound_microphone_amplifier_agc_max9814_purple_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_sound_microphone_amplifier_agc_max9814_purple_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 25.4 × 14.097 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/sound/microphone_amplifier/agc/max9814/purple_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_sound_microphone_amplifier_agc_max9814_purple_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_sound_microphone_amplifier_agc_max9814_purple_pcb_aliexpress`.

## Evidence and checks

Seller separates MAX9814 from MAX4466; selected option shows purple microphone board with MAX9814 marking and gain-related labels.

**Outline** · Reference aspect 1.802. Gallery 3 projected edge lengths roughly 450 by 218 px with greater foreshortening on the short axis. Intersect straight sections at &#91;86,427&#93;, &#91;440,149&#93;, &#91;581,318&#93;, &#91;208,607&#93;. Exclude bevel, shadow and rounded corners. Both gold discs project to &#91;5.41,12.58&#93; and &#91;15.76,1.64&#93; against fiducials &#91;5.461,12.192&#93;, &#91;15.494,1.651&#93;. Projected solder pair at X 20.5 and Y 5.89/8.58 matches nominal X 20.161 and Y 5.685/8.285 within 0.5 mm each. Gallery 2 turns over about the long axis, reversing the row top to bottom. Capsule hides an edge there. No second calibration. Retain reference precision only for registration. Assumed 1.6 mm stock. Material and tolerances unknown.

**Contacts** · Independent row span 10.611 vs 10.16 mm. Residual 0.451 within 0.5 mm limit for two centres at about 16 px/mm and four pixels per reading. Intervals 2.68, 2.63, 2.68, 2.62. X spread 0.046. Last contact projects 0.50 mm lower than nominal. Overall estimated reading uncertainty 1.68 mm. Use documented layout only as a comparison model. Exclude elevated parts and loose strip as scales. Check possible board size difference before mating. The IC centre is above the calibration plane.

**Holes** · Projected &#91;23.77,2.04&#93;, &#91;23.66,12.45&#93; vs nominal &#91;23.368,2.032&#93;, &#91;23.368,12.065&#93;. Use reference drill as an estimated opening only. Edge web about 0.93 mm. Capsule to bore edge about 1.3 mm. Confirm plating, head, washer, nut, acoustic access and PCB edge clearances. Small gold discs are fiducials on reference, excluded from drilling.

Amplifier up, J1 left, GND top. Millimetres right and down from top left. Hole offsets right and up from centre.

### Connector study · 2026-12-27 · MAX9814

Realpoy Module Wholesale Store item 1005006468621971. Changed MAX4466 to MAX9814 and read back. Seven gallery positions. First compares two boards. 2 and 7 show the selected microphone face and separate five-pin strip. 3 shows the amplifier face marked MAX9814, AGC Mic Amp and adafruit! with two large openings, two small gold discs, five round contacts and two solder joints at the microphone end. 4 to 6 are MAX4466. Read both expanded Description panels. The 20.8 x 13.8 x 7.5 dimensions in panel 1 belong to MAX4466. Panel 2 gives MAX9814 chip claims including 3 x 3 mm TDFN14, 2.7 to 5.5 V and 40/50/60 dB gain. Specifications combine the variants and use generic regulator wording. Two-page manual lacks a model. No independent seller board dimensions.

The layout matches an Adafruit design. Origin, revision and scale on the supplied copy are unverified. Verify the carrier, pin order, drills, capsule height, actual device, gain straps and supply limits before use.

### Physical checks

- Measure the selected MAX9814 board outline, hole centres and microphone envelope, and verify fitted IC marking and gain and attack-release connections.

From top to bottom on the left. Local pad 1 is GND. Amplifier face up. Five pads left, microphone underneath at right. GND VDD GAIN OUT AR. Estimated from matching reference layout. Loose strip omitted.

Amplifier face up. Microphone underneath. Loose straight strip omitted. OOMP five-pin straight header has a symbol, 1 x 5 machine-solder grid and model. Same 2.54 mm pitch and 1 mm drill as reference. OOMP uses 1.7 mm lands and rectangular pad 1 vs 1.9304 mm round reference lands. Seller shows round pads. Nominal OOMP copper to left edge 0.547 mm but rectangular GND at &#91;1.397,2.159&#93; leaves only 0.422 mm to the arc in DRC vs 0.5 mm rule. Straight side gap 0.37 to 0.41 mm over observed X, less for the corner. Reference round lands would leave just 0.432 mm nominal on the left. Photo cannot resolve actual copper, drill or web at this precision. Reject the rectangular pad and do not transfer a reference drill pattern to the pictured copy. Local J1 corresponds to Eagle J2. Right-angle alternatives conflict with straight strip. Pin length unknown. Fitted device marking, control states, voltage, bias, continuity and exact connector dimensions.

### Seller gallery

- Board has an electret microphone at one end, mounting holes and five header pads.
- Images show gain and attack-release labelling; pin order and chip marking need close physical confirmation.
- Selected MAX9814 photograph shows five unsoldered contacts labelled A/R, GAIN, OUT, VDD and GND, and a separate five-pin header.
- Selected variant images are oblique and have no reliable board dimensions or microphone height; the listing also shows a physically different MAX4466 option.

### Discrepancies

- Platform AI overview implies one board supports both MAX4466 and MAX9814; seller actually offers distinct options.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
