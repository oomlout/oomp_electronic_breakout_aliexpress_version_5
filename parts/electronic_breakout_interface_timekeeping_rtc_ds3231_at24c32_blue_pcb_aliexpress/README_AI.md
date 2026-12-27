<!-- oomp:readme:start -->
# DS3231 AT24C32 real-time clock module, blue PCB · AI notes

Part ID `electronic_breakout_interface_timekeeping_rtc_ds3231_at24c32_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/0f47a1](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_timekeeping_rtc_ds3231_at24c32_blue_pcb_aliexpress) · BIP39 **aunt dial fly person** · MD5-6 `0F47A1`

[Exact item](https://www.aliexpress.com/item/1005012408387206.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_timekeeping_rtc_ds3231_at24c32_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_timekeeping_rtc_ds3231_at24c32_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 38 × 22 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/timekeeping/rtc/ds3231/at24c32/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_timekeeping_rtc_ds3231_at24c32_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_timekeeping_rtc_ds3231_at24c32_blue_pcb_aliexpress`.

## Evidence and checks

Selected DS3231 Module option shows blue rectangular board with coin-cell holder, three visible mounting holes, fitted six-pin header and four exposed end contacts; seller identifies DS3231 and AT24C32.

**Seller** · Seller description states 38 x 22 x 14 mm overall; outline taken as provisional 38 x 22 mm.

**Photo** · Straight-on gallery image spans x163–409, y205–351 pixels, with visible hole centers approximately (190,218), (361,218), (361,340), equivalent to &#91;4.1,2.0&#93;, &#91;30.6,2.0&#93;, &#91;30.6,20.3&#93; mm. Approximate hole diameter 2.1 mm. No fourth hole is visible at lower left.

**Connections** · Right fitted header top to bottom 32K SQW SCL SDA VCC GND, center x about 36.6, y=5.2 to 17.9 mm. Left exposed contacts SCL SDA VCC GND, estimated x=1.7, y=7.4 to 15.02 mm. Both pitch assumed 2.54 mm.

**Limits** · Dimensions and placement need specimen measurement, including edge clearance, corner chamfers and holder size. Board thickness 1.6 mm and square corners are assumptions; chamfers are omitted.

Component face up, auxiliary contacts at left, fitted header at right, 32K uppermost. Hole coordinates from board centre (+Y up); connectors and bodies from upper left (+Y down), mm.

### Connector study · 2026-12-23 · DS3231 Module

- Selected gallery photo shows three visible bores, fitted six-pin right-angle host header and four exposed contacts at opposite end, with readable labels.
- Right row 32K SQW SCL SDA VCC GND top to bottom. Left row SCL SDA VCC GND top to bottom. Separate signal names preserve unknown continuity.
- Seller claims 38 x 22 x 14 mm and DS3231/AT24C32; listing says battery not included while describing an LIR2032 rechargeable cell.

Measure outline, chamfers, hole positions and sizes, contact copper, host header and holder. Verify actual IC markings, connectivity and charging circuit/battery chemistry.

### Physical checks

- Measure PCB and mounting centres, holder footprint and height and header overhang.
- Confirm DS3231 and AT24C32 component markings, both connector pin orders and bus connections.
- Verify charging circuitry and compatible battery chemistry on the actual board.

Right header top to bottom; independent left contact drawings top to bottom. Holder face up; fitted header at right, 32K uppermost. Right: 32K SQW SCL SDA VCC GND. Left: SCL SDA VCC GND. Photo-estimated centers; 2.54 mm pitch candidate, edge clearance to be verified.

Holder component face up; fitted host header right, auxiliary contacts left. Six-pin 2.54 mm OOMP header is a pitch candidate and is pads-only because pictured tails are bent. Auxiliary contact positions are drawing-only and their copper and drills are unverified; no continuity assumed. Chip markings, auxiliary continuity, battery charging circuit, compatible chemistry, and all dimensions require physical verification.

### Seller gallery

- Selected option image shows blue board, large coin-cell holder, fitted six-pin end header and three visible mounting holes. The earlier four-hole description was corrected after viewing the straight-on gallery image.
- Seller description claims 38 by 22 mm, DS3231 clock and AT24C32 memory; component markings need verification.
- Selected board image labels 32K, SQW, SCL, SDA, VCC and GND; other end has additional pads.
- Specification states battery not included; listing distinguishes a mini option.

### Discrepancies

- Seller description mentions an LIR2032 rechargeable cell but also says battery is not included; verify charging circuit and actual compatible cell before use.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
