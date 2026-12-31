# Full breakout ingestion for Terra

When asked to prepare N-series YAML and leave questions for Astra, follow
[Terra drafts](TERRA_250.md) for the queue, minor differences and stopping point.
Use the study techniques below and leave rendering and sign-off for the later pass.

Use this pass for **registered** boards. Start in the AliExpress checkout.
Read [AGENTS.md](../AGENTS.md) and [AGENT_INGEST.md](../AGENT_INGEST.md).
The shortlist, registration queue and report drafts are historical context.
Use the IDs in the user's request, in order. Verify each board or
[log its block](#blocked-boards) before opening the next. No Make All,
unrelated builds, commit or push.

For the [remaining catalogue run](#remaining-catalogue-run), the supplied
queue gives the exact IDs and order. For a requested [targeted retry](#targeted-retry)
use the recovery plan below. For a named subset work only on that
subset and leave the queue unchanged.

The registration agent skips existing IDs. This pass requires existing IDs.
If the specified ID already has a finished study, verify it in place and
report it separately. Never substitute another ID. If a previous attempt
left a worksheet, use its source definition and continue to a study.

## Establish what is known

1. Set `$id` to the first exact folder name. Read
   `config/part_details/$id/working.yaml`, then run `.\make $id --plan`.
   Retain taxonomy, item number, variant, conflicts, manual choices, source
   links and any `oobb_details` overrides. Check the plan's URL against the
   YAML. For a relay also follow [AGENT_RELAY.md](../AGENT_RELAY.md).
2. Open that exact item first in a **visible in-app browser**. Check
   the live numeric URL, store and selected option. Select and read back the
   configured labels. Inspect each gallery thumbnail in order, including
   those reached by scrolling the strip. Zoom the option and both faces.
   Expand seller Description and Specifications. Ignore the AI summary.
   For missing facts on a verified option, follow [supplementary research](SUPPLEMENTARY.md)
   before deciding the evidence is insufficient.
   If the listing, photos or variant fails, or the [physical evidence](#physical-evidence)
   is insufficient after checking, stop this
   board. In a queue run log the block and continue. For a single intake
   ask for help with the URL, exact issue and requested screenshot.
   Secondary evidence cannot establish a missing primary identity.
   For a research-only subset, record leads without building or changing
   queue status.
3. Record findings in that same source YAML. Keep the initial review.
   Use `study_review.checked`, `study_review.option` and `study_review.evidence`
   for the date, selected option, image numbers, visible markings,
   contradictions, occluded details and open checks. Separate seller
   claims, observed geometry, estimates, physical measurements and unknowns.
   Readable markings do not confirm voltage ratings or continuity.

## Physical evidence

Follow [local listing capture](CAPTURE.md) on the current configured item.
Check the gallery and selected option against the preview. Check image-only
descriptions for conflicting dimensions, assembly drawings and alternate
board colours. Match photo coordinates to the exact saved file and pixel
dimensions. A cached photo alone cannot release a block. If browser export
fails, continue the normal visual inspection when the same listing is usable.

On multi-option listings, count the seller panels after expanding Description.
Review the entire sequence even if the text specifies a different colour.
Keep each dimensioned picture with its own adjacent face views. Match the
pad count, socket, bore arrangement, legends and asymmetric features to the
selected option. Number the description panels independently of the gallery.
For the [blue USB-C board](../config/part_details/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress/working.yaml)
the text specified a red finish, but the middle group included the correct
blue dimension arrows and both faces. Compare the bare aspect and pad
intervals before using the pictured size. Never infer a scale from the
neighbouring option, title or loose header.

Arrows in a comparison picture apply only to the board they touch. On
the [MAX98357AEWL](../config/part_details/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress/working.yaml)
the dimensions refer to the adjacent TQFN version. When a scale is
disproved, move the unsupported dimensions and dependent coordinates to
`withdrawn_geometry` with the reason. Move any remaining signal notes to
`observed_interface` so a partial `interface` cannot trigger drawing generation.
Keep observations without a scale
in `photo_alignment`. Repopulate and ensure `--plan` now requests the
missing evidence. Agreement in fractions of an edge cannot validate mm.

Read [measurement and outline support](GEOMETRY.md) before blocking on
scale, angled images, curved edges, cutouts, connector banks or rear contacts.
Where scale is missing, test the [provisional route](GEOMETRY.md#provisional-connector-scale)
before blocking. State the assumption explicitly and check the actual
candidate footprint against the observed row. Use a second connector for
corroboration when available. Preserve the uncertainty on all outputs.
If the header row is hidden but several DIP-4 parts have visible lands,
check the [repeated package method](GEOMETRY.md#repeated-dip-4-packages-on-an-undimensioned-board).
For a straight-on face with an angled reverse, try the
[four-edge transfer](GEOMETRY.md#angled-opposite-face-with-four-exposed-edges)
when the same solder joints are visible across both axes.
If the entire pitch row is visible only on the oblique underside, check
whether a perpendicular front and four shared round bores support the
[aspect and pitch comparison](GEOMETRY.md#straight-front-aspect-and-angled-rear-pitch).
For a board with two bores, also check for at least eight distinct visible
through-hole joints distributed across both faces as in N025.
For two angled rectangular faces with a complete header row, two
round rings and a separate asymmetric via, check the
[two rim method](GEOMETRY.md#two-oblique-faces-with-circular-rims).
Require both faces to pass independently before comparing them.
For a fitted rear adapter with its own dimensions and a common row,
use the [rear adapter procedure](GEOMETRY.md#rear-adapters-on-a-shared-row).
Check the connector and shunt on the actual assembly before comparing
a loose adapter. Keep their projected markers at the appropriate height.

Decide what the selected item's photos and dimension lines establish before
requesting measurements. Work to the scope of an interface study.

| Observation | Next step |
| --- | --- |
| A straight-on face and credible PCB dimensions are available | Scale the visible contacts and bores. Record estimates, axes, image number, bounds, uncertainty and unresolved fit checks. |
| The selected face shows a complete connector row but no reliable metric span | Consider a provisional drawing-only study. Check the candidate footprint, image regularity and all observed centres. Keep every disputed dimension in the notes. |
| Contact locations are visible but the pinout is unreadable or contradictory | Assign distinct local positions such as L1 and R1. Give each a description such as “Left row, top position. Function unknown.” Keep ambiguous seller signal lists separate. |
| The seller claims voltage, chip identity, polarity, continuity or internal wiring that cannot be verified | Preserve the claim and uncertainty. An observed physical layout can still be studied. Never use it as wiring or safety advice. |
| A USB, RJ45 or card port has visible external geometry | Document an estimated envelope and insertion direction where supported. Leave internal mating pins and routing unknown. Include all accessible board-side contacts. |
| The pitch and centres are visible but a connector land pattern is unsupported | Check the local catalogue first. Consider [surveyed rows](#surveyed-rows) and explicitly document the missing copper and drills. |
| The option, scale, actual outline, contact count or individual positions cannot be established | Block with the specific missing view or measurement. Do not fill hidden positions from a typical module or assert a rectangular outline for a shaped board. |

Before logging a geometry block, separate the missing facts.

Inspect the **images inside the expanded seller description** above and
below the text. Scroll back if expanding jumps to the middle of a table.
The useful straight-on view may be a FRONT / BACK panel missing from
the thumbnail strip. Confirm markings, version and landmarks against
the selected option. Keep generic signal tables separate from board silk.
For a long embedded table, count the [seller panels](CAPTURE.md) with the
browser locator and inspect the final picture even when earlier panels
repeat the gallery. The [MT3608](../config/part_details/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress/working.yaml)
has a dimensioned no-USB board after the hand-held photo despite the
seller mentioning USB. Check the endpoints of each dimension separately.

1. Identify the bare outline. For two credible dimensions save a
   [dimensioned view](GEOMETRY.md#straight-on-view) and inspect the aspect
   check. Keep contradicted values and the resulting position uncertainty.
   For angled photos try an [independent distance](GEOMETRY.md#angled-view)
   between new points if an absolute fifth point is unavailable.
   For two oblique faces with explicit bare dimensions and a distinct
   through via, run the [shared via check](GEOMETRY.md#checking-a-shared-feature-across-two-faces)
   before accepting the rear view. Keep uncertain copper and drills out
   of the model.
   For two oblique views of a rounded board, follow the
   [MAX4466 example](../config/part_details/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress/working.yaml).
   Confirm both dimensions and four exposed straight sections per face.
   Fit [virtual corners](GEOMETRY.md#rounded-or-clipped-corners-on-an-angled-rectangle)
   from the PCB surface, avoiding the thickness shadow. Project a distinct
   bore or contact from each fit into the opposite photo's physical frame
   for its independent check. Compare all shared centres after reflection.
   The same size reference applies to both views. A small residual checks
   correspondence only. Document any centre seen on just one side.
   When a header hides one front corner, check whether the rear shows
   four corners and both faces share [two distinct vias](GEOMETRY.md#one-hidden-corner-on-the-component-face).
   Compare the solder groups with the socket, exposed posts and link cap.
   Count tails independently of mating contacts. Name each unverified
   position separately and avoid inferring continuity through the shunt.
2. Establish every accessible board position. Check the underside for
   solder tails behind fitted sockets, compare asymmetric features and
   mirror once. A clearly visible row of tails can be surveyed independently
   of an unseen plug. Name the reference as tails in the guide. Never assign
   hidden mating pins or claim that matching legends imply continuity.
   Record configuration bridges separately, including their observed state
   when known. The MCP23017 study illustrates this distinction.
3. Audit signal names separately. An unreadable polarity, clipped abbreviation
   or disputed function needs a positional alias with a warning, provided
   the physical position is established. Keep the original text in evidence.
   Withhold a study if the count, placement or outline still needs guesses.
   Save useful partial evidence and identify just the remaining measurement.

For an unknown pin, put the physical designation in the guide and explain
the uncertainty in its adjacent table row. Never infer a shared net from
matching aliases. For loose hardware, distinguish the supplied part from
the fitted assembly. Keep unknown mounting centres out of the model with
an explicit mounting note. Relay studies still require the full relay guide.

The read-only calculator below takes the board width and height in mm,
pixel bounds left/top/right/bottom and one pixel pair per **observed**
centre. These synthetic numbers illustrate the syntax only.

```powershell
py -3.12 -m kicad_agents.photo_scale --size 20 15 --bounds 10 20 210 95 --point 30 30 --point 50 30 --point 80 31 --row x
```

Use one image and zoom level per calculation. Add `--rear` only when the
same edge remains up and X has yet to be mirrored. Supply centres in
component-side order. Use `--row y` for vertical rows. Omit `--row` for
independent points. Use top-left values for connectors and centre-origin
values for bores. Compare all gaps and cross-axis spread with the image
resolution. The example shows unequal gaps. Never snap an uneven row to
a standard pitch. The centre-to-edge distance excludes the copper radius.
Retain the calculation in `geometry_evidence` and round to defensible
precision. For oblique views require the [independent plane check](GEOMETRY.md#angled-view).
An unscaled photograph cannot supply reliable mm.

### Dimensioned views and unidentified holes

For a missing description diagram try the [seller panel recovery](CAPTURE.md#when-a-seller-diagram-is-missing).
When the two bare faces are clear but the scale fails, save the original
[pixel observations](GEOMETRY.md#comparing-faces-without-a-scale) and
the exact measurement needed. Log the metrology block and continue.

For an orthogonal drawing or face-on photo with two explicit **bare PCB**
dimensions, check the arrow endpoints, option, orientation and aspect using
the [dimensioned method](GEOMETRY.md#straight-on-view). This method already
tests two axes. It does not need a third known length. The separate check
point or span applies to perspective rectification. Never call a slanted
photo straight-on to avoid that check.

1. In a two-face drawing identify the component face from the fitted parts.
   Align the same top edge and name the same physical points in both views.
   Use an off-centre feature and the row endpoints to check the mirror.
   Enter the raw pixel observations separately, including unreadable positions.
   Review the calculator's [coverage output](GEOMETRY.md#comparison-coverage).
   When one front corner is covered, use the [paired method](GEOMETRY.md#one-hidden-corner-on-the-component-face)
   if two shared features and all four rear corners are clear. Enter front
   and rear rows separately. Never count the feature used to align the
   faces as an independent check.
   If an entire front edge is hidden, look for a panel that shows both
   faces. Use [four shared landmarks](GEOMETRY.md#registering-a-front-view-with-four-shared-landmarks)
   only with a calibrated reverse and additional independent checks.
   If the socket hides a different rear corner in each photo, try the
   [three-corner rear procedure](GEOMETRY.md#one-hidden-rear-corner-and-shared-vias)
   only with a complete front, separately supported PCB size, shared
   through vias and visible segments of all four edges. Measure the
   exposed row on each image. Preserve the actual tail intervals.
2. Classify each opening. A plated pair near a legend may be an auxiliary
   connection. Establish whether it duplicates a reverse-side pair or is a
   separate contact group. Use distinct local positions if only the function
   is unknown. Keep silkscreen, continuity and electrical limits separate.
   Block if accessible contact count or positions remain ambiguous.
3. A perimeter circle alone does not establish a mounting bore. Record
   unidentified openings and any observed centres separately in the YAML.
   When bore geometry is unresolved but the interface is established, use
   the mixed-study omission below. Document the missing mounting pattern
   and explicitly check that omission on the drawing. Never use a pad's
   outer ring as a drill diameter.
4. A mixed study can model one to six supported equal-diameter bores.
   For five or six, check every H label against its own coordinate row
   on both drawings and the actual KiCad cut. Keep the original order.
   Do not force staggered positions onto a grid or discard a pair to fit.
   The drawing uses a coordinate table for staggered holes on the same
   side of a centre line. Keep the measured offsets. Recheck the two
   coordinate rows and their edge margins even when they look level.
   After editing the source, rerun `.\make $id --plan` to catch layout
   errors in memory before rendering. Still inspect the printed result.

## Make an interface study

Use the [ultrasonic example](../config/part_details/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/working.yaml)
for a bent contact row with separate clearance bodies. The
[OLED example](../config/part_details/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/working.yaml)
shows a dimensioned drawing, conflicting photo variants and rear pins.
Use their structure only. Obtain all new values from the current board.

- Choose a component-side view and name the top edge. Mirror the rear once
  when the same edge is up. Record the bare board width and height in mm
  in `breakout_pcb_width` and `breakout_pcb_height`. Record any stated
  tolerances, the thickness and corner assumptions, `hole_diameter_mm`,
  `mounting_holes`, `coordinate_system` and `geometry_evidence`.
  A seller module envelope is only a provisional outline if the image
  supports that interpretation. Prefer straight-on views. Document reference
  spans and calculations. Do not derive PCB width from a screen diagonal.
- For a W by H outline in mm, convert photo positions relative to the upper
  left with separate X and Y scales. Save holes as [x − W/2, H/2 − y].
  Connector and clearance coordinates stay [x, y] from the upper left,
  +Y down. If mounting bores are absent or cannot be located, a mixed
  study can use `mounting_holes: []` and `interface.mounting_note` with
  the reason. Omit an unknown diameter in this case. Do not invent
  holes or use zero dimensions. For modelled bores give a positive
  diameter and check the offsets and edge clearances.
- Add `electronics` with function, placement_assumption, matching_notes and
  unknowns. Inventory visible component families in `components` with item,
  quantity if known, marking, status and candidate OOMP ID where supported.
  Inspect the matching local symbol, footprint, pad count, pitch, orientation
  and model in the [local OOMP parts tree](#local-oomp-library). Keep rejected alternatives
  and unmatched parts explicit. Do not infer internal wiring.
- Use the existing Nano or terminal recipe only when the actual layout fits.
  For a single header or multiple independent rows use `interface.kind: mixed`.
  Each connector mapping needs ref, family, id, pitch_mm, angle, direction,
  pad1_mm, pads and signals. Use a matching candidate inventory row. Board
  pin order follows the physical signals array. Local pad numbers can differ.
  Horizontal rows read left to right, vertical rows top to bottom. For
  direction 1 list pads 1 to N. For direction −1 use N down to 1 and give
  the rightmost or bottommost centre for pad 1. Check every contact against
  its photo. Use the following KiCad rotations for the supported local parts.

  | Family | Right (+1) | Left (−1) | Down (+1) | Up (−1) |
  | --- | --- | --- | --- | --- |
  | header | 90 | 270 | 0 | 180 |
  | terminal_block | 0 | 180 | 270 | 90 |

- Provide `interface.pin_descriptions` for **every** signal, orientation,
  numbering, row_order, placement, model_note, pinout_note, mask and four
  concise survey pairs. Use distinct IDs for separate unverified nets.
  Record `pin_names` for printed aliases. If only a candidate footprint
  is justified, use `pads_only: true` on that group to omit the 3D body.
- For a dense layout see the [motor driver](../config/part_details/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/working.yaml).
  Preserve the rear photograph's top edge before mirroring it. Observe
  the actual output order, even if the numbers run backwards. Give both
  posts of a removable link independent names unless continuity is known.
  Use `label_edge: split` on a vertical pair for one leader at each end,
  or `label_edge: top` or `bottom` to route a horizontal row past another.
  If a land obscures the reference on a vertical row with side leaders,
  use `ref_pin: 3` to align the reference beside the third position from
  the top. This moves only the reference text. Leave it out to centre it.
  Inspect the rendered guide for crossings and obscured holes.
- For physically abutting straight 2.54 mm headers only, a local copy can
  use `bank_faces: left`, `right` or `ends` in **unrotated footprint**
  coordinates. This places the courtyard at the housing edge on shared
  faces. Verify pitch, body size, clearance and adjacent contacts first.
  Preserve the other margins, copper and drills. Never use this to hide
  an actual clash. Record the assumption in the source.
- Model significant clearance shapes under `study_geometry` with a basis.
  Boxes use [name, colour, x, y, base Z, width, depth, height]. Upright
  cylinders use [name, colour, x, y, base Z, radius, height]. Z = 0 is
  the top surface. Use negative Z for rear components. Keep all board
  values in YAML. Leave sample verification and unperformed checks open.
  Use `rotated_boxes` for an oblique rectangular package. Append the
  clockwise angle in degrees to the normal box fields. The centre stays
  fixed and width and depth refer to the package before rotation. Inspect
  the result against the front view. The STEP check verifies the enclosing
  bounds and solid volume, which alone cannot distinguish opposite angles.
  For a seven-segment display, `segment_windows` takes a list of mappings
  with name, colour, centres (X positions), y, z, digit width, height,
  stroke and relief, all dimensions in mm. Use `width` for the digit width.
  Treat a lit pattern as an illustration. Avoid implying an electrical test.
- If a layout needs new reusable support, implement and test that support.
  When evidence genuinely cannot establish a study, explain the missing
  input. A measurement worksheet is an incomplete result.

## Surveyed rows

Use this mixed recipe only for an observed, regularly spaced row of two
or more positions where a real land pattern cannot be established.
Inspect candidate OOMP parts first. A known footprint must retain its
copper, drills and DRC. A failed DRC alone never justifies changing mode.
For rejected candidates preserve the original ID, estimated centres,
failure and gap range in the evidence. Explain what the photo actually
supports. Keep established contacts on other connectors unchanged.

Synthetic example for one horizontal row in `interface.connectors`

```yaml
- ref: J1
  family: contact_row
  id: study_contact_row_4
  inventory_item: Control socket
  location_only: true
  location_basis: All four centres visible. Copper, drills and pin functions unknown.
  pad1_mm: [3, 3]
  pitch_mm: 2.5
  marker_mm: 1
  angle: 90
  direction: 1
  pads: [1, 2, 3, 4]
  signals: [A1, A2, A3, A4]
  label_edge: top
```

- Use `study_contact_row_N` with the actual count. The local numbers mean
  physical positions. Angle 90 goes right, angle 0 goes down. Always
  start at the left or top. Keep signals unique. Set `inventory_item`
  to the exact unmatched component name in `components`. Keep candidate
  alternatives and rejection reasons in `electronics.matching_notes`.
- For one observed two-row connector record one housing with two J row
  references sharing the inventory item. Describe their relationship,
  orientation and row spacing. Position each independently. Route horizontal
  rows to opposite edges with `label_edge: top` and `bottom`. Use
  `ref_side: left` if needed. Inspect for crossed leaders or overlaps.
  Never split it into two assumed OOMP connector bodies.
- Set a positive `marker_mm` below the pitch and a small positive
  `study_geometry.contact_relief_mm`. Both control display only. Record
  that basis. Circles on F.Fab, a thin STEP marker and schematic-only
  labels identify positions. No fabrication pads, drills, copper nets,
  connector STEP or accepted match are created for these rows.
- State the drawing-only count in the review. Include the limitations
  in the survey, model and pinout notes. Compare every position, the
  first and last legends on each row, the CSV and the schematic. A clean
  DRC cannot verify omitted copper or an actual edge clearance.

## Solder contact locations

First distinguish a fitted connector from an exposed contact. For matched
connectors the local OOMP Electronics catalogue provides the KiCad symbol
and machine-solder footprint. The generator copies the referenced STEP
from KiCad's installed 3D models. Clearance solids and independent contact
drawings are generated from YAML. They have no accepted OOMP part ID.

1. Use the exact item to check which details are established for **each**
   contact. Identify the face, origin, estimated centre, extent, shape,
   legend, observed copper and any drill separately. A bright centre in
   a photograph alone gives no finished drill diameter. Never assume
   continuity between two positions with a shared polarity marking.
2. For an established rectangular SMD land, use the actual copper pattern
   with its dimensions. Check the edge gap first. For a rectangle of size
   `w × h` at `x, y` on a rectangular board `W × H`, the smallest gap in
   mm is `min(x-w/2, W-x-w/2, y-h/2, H-y-h/2)`. Compare with the project
   rule. Investigate anomalous scale, overhang, offsets or orientation.
   Preserve measured or documented copper, including any genuine violation.
3. If evidence establishes contact locations but leaves the physical land
   construction unknown, use the [TP4056 example](../config/part_details/electronic_breakout_power_battery_charger_lithium_tp4056_usb_c_protected_black_pcb_aliexpress/working.yaml).
   Use `family: solder_land`, `id: study_solder_land`, `location_only: true`,
   `outline: rect` or `circle`, positive `size_mm: [width, height]`,
   `pad1_mm: [x, y]`, `pads: [1]`, one signal, angle 0 and direction 1.
   For this single contact, `pitch_mm` sets the guide marker span.
   Use a separate J reference per contact and an unmatched inventory item
   named `Solder lands`. Give the reason in `interface.land_location_note`
   and explain the simplification in the model note, pin guide and survey.
   Set `study_geometry.contact_relief_mm` to a small positive display
   thickness and document its illustrative purpose.
4. The drawing uses the original estimated extents on F.Fab and a thin
   3D marker. Each drawing has a named schematic-only contact. The audit
   checks the reference, signal, centre, shape, size and absence of pads
   or drills. Inspect the six corresponding entries in the TP4056 example.
   State the number of drawing-only contacts in the review. A clean DRC
   cannot confirm missing copper or drilling. Do not use this mode for
   established footprints or merely because their DRC failed.
5. If an earlier attempt used guessed copper for a location-only observation,
   save the original evidence and failed gap range. Correct the representation,
   run the single-ID build and checks again and inspect the result before
   deciding whether to log a block. A missing contact location or unresolved
   error in established geometry still requires follow-up.

## Pin guide layout

The [pinout renderer](../breakout_pinout.py) keeps the board in its
documented orientation. The [leader router](../breakout_leaders.py)
adapts Electronic Project's short 45-degree bends to top and bottom exits.
Straight rows can keep a direct leader. On a close horizontal double row
use `label_edge: inline` for the inner bank where the board interior is
clear. Check the fanned lines at the actual print size, including the
first and last pin. Confirm local numbers, aliases and rear projection.

For a dense array of surveyed rows, the [PCA9685 definition](../config/part_details/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress/working.yaml)
uses `interface.guide_layout: indexed_rows`. The numbered outline keeps
the actual centres. A key groups the contacts by row beneath the outline.
The key also accepts individual drawing-only solder lands alongside
rows. On the [W5500](../config/part_details/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress/working.yaml) the socket's twelve
tails have wider intervals near both ends. Keep local tail numbers
distinct from mating pin numbers and put the shield tabs on the
photographed face. Grouping for print never establishes a connection.
The adjacent tables split between complete rows. Use concise printed
aliases and unique signal IDs. Read down the first table before the
second. Check the first and last contact of every bank against the
key, schematic, CSV and physical orientation. Inspect each solder jumper
half separately. Never assign a bit from the bus diagram alone. This
layout supports 2 to 18 surveyed rows. The first half (rounded up) fills
the left column of the key. Add the longest row count in each column.
The sum must fit 12, for example eight plus four. For two wide banks,
use `interface.key_columns: 1` to stack up to nine rows of up to twelve
contacts each. Check the remaining space for the outline. Keep each actual row
intact and inspect all label sizes and contact clearances. Split an
irregular line of solder tails only at observed changes in spacing,
documenting which groups belong to the same part.
The survey shows ranges and endpoints.
Use the pin guide for all individual names.

For fine-pitch joints on a single indexed outline, try
`interface.wide_outline: true` when the outer margins leave room.
This expands the drawing horizontally within the page while keeping
the scale equal on both axes. It leaves the clearance checks in place.
Inspect the gap to the first table, the numbered circles and both
ends of each group in the finished PDF.

For long surveyed rows set `key_columns: 1` and `key_wrap: 10` under
`interface` with `guide_layout: indexed_rows`. This wraps the printed key
after ten positions, repeating the same connector reference on the next
line. The width can be 2 to 12. Short groups can share one line. Check
the contacts on both sides of each break, the adjacent table and the
original pad order. Keep the physical rows intact. The key must fit in
nine lines and the ordinary outline and table clearance checks still apply.

When one fine-pitch connector cannot fit numbered circles on a tall
outline, keep its groups last in physical order. With a single wrapped
key of up to six lines, set `detail_refs` to those final references in
order and `detail_title` to a short description. See the
[ESP32 Type-C example](../config/part_details/electronic_breakout_microcontroller_esp32_devkitc_v4_32d_usb_c_38_pin_black_pcb_aliexpress/working.yaml).
The guide shows position dots on the main outline and the corresponding
numbers in an enlarged view without rotation. Inspect both views, the
boxed locator, the key and table. The study check compares each location
at both scales. A numbered solder tail does not identify its mating pin.
Keep shell retention features and routing uncertainty separate.

For boards with many short groups and a few long banks, try
`compact_key: true` with one wrapped key column and a projected outline.
The [Uno Rev3e study](../config/part_details/electronic_breakout_microcontroller_arduino_uno_rev3_atmega328p_usb_b_teal_pcb_aliexpress/working.yaml)
places 17 groups on eight lines. Check the closest pairs on the A4 guide,
including the two solder links. At most eight lines fit. Use a separate
detail layout if the numbers cannot be distinguished. For more than
twelve marker groups the schematic allows extra height for the longest
symbol in each row. Inspect the reference and value spacing between rows.

For two consecutive horizontal details following the main rows, use
`adjacent_details: true`. The [Pro Micro example](../config/part_details/electronic_breakout_microcontroller_arduino_pro_micro_atmega32u4_5_volt_usb_c_blue_pcb_aliexpress/working.yaml)
keeps the two jumper pads in detail A and the USB-C tails in detail B.
Keep both groups contiguous and in physical order. Check the locator
letters against the outline, especially for a link near the top edge.

For wide boards with two perpendicular fine-pitch rows, see the
[ESP32 display](../config/part_details/electronic_breakout_microcontroller_esp32_2432s028r_resistive_touch_yellow_pcb_aliexpress/working.yaml).
Use `indexed_rows`, `landscape_details: true`, `single_table: true`,
`key_columns: 1` and `key_wrap`. Reserve the final two groups for
`detail_refs` (A, left to right) and `second_detail_refs` (B, top to
bottom), one group each. Check both enlarged endpoints against the
photo and the table. Include switch contacts in the physical sequence
if visible. A card socket's solder order can differ from card numbering.

For two banks of split pads, the same layout can instead use the last
four groups. Give A the first pair of rows and B the second pair.
Each bank must have two horizontal rows in top to bottom order with
the same number of contacts (two to four per row). Keep any lateral
offset between them. See the [LCD2004A example](../config/part_details/electronic_breakout_output_display_character_lcd_lcd2004_i2c_blue_screen_green_pcb_aliexpress/working.yaml).
Check the two halves of each split independently, including the reversal
of the address labels when looking through the LCD toward the rear.

For a tall column of close contacts on a wide board, see the
[e-paper HAT example](../config/part_details/electronic_breakout_output_display_e_paper_spi_waveshare_hat_250x122_monochrome_blue_pcb_aliexpress/working.yaml).
Use `side_detail: true` with `indexed_rows`, a single wrapped key column
and two signal tables. Give `detail_refs` only the final group, running
down the board. Use a short `detail_title` above the enlargement.
Check both endpoints, all locator dots and the physical row spacing.
Use physical indices when pin 1 is hidden. Keep the electrical sequence
from any supporting schematic separate until orientation is verified.

For two vertical details, use `vertical_details: true` with
`detail_refs` and `second_detail_refs` on the wrapped indexed layout.
The [ILI9341 study](../config/part_details/electronic_breakout_output_display_tft_lcd_spi_ili9341_240x320_resistive_touch_v1_2_red_pcb_aliexpress/working.yaml)
uses one column for two runs of SD tails and another for the supply link.
Each column must run top to bottom at one X coordinate after reflection.
Keep the real groups in order. The second detail may immediately follow
the first. Check A and B against both locators, the key and the schedule.
Each enlargement uses its own scale. An observed rear straight strip can
use the standard single-row 2.54 mm OOMP header with its model. Preserve
its actual candidate pads and inspect the rear placement and DRC.

For two sockets with identical group counts, put each bank next to
its own socket in the inventory. Use `guide_layout: indexed_rows`,
`key_columns: 1` and `key_wrap: 12` for two long banks with twelve
tails per socket. In the [dual Type-C example](../config/part_details/electronic_breakout_microcontroller_esp32_s3_n16r8_dual_usb_c_44_pin_black_pcb_aliexpress/working.yaml),
`detail_refs: [J3, J4, J5]` and `second_detail_refs: [J6, J7, J8]`
select the two views. Check both locator boxes, printed pin ranges
and the space between schematic rows. A verified pitch alone cannot
establish land size or drill diameter. If the proposed copper fails
clearance and the photos do not support its shape, record the measured
centres, candidate, failed clearance and required measurements. Use
surveyed rows for the supported positions and retain the clearance rule.

The [USB-C PD trigger](../config/part_details/electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress/working.yaml)
uses three groups for the twelve solder tails on one socket. Look
along the back edge of the metal cover in the enlarged side-on and
face-on views. Check each shell attachment separately from signal
joints. Compare the output spacing after rotating the second image.
Keep the resistor end and the adjacent selector pad distinct, even
when a thin link appears to join them.

For wide arrays use `interface.single_table: true` with `guide_layout: indexed_rows`
on a single projected face and up to 41 contacts. This widens the numbered
outline and keeps one adjacent table in board pin order. For a rectangular
carrier with seven to sixteen equal bores use two separated rows. Check
each leader and the complete A4 schedule. Preserve the individual measurements
at every tile boundary. The optional `study_geometry.matrix_windows` grid uses
the named display bodies, rows, columns, pitch, lens diameter and relief
from the YAML. Lens geometry is illustrative. Never infer circuitry from
the drawing. See [the display comparison](../config/part_details/electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress/working.yaml).

When opposing faces have overlapping positions on the indexed outline,
set `interface.split_faces: true` with `guide_layout: indexed_rows`.
Each group uses its observed face. Both outlines retain component-side
coordinates. The right outline shows rear contacts viewed through the
front. Check the captions, asymmetric features, holes and both sets of
positions. Resolve any same-face clash before accepting the drawing.

For a **guide, survey or bore label layout change only** on an already verified
study, run `.\make $id --presentation`. It checks the source hash, generated
hashes, populated fields and existing KiCad reports before staging a
reprint. It reuses the existing CAD and renders. The mounting drawing may
be reprinted when only the positions of the plain H identifiers change.
Compare every H identifier against its centre, both tables and the
standalone plan. Use the full single-ID build for changes to evidence,
YAML, geometry, other mounting content or CAD code. Follow the same audit and visual review
after either command, record the review in queue order and refresh the
catalogue. A changed manifest invalidates the old review.

Run `py -3.12 action_pinout_examples.py` for a standalone comparison of
five source definitions. The optional `--bundle` adds the published A4
pin tables when their SVGs match. This report never rebuilds a board.

## Build and review

Run these commands from the repository root. Stop this board's command
sequence on a nonzero exit and follow [blocked boards](#blocked-boards).
Resolve any gaps in the plan before the build.
High-quality PCB renders have a six-minute limit per view. Check the last
printed step and the running process before diagnosing a stall. A shell
poll that times out does not stop the build. Keep polling the same job.
For pace reports note when listing inspection starts, when the full photos
are saved, when the source is ready, each build start and exit and the
completed review. A capture timestamp may fall midway through a visit.
Keep each attempt's log. Read the `Timing` line for a full build or
`--presentation` refresh. Its total already includes all render attempts
(`pcb_render`), parity checks including any automatic retry (`pcb_drc`),
schematic checks (`sch_erc`), exports, Inkscape and remaining work
(`other`). A finished command still requires inspection of the reports.
Show interrupted runs and reprints separately. If no timings are present,
leave them unknown. Keep tool development,
overlapping tests and shared catalogue checks out of per-board estimates.
If the command exits with `TimeoutExpired`, distinguish the render, SVG
export and schematic parity stages. A timeout alone says nothing about
the geometry or supplier access. Retain the log and check the failed tool
before repeating a build. Never run two builds for the same ID at once.
The 3200 px isometric view and high-quality renders allow 360 seconds.
Smaller ordinary views allow 180 seconds. A timeout ends the render.
If KiCad exits successfully without an image or returns an empty file,
the build logs the tool output and retries once at the same zoom. A second
missing image fails that view. A damaged image still fails decoding.
An image that renders but clips the part can trigger a wider camera view.
KiCad parity checks have 360 seconds per attempt. A timeout triggers
one fresh attempt. Wait for the command to exit. A second
timeout or a reported error still fails. Inspect the first diagnostic and
save it with the ID. Never use a partial report or skip parity checks.

```powershell
.\make $id --plan
.\make $id
.\make $id --check
py -3.12 -m kicad_agents.check_breakout_study $id
```

Require **Mode: interface study**. Compare the source with both populated
records and CAD overrides. Check the actual KiCad board, schematic, local
matches, STEP, DRC and ERC. Check the `CAUTION` lines from both
`photo_measure` and the study audit. A surveyed centre can be nearer the
bounding edge than the photo reading error. Keep the observed position,
record the uncertainty in the source and review, and request a sample
measurement before drilling. Do not move a centre to silence this warning.
Read warning types and counts. A warning needs
a reason. Never suppress errors. Verify the component survey, links and
open checks in both READMEs. Open the two-page survey, full A4 mounting
drawing and pin guide. Check physical orientation, pad 1, leader crossings,
numbering, names and descriptions against the CSV and the listing. Confirm
the short board code, four words and MD5-6. Keep holder links separate.

The audit checks each numbered callout and printed table row, PCB signals
by reference and local pad, and the mixed recipe's rotated pad centres,
mounting holes and omitted fitted bodies. For instance the [four-digit display](../config/part_details/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/working.yaml)
has the square pad at the bottom and the first board position at the top.
The audit cannot detect a mirrored source photograph or verify a seller
claim. Inspect those independently. An `isolated_pin_label` warning is
expected for a one-pin external net in this connector-only study. Report
any other warning separately.
For `nonmirrored_text_on_back_layer` on a rear tab, check the contact's
`face` and the actual B.Fab property. The mixed generator mirrors its
visible label. Keep the tab on the observed side and rerun the full
single-board build after a CAD correction. A pin-guide refresh cannot
repair a PCB warning.

For a mixed study with drawing-only contacts, also inspect the
exported solids with `py -3.12 -m kicad_agents.check_marker_step $id`
when `cadquery-ocp` is installed or available in `build/cadlib`.
This compares the two exported cores, checks topology and matches every
marker by face, XY, size, relief and volume. For each mounting hole it
checks the cylindrical wall on both exported cores against the specified
centre, diameter and full depth. For semicircular recesses opening on a
straight outside edge, check the reported wall count against the photo
and the projected outline. The wall check covers centre, diameter and
depth. Verify the arc direction visually. These recesses do not establish
copper or drilling details. A missing wall or off-centre bore needs
inspection even when the total volume agrees. KiCad can export the core
without the copper and masks and place the markers at a separate Z.
Use the stackup to check overall nominal thickness. For custom outlines the
check also compares the STEP volume divided by core thickness with the
profile area after cutouts and mounting bores. This catches a missing
acoustic opening even if both STEP exports omit it. Verify the position of
each feature separately. The check also matches boxes, cylinders, simple shafts and matrix lenses by position, size and volume. Inspect ribbed shafts and segment windows separately.

For an upright transistor with a tab facing along Y, use a separate box
for the exposed metal. In `study_geometry.tab_bores` add a row
`[box_name, diameter_mm, centre_below_top_mm]` for a centred round
opening through its depth. For a tab facing along X append `x` as the
fourth entry. The hole then crosses the box width and is centred on Y.
See the two orientations on the [adjustable regulator](../config/part_details/electronic_breakout_power_voltage_regulator_linear_lm317_adjustable_green_pcb_aliexpress/working.yaml).
Keep measured or candidate package dimensions
in the board definition. See the [IRF520 module](../config/part_details/electronic_breakout_output_switch_mosfet_irf520_red_pcb_aliexpress/working.yaml).
The STEP audit checks the remaining volume and the transverse wall on
that solid. Keep this feature out of the PCB mounting hole list.

The same check supports standard OOMP 2.54 mm single-row straight strips
with 1.7 mm lands and 1 mm drills, with or without markers. It checks each
bore, both pad faces and each plated barrel. Fitted strips are compared
with the local STEP by position, face, extents and volume. An empty row
must have no fitted solid. These checks concern the exported candidate.
Verify actual post length, copper and drilling on hardware. Check the
Z range of each body, particularly the mouth of a rear socket. The tool
flags bodies centred in an unbroken part of a plain rectangular board
when their envelope enters the stack. Inspect overhangs, routed outlines,
openings and other connector families separately.

For a reversed empty row, compare the square pad with the connector
numbering in the schematic. In the [round display study](../config/part_details/electronic_breakout_output_display_tft_lcd_spi_gc9a01_240x240_round_blue_pcb_aliexpress/working.yaml)
the row reads from pad 7 to pad 1 in front view. Use `angle: 270`,
`direction: -1`, descending `pads` and `pad1_mm` at the right end.
Use `pads_only: true` when the listing supplies a loose strip. Explain
the difference between the drawing index and the pad number in the guide.
Check that the square land appears on the correct end in both views.

After drawing changes run `.\action_documentation_regenerate.bat` or the
`_all` variant for a featured board. Check the individual dimension sheets, gallery and
navigation. Give a short board-by-board report, show each survey and link
its source, README, pin guide and PDF. Separate physical checks still
needed from checks actually run. Stop at the final requested ID.

## Trial findings

See the [two-board review with drawings](../report/terra_trial_review.md).

- [RC522](../config/part_details/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/working.yaml)
  has the host row at the top. Board position 1 is 3.3V at the left and
  local pad 1 is SDA at the right. Check both endpoints even if the middle
  contacts look plausible. The reverse was unavailable in the gallery.
  Document which face the seller showed. Do not assert rear routing.
  Loose header strips call for `pads_only: true` unless installation is
  established. A PCB antenna belongs in the inventory. Note that its
  geometry and keepout are absent from the simplified model.
- [AHT20 and BMP280](../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/working.yaml)
  records 15 mm on the dimensioned image and 1.5 mm in seller text.
  Cite both, explain the provisional choice and cross-check it against
  pad span. Keep the unusual VDD, SDA, GND, SCL order. Check end labels,
  square pad and supply direction individually. Leave conflicting voltages
  unresolved. Two package envelopes do not establish which device is which.
- For each board explicitly distinguish the inventory from what appears in
  the 3D model. Capture omitted passives, conductors, antenna areas, vents,
  insertion paths, overhangs and thermal clearance where relevant. Record
  these findings and the biggest physical checks in source YAML. Prefer
  `study_review.uncertainty`, `study_geometry.basis` and `open_questions`.
  The generated reverse view is a CAD illustration even when no rear photo
  is available. Never use it as evidence.

## Remaining catalogue run

The [fixed list](remaining_studies.csv) is the scope for this goal. It has
85 ranked definitions in numeric order followed by the unranked servo
tester and LM2596. Use the exact configured URLs. The LM2596 has a
different item number from the original shortlist. Do not substitute the
shortlist item or revive missing or previously deferred ranks. Leave the
13 pre-existing interface studies untouched. Do not use the registration
agent's next-target command for this pass.

1. From the repository root run `py -3.12 -m kicad_agents.study_queue next`.
   Use the exact ID it returns as `$id`. Use `list` for an outstanding
   inventory. These commands only read local files. A listing-only record
   or worksheet still needs work. If an earlier attempt finished a study
   but missed the review, check the existing package and live option,
   then record the review without a needless rebuild. Resume from the
   ID printed by `next` even if a previous turn mentioned a different ID.
2. Follow the single-board procedure above. The two unranked definitions
   have only taxonomy and a URL. Read the selected item, establish the
   board identity, add the quoted item number, title, description, variant,
   identity evidence, `sources.listing`, `listing_review` including the
   quoted `item`, and the full study fields. Leave their ranks absent.
   Log unresolved option ambiguity and continue with the next ID.
3. For USB and solder-land boards such as the TP4056, inspect the port,
   separate solder pads, polarity marks and the bare board boundary.
   Do not assume positive pads are connected, transfer a charging rating
   or substitute a standard header. A port body may be a clearance solid
   with a documented opening and unknown internal contacts. Locate and
   describe each visible external pad. Apply the [contact drawing procedure](#solder-contact-locations)
   when the photo supports locations only. For an unsupported land pattern,
   add a reusable recipe and tests for PCB, schematic, pad ordering,
   guide, CSV and audit before proceeding. Keep newly supported shapes
   and component values source driven. Never classify an approximate
   clearance body as a matched component.
4. Inspect the survey, pin guide, mounting drawing, PCB and component
   inventory. Compare the **first and last labelled contact on every row**
   to the live evidence. Confirm the alias, board number, local pad and
   whether the header is separate. Check the coordinate table, all
   leaders, highlighted pin 1 and scale. Explain every unexpected
   warning. For a build or validation error, correct the source or reusable
   code when supported and rerun that ID. If it remains blocked, log it
   and continue. A worksheet cannot pass review.
5. When the checks and visual inspection pass, save a short, board-specific
   review. Include the observed endpoints, which physical features were
   simplified or omitted, the main unverified measurement and any warning
   that requires investigation. Replace the placeholder below.

   ```powershell
   py -3.12 -m kicad_agents.study_queue record $id --review "Actual inspection findings and open checks"
   ```

   The command repeats file verification and the audit, saves the review
   under `report/terra_study_reviews.json`, updates `report/terra_studies.md`
   with links to every survey and prints the next ID. Continue from
   `next` until there are no outstanding IDs. A changed source or generated
   manifest reopens a review. Keep the same checkout for resumptions.
   Never edit the queue, generated report or review log to bypass checks.
6. Refresh documentation after drawing changes, at handoff and before
   final verification. Use the featured-board command when applicable.
   Run `py -3.12 -m kicad_agents.study_queue finish` when no IDs are
   pending. Every ID must be reviewed or explicitly blocked. This command
   rechecks files, navigation, gallery and A4 sheets for reviewed IDs only.
   If a final check fails, resolve the reported ID or regenerate the
   catalogue as appropriate and retry. Hand back the linked report with a
   concise summary by branch, warnings, model omissions and open checks.
   Distinguish new builds, resumed reviews, blocked IDs and the 13 earlier
   studies. Include a consolidated list of the evidence needed for retries.
   Never claim physical validation from a successful build.

## Local OOMP library

Check the shared connector library with `py -3.12 -m kicad_agents.oomp_library`.
It reports the selected path and checks referenced connector symbols and
machine-solder footprints. Search, builds and audits use the same path.
The normal path is `../oomp_electronic_version_5/parts`. If it lacks
referenced connector files, this checkout can use `build/oomp_connector_check/parts`
when that tree has the full referenced set. This local sparse checkout contains connector symbols
and footprints only. Check the KiCad installation separately for referenced
3D models. Never interpret a missing library as zero matching parts.

If the normal checkout is partially populated, point
`$env:OOMP_ELECTRONIC_PARTS` at a verified local parts directory before
running the checks. For the connector copy prepared for this run use
`$env:OOMP_ELECTRONIC_PARTS = (Resolve-Path build/oomp_connector_check/parts).Path`.
Use the same setting in each new shell. An explicit override takes precedence.
If the common library is unavailable, preserve the queue and report the
shared problem. A missing single candidate in a healthy library still
follows the normal evidence and surveyed-row procedure.

## Provisional geometry retry

The [snapshot](provisional_retries.csv) covers the 42 outstanding cases
after selecting the MAX98357AEWL pilot. It includes the two page failures
for a fresh access check. Use the preview while the pilot is running.
Apply once after its review, when the queue has no pending ID.

```powershell
py -3.12 -m kicad_agents.study_queue retry-plan --provisional
py -3.12 -m kicad_agents.study_queue retry-plan --provisional --apply
py -3.12 -m kicad_agents.study_queue next
```

On resumption use only `next`. Keep the exact item and visible browser
procedure. Compare previous capture identifiers before reusing an
unchanged image from the same option. Check the seller panels and manual
for updates. A hint in the plan is a question to test. Prefer explicit
selected-board measurements when available. Otherwise use the
[provisional procedure](GEOMETRY.md#provisional-connector-scale) where
the observed row and candidate support it. Never borrow an adjacent
option's measurements, invent concealed positions or clear genuine errors
by replacing known copper with markers.

For a round board with two aligned rows and an oblique view, test the
[disk projection](GEOMETRY.md#oblique-disk-with-two-complete-rows). Check the
reflection against off-centre landmarks before transferring rear legends.
When one face shows a pitch reference and the other exposes the missing
joint centres, try [paired face-on bounds](GEOMETRY.md#opposite-face-with-the-same-bare-bounds).
On the MB102, the shunts hide selector posts on top and the rail spacers
hide solder centres beneath. Read the opposite face for each. Keep every
jumper post and socket terminal distinct even when continuity is unknown.
Keep shell tabs separate from USB tails. Record the reason for rejecting
any incompatible seller dimensions.

If the seller mixes variants in a shared rear image, check the photo
reviews on the configured item. For the FT232RL, a Type-C review includes
both faces and shows all nine joints hidden by the header and jumper.
Check the actual socket, supports, PCB landmarks and option. Record the
review date and image IDs without customer details. Keep the board photos
in the ignored supplementary folder. Verify the projection against
independent landmarks before using any hidden positions.

For individual `solder_land` locations record the exact inventory item
`Solder lands` with `status: unmatched` and explain the missing copper
dimensions in `interface.land_location_note`. Run `.\make <oomp_id> --plan`
again after editing. It checks these fields before rendering.

Save gallery images and seller panels before following a manual link.
A failed PDF may replace the item tab with a browser error page. Preserve
the partial capture, record the failed manual and use the configured URL
in a fresh visible tab if needed. Recheck the selected option. When no
selector appears, use the configured `listing_review.selected_variant`
wording for the capture and an empty options list after verifying the item.

For uncertain labels use position-specific aliases and describe each in
the adjacent table. Verify every endpoint and state which functions remain
unknown. Review the pitch warning on both drawings, the survey and the
pin guide. Keep the source of every dimension and the sample check in the
YAML. Record a passed study as provisional in the review. Count these
separately in the handoff. Follow the normal block-and-continue and
documentation steps. Run `finish` after the last pending ID.

## Full retry after the five-board trial

The historical plan was consumed on 23 December 2026. All 52 entries
received newer blocks, 50 at metrology and two at listing access. Zero
eligible entries on that snapshot is expected. See the
[recovery notes](../report/terra_geometry_followup.md) for the next steps.
Use `next` and the live log for current status.

Use the [full retry plan](full_retries.csv) for the requested full-list
pass. It contains the 52 unresolved IDs after the INA226 trial, including
the four still blocked in that trial and both unranked items. The 35
reviewed queue studies and 13 original studies are outside this retry.
The smaller metrology plan is spent. Do not combine plans.
Check the [local library](#local-oomp-library) before applying the plan.

```powershell
py -3.12 -m kicad_agents.oomp_library
py -3.12 -m kicad_agents.study_queue next
py -3.12 -m kicad_agents.study_queue retry-plan --full
```

If a pass is already pending, resume from `next` and avoid applying a plan
while work remains. When idle with eligible entries, apply once and use
the ID printed by `next`.

```powershell
py -3.12 -m kicad_agents.study_queue retry-plan --full --apply
py -3.12 -m kicad_agents.study_queue next
```

Follow the [remaining catalogue procedure](#remaining-catalogue-run)
through review or block for every pending board. The plan only reopens
the recorded item and block timestamp. A new block stays closed on resume.
If no entries are eligible and none are pending, run finish and report
the existing results. Do not reset the log or repeatedly retry a board.

### Checks from the five-board trial

- On the [INA226](../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/working.yaml)
  the rear silk and seller artwork resolve four terminal names. Align
  the faces with a square pad and a second landmark before mirroring.
  Read every label, including repeated grounds. Use separate signal IDs
  plus `pin_names` for identical legends. Reserve H1, H2 etc. for bores.
  Check the survey, CSV and pin guide display the same printed names.
  A verified legend does not establish continuity, polarity or a rating.
  Prefer an explicit dimension arrow to a rounded pixel estimate.
- For a PCA9685-style bank, check the [straight edges around rounded
  corners](GEOMETRY.md#rounded-or-clipped-corners-on-an-angled-rectangle).
  Verify an independent span inside a single bank if the option documents
  its pitch. Address bridges are configuration features. Log missing
  external positions separately from unknown bridge states.
- For DB9 and RJ45 modules, distinguish true board edges, solder tails,
  retention points and shell overhang. Keep mating pin order separate.
  For range-specific modules such as the ACS712, reject an image from
  another range unless the same physical layout is independently established.
- Save new evidence in the exact source YAML even for partial work. Use
  a dated entry under `recovery_attempts` with `checked`, `option`,
  `images`, `observations`, `limits` and `needed`. Retain earlier notes.
  Record the actual pixel frame, visible centres and rejected calibration
  reason where available. Keep rejected fits outside `photo_metrology`.
  Refresh populated records and confirm the notes reached `parts_source`.
  Log the smallest remaining physical evidence gap and immediately proceed.
  Never turn a partial survey into a complete study to meet a target.

## Metrology retry

When asked to run the metrology retry, use this standalone plan for the
five historical failures in [metrology_retries.csv](metrology_retries.csv).
It selects only matching ID, item and block timestamps. The previous
`--geometry` plan is independent and may already be exhausted.

```powershell
py -3.12 -m kicad_agents.study_queue retry-plan --metrology
py -3.12 -m kicad_agents.study_queue retry-plan --metrology --apply
py -3.12 -m kicad_agents.study_queue next
```

Preview first. If work is pending, resume it using `next`. Apply once on
an idle queue when the requested plan has eligible entries. Follow the
remaining catalogue procedure, including live item review, the printed
recheck for each ID, individual builds, review or block, catalogue refresh
and finish. Never change timestamps to retry the same failure. If the
preview is empty and no work is pending, report the existing outcome.

## Geometry recovery

For a requested geometry pass read [GEOMETRY.md](GEOMETRY.md). The extended
plan combines the 14 targeted checks and [49 further investigations](geometry_retries.csv).
Preview and apply once from the project root. The normal targeted command
without `--geometry` still handles just the first plan.

```powershell
py -3.12 -m kicad_agents.study_queue retry-plan --geometry
py -3.12 -m kicad_agents.study_queue retry-plan --geometry --apply
py -3.12 -m kicad_agents.study_queue next
```

The initial preview contains up to 63 historical blocks. Use the actual
returned count and order. If already running, resume with `next`. Leave
reviewed boards and newer blocks untouched. Check the supplied recovery
hint against the exact live option. A missing independent reference,
irreconcilable options or a hidden contour still warrants a specific block.
Use the normal review, block, documentation and finish steps below.

## Targeted retry

For the requested recovery pass, [the plan](study_retries.csv) identifies
14 specific historical blocks with a separate check for each. These are
investigation leads. Re-establish every observation from the exact live
option. Use the separate geometry pass above when requested.

```powershell
py -3.12 -m kicad_agents.study_queue retry-plan
py -3.12 -m kicad_agents.study_queue retry-plan --apply
py -3.12 -m kicad_agents.study_queue next
```

Preview is read-only. Apply once at the start of a requested recovery run.
Only the original rank, item and block timestamp qualify. Completed work
and later failures stay closed. On resumption use `next`. Each retry shows
the original reason and a suggested check. Keep the previous evidence and
add a dated account of what changed. Follow the [normal review steps](#remaining-catalogue-run)
for every ID. Never requeue a new failure in the same pass. Finish when
pending reaches zero, even if some attempts remain blocked. Report newly
reviewed, reblocked and untouched boards separately.

## Blocked boards

Check [recovery](RECOVERY.md) for shared PCB comparisons and sample forms.
Use its registration helper only when the user has requested a replacement
or revision correction. A regular retry preserves the registered item.

In this queue, a problem specific to one board ends only that attempt.
This applies to a missing listing, ambiguous option, unavailable measurements,
unsupported geometry, failed DRC or ERC, failed audit and unsuccessful visual
review. Work through fixes supported by the evidence. For a copper-edge
failure, distinguish [connector rows](#surveyed-rows) from [individual lands](#solder-contact-locations).
Do not repeat an unchanged failure, invent dimensions, weaken checks or edit generated files.
Preserve the evidence and diagnostics already obtained.

Use the exact current ID returned by `next`. Replace the example details
with the actual findings. Run the following from the project root.

```powershell
py -3.12 -m kicad_agents.study_queue block $id --stage "DRC" --reason "Copper too close to the edge on six estimated lands" --needed "Measure the bare outline, land centres and copper sizes"
py -3.12 -m kicad_agents.study_queue next
```

Confirm the block was saved. Continue immediately with the next pending ID
in the same run. Never count a block as a pass. The log preserves the item,
time, stage, reason and recovery step across restarts. See outstanding blocks
with `py -3.12 -m kicad_agents.study_queue blocked`. Only reopen a specific
block after new evidence or a fix is available and a retry is requested.
Use `py -3.12 -m kicad_agents.study_queue retry $id`, then follow `next`.

Stop the batch only for a shared failure that prevents progress, such as
site-wide verification, an unavailable browser, a broken common toolchain
or a queue that cannot save. Follow any required browser handoff. Never
mark a run of unrelated boards blocked for a shared outage. Do not bypass
access controls or replace an unavailable item with a similar board.

## Full retry goal

```text
/goal Run the full retry after the five-board trial in kicad_agents/TERRA_FULL_INGEST.md. Start with py -3.12 -m kicad_agents.study_queue next. Resume pending work if present. Otherwise preview py -3.12 -m kicad_agents.study_queue retry-plan --full and apply it once with --apply if eligible. Process every pending ID in order opening its configured AliExpress item first in the visible in-app browser. Use kicad_agents/SUPPLEMENTARY.md for gaps. Follow each recheck hint, preserve the source evidence, verify geometry and build one supported ID at a time. Inspect both faces, every printed label, survey, pin guide and KiCad results. Record verified studies. For each unresolved board save the evidence, log the specific block and immediately continue. Never retry a new block in this pass. Pause only for a shared blocker. Refresh the catalogue, run study_queue finish and report newly reviewed studies and remaining gaps. No Make All, commit or push.
```

## Metrology goal

```text
/goal Run only the Metrology retry in kicad_agents/TERRA_FULL_INGEST.md. Preview study_queue retry-plan --metrology, apply the eligible plan once when idle and resume using next. Use the exact configured items in the visible in-app browser. Test the physical evidence with photo_measure before building one ID at a time. Review each guide, survey, mounting warning and KiCad report. Save partial measurements, log any unresolved board and immediately continue. Stop only for a shared blocker. Refresh the catalogue after drawing changes, run study_queue finish and report newly reviewed studies and remaining measurement needs. No Make All, commit or push.
```

## Geometry goal

```text
/goal Follow the Geometry recovery section of kicad_agents/TERRA_FULL_INGEST.md and read kicad_agents/GEOMETRY.md. Preview py -3.12 -m kicad_agents.study_queue retry-plan --geometry and apply once with --apply. Process next in order, one board at a time, opening its configured item first in the visible in-app browser. Use kicad_agents/SUPPLEMENTARY.md for gaps. Validate every estimate and inspect all builds and drawings. Record unresolved blocks and immediately continue. Pause only for a shared blocker. Refresh the catalogue after drawing changes, run study_queue finish and report newly reviewed and still blocked boards separately. No Make All, commit or push.
```

## Retry goal

```text
/goal Run the targeted retry in kicad_agents/TERRA_FULL_INGEST.md. Preview py -3.12 -m kicad_agents.study_queue retry-plan and apply once with --apply. Follow next in order using the exact live items in the visible in-app browser. Check every recovery hint against the selected option. Preserve unknowns and rejected geometry. Verify each study and its drawings before recording. Log unresolved failures and immediately continue. Pause only for a shared blocker. Refresh documentation after drawing changes, run study_queue finish and report new reviews, renewed blocks and untouched blocks separately. No Make All, commit or push.
```

## Resume goal

```text
/goal Resume the remaining catalogue run in kicad_agents/TERRA_FULL_INGEST.md. Start with py -3.12 -m kicad_agents.study_queue next and process every pending ID in order, one at a time. Open the exact configured item first in the visible in-app browser. Follow kicad_agents/SUPPLEMENTARY.md for missing evidence. Fix supported issues and verify each build and its drawings. If one board remains blocked, run study_queue block with the stage, reason and evidence or fix needed, then immediately continue to the next ID. Do not retry logged blocks, weaken checks or stop for individual boards. Pause only for a shared failure that prevents further work. When no IDs are pending, refresh the catalogue, run py -3.12 -m kicad_agents.study_queue finish and report verified and blocked boards separately. No Make All, commit or push.
```
