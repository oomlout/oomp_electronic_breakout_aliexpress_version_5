# NodeMCU V3 ESP8266 with Micro-USB

V3-CH340-MICRO-1PCS

AI-generated reference. Check the physical board before using the dimensions or pinout.

| Board reference | Two-page survey | Pin names and functions |
| :---: | :---: | :---: |
| <a href="presentation/contact_sheet.png"><img src="presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](presentation/contact_sheet.png) · [Print A4](presentation/board_reference.pdf) | <a href="presentation/contact_sheet.pdf"><img src="presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](presentation/contact_sheet.pdf) · [Full image](presentation/survey.png) | <a href="presentation/images/pinout.png"><img src="presentation/previews/pinout.webp" width="245" alt="Pin names and functions"></a><br>[PNG](presentation/images/pinout.png) · [PDF](presentation/images/pinout.pdf) · [SVG](presentation/images/pinout.svg) · [CSV](presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="presentation/images/pcb_isometric.png"><img src="presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](presentation/images/pcb_isometric.png) · [STEP](oomp/interface.step) | <a href="presentation/images/pcb_front.png"><img src="presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](presentation/images/pcb_front.png) · [PCB](oomp/working.kicad_pcb) | <a href="presentation/images/pcb_back.png"><img src="presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="presentation/images/dimensions.png"><img src="presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](presentation/images/dimensions.png) · [SVG](presentation/images/dimensions.svg) · [Bare STEP](oomp/bare.step) | <a href="presentation/images/dimensions_a4.png"><img src="presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](presentation/images/dimensions_a4.png) · [SVG](presentation/images/dimensions_a4.svg) · [PDF](presentation/images/dimensions_a4.pdf) | <a href="presentation/images/schematic.png"><img src="presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](presentation/images/schematic.png) · [SVG](presentation/images/schematic.svg) · [KiCad](oomp/working.kicad_sch) |

[Component CSV](presentation/bom.csv) · [KiCad project](oomp/working.kicad_pro) · [Matches](oomp/matches.json) · [DRC](oomp/working.kicad.drc) · [ERC](oomp/working.kicad.erc)

| Component | Identification |
| --- | --- |
| Rear strips · 15 positions each | unmatched |
| USB socket · Micro-B | unmatched |
| Radio · ESP8266MOD | unmatched |
| [USB bridge · CH340G](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340g) | Candidate — unverified |
| [Regulator · AMS1117, likely 3.3 V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3) | Candidate — unverified |
| Crystal · 12.000 MHz | unmatched |
| Pushbuttons · RST and FLASH | unmatched |
| Yellow capacitors · 106 and 476 likely | unmatched |
| Three-lead parts · J3Y candidate | unmatched |
| Other SMD · 103 and small passives | unmatched |

## Scope

V3-CH340-MICRO-1PCS in gallery 11 shows ESP8266MOD, four corner holes and two long rows. Distinct from the blue D1 mini. Gallery 7 is the default carrier, 8 is USB-C.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Luma above 220 on G11 gives four inner areas 941 to 988 px² equivalent to 3.28 to 3.36 mm. D3 about 3.29 to 3.45. Use 3.3. Minimal nominal web at top about 0.65. Confirm rim and fastener clearance near radio.

G11 solder dots. Local straight electronic_connector_header_2_54_mm_pitch_through_hole_15_pin has 1.7 mm lands and 1 mm drill. Gap 1.09−0.85 = 0.24 left and 1.28−0.85 = 0.43 right below 0.50. Marker study with illustrative pins only. J3 likely standard Micro-B, 0.64 measured pitch. Assume pin 1 on left with USB opening down as in KiCad USB_Micro-B_Amphenol_10103594-0001LF_Horizontal comparison only. No footprint transfer.

Gallery 5 nominal inch labels converted at 25.4 mm/in. Antenna up, USB down. Precision reflects conversion only. Board versus assembly extent and tolerance unconfirmed.

Keep G5 nominal 31.75 × 59.944 mm with 11.94 height as assembly estimate. On those bounds G11 14 gaps project to 37.47 rather than 35.56 and SOP pitch to 1.33 rather than 1.27. Conditional 2.54 gives G11 bare 30.15 × 56.90, D3 30.30 × 56.99. G11 width of 293.5 px across rows gives 27.83, D3 27.96. G11 USB tip 13 px beyond edge and SOP seven intervals 94 px gives 1.27. D3 shares artwork. Approximate radius 1 and thickness 1.6. No material or tolerance measurement.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 35 contact markers. Post heights approximate. No copper or header drills. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_esp8266_nodemcu_v3_ch340_micro_usb_black_pcb_aliexpress/working.yaml)
