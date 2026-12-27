# TP4056 USB-C lithium charger with protection

1PCS black USB-C charging board with protection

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
| Solder lands · IN− IN+ OUT− B− and plus near two positive-side lands | unmatched |
| USB-C receptacle · unreadable | unmatched |
| Eight-pin controller · unreadable; seller claims TP4056 | unmatched |
| Small protection package · unreadable; protection claimed by seller | unmatched |
| Chip passives and indicators · R 010 and 202 visible; others unverified | unmatched |

## Scope

Selected image shows a black USB-C board with OUT- and B- pads, two positive pads and a small device; listing title identifies TP4056 with protection.

{'contact_review': 'Rechecked the configured NovaLink 1PCS listing in the visible browser on 2026-12-23. Gallery 3 and 5 show round input contacts and four square contacts at the opposite edge. Gallery 4 and expanded seller description give the module dimensions only. The zoomed option shows the six bright centres. No copper dimensions or drill schedule are supplied. Retain the prior 1.5 mm illustrative extents and centre estimates in the drawing. Treating those extents as copper would give 0.11 to 0.30 mm edge gaps versus the 0.50 mm rule. Verify actual land dimensions, drilling and edge clearance before footprint design.', 'estimate': 'Gallery 6 selected option near normal: apparent PCB spans x=172..329 and y=189..390 pixels. Separate X and Y scaling 15/157 and 20/201 mm per pixel: input lands near (183,221) and (320,221) give [1.05,3.18] and [14.14,3.18] mm; lower lands near (183,380),(212,380),(292,380),(320,380) give [1.05,19.00],[3.82,19.00],[11.46,19.00],[14.14,19.00] mm. Rough contact shape and size estimated at 1.5 mm square. Rounded values are not measurements.', 'limits': 'Module dimensions may include port overhang; PCB thickness 1.6 mm, square corners, land size and component heights are assumptions. Photographs do not conclusively establish land drill or positive-pad continuity.', 'note': 'Seller gallery 4 states 2 x 1.5 x 0.5 cm for module. With USB-C at top use provisional 15 mm width and 20 mm height for bare PCB; whether the 20 mm includes port overhang is unconfirmed.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Six estimated contact locations only. Copper, drill and edge clearances remain unverified. The USB-C envelope omits the opening and internal contacts. Do not fabricate or wire from this study. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress/working.yaml)
