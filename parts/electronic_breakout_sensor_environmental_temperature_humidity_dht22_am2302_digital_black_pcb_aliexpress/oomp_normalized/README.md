# DHT22 AM2302 temperature and humidity module

DHT22 AM2302 1PCS carrier and cable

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
| Bent header · Plus I/O minus | unmatched |
| [Short candidate · Assumed grid](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_3_pin) | Candidate — unverified |
| [Long candidate · Verify reach](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_3_pin) | Candidate — unverified |
| Spare row · Below window | unmatched |
| Spare pair · Plus at left | unmatched |
| Sensor · DHT22 per seller | unmatched |
| Rear passives · R1 C1 | unmatched |
| Empty sites · R2 and three pads | unmatched |
| Jumper cable · Three wires | unmatched |

## Scope

Seller title and image identify DHT22 AM2302 sensor on a three-pin black carrier.

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Gallery 4 rear 800 square corners [538,384] [472,493] [243,365] [309,258] mapped to this rectangle then mirrored once. Solder bases [275,334] [287,316] [300,296], H1 [326,337], open triplet [374,397] [386,377] [398,357], flanking pair [436,439] [472,378] differ by under 0.2 mm from gallery 3. Allow 3 px for oblique reading. Checks position and revision only, not absolute scale.

Gallery 3 tab opening near [398,515], end near [398,537]. Apparent extension about 9.6 mm. Gallery 2 body about 244 px across vs 222 px PCB at double zoom. Approximate width 15 mm. Assume centred case and allow lateral offset. Reserve room for tab above, grille, rear passives and projecting pins. Tab bore is in plastic. Omit it from PCB and do not locate a fastener from the housing estimate.

H1 inner width 19 px gives 2.65 mm excluding annular metal. No second PCB bore in the detail series. A to D trace square window inside white silk. Straighten opposite sides. Gallery 4 bright opening [485,401] [462,439] [422,417] [446,379] gives about 4.9 by 4.8 mm displaced up to 0.9 mm, possibly parallax to the white body. Verify router corners and roughly 1 mm from left ring centre to cut. Circular silk around the window is not a circular board cut.

Gallery 3 rear, face-on within two pixels. Edges near 99 and 100 px across and 201 px long. Header joints project to 2.47 and 2.61 mm gaps using assumed 2.54 mm pitch. Three empty rings span 5.15 mm, outer sensor leads 7.91 mm. Reading allowance 2.35 by 4.10 mm before pitch error. Stock 1.6 and square corners assumed. Material, router radius and tolerances unknown. Verify 1.16 mm header to edge.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Eight locations. Approximate case and tab. No wiring, contact drills or cable. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_dht22_am2302_digital_black_pcb_aliexpress/working.yaml)
