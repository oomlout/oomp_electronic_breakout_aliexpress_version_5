# Arduino Nano compatible · V3.0 Mini-USB

ATmega328P-AU / CH340G / Mini-B / two 15-way headers

![Reference contact sheet](presentation/contact_sheet.png)

[Print one A4 page](presentation/board_reference.pdf) · [Two-page reference](presentation/contact_sheet.pdf) · [Mounting drawing](presentation/images/dimensions_a4.pdf) · [Pin map](presentation/pinout.csv) · [Component survey](presentation/bom.csv)

## Scope

Secondary manual indexed by listing number. Live seller and exact PCB revision unconfirmed. Exclude USB-C versions.

Manual figure 4 gives nominal 45 by 18 mm. Centred header and optional hole patterns derived from KiCad module. Thickness and square corners are modelling assumptions. Confirm even the presence of holes.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models two header rows only. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

[Bare STEP](oomp/bare.step) · [Header STEP](oomp/interface.step) · [Board](oomp/working.kicad_pcb) · [Schematic](oomp/working.kicad_sch) · [Matches](oomp/matches.json)

Header footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The model is from the KiCad 3D library. [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/working.yaml)
