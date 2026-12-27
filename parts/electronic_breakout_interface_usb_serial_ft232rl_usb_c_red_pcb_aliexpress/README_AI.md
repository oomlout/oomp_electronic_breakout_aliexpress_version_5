<!-- oomp:readme:start -->
# FT232RL USB-C serial adapter, red PCB · AI notes

Part ID `electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/8e81aa](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress) · BIP39 **model ask nuclear awesome** · MD5-6 `8E81AA`

[Exact item](https://www.aliexpress.com/item/1005007395673301.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 17.5 × 35.4 mm · Provisional scale · 2.54 mm pitch assumed

[Taxonomy record](../../navigation/electronic/breakout/interface/usb_serial/ft232rl/usb_c/red_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress`.

## Evidence and checks

Selected Type-C option shows red board with USB-C socket, six-pin header and voltage jumper; seller identifies FT232RL.

**Scale** · Gallery 7, 750 px. 247 px between the first and last left holes at an assumed 8 x 2.54 mm gives 0.08227 mm/px. Bare edges 213 x 430 px give 17.52 x 35.37 mm. Use 17.5 by 35.4 mm. Right span 248 px gives 20.40 mm. Seller 43 by 17 mm lacks endpoints and disagrees with bare aspect. No independent metric standard. If actual pitch is 2 mm, rescale by 2/2.54. Material and tolerances unknown. Red mask. Square corners estimated. Thickness 1.6 mm for display.

**Registration** · USB up. Project the four rear edges of the review photo and reflect horizontally. Left and right side holes withheld from the fit agree to within 0.36 mm on the assumed scale. J3 span 12.41 mm and J4 span 4.83 mm against assumed 12.70 and 5.08. Regularise about the observed row midpoints at nominal pitch. Use front centres for J1 and J2. Reading allowances about 0.63 x 0.92 mm front, 1.90 x 2.20 mm rear exceed some edge margins including J3 at 1.3 mm from the lower edge. No known drill diameter, copper, mounting holes or safe clearance.

**Connectors** · Front J3 projects about 5.7 mm beyond the bottom edge. DTR and GND at the two ends appear plausible. Middle legends obscured, so use local H1 to H6 throughout. Selector left and middle appear linked. Left 5V and right 3.3V markings do not establish continuity or logic voltage. J1 first two legends run together. Keep RSD literally as seen. Check every assignment and the actual chip.

**Usb** · {&#x27;source&#x27;: &#x27;Gallery 7 front shell projection only. USB enters from top edge towards positive Y.&#x27;, &#x27;projected_bounds_ltrb_mm&#x27;: &#91;4.3, -0.5, 13.2, 6.7&#93;, &#x27;limits&#x27;: &#x27;Check lip, insertion space, tab geometry, shell height and mating clearance. Four support joints separate from fine solder tails. Internal USB mating positions and routing unknown. No USB footprint or fit solid.&#x27;}

Component face, USB up. Millimetres from top left, positive right and down.

### Connector study · 2026-12-27 · Type-C

- HZWDONE Store item 1005007395673301. Type-C selected before and after checking all eight pictures.
- Gallery 1 composite, 2 and 3 Mini USB, 4 and 6 oblique Type-C, 7 Type-C front, 8 Mini USB front.
- Gallery 5 rear lip and via pattern look closer to Mini USB. Use the Type-C review pair instead.
- Expanded specifications say standard supply. Description lists 3.3 V or 5 V, DTR reset, 500 mA fuse and 43 by 17 mm. Title mentions 5.5 V. Three broken local image references.
- Front side holes and review solder joints support a provisional 27-position drawing. This supersedes the earlier unscaled decision below.

Confirm actual pitch, dimensions, all labels, shunt and USB details physically.

### Physical checks

- Measure selected PCB, USB connector overhang, header pitch and jumper clearance.
- Verify chip marking and identity, six-pin physical order, DTR function and voltage-selection circuitry.
- Confirm supply and logic levels for the actual selected adapter.

Read down each side then across the header and selector. Chip side. USB up, six male posts down. Left holes, right holes, end header, selector. J3 and J4 use rear joints viewed through the front.

Chip side with Type-C socket up and male header down. Nine-pin OOMP header used only as a pitch comparison for bare side holes. The six-pin right-angle short and long candidates both have compatible count and assumed grid. Pin length, drill, land and bend offsets unknown. A three-pin upright candidate cannot establish jumper fit. No accepted bodies. Chip identity, USB routing, link wiring, signal order, voltage limits and clearances.

### Seller gallery

- Selected image shows red PCB, USB-C connector, six-pin end header, side pads and a jumper marked for voltage selection.
- Zoomed image shows DTR among signal labels; seller says it is used for auto-reset.
- Seller description claims 43 by 17 mm but does not clearly distinguish USB-C and Mini USB geometries; dimensions left unassigned.
- Seller identifies FT232RL and claims selectable 3.3 V or 5 V; verify actual device and jumper behavior.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
