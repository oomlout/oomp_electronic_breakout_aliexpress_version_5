# PAM8403 stereo amplifier with volume control

PAM8403 potentiometer version, green PCB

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
| Speaker contacts · rout and lout | unmatched |
| Supply contacts · power | unmatched |
| Audio contacts · input L G R | unmatched |
| Volume control · VR1 on layout. Eight solder joints. | unmatched |
| Panel hardware · Separate nut and washer | unmatched |
| Amplifier · U1. PAM8403 per seller. | unmatched |
| Filter capacitor · C2 can 470 6V | unmatched |
| Chip capacitors · C1 C3 C4 C5 | unmatched |
| Resistors · R1 R2 | unmatched |
| [Output grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Candidate — unverified |
| [Supply grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Candidate — unverified |
| [Input grid · Pitch only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Candidate — unverified |

## Scope

Seller title and image identify PAM8403 stereo amplifier with volume potentiometer; image shows green PCB and projecting threaded shaft, nut and washer.

Panel 1 gives 2.55 to 2.59 mm output intervals, 2.54 power and 2.50 to 2.59 input. Use straight fits preserving endpoints from dimensioned art. J1.1 X is 2.12 mm in drawing but about 1.53 to 1.62 from photos. Keep drawing nominal with discrepancy recorded. Rear interval checks project near 2.6 mm. Reading allowances about 1.65 mm cover all nine Y edge margins and J1.1 and J3.3 side margins in both rear views. Confirm termination, plating, drill and edge clearance.

In gallery 4 CUT1 and CUT2 project to X 27.78 and Y 1.23 on adjacent edges. Gallery 5 gives X 27.92 and Y 1.27. Use approximate 1.2 mm clip at upper right and three nominal square corners. Check before fitting.

Rear views have small chamfer, unlike the drawing. Fit straight sides outside clip using exposed laminate. Rotate contacts down, mirror X once. Hold out the complete 25.35 mm contact span from panel 1. Limit 0.7 mm from two 3 px endpoint readings at about 12 px/mm and 0.2 mm drawing uncertainty. Gallery 4 and 5 residuals 0.471 and 0.470 mm. This tests relative placement, not absolute scale. Compare outer potentiometer joints VRL and VRR and lower pair SWL and SWR to the drawing. Their functions are not assigned. Central reverse openings correspond to C2 footprint, not mounting bores. Two tiny vias below U1 also excluded.

Description 1 shows HW-012 alone with bare edge arrows 29.07 by 19.84 mm. Green face 617 x 427 px, about 1.4 percent aspect difference. Read X and Y separately. Allow 2 px per edge and ring for stroke width, around 0.19 mm per axis before artwork or manufacturing errors. Seller claims 1.6 mm glass fibre. Product size 30 x 20 x 15 mm excludes rod. Generic 1 to 2 cm measurement disclaimer gives no useful PCB tolerance.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Nine markers and illustrative bodies. No copper, drills, panel hardware or small passives. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_output_audio_amplifier_stereo_pam8403_volume_control_green_pcb_aliexpress/working.yaml)
