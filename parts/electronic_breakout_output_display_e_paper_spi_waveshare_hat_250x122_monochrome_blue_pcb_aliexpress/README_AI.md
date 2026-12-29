<!-- oomp:readme:start -->
# Waveshare 2.13 inch monochrome e-Paper HAT · AI notes

Part ID `electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/21a2eb](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress) · BIP39 **canvas blanket setup case** · MD5-6 `21A2EB`

[Exact item](https://www.aliexpress.com/item/1005009775360157.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 65 × 30.2 mm

[Taxonomy record](../../navigation/electronic/breakout/output/display/e_paper/spi/waveshare/hat/250x122/monochrome/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress`.

## Evidence and checks

Selected 2.13 e-paper Hat in gallery 14, marked black and white 250 x 122 with cable and hardware. Gallery 3 shows it stacked, 7 shows the rear. Exclude case, raw displays and B variants.

**Registration** · Panel 45 outline for black and white HAT, two greys 250 x 122. Landscape rear from panel 38, flex left, Pi socket down. Confirm bare edges and tolerances before use.

**Scale** · D41 x102 to 833 and y100 to 437 arrows at laminate ends. Exclude gold flex beyond x833. D38 x135 to 826 y76 to 398 about 10.64 px/mm. D38 to D41 approximate 3 mm rounded corners, tangent 32 to 34 px. Board material, 1.6 thickness and tolerances unverified. No independent holes in D38, stack hardware in G14 not evidence of holes.

**Sockets** · D38 sockets measured at mating apertures not solder feet. Mean 2.570, cross 2.533. A centred 2.54 grid fits within about 0.30 mm per end. D16 display up Pi ports left, red posts at lower right. Reflect horizontally for D38, estimate Pi1 at inner left and Pi2 at outer left. Confirm keying physically. D38 8 tails 2.016 mean. G7 side opening at top edge. BS option resistor joins centre to 0 near 1.69 spacing.

**Flex** · D38 24 fingers through translucent fold, y173–297 mean 0.506 mm. x161 is the exposed finger line at insertion edge, not the solder row on the opposite side of the latch. Count corroborated by G7 rear joints and Waveshare schematic. Model the 0.50 mm contact series about midpoint. G7 shows flex tails on right of housing after rotation. Cable exits left. Omit shell tabs as electrical positions. No flex pin 1 assignment.

**Parts** · D38 rotated counterclockwise reads TI YE08 06K CKV9, consistent with TXB0108. D39 indistinct. TXS0108E per reference only. Three B3 or B8 body marks, 680, J3Y and 0 link visible. 103 and 472 resistor readings tentative. 8050, AO3401, Si1308EDL, RT9193-33, 3 × MBR0530 are schematic candidates. Confirm controller and actual fitted values.

D38 electronics facing viewer used as front. Flex left, Pi socket below. X right and Y down in mm. D41 display horizontally reflected.

### Connector study · 2026-12-29 · 2.13 e-paper Hat

Raspberry Pi Discount Store 1005009775360157. Changed Only Case to 2.13 e-paper Hat. G14 zoom black and white 250 × 122. Verified G2–15, G3 stack, G7 reverse, expanded specs, description, D1–48, six-page general PDF and 43.6 s G1 video sampled every 3 s. Capture 20261229T155521910960Z. D18,19,35–37 small panel, cable and hardware icons, D43 store banner checked separately. D16 stacked on Pi, D38 and D39 marked Rev2.1. D41 dimensions, D45 table. Exclude B, raw, plus, case, touch, D variants. Carrier revision is not the display revision.

### Physical checks

- Check rear revision on shipped option, panel controller, connector positions, header offset, flex, standoff fit and mounting method.

Physical rows left to right. Flex top down. Electronics up. Flex left. Pi socket along lower edge. Pi inner odds, outer evens, cable, BS, then flex. Pi numbering inferred, verify pin one.

Use Pi socket apertures and cable exits, looking into component side. No TXB0108, TXS0108E, 2 × 20 or 24-way 0.5 mm FPC local match in filtered search. electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_8_pin_jst_s8b_ph_sm4_tb symbol and footprint but no model, retention and series unverified. No drill or pad geometry assigned. Verify revision, height, keying, flex folding, BUSY, voltage and switch state.

### Seller gallery

- Panels 38-39 show 2.13inch e-Paper HAT Rev2.1, 2x20 socket, eight-pin cable connector, flex and voltage translator. BS resistor at 0 selects four-line SPI, 1 selects three-line. No independent mounting bores apparent.
- Panel 45 black and white HAT row lists 48.55 x 23.70 mm display, two greys, partial refresh and 2 s full. Specification claims partial in 0.3 s and 3.3 V or 5 V.

### Discrepancies

- Opening description refers to raw panel without PCB. Gallery 14 explicitly selects the HAT. Rev2.1 is the pictured carrier marking and does not identify the glass or firmware revision.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
