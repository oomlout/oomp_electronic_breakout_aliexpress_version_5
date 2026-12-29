<!-- oomp:readme:start -->
# Raspberry Pi Pico RP2040 with Micro-USB · AI notes

Part ID `electronic_breakout_microcontroller_raspberry_pi_pico_rp2040_micro_usb_green_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/3baead](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_raspberry_pi_pico_rp2040_micro_usb_green_pcb_aliexpress) · BIP39 **desert install leader shoot** · MD5-6 `3BAEAD`

[Exact item](https://www.aliexpress.com/item/1005005617180169.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_raspberry_pi_pico_rp2040_micro_usb_green_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_raspberry_pi_pico_rp2040_micro_usb_green_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 51 × 21 mm

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/raspberry_pi/pico/rp2040/micro_usb/green_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_raspberry_pi_pico_rp2040_micro_usb_green_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_raspberry_pi_pico_rp2040_micro_usb_green_pcb_aliexpress`.

## Evidence and checks

Selected Color RP2040 micro matches gallery 4 and 12. Green PCB, Micro-USB, unpopulated edge holes, no wireless shield. Description panel 4 reads Raspberry Pi Pico © 2020 and RP2-B1.

**Registration** · Selected photo and gallery 4 dimension arrows along the bare board with Micro-USB left and DEBUG right, component side up. Seller nominal mm only. Verify outline independently before CAD. Header pitch claim 0.1 inch (2.54 mm). Thickness, tolerances, bore sizes and centres unmeasured.

**Reference** · Use Pico Rev3 nominal 51 × 21 mm based on both maker files. Corners R0.5 and 43 half holes R0.5 encoded in outer contour. Outer row notch axes inset 0.01 mm as in STEP. Header pitch 2.54, occupied span 48.26. Half of remaining length is 1.37 mm at each end. Figure 3 typical end legend is rounded. Bare row drilling nominal 1 mm recorded separately from unverified land and plating construction. No fabrication pattern.

**Method** · Use D4 front and D5 back, raw pixels before mirroring. Four end pad centres control each plane. Hold out 11.4 mm transverse mounting span at debug end. Allow 0.36 mm for two rim picks at about 14 px/mm with oblique holes. Bound picks use exposed edges. Image reading allowance 3 px front and 4 px softer rear. No heights derived from the perspective views.

**Result** · D4 50.744 × 20.772 mm, D5 50.774 × 20.963 mm. Conservative reading errors 0.594 and 0.769 mm. Holdout residuals 0.030 and 0.029 mm. Largest difference across 46 common points 0.358 mm. Debug pitches 2.553 and 2.547 mm. The images cannot resolve 51 versus 51.2. Use maker reference length with seller discrepancy open.

**Limits** · Reference bores 2.1 ±0.05 mm per maker. Other tolerances, mounting hardware clearance, laminate composition, plating and actual copy unknown. Verify before fit.

**Bore web** · All four nominal bores have 0.95 mm minimum web to the routed profile including edge scallops. Check on hardware before drilling or clamping.

Component face with USB to left. For contacts and bodies use mm from upper left, X right and Y down. Mounting centres use PCB centre, X right and Y up. Rear projected once.

### Connector study · 2026-12-29 · RP2040 micro

Advanced Tech 1005005617180169. Changed case-only default to RP2040 micro. Checked 18 gallery positions and all five expanded photos. G4 and G12 repeat the selected green bare Pico. D4 shows RP2-B1, BOOTSEL, LED, DEBUG, Micro-B at left and © 2020. D5 reverse has GP0 by USB, SWDIO near GP16, six test lands and four shell anchors. The mounting hole behind USB is clearer on D5. The black and purple alternatives, Type-C, wireless and headed boards were excluded. No linked item manual. Photos cannot establish authenticity, lot, electrical ratings or continuity.

### Physical checks

- Check 51 versus 51.2 mm, bore and edge tolerances, thickness, PCB material and actual plated holes on a sample.
- Verify port and BOOTSEL clearance, revision, flash, copper lands and continuity. Test points 4 and 5 are reserved. No signal-level tests performed.

Study order. J1 is Pico 1–20. J2 reads 40–21. J3 reads D3 to D1. J4–J9 are TP1–TP6. USB left, components up. Rear pads projected. Lower then upper row, left to right. Debug top to bottom. Test pads in TP order. Unpopulated edge positions. Match the USB end to GP0 and VBUS. Rear test pads shown through PCB.

G4 bare castellated PCB, no post strips. Use reference solids for clearance only. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_20_pin and electronic_connector_header_2_54_mm_pitch_through_hole_3_pin have matching pitch and available symbols, footprints and models. Reject fitted and pads-only headers because integral castellated lands differ. No castellated connector candidate found. Neither electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329 nor electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb has a matching local machine-solder footprint. RP2040 candidate symbol and QFN machine footprint have 56 perimeter contacts at 0.4 mm and a thermal land. Reference only. Internal circuit outside study. Flash variant, regulator and passive values, port insert, copper finish, plating, material, trace continuity and assembly tolerances.

### Seller gallery

- Default Only shell no module excluded. Gallery 5 and 8 show Type-C, 6 shows a shielded wireless variant, 13 has soldered headers. These are separate options.
- Selected photo repeats gallery 4 with length 51.2 mm and width across the short end 21 mm. Four apparent mounting holes, one partially hidden by the port. Description panel 5 confirms four.
- Description panels 1–4 show component side and 5 shows rear. Panel 4 has USB, LED, BOOTSEL, DEBUG, Raspberry Pi Pico © 2020 and package marking RP2-B1. Rear has six test lands and edge signal legends.
- Seller specifies castellations, 0.1 inch header pitch, USB, PIO and 2 MB flash. Actual parts and memory unverified.

### Discrepancies

- Description lists 264 KB SRAM and 26 multifunction GPIO but introduction says 256 KB RAM and 30 GPIO. Neither memory nor functional counts verified on hardware.
- Specifications classify this as a Voltage Regulator under SIMPLE ROBOT. Seller title says Official. Authenticity not established.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
