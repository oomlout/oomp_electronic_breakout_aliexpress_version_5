<!-- oomp:readme:start -->
# FT232RL USB-C serial adapter, red PCB

AI-generated CAD images and instructions. Errors possible.

## Summary

**Provisional scale · 2.54 mm pitch assumed. Verify on a sample before use.**

Red Type-C option with six-pin output header; Mini USB is a separate option.

27 markers only. Bodies, copper and drills omitted.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/interface/usb_serial/ft232rl/usb_c/red_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005007395673301.html)

## Details

[oom.lt/8e81aa](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress) · BIP39 **model ask nuclear awesome** · MD5-6 `8E81AA`

PCB outline · 17.5 × 35.4 mm · Provisional scale · 2.54 mm pitch assumed<br>
[Part folder](./) · `electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: interface
taxonomy_4: usb_serial
taxonomy_5: ft232rl
taxonomy_6: usb_c
taxonomy_7: red_pcb
taxonomy_14: aliexpress
shortlist_rank: 35
webpage_aliexpress: https://www.aliexpress.com/item/1005007395673301.html
part_number_aliexpress: '1005007395673301'
sources:
  listing: https://www.aliexpress.com/item/1005007395673301.html
title: FT232RL USB-C serial adapter, red PCB
description: USB-to-TTL serial adapter with a six-pin programming header, additional
  signal pads and voltage-selection jumper.
variant: Red Type-C option with six-pin output header; Mini USB is a separate option.
identity_evidence: Selected Type-C option shows red board with USB-C socket, six-pin
  header and voltage jumper; seller identifies FT232RL.
listing_review:
  checked: '2026-12-22'
  item: '1005007395673301'
  store: HZWDONE Store
  selected_variant: Type-C
  source: Exact AliExpress item in visible in-app browser, selected option, gallery,
    specifications and expanded seller description.
  observations:
  - Selected image shows red PCB, USB-C connector, six-pin end header, side pads and
    a jumper marked for voltage selection.
  - Zoomed image shows DTR among signal labels; seller says it is used for auto-reset.
  - Seller description claims 43 by 17 mm but does not clearly distinguish USB-C and
    Mini USB geometries; dimensions left unassigned.
  - Seller identifies FT232RL and claims selectable 3.3 V or 5 V; verify actual device
    and jumper behavior.
  conflicts: []
open_questions:
- Measure selected PCB, USB connector overhang, header pitch and jumper clearance.
- Verify chip marking and identity, six-pin physical order, DTR function and voltage-selection
  circuitry.
- Confirm supply and logic levels for the actual selected adapter.
study_review:
  checked: '2026-12-27'
  option: Type-C
  cache: web_aliexpress/20261227T134624903492Z
  evidence:
  - HZWDONE Store item 1005007395673301. Type-C selected before and after checking all eight pictures.
  - Gallery 1 composite, 2 and 3 Mini USB, 4 and 6 oblique Type-C, 7 Type-C front, 8 Mini USB front.
  - Gallery 5 rear lip and via pattern look closer to Mini USB. Use the Type-C review pair instead.
  - Expanded specifications say standard supply. Description lists 3.3 V or 5 V, DTR reset, 500 mA fuse and 43 by 17 mm. Title mentions 5.5 V. Three broken local image references.
  - Front side holes and review solder joints support a provisional 27-position drawing. This supersedes the earlier unscaled decision below.
  uncertainty: Confirm actual pitch, dimensions, all labels, shunt and USB details physically.
previous_study_review:
  checked: '2026-12-23'
  option: Type-C
  evidence:
  - Selected red USB-C option shows a fitted six-pin end header, two rows of exposed
    side contacts, USB-C receptacle and 3.3 V/5 V selector jumper.
  - Enlarged photo shows side legends including SLEEP, CTS, 3.3V, 5V, RXL, TXL, GND
    on one side and GND, RI, RXD, VCC, RTS, DTR, TXD on the other. Uppermost labels
    and six-pin header legends are partly obscured; none should be assumed electrically
    connected from similar names alone.
  - Seller description says 43 x 17 mm for a listing with both Mini USB and Type-C
    options; it does not attribute that size to the selected PCB. It claims DTR auto-reset
    and 3.3/5 V selection.
  blocker: Need a dimensioned, straight-on image of both faces of the Type-C board,
    unambiguous six-pin and side-pad mapping, exposed contact centers and construction,
    USB housing placement and selector connections. Verify actual supply and logic
    behavior.
recovery_attempts:
  - checked: '2026-12-23'
    option: Type-C
    images: 'Exact configured listing, enlarged selected front image and rear gallery image.'
    observations: 'The selected front image shows side contacts and a six-pin end header; the rear shows side holes and end joints. The selector and front end-header legends remain partly covered. The visible bare PCB in the 1280 x 720 front screenshot spans approximately 188 x 378 pixels, about 2.0:1; the unqualified 43 x 17 mm description is about 2.53:1 and is not a defensible calibration for this image.'
    limits: 'No Type-C-specific independent dimensional scale or completely resolved selector and end-header mapping is supplied; the USB receptacle mating pins are distinct from board interface contacts.'
    needed: 'Variant-specific PCB dimensions or a stated verified pitch, plus physical end-header and selector mapping and USB housing position.'
  - checked: '2026-12-26'
    option: Type-C
    images: 'Exact item in visible in-app browser. Gallery 07 selected front, 05 shared rear and 01 comparison of both options. Expanded specifications and description checked.'
    observations: 'The selected thumbnail failed but its enlargement loaded. The 750 px front resolves both rows of nine open holes, six projecting posts and the selector. Three description images were broken seller-local references. No manual or dimension arrows were visible.'
    limits: 'The shared rear has two dark features under the socket with no visible correspondence to the four lateral Type-C tabs. Neither the rear nor the text size is assigned to this variant. Do not transfer underside centres to the Type-C footprint.'
    needed: 'One measured bare edge or a verified in-plane pitch for this Type-C revision and a matching square-on underside identifying the socket, selector and end-header joints.'
observed_interface:
  status: Unscaled observations only
  cache: web_aliexpress/20261226T231540724267Z
  front:
    file: gallery-07.avif
    sha256: 01ff66c32b5c543de62c554c104092ea3b4c1ed610fa1b79b0fdf224d0d4440d
    frame: '750 x 750 px, USB up, origin at upper left, x right and y down. Approximate visual readings to a few pixels.'
    bare_bounds_ltrb_px: [268, 125, 481, 555]
    socket_shell_ltrb_px: [320, 119, 428, 207]
    socket_note: 'Projected shell only. No independent height or fit clearance. Mating contacts and PCB tails are distinct.'
    marking: 'FTDI and apparent FT232RL on the package. Authenticity unverified.'
    left_top_to_bottom:
      centres_px: [[279, 271], [279, 302], [279, 333], [279, 364], [279, 395], [279, 426], [279, 457], [279, 487], [279, 518]]
      legends: [null, null, SLEEP, CTS, 3.3V, 5V, RXL, TXL, GND]
      note: 'Upper pair has a continuous rotated legend resembling PWREN/TEN. Division unclear.'
    right_top_to_bottom:
      centres_px: [[469, 270], [469, 301], [469, 332], [469, 363], [469, 394], [469, 425], [469, 456], [469, 487], [469, 518]]
      legends: [DCD, RSD, GND, RI, RXD, VCC, RTS, DTR, TXD]
      note: 'Upper two appear to read DCD and RSD when rotated. Retain RSD as seen pending verification.'
    end_header:
      post_x_at_y_580_px: [294, 325, 356, 388, 419, 451]
      note: 'Exposed shafts only. DTR and GND appear at opposite ends. Middle legends partly hidden. No inferred hole centres or electrical mapping.'
    selector:
      apparent_post_centres_px: [[341, 501], [370, 501], [403, 501]]
      note: 'Shunt appears over left and middle positions. 5V at left, 3.3V at right. Verify shunt continuity and actual I/O levels. Title mentions 5.5V while seller text says 5V.'
  rear_candidate:
    file: gallery-05.avif
    sha256: 556d0104f95a8eeef78c16378da5a5205229d1bf421dee8e78ce3b9073a81ab9
    frame: '750 x 750 px, USB up, unreflected rear. Variant unconfirmed.'
    bare_bounds_ltrb_px: [268, 125, 481, 555]
    dark_features_px: [[350, 185], [403, 185]]
    selector_joints_px: [[347, 501], [377, 501], [407, 501]]
    end_joints_px: [[300, 541], [330, 541], [361, 541], [392, 541], [423, 541], [454, 541]]
  scale_check:
    seller_size_mm: [43, 17]
    comparison: 'Bare front 430/213 = 2.02. Assembly from shell to post tips about 505/213 = 2.37. Seller 43/17 = 2.53. No endpoints, explicit pitch or variant-specific width. Gallery 01 repeats the same views.'
    decision: 'Leave PCB dimensions, drill sizes, tolerances and clearances unset. No visible separate mounting pattern. Do not assume a standard pitch.'
supplementary_reviews:
- checked: '2026-12-27'
  primary: https://www.aliexpress.com/item/1005007395673301.html
  option: Type-C
  question: Which rear solder centres belong to the USB-C option, and is there a bare size?
  sources:
  - url: https://www.aliexpress.com/item/1005007395673301.html#nav-review
    status: matched
    match: >-
      Type-C review of 9 June 2026, paired photographs. Red solder mask, wide socket, two
      stacks of three parts under it, six projecting pins, two nine-hole rows and selector.
      Four underside shell joints and two locating features. All 18 holes match after reflection.
    finding: Six header and three link joints visible. No dimension reference.
    use: Project the solder face for J3 and J4 only. No electrical assignments from photos.
    cache: web_aliexpress/20261227_supplementary
    images:
    - {file: front.avif, asset: A504fb9657f13466e9e2b78562d41170aG.jpg, sha256: 6bcab5bb8ee419110e03107f952994592ad9c426b56e3610df10e36f904af372}
    - {file: rear.avif, asset: A21b502121c564f878a7400bb438f999bR.jpg, sha256: 7e557f9ef303487615e17614ac946cadd92c48c7d04141f688bd6937f5721504}
  - url: https://makerselectronics.com/product/ftdi-ft232rl-3-3-or-5v-type-c/
    status: candidate
    match: Type-C with six end pins and 18 additional positions. Side names and order differ.
    finding: 2.54 mm pitch and module 36 by 19 mm. Lists DTR RX TX VCC CTS GND.
    use: Pitch hypothesis only. Do not transfer signal map or size.
  - url: https://circuit-electronics.com/product/ftdi-module-usb-to-ttl-ft232rl-type-c-usb/
    status: candidate
    match: Same nominal Type-C family and repeated description.
    finding: Similar 36 by 19 mm claim with no bare endpoints.
    use: Duplicate text gives no independent support.
  - url: https://parts4laptops.eu/en/communication-modules/3575-communication-module-usb-to-ttl-uart-rs232-serial-port-with-type-c-usb-connector.html
    status: candidate
    match: Six positions and USB-C, revision uncertain.
    finding: 2.54 mm and 36 by 18 by 11 mm. Lists DTR RXD TXD VCC CTS GND.
    use: Compare header count and plausible pitch only. Envelope and pin order unconfirmed.
  - url: https://store.dremc.com.au/en-us/products/ftdi-ft232rl-usb-to-ttl-serial-converter
    status: conflict
    match: Related six-pin board without a verified matching USB-C variant.
    finding: 17 by 32.5 mm gives a different aspect.
    use: Exclude from geometry.
  next_check: Measure the bare edges, hole centres, shunt links and clearances on the selected revision.
geometry_evidence:
  scale: >-
    Gallery 7, 750 px. 247 px between the first and last left holes at an assumed
    8 x 2.54 mm gives 0.08227 mm/px. Bare edges 213 x 430 px give 17.52 x 35.37 mm.
    Use 17.5 by 35.4 mm. Right span 248 px gives 20.40 mm. Seller 43 by 17 mm
    lacks endpoints and disagrees with bare aspect. No independent metric standard.
    If actual pitch is 2 mm, rescale by 2/2.54. Material and tolerances unknown.
    Red mask. Square corners estimated. Thickness 1.6 mm for display.
  registration: >-
    USB up. Project the four rear edges of the review photo and reflect horizontally.
    Left and right side holes withheld from the fit agree to within 0.36 mm on the assumed scale.
    J3 span 12.41 mm and J4 span 4.83 mm against assumed 12.70 and 5.08.
    Regularise about the observed row midpoints at nominal pitch. Use front centres
    for J1 and J2. Reading allowances about 0.63 x 0.92 mm front, 1.90 x 2.20 mm rear
    exceed some edge margins including J3 at 1.3 mm from the lower edge.
    No known drill diameter, copper, mounting holes or safe clearance.
  connectors: >-
    Front J3 projects about 5.7 mm beyond the bottom edge. DTR and GND at the two
    ends appear plausible. Middle legends obscured, so use local H1 to H6 throughout.
    Selector left and middle appear linked. Left 5V and right 3.3V markings do not
    establish continuity or logic voltage. J1 first two legends run together.
    Keep RSD literally as seen. Check every assignment and the actual chip.
  usb:
    source: Gallery 7 front shell projection only. USB enters from top edge towards positive Y.
    projected_bounds_ltrb_mm: [4.3, -0.5, 13.2, 6.7]
    limits: >-
      Check lip, insertion space, tab geometry, shell height and mating clearance.
      Four support joints separate from fine solder tails. Internal USB mating
      positions and routing unknown. No USB footprint or fit solid.
electronics:
  function: USB serial adapter with two side rows, programming header and selector.
  placement_assumption: Chip side with Type-C socket up and male header down.
  matching_notes: >-
    Nine-pin OOMP header used only as a pitch comparison for bare side holes.
    The six-pin right-angle short and long candidates both have compatible count
    and assumed grid. Pin length, drill, land and bend offsets unknown.
    A three-pin upright candidate cannot establish jumper fit. No accepted bodies.
  unknowns: Chip identity, USB routing, link wiring, signal order, voltage limits and clearances.
components:
- {item: Left holes, quantity: 1, marking: Nine exposed positions, status: unmatched}
- {item: Right holes, quantity: 1, marking: Nine exposed positions, status: unmatched}
- {item: Programming strip, quantity: 1, marking: Six bent posts, status: unmatched}
- {item: Selector, quantity: 1, marking: Three posts and one link, status: unmatched}
- {item: USB socket, quantity: 1, marking: Type-C, status: unmatched}
- {item: Bridge chip, quantity: 1, marking: Apparent FT232RL, status: unmatched}
- {item: Pitch comparison, marking: Assumed grid only, status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_9_pin}
breakout_pcb_width: 17.5
breakout_pcb_height: 35.4
thickness_mm: 1.6
corner_radius_mm: 0
mounting_holes: []
coordinate_system: Component face, USB up. Millimetres from top left, positive right and down.
interface:
  kind: mixed
  mask: Red
  guide_layout: indexed_rows
  key_columns: 1
  orientation: Chip side. USB up, six male posts down.
  numbering: Read down each side then across the header and selector.
  row_order: Left holes, right holes, end header, selector.
  placement: J3 and J4 use rear joints viewed through the front.
  mounting_note: No mounting holes identified. Check socket and edge gaps.
  model_note: 27 markers only. Bodies, copper and drills omitted.
  pinout_note: Estimated positions. Confirm signals and voltage before use.
  survey:
  - [Sides, Nine open holes per side.]
  - [Header, Six bent posts below chip.]
  - [Link, Check all three positions.]
  - [USB, Check shell and overhang.]
  pin_names: {LG: GND, RG: GND}
  pin_descriptions:
    L1: Top left. Legend unclear.
    L2: Second left. Check label.
    SLEEP: Sleep status marking.
    CTS: Clear to send.
    3V3: Marked 3.3 V. Verify.
    5V: Marked 5 V. Verify.
    RXL: Receive light marking.
    TXL: Transmit light marking.
    LG: Left ground marking.
    DCD: Carrier detect marking.
    RSD: Reads RSD. Check label.
    RG: Right ground marking.
    RI: Ring indicator.
    RXD: Receive data marking.
    VCC: Supply. Check voltage.
    RTS: Request to send.
    DTR: Data terminal ready.
    TXD: Transmit data marking.
    H1: Left end. Possible DTR.
    H2: Post 2. Signal unknown.
    H3: Post 3. Signal unknown.
    H4: Post 4. Signal unknown.
    H5: Post 5. Signal unknown.
    H6: Right end. Possible GND.
    S1: Left near 5 V label.
    S2: Middle link post.
    S3: Right near 3.3 V label.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_9
    inventory_item: Left holes
    location_only: true
    location_basis: All nine visible on both faces. Upper pair unclear. Copper and drills unknown.
    pad1_mm: [0.9,12]
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    signals: [L1, L2, SLEEP, CTS, 3V3, 5V, RXL, TXL, LG]
  - ref: J2
    family: contact_row
    id: study_contact_row_9
    inventory_item: Right holes
    location_only: true
    location_basis: All nine visible on both faces. Check RSD legend. Copper and drills unknown.
    pad1_mm: [16.5,12]
    pitch_mm: 2.54
    marker_mm: 1
    angle: 0
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    signals: [DCD, RSD, RG, RI, RXD, VCC, RTS, DTR, TXD]
  - ref: J3
    family: contact_row
    id: study_contact_row_6
    inventory_item: Programming strip
    location_only: true
    location_basis: Six joints on Type-C review underside. Check right-angle pin length. Copper and drills unknown.
    pad1_mm: [2.35,34.1]
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6]
    signals: [H1, H2, H3, H4, H5, H6]
  - ref: J4
    family: contact_row
    id: study_contact_row_3
    inventory_item: Selector
    location_only: true
    location_basis: Three rear solder centres under the voltage markings. Link wiring unknown. Copper and drills unknown.
    pad1_mm: [6.2,30.9]
    pitch_mm: 2.54
    marker_mm: 1
    angle: 90
    direction: 1
    pads: [1, 2, 3]
    signals: [S1, S2, S3]
study_geometry:
  basis: Display only. All 27 positions use 1 mm markers with thin relief.
  contact_relief_mm: 0.05
photo_metrology:
  provisional:
    oomp: electronic_connector_header_2_54_mm_pitch_through_hole_9_pin
    pitch_mm: 2.54
    basis: Left nine holes scaled as eight 2.54 mm intervals. Test right row, end header and selector separately.
    limits: Candidate spacing only. A 2 mm grid would scale linear estimates by 2/2.54. Verify all spans on a sample.
  views:
  - image: Gallery 7 front 750 px
    source: Straight bare edges on selected Type-C photo. Exclude socket lip and projecting pins.
    option: Type-C
    face: front
    error_px: 2
    bounds_px: [268,125,481,555]
    straight_on: true
    axis: y
    pitch_points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9]
    points_px:
      J1.1: [279,271]
      J1.2: [279,302]
      J1.3: [279,333]
      J1.4: [279,364]
      J1.5: [279,395]
      J1.6: [279,426]
      J1.7: [279,457]
      J1.8: [279,487]
      J1.9: [279,518]
      J2.1: [469,270]
      J2.2: [469,301]
      J2.3: [469,332]
      J2.4: [469,363]
      J2.5: [469,394]
      J2.6: [469,425]
      J2.7: [469,456]
      J2.8: [469,487]
      J2.9: [469,518]
    rows:
      J1: {axis: y, points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9]}
      J2: {axis: y, points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9]}
  - image: Type-C buyer rear 360 by 640 px
    source: Type-C photo review dated 9 June 2026. Four edges of solder face. USB up. Reflect X once.
    option: Type-C
    face: rear
    error_px: 2
    paired_bounds:
      image: Gallery 7 front 750 px
      checks: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9]
      max_error_mm: 0.65
    edge_samples_px:
      top: [[125,268],[168,267],[222,267]]
      right: [[231,280],[234,338],[240,499]]
      bottom: [[120,513],[175,513],[223,512]]
      left: [[117,281],[115,349],[112,493]]
    points_px:
      J1.1: [227,344]
      J1.2: [228,361]
      J1.3: [228,378]
      J1.4: [229,396]
      J1.5: [230,413]
      J1.6: [230,431]
      J1.7: [231,450]
      J1.8: [232,469]
      J1.9: [232,488]
      J2.1: [124,345]
      J2.2: [123,362]
      J2.3: [123,379]
      J2.4: [123,396]
      J2.5: [123,414]
      J2.6: [122,432]
      J2.7: [122,451]
      J2.8: [122,469]
      J2.9: [121,488]
      J3.1: [222,502]
      J3.2: [204,502]
      J3.3: [186,502]
      J3.4: [167,503]
      J3.5: [149,503]
      J3.6: [131,503]
      J4.1: [193,478]
      J4.2: [176,478]
      J4.3: [158,478]
    rows:
      J1: {axis: y, points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9]}
      J2: {axis: y, points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9]}
      J3: {axis: x, points: [J3.1, J3.2, J3.3, J3.4, J3.5, J3.6]}
      J4: {axis: x, points: [J4.1, J4.2, J4.3]}
  corroboration:
  - {option: Type-C, source: Right side row on front, independent: false, mm: 20.32, error_mm: 0.4, span: [J2.1, J2.9]}
  - {option: Type-C, source: Rear six pin header, independent: false, mm: 12.7, error_mm: 0.7, span: [J3.1, J3.6]}
  - {option: Type-C, source: Rear selector, independent: false, mm: 5.08, error_mm: 0.7, span: [J4.1, J4.3]}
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
| Left holes · Nine exposed positions | unmatched |
| Right holes · Nine exposed positions | unmatched |
| Programming strip · Six bent posts | unmatched |
| Selector · Three posts and one link | unmatched |
| USB socket · Type-C | unmatched |
| Bridge chip · Apparent FT232RL | unmatched |
| [Pitch comparison · Assumed grid only](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Candidate — unverified |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
