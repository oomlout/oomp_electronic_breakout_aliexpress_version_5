# Ebyte E32-433T20D V8 UART LoRa radio

Single E32-433T20D 433 MHz with pictured antenna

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
| UART header · Seven rear posts, D7 | unmatched |
| RF module shield · E32-433T20D Version V8. Internal parts hidden. | unmatched |
| Antenna connector · SMA-K | unmatched |
| Separate antenna · TX433-JKD-20P | unmatched |

## Scope

Single selection. Both gallery pictures read E32-433T20D, Version V8, EBYTE. Separate TX433-JKD-20P antenna in gallery 1. Distinct from RA-02, HC-12 and Heltec layouts.

{'outline_tolerance_mm': 0.1, 'pin_10_mm': [3.5, 33], 'pin_1_mm': [2.88, 1.5], 'pitch_mm': 2.54, 'side_view': '4.2, 11.0 and 12.8 mm assembly dimensions each ±0.1 mm. Do not treat as board thickness.', 'sma_axis_x_mm': 15.6, 'sma_diameter_mm': 6.2, 'sma_extension_mm': 12.5, 'sma_threaded_length_mm': 11.1, 'source': 'Description panel 7 product drawing. Outline excludes SMA. Coordinates in mm on reverse as drawn with SMA down, origin top left, x right y down.'}

D7 explicit dimension arrows take precedence over schematic spacing. Shield up, SMA down. Mirror reverse X once. Pin 7 at 21 - 2.88 - 6 x 2.54 = 2.88. Fixing holes 8-10 at X 12.42, 14.96, 17.50 and Y 33. G1 800 px view shows roughly 9 px clear openings against 22 px pitch, hence about 1 mm diameter with several tenths uncertainty. Do not assume a screw fit. Thickness 1.2 mm and corner radius 0 mm are study assumptions. Verify on sample.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Drawing only. Copper, drills and strip fit unverified. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_wireless_rf_transceiver_lora_uart_e32_433t20d_v8_green_pcb_aliexpress/working.yaml)
