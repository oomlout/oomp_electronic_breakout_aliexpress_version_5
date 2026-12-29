<!-- oomp:readme:start -->
# STM32F103C8T6 Blue Pill with Micro-USB · AI notes

Part ID `electronic_breakout_microcontroller_stm32_blue_pill_stm32f103c8t6_micro_usb_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/00bec6](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_stm32_blue_pill_stm32f103c8t6_micro_usb_blue_pcb_aliexpress) · BIP39 **absent wage main garage** · MD5-6 `00BEC6`

[Exact item](https://www.aliexpress.com/item/1005009717969232.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_stm32_blue_pill_stm32f103c8t6_micro_usb_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_stm32_blue_pill_stm32f103c8t6_micro_usb_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 22.3 × 52.8 mm

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/stm32/blue_pill/stm32f103c8t6/micro_usb/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_stm32_blue_pill_stm32f103c8t6_micro_usb_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_stm32_blue_pill_stm32f103c8t6_micro_usb_blue_pcb_aliexpress`.

## Evidence and checks

Explicit STM32F103C8T6 Micro selection read back in gallery 4 with loose strips, Micro-USB and red reset switch. Gallery 2 is the default C6 option, 3 is C8 Type-C. Panels 1-2 distinguish the memory variants.

**Registration** · Panel 1 claims 2.54 mm header pitch. Two 20-position rows observed in selected image. No independent bores apparent from top.

**Scale** · D1 seller 2.54 mm pitch. G4 P4 full 19 intervals. P3 average 2.538 mm. G4 22.302 × 52.765 mm. D5 and G1 left repeat this artwork. D6 different angle 22.414 × 52.995 via G4 transverse spacing 15.16 and D1 length, dependent check. STM32-base length agrees, nominal 23 mm width 0.7 mm wider. Retain G4 rounded to 0.1 mm. No mechanical tolerance. Thickness 1.6 and finish illustrative. Material unknown.

**Method** · G4 threshold L &gt;175 connected bright regions, confirm 20 hole centres per bank with silk. ±2 px at bare edges. D6 ±3 px. D6 P3.15–17 covered by jumper projection, omit these centres from the comparison. Angled P3.1 and P4.1 square centres read by eye. SWD and boot positions from G4 only. Both front views lack underside verification.

**Outline** · Top lip steps down about 10 px over 10 px either side of Micro cutaway. G4 X310,321,414,424 and Y252 to 262. Inner edge under USB interpolated straight between shoulders. Confirm cut depth and socket engagement. No visible independent through bores.

**Headers** · G4 annular lands about 14–15 px. Square copper at bottom of each 20-way. Candidate OOMP machine 20 pin 1.7 mm lands and 1 mm drills. Bottom gap 52.8−50.64−0.85 = 1.31 mm, top gap 1.53 mm. Verify hole size, plating and web. No loose strips fitted.

**Projections** · J3 metallic exits at edge of plastic block on P2, x336 to 404. No drill assignment. J4 and J5 estimated centres under yellow caps from shunt windows and exposed pins. G4 spans 46 px. Allow another ±0.6 mm at projecting parts. J6 five tails left to right with average pitch 0.643 mm. Outer shell lugs visible, no unambiguous shield drill centres. No unseen terminals inferred.

Micro-USB at top, component side, red RESET left. X right Y down mm from top left PCB.

### Connector study · 2026-12-29 · STM32F103C8T6 Micro

HZWDONE Store 1005009717969232. Changed default C6 to STM32F103C8T6 Micro and checked readback on G4. Gallery G1 to G4, magnifier at processor and SWD, expanded details and D1 to D6. No manual or rear. Capture 20261229T015050485279Z. Use G1 left, G4, D5, D6 red RESET and notch. G2 and D3–4 pale switches, G3 Type-C excluded. D6 appears STM32F103 but suffix indistinct. D6 32.768K can and G4 8.000 can. D1 serial bridge unconfirmed. D2 PC13 agrees with silk.

### Physical checks

- Verify board outline, edges, pitch and row separation, rear, SWD numbering, actual controller suffix and USB circuit.

Top to bottom on edges and boot, across SWD and USB. Red RESET left. Micro-USB up. Read both banks down. P4 and P3 start at pad 20 here. P2 then P1 and USB. Loose strips omitted. SWD pins project past edge.

P4 left, P3 right. P2 bent header, P1 yellow links, red switch. OOMP 20 pin straight candidate for bare land rows. Bent four-way short and long pin bodies differ in projection. Dual row 6 pin numbering and seating unknown. Keep fitted contacts as markers. Processor suffix and authenticity, actual flash, boot wiring, Micro-B USB orientation and underside assembly.

### Seller gallery

- Panels 5-6 show P4 and P3, P1 jumpers, PWR and PC13 indicators and a fitted right-angle SWD header. Seller specifies 2.54 mm rows, 8 MHz crystal and C8 as 64 KB flash and 20 KB RAM versus C6 at 32 KB and 10 KB.
- The selected SKU is C8. Package suffix, die identity and memory capacity not independently legible or tested.

### Discrepancies

- Panel 1 advertises a CH340G or CP2102 USB serial bridge. No such part identified on the pictured front. Confirm actual USB circuit before documenting programming support.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
