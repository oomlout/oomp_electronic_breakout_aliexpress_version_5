# CC1101 433 MHz SMA radio module, blue PCB

Blue CC1101 433 MHz radio board from type-1 SMA antenna option; removable antenna is a separate accessory.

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
| Dual header · Two rows of four pins | unmatched |
| SMA jack · Three front and two rear joints | unmatched |
| Solder lands · Gold circle and central back spot | unmatched |
| Radio IC · Seller CC1101 | unmatched |
| Crystal · Metal can | unmatched |
| Passives · Surface mount network | unmatched |
| Detachable antenna · Straight black stub | unmatched |

## Scope

Selected type-1 option and gallery show blue board with edge SMA connector, two holes and dual-row pins; listing identifies CC1101 433 MHz.

Rear header housing with two banks of front solder feet. J1 is 7,5,3,1 and J2 is 8,6,4,2. Interior numbers inferred from end legends. Use a provisional 2.54 mm grid starting at (3.5,1.5). J3 represents three front SMA joints at about 3 mm intervals. J4 represents two rear tabs at 5.4 mm spacing. J5 is the round gold spot near the crystal. J6 is a rear solder spot between the tabs, possibly the centre termination. Preserve each separately pending continuity tests. Nominal 1.2 to 2 mm symbols indicate locations only. Threaded jack exits downwards. Check barrel projection, board thickness, pin length and detachable antenna sweep on hardware.

Front H1 (2.48,20.22) and H2 (12.42,20.27) mm give centre offsets (-5.02,-6.22) and (4.92,-6.27) mm. Use tenths. The near inner rim of H1 spans 3.24 mm from innerL to innerR. Use 3.2 mm for the two visually equal openings provisionally. The outer plated rings are larger. About 0.9 and 1.0 mm nominal edge webs. Check both bores, purpose, isolation, head space and actual edge gaps. H1 front reading allowance 0.92 mm and H2 rear allowance 1.77 mm each exceed the respective web. These estimates cannot establish clearance. Measure both edges on a sample before drilling.

Seller panel 4 and SMA family size give 15 x 28 mm. Gallery 9 corners exclude board thickness. The control-free horizontal solder spans are 7.70 and 7.84 mm for three inferred 2.54 mm intervals. Column spacing down the board is about 2.5 to 2.6 mm. Both axes agree within the 3 px reads. Front plane residual 0.084 mm. Rear H2 transfer checks two exposed vias on its edge side at 0.23 and 0.21 mm and four edge segments within 0.24 mm. Mirror rear X once. Tolerances, material and lens error unknown. Square corners and 1.6 mm thickness for display only.

The [source manifest](original/source_manifest.yaml) identifies user files or a generated snapshot. Native files pass through to original_converted. The separate [OOMP project](oomp/working.kicad_pro) models the external connectors. 15 markers only. Bodies, aerial, contact copper and pin drills omitted. Do not fabricate from this reference. See [ERC](oomp/working.kicad.erc) and [DRC](oomp/working.kicad.drc).

All contacts are drawing locations with independent schematic labels. The markers do not specify copper, drilling or fitted connector hardware.  [Library licence](oomp/libraries/LICENSE.md).

[Definition and research sources](../../../config/part_details/electronic_breakout_wireless_rf_transceiver_cc1101_433mhz_sma_blue_pcb_aliexpress/working.yaml)
