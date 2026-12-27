<!-- oomp:readme:start -->
# RCWL-0516 microwave motion sensor · AI notes

Part ID `electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/9ed077](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress) · BIP39 **paddle lonely this current** · MD5-6 `9ED077`

[Exact item](https://www.aliexpress.com/item/1005004514421669.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 35.8 × 17.3 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/motion/microwave_radar/rcwl_0516/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress`.

## Evidence and checks

Seller title and pack identify RCWL-0516. Enlarged rear silk appears to read REWL-0516. This study identifies the pictured board by layout and listing, pending actual revision confirmation.

**Initial** · Exact listing dimensioned two-face image labels 35.8 x 17.3 mm PCB. Confirm with independent scale and specimen.

**Estimate** · Gallery 3 arrows terminate at the lower bare PCB edges. The front spans 362 by 174 pixels, about 0.099 by 0.0994 mm per pixel. Rear spans 362 by 173 pixels. Both pass the aspect test with 2 px picking uncertainty, about 0.41 mm per axis excluding image distortion.

**Registration** · Five-way edge at right on both images. The diagonal CDS pair goes from upper left to lower left. Rotate the raw rear 180 degrees before mirroring X. This flips only Y and recovers component-side CDS through 3V3.

**Spacing** · Front four intervals each 26 px, about 2.59 mm. Back 26 to 27 px. Use the front estimate without assuming a header standard. The diagonal CDS pair is two independent positions. Rear adjustment lands are estimated from the rear only.

**Apertures** · Six repeated large openings are visible through the board in galleries 2 and 4. Model as provisional circular cutouts using the mounting pattern field. White openings about 19 to 20 px across in gallery 3 suggest approximately 1.9 mm with edge uncertainty around 0.4 mm. Fastener use and plating unknown. Thin outer webs fall within reading error. Never drill from this study.

**Limits** · The two panels share one source. Square corners and 1.6 mm thickness are illustrative assumptions. Verify every size on a sample.

Main IC face up with edge row on right. Contacts from top left, X right and Y down. Hole offsets from centre, Y up. All mm.

### Connector study · 2026-12-26 · 10pcs

- HNX DIY Electronic Store, exact item in visible browser. One ten-piece pack with no variant selector. Quantities below apply to one board. Gallery 1 shows green modules and 10PCS. Gallery 2 shows both faces at an angle and the open perimeter holes.
- Gallery 3 enlarged shows the upper rear with 3V3 GND OUT VIN CDS top to bottom, U2, R-GN, R-CDS and C-TM. The model text appears REWL-0516. The lower component face and gallery 4 read CDS VIN OUT GND 3V3. Zoom shows two bare holes in a separate CDS outline, a meander, a small three-lead package, passives marked 223 and a 16-lead body with no reliable code.
- Expanded specifications say SMD, Alarm and Voltage Regulator. Expanded description identifies a Doppler sensor, RCWL-9196, 4-28V and a 3.3V supply output. No numeric voltage in the specification field. Only gallery pictures used for geometry.

Verify variant, antenna clearance, rear adjustment pads, actual voltage limits, six openings and contact sizes. Model includes no wiring.

### Physical checks

- Check the actual model and IC codes, regulator, supply range, output drive and all CDS connections. Establish adjustment functions and values independently.
- Measure the narrow webs, all six apertures and intended use before selecting fixings. Keep hardware clear of both antenna faces. Material and tolerances unknown.
- Verify PCB dimensions, edge holes, antenna clearance, connection labels and component heights.

J1 top down. CDS pair left to right. Rear positions projected to front. Main IC up. Antenna left and five contacts right. J1 CDS VIN OUT GND 3V3. J4 left to right. J5 and J6 top down in front view. Estimated from gallery 3. About 0.41 mm image reading error per axis.

Main IC up, meander at left. Rear pads projected through the board. No local RCWL match. Bare locations only. No fitted header or established connector pattern. Supply limits, CDS circuit, output type, timing, component values, grounding and clearance on both faces.

### Seller gallery

- On 2026-12-26 the four gallery images matched the four description photos in order. The saved originals are 1000 x 1000 pixels. Keep earlier enlarged-view coordinates tied to their original capture.
- Green rectangular PCB has a printed antenna trace and a row of connection holes at one end.
- No protruding PIR lens is pictured.
- Seller description identifies RCWL-9196 and claims 4–28 V operating range and a 3.3 V output; buyer reports VIN 5–12 V. Both ranges are unverified.

### Discrepancies

- Gallery 3 rear appears marked REWL-0516. Seller calls the module RCWL-0516. Specifications classify it as Voltage Regulator despite the radar description.
- Seller 4–28 V input claim and buyer 5–12 V advice differ; verify the fitted board and regulator.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
