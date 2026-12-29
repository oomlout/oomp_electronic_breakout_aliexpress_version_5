<!-- oomp:readme:start -->
# ESP32-2432S028R resistive touch display · AI notes

Part ID `electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/1e0724](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress) · BIP39 **bulk decrease curve glare** · MD5-6 `1E0724`

[Exact item](https://www.aliexpress.com/item/1005009291140081.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 86 × 50 mm

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/esp32/2432s028r/resistive_touch/yellow_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress`.

## Evidence and checks

Gallery 11 selected 1 display. Four corner bores and exposed yellow PCB. Panel 6 rear has ESP32 radio, Micro-USB and expansion sockets. Excludes default case and separate ILI9341 display without ESP32.

**Registration** · Seller module size 50 x 86 mm assigned in landscape as shown on panel 6, rear up, USB left. Nominal only. Confirm bare outline, four bores and tolerance.

**Scale** · Nominal module size confirmed by bare board dimensions in Jingcai p6. D6 spans x29–949 and y25–557 excluding socket overhang, about 10.7 pixels per mm. Error allowance 5 px for edge blur, slight perspective and annotations. Tail steps read to about 1–2 px locally. D6 H1 to H2 about 78.71 and H1 to H3 42.21. Use dimension arrows. No thickness or tolerance given. Material unknown.

**Shape** · Jingcai p6 embedded image 800 by 800, clockwise 90 into reading frame. Display face, notch on right. Corner tangents near 4 mm inset. Antenna step at x670 compared to x719 edge, y314 to 452. Estimate 6.6 mm deep from y15.8 to 34.4. D6 antenna starts near x881. Bore diameter 3.20 from R1.60. Verify before assembly. USB tabs, TFT flex and antenna clearance require physical inspection.

**Contacts** · P1 P4 CN1 P3 locations on D6 soldered ends. D6 says PH1.25, D8 corroborates four joints per expansion socket. Assume 1.25 grid, means 1.22,1.22,1.31,1.28 mm. D6 voltage test lands S5 S1 S3 and S2 S4 near R1 retained as separate positions. USB five tails top down per D7, 0.66 pitch estimate. TF nine visible joints D6 mean 1.075. Read D6 labels in the socket crop from left to right as CD DAT1 DAT0 VSS CLK VDD CMD CD DAT2. Second CD is annotated IO5 TF_CS. First CD function unverified. Thin shell anchors and unseen contacts omitted. No mating pin numbering or drill sizes inferred. Case hardware and display bond pads under glass excluded.

**Parts** · D6 Espressif module reads ESP-WROOM-32 Revision 3, CH340C, XPT2046 and 25Q32 printed annotations, 8002A and 2 × AMS1117 per diagram. D6 cap positions C1–13 include multiple 10uF callouts. 103 and 102 resistors, three R G B series sites and R21 at IO34. Confirm values and actual fitted models, including flash, on unit.

Component side facing viewer, single Micro USB left. Coordinates in mm from top left, Y down. Hole offsets from centre Y up. Screen on opposite side.

### Connector study · 2026-12-29 · 1 display

STEM Hub Store 1005009291140081 switched only 1 case to 1 display. G11 zoom and G2–13, expanded description and specs, D1–8. Capture 20261229T153426331946Z. Video every second 0–14 shows supplier montage. D1 option comparison, D2 stylus, D3–4 acrylic, D5 case, D6 component map and D7 and D8 close-ups. G7 shows CN1 example. D8 V1.2 microSD side. D6 USB left and four corner bores, antenna exposed through right cut. G11 shows opposite face turned so notch at right. Case, wiring and stylus excluded.

### Physical checks

- Verify USB and connector revision, housing pin numbering, CN1 conflict, connector spacing, board thickness, bore pattern, flex and antenna clearances.

Vertical rows down and horizontal rows across from left. Electronics up. Micro USB at left. Display underneath. P1 P4 CN1 P3, test pads, card and USB joints. No case or cables.

Rear electronics used as front of drawing. Screen on reverse. Local electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf lacks footprint and unconfirmed housing. Micro USB 4UCON 20329 lacks footprint. No microsd or XPT2046 matching result. OOMP WROOM 32E N8 is a different revision. CH340C SOP16 plausible from D6 only. JST family, S labels, SD switch, connector rating, internal routing, board thickness, LED roles and power limits.

### Seller gallery

- Galleries 1-7 show assemblies and calibration. Options 8-10 and 12-13 include cases or multiple units. Seller specifies ILI9341, 43.2 x 57.6 mm display area, RGB 65K, 5 V and approximately 115 mA.
- Panel 6 diagram labels ESP-WROOM-32, XPT2046, CH340C, 25Q32, 8002A and two AMS1117 devices. Panel 7 indicates LDR on IO34 and TF MISO/MOSI/SCK/CS on IO19/23/18/5. Panel 8 shows V1.2 near card slot. Check against actual assembly.

### Discrepancies

- Panel 6 calls CN1 second contact NC when counted from ground. Panel 8 says GPIO22 is connected there. Check continuity. GPIO21 is reportedly shared with the backlight.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
