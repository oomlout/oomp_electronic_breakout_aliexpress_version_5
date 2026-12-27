<!-- oomp:readme:start -->
# Arduino Nano compatible · V3.0 Mini-USB

AI-generated CAD images and instructions. Errors possible.

## Summary

ATmega328P-AU / CH340G / Mini-B / two 15-way headers

This model shows the board outline and headers only. Verify the mounting pattern and pinout on a sample before use.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/arduino/nano_v3/ch340g/mini_usb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005006783113375.html)

## Details

[oom.lt/3c083d](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress) · BIP39 **despair draft hammer shop** · MD5-6 `3C083D`

PCB outline · 45 × 18 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: arduino
taxonomy_5: nano_v3
taxonomy_6: ch340g
taxonomy_7: mini_usb
taxonomy_14: aliexpress
title: Arduino Nano compatible · V3.0 Mini-USB
manufacturer: AYWHP
part_number_aliexpress: '1005006783113375'
webpage_aliexpress: https://www.aliexpress.com/item/1005006783113375.html
variant: ATmega328P-AU / CH340G / Mini-B / two 15-way headers
identity_evidence: Secondary manual indexed by listing number. Live seller and exact PCB revision unconfirmed. Exclude USB-C versions.
sources:
  microcontroller: https://www.microchip.com/en-us/product/atmega328p
  bridge_reference: https://www.wch-ic.com/downloads/CH340DS1_PDF.html
  classic_reference: https://docs.arduino.cc/hardware/nano/
  local_comparison: references/easyduino/oomp_normalized
  manual: https://manuals.plus/ae/1005006783113375
  classic_pinout: https://docs.arduino.cc/resources/pinouts/A000005-full-pinout.pdf
  classic_schematic: https://docs.arduino.cc/resources/schematics/A000005-schematics.pdf
  module_geometry: KiCad 10.99 Module/Arduino_Nano_WithMountingHoles.kicad_mod
  connector: https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin
  icsp_header: https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin
  d13_led_candidate: https://oom.lt/electronic_led_0603_red
  project_example: https://github.com/Hanqaqa/Easyduino
  project_difference: Easyduino has USB-C and CP2102N. Use only as a directory example. The Arduino original uses FT232RL.
research_date: '2026-12-20'
shape: breakout_board
breakout_pcb_width: 45
breakout_pcb_height: 18
thickness_mm: 1.6
corner_radius_mm: 0
hole_diameter_mm: 1.78
mounting_holes: [[-20.32, 7.62], [20.32, 7.62], [20.32, -7.62], [-20.32, -7.62]]
coordinate_system: Top view, USB left. Holes in mm from PCB centre, +X right, +Y up. Drawing and interface use upper left, +Y down.
geometry_evidence: Manual figure 4 gives nominal 45 by 18 mm. Centred header and optional hole patterns derived from KiCad module. Thickness and square corners are modelling assumptions. Confirm even the presence of holes.
board_revision: null
material: null
tolerance_mm: null
clearances_mm: null
measurements: null
electronics:
  source: manual and classic Nano pinout, not measured
  logic_v: 5
  clock_mhz: 16
  mcu: ATmega328P-AU
  mcu_specification: {package: TQFP-32, flash_kb: 32, sram_kb: 2, eeprom_bytes: 1024, adc_bits: 10}
  mcu_evidence: Microchip ATmega328P family specification. Flash available to applications depends on bootloader.
  placement_assumption: Both OOMP header models are drawn on the front for the fit study. Verify actual side, soldering and projection.
  matching_notes: >-
    The ICSP catalogue footprint has two columns of three through-hole pads at 2.54 mm pitch.
    Confirm header fit and pin 1 orientation on the sample.
    The red 0603 D13 LED is a user-specified assumption. Check the package, colour and polarity.
    No exact CH340G catalogue ID found. Do not substitute CH340C or CH340E. MCU is a candidate until markings are read.
  serial_bridge: CH340G
  connector: USB Mini-B
  digital: D0-D13
  analog: A0-A7 (A6 and A7 analog only)
  pwm: [D3, D5, D6, D9, D10, D11]
  uart: {RX: D0, TX: D1}
  spi: {SS: D10, COPI: D11, CIPO: D12, SCK: D13}
  i2c: {SDA: A4, SCL: A5}
  icsp_classic_pin_order: [D12, +5V, D13, D11, RESET, GND]
  builtin_led: D13
  unknowns: Verify regulator and power selection, bridge clock, auto-reset circuit, LED polarity, bootloader, ICSP position and underside components.
interface:
  pinout_note: Classic Nano functions. Confirm the header labels on your board.
  port_label: Mini-B USB
  pin_descriptions:
    D1: Digital I/O · UART transmit (TX)
    D0: Digital I/O · UART receive (RX)
    RESET: Microcontroller reset input
    GND: Ground reference
    D2: Digital input or output
    D3: Digital I/O · PWM output
    D4: Digital input or output
    D5: Digital I/O · PWM output
    D6: Digital I/O · PWM output
    D7: Digital input or output
    D8: Digital input or output
    D9: Digital I/O · PWM output
    D10: PWM output · SPI chip select (SS)
    D11: PWM output · SPI data out (COPI)
    D12: Digital I/O · SPI data in (CIPO)
    D13: SPI clock (SCK) · onboard LED
    +3V3: 3.3 V supply rail
    AREF: Analog converter reference
    A0: Analog input 0
    A1: Analog input 1
    A2: Analog input 2
    A3: Analog input 3
    A4: Analog input 4 · I²C data (SDA)
    A5: Analog input 5 · I²C clock (SCL)
    A6: Analog input 6 only
    A7: Analog input 7 only
    +5V: 5 V supply rail
    VIN: Input to the onboard regulator
  header_id: electronic_connector_header_2_54_mm_pitch_through_hole_15_pin
  pitch_mm: 2.54
  row_spacing_mm: 15.24
  orientation: USB at left in the top view. Pin 1 is D1 at upper right.
  numbering: Counterclockwise in top view. J1 spans 1–15 from right to left. J2 spans 16–30 from left to right.
  row_order: J1 and J2 arrays list signals in physical left-to-right order. Each OOMP connector uses local pads 1–15.
  J1: [D12, D11, D10, D9, D8, D7, D6, D5, D4, D3, D2, GND, RESET, D0, D1]
  J2: [D13, +3V3, AREF, A0, A1, A2, A3, A4, A5, A6, A7, +5V, RESET, GND, VIN]
components:
  - {item: Side headers, quantity: 2, marking: 1x15 P2.54, status: interface model, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_15_pin}
  - {item: MCU, quantity: 1, marking: ATmega328P-AU, status: manual candidate, oomp: electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au}
  - {item: USB UART, quantity: 1, marking: CH340G, status: manual only}
  - {item: USB connector, quantity: 1, marking: Mini-B, status: footprint unknown}
  - {item: Reset switch, quantity: 1, status: footprint unknown}
  - {item: ICSP header, quantity: 1, marking: 2×3 2.54 mm, status: matched, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin}
  - {item: D13 LED, quantity: 1, marking: Red 0603, status: "assumed, unverified", oomp: electronic_led_0603_red}
  - {item: Remaining passives and power circuitry, status: inventory needed}
connections: null
component_review: null
continuity_review: null
pinout_review: null
schematic_review: null
verification: null
```
</details>

## Parts

| Board reference | Two-page survey | Pin names and functions |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/contact_sheet.png"><img src="oomp_normalized/presentation/previews/contact_sheet.webp" width="245" alt="Board reference"></a><br>[PNG](oomp_normalized/presentation/contact_sheet.png) · [Print A4](oomp_normalized/presentation/board_reference.pdf) | <a href="oomp_normalized/presentation/contact_sheet.pdf"><img src="oomp_normalized/presentation/previews/survey.webp" width="245" alt="Two-page survey"></a><br>[PDF](oomp_normalized/presentation/contact_sheet.pdf) · [Full image](oomp_normalized/presentation/survey.png) | <a href="oomp_normalized/presentation/images/pinout.png"><img src="oomp_normalized/presentation/previews/pinout.webp" width="245" alt="Pin names and functions"></a><br>[PNG](oomp_normalized/presentation/images/pinout.png) · [PDF](oomp_normalized/presentation/images/pinout.pdf) · [SVG](oomp_normalized/presentation/images/pinout.svg) · [CSV](oomp_normalized/presentation/pinout.csv) |

| Assembly | Top view | Underside |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/pcb_isometric.png"><img src="oomp_normalized/presentation/previews/pcb_isometric.webp" width="245" alt="Assembly"></a><br>[PNG](oomp_normalized/presentation/images/pcb_isometric.png) · [STEP](oomp_normalized/oomp/interface.step) | <a href="oomp_normalized/presentation/images/pcb_front.png"><img src="oomp_normalized/presentation/previews/pcb_front.webp" width="245" alt="Top view"></a><br>[PNG](oomp_normalized/presentation/images/pcb_front.png) · [PCB](oomp_normalized/oomp/working.kicad_pcb) | <a href="oomp_normalized/presentation/images/pcb_back.png"><img src="oomp_normalized/presentation/previews/pcb_back.webp" width="245" alt="Underside"></a><br>[PNG](oomp_normalized/presentation/images/pcb_back.png) |

| Mounting plan | Dimensioned drawing | Schematic |
| :---: | :---: | :---: |
| <a href="oomp_normalized/presentation/images/dimensions.png"><img src="oomp_normalized/presentation/previews/dimensions.webp" width="245" alt="Mounting plan"></a><br>[PNG](oomp_normalized/presentation/images/dimensions.png) · [SVG](oomp_normalized/presentation/images/dimensions.svg) · [Bare STEP](oomp_normalized/oomp/bare.step) | <a href="oomp_normalized/presentation/images/dimensions_a4.png"><img src="oomp_normalized/presentation/previews/dimensions_a4.webp" width="245" alt="Dimensioned drawing"></a><br>[PNG](oomp_normalized/presentation/images/dimensions_a4.png) · [SVG](oomp_normalized/presentation/images/dimensions_a4.svg) · [PDF](oomp_normalized/presentation/images/dimensions_a4.pdf) | <a href="oomp_normalized/presentation/images/schematic.png"><img src="oomp_normalized/presentation/previews/schematic.webp" width="245" alt="Schematic"></a><br>[PNG](oomp_normalized/presentation/images/schematic.png) · [SVG](oomp_normalized/presentation/images/schematic.svg) · [KiCad](oomp_normalized/oomp/working.kicad_sch) |

[Component CSV](oomp_normalized/presentation/bom.csv) · [KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [DRC](oomp_normalized/oomp/working.kicad.drc) · [ERC](oomp_normalized/oomp/working.kicad.erc)

| Component | Identification |
| --- | --- |
| [Side headers · 1x15 P2.54](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) (J1, J2) | Matched in header model |
| [MCU · ATmega328P-AU](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au) | Candidate — unverified |
| USB UART · CH340G | manual only |
| USB connector · Mini-B | footprint unknown |
| Reset switch | footprint unknown |
| [ICSP header · 2×3 2.54 mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) | Matched |
| [D13 LED · Red 0603](https://oom.lt/electronic_led_0603_red) | Candidate — assumed, unverified |
| Remaining passives and power circuitry | inventory needed |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
