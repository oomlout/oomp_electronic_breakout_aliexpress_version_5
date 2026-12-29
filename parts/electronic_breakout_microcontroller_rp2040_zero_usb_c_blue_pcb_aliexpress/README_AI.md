<!-- oomp:readme:start -->
# RP2040-Zero with USB-C and loose headers · AI notes

Part ID `electronic_breakout_microcontroller_rp2040_zero_usb_c_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/12bb3a](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_rp2040_zero_usb_c_blue_pcb_aliexpress) · BIP39 **bargain supply place excess** · MD5-6 `12BB3A`

[Exact item](https://www.aliexpress.com/item/1005010768723373.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_microcontroller_rp2040_zero_usb_c_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_microcontroller_rp2040_zero_usb_c_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 17.8 × 23.2 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/microcontroller/rp2040/zero/usb_c/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_microcontroller_rp2040_zero_usb_c_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_microcontroller_rp2040_zero_usb_c_blue_pcb_aliexpress`.

## Evidence and checks

Selected 1PCS in gallery 7. RP2040-Zero and V1083 markings, USB-C and two white switches with central LED. Three edge rows and a reverse processor distinguish this from Pico.

**Registration** · None

**Scale** · Provisional 2.54. G3 right front 17.48 × 22.78, left rear 17.83 × 23.23 mm. Prefer the less distorted rear. Eight spans front left recover 19.87 and rear right 20.42 mm against 20.32 nominal. ±4 px covers rough edge and fuzzy centres. Compare row separation 14.98 and 15.18 to 15.24 reference. D6 and D7 reuse G3, not independent. No hardware measurement.

**Profile** · G3 15 to 17 px radii edge cuts, corner rounding around 22 px. Use 0.47 mm semicircles and 0.7 mm corner approximations. Lower edge excludes breakoff remnants. Socket projection about 44 px. Estimate 1.4 mm overhang. Thickness 1.2 mm illustrative, material, drills and tolerances unknown.

**Cross check** · J4 353 px across nine gaps gives 1.267 mm at rear scale. USB tail span front 6.23 mm. Four rear anchor centres about 4.16 mm apart vertically. No internal bores established at shield. Check all clearances.

**Candidates** · Local 5 and 9 way 2.54 through hole OOMP footprints have 1.7 mm pads and 1 mm drills. With 0.47 relief at x1.29, nominal web to copper −0.03 mm. Reject for castellated edge. No through header model fitted.

Switches facing viewer, USB up. X right Y down in mm. Reflect rear X once.

### Connector study · 2026-12-29 · 1PCS

Good Luck Electronic Products Store 1005010768723373, 1PCS active. G1–9 in order, G7 selected, magnified switches and G3 solder joints on both faces. Expanded listing, no PDF. Same D1–7 as 20261229T014938419654Z. G3 V1083 silk, 23 drilled castellations plus 10 rear pads and four retention slots, 12 visible Type-C tails grouped 2+8+2. No separate fixing holes. No Waveshare logo. G4 rotated comparison. G5 and G6 match D6 and D7.

### Physical checks

- Verify GPIO map against V1083, including inner lands and SPI roles. Check contact pitch, castellations, outline, USB projections and rear component clearance.

Down each side, across base, then rear pads, tabs and USB. USB up, BOOT left. Rear positions viewed through front. J1 to J3 edges, J4 to J6 rear, J7 to J9 tails. Loose strips excluded.

USB-C above BOOT and RESET. J4 visible on reverse. Loose headers excluded. OOMP electronic_connector_header_2_54_mm_pitch_through_hole_9_pin and electronic_connector_header_2_54_mm_pitch_through_hole_5_pin complete but loose. Anchors and 12 visible tails of one socket, no verified package. Confirm GP51 misprint, all alternate functions, switch wiring, exact chip markings, material, regulator and voltage paths.

### Seller gallery

- Gallery 1 and 8-9 are multipacks. Galleries 2-4 show loose 9, 9 and 5 way strips and rear lands. No separate mounting holes apparent.
- Panel 7 identifies RP2040, W25Q16JVUXIQ 2 MB flash, WS2812 and ME621 regulator. Verify actual chip markings. Panel 6 assigns GP16 to RGB data and GP26-29 to ADC0-3.

### Discrepancies

- Panel 6 prints GP51 between GP22 and GP20. Do not silently renumber. Some SPI bus names look inconsistent.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
