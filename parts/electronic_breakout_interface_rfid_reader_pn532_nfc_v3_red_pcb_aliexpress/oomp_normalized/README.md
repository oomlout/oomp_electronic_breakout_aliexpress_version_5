# PN532 V3 NFC RFID module, red PCB

Red NFC MODULE V3 reader PCB from the PN532 kit; card, key fob, cable and loose headers are accessories.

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
| [Eight-pin header strip · Loose in kit](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) (J1) | Candidate — unverified |
| [Four-pin header strip · Loose in kit](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (J2) | Candidate — unverified |
| Solder lands · Fine-pitch exposed row; functions unverified | unmatched |
| NFC controller · PN532 per seller | unmatched |
| Selector switch · Two switches | unmatched |
| PCB perimeter antenna · Visible loop | unmatched |
| Accessory card, fob and cable · Shown separate | unmatched |
| Small devices · Passives and additional ICs | unmatched |

## Scope

Selected PN532 listing option and gallery show a red ELECHOUSE NFC MODULE V3 PCB with perimeter antenna and two-switch selector.

{'estimate': 'Enlarged description image: board spans x302..718 and y201..638 px. Separate scales 41/416 and 43/437 mm/px. Upper right bore centre (640,276) gives [33.3,7.4] mm; lower left (378,563) gives [7.5,35.6]. Visible openings roughly 31 px suggest 3.1 mm diameter. Eight-contact row x369, y298..481; four-contact row y571, x468..545. Fine row x615, y337..454, approximately 13 px spacing (1.28 mm). Candidate header pitch 2.54 mm.', 'limits': 'Physical PCB size, chamfers, bore and pad centres, drill and copper sizes, fine contact construction, antenna keepout and component heights require sample measurements.', 'note': 'Seller gallery 6 marks a 41 x 43 mm board. Approximate square outline omits visible corner chamfers; 1.6 mm thickness assumed. No hole diameter is specified.'}

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. Loose headers are pads-only. Fine contacts are locations only. IC and selector are clearance boxes; PCB antenna, tracks, corner chamfers, small devices and separate accessories omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

Connector footprint and symbol from the OOMP electronic catalogue. Local footprint silkscreen trimmed for edge clearance. The connector model is from the KiCad 3D library.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_interface_rfid_reader_pn532_nfc_v3_red_pcb_aliexpress/working.yaml)
