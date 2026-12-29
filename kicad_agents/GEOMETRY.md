# Measuring and drawing breakout boards

Use this procedure during [Terra intake](TERRA_FULL_INGEST.md) after opening
the exact configured item in the visible in-app browser. Keep observations,
coordinates, contradictions and decisions in that board's source YAML.
Examples below use synthetic data. Never transfer those values to a part.

## Identify a scale

1. Check the option, colour, mounting pattern, connector count, component
   side and top edge independently in each image. Compare enlarged silk
   with the original. Inspect both ends of every row. Use browser zoom and
   the seller magnifier. Preserve unreadable text as unknown. Never redraw
   a label or treat image enhancement as independent evidence.
2. Prefer dimension arrows that clearly terminate at the bare PCB. If the
   width and height are both known, use the dimensioned view below.
   Otherwise look for an independently established pitch or span on this
   same board and plane. A candidate OOMP ID, apparent connector type or
   common 2.54 mm pitch alone cannot establish scale. A component can
   supply a reference only when its exact variant and span are supported
   by the selected item's evidence. Keep socket overhangs out of PCB bounds.
3. Classify each value as measured on a sample, seller-stated, photo
   estimate, illustrative or unknown. Record confidence and its basis
   separately for each important feature. Keep unresolved checks open.
   With a visible candidate connector row, try the conditional method
   below. If neither route applies, log the missing dimension or view.

## Provisional connector scale

Use this route for an **interface study only** when the exact board and
positions are visible but its scale remains uncertain. A regular pattern
alone does not identify a connector. Look for a matching strip, socket,
silk or assembly in the selected option. Keep the mounting plane separate
from loose hardware, raised leads and the plastic housing. Read the
centres of holes or joints on the PCB itself. Preserve contrary evidence.

For the [AEWL study](../config/part_details/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress/working.yaml)
the selected kit has a loose straight seven-pin strip. The seven signal
holes give six intervals. The two speaker holes offer a separate comparison
with a candidate two-pole footprint. Measure each face separately. Keep
the other package's dimension arrows out of both calculations.

1. Run `py -3.12 -m kicad_agents.component_candidates connector header --pins 7 --rows 1 --pitch 2.54`
   with the applicable family, count and plausible pitch. Use the full
   candidate ID. The calculator checks the pad coordinates in its local
   machine-solder footprint. Keep the proposed component a candidate.
2. Save `photo_metrology.provisional` with `oomp`, `pitch_mm`, `basis` and
   `limits`. Include the visual reason for that specific choice, competing
   pitches and how to check it on a sample. A different true pitch rescales
   every inferred length by true pitch divided by assumed pitch.
3. For each perpendicular view use `image`, `source`, `option`, `face`,
   `straight_on: true`, `axis`, `error_px`, `points_px` and either
   `bounds_px` or four `corners_px` as in the example. Use corners for a
   small in-plane rotation. List consecutive hole names in `pitch_points`
   in component-side order. On a horizontal rear row the raw X coordinates
   decrease. Every candidate position must be observed, with at least three
   in a row. Do not supply reference pixels or a documented pitch in the view.
4. Check each gap, drift and cumulative displacement from the fitted row.
   The calculator flags gaps beyond the smaller of two reading errors and
   15 percent of mean pitch. Mean separation must exceed four reading errors.
   These are image quality screens. They cannot establish the pitch or a
   machining tolerance. Inspect alternate faces, second rows and asymmetric
   features. If a separate two-pole connector is identifiable, add
   `cross_check` under `provisional` with its own `oomp`, `pitch_mm` and
   `points` naming both contacts. Review `check_span_mm` and
   `check_residual_mm` for each view. A conflict needs investigation.
5. Run `py -3.12 -m kicad_agents.photo_measure "config/part_details/$id/working.yaml"`
   before and after defining the interface. Check every modelled centre
   against a same-name observation. Use mixed drawing-only locations.
   The pitch of a single marker controls its display span. Keep it inside
   the outline and document its size independently of the assumed row pitch.
   Retain the provisional warning on the dimension drawings, pin guide,
   survey, KiCad title blocks, READMEs, navigation and review log.

For registered-board gaps, evaluate [supplementary sources](SUPPLEMENTARY.md).
For corroboration use the same item's other views, its linked manual,
local component footprints and any supplied measured photographs or
manufacturer drawings for the exact revision. Record source, option, units,
endpoints, discrepancies and whether the second source is independent.
An identical image in another panel adds no evidence. Check the configured
item first. When an independent measurement establishes the scale, use
the documented calibration route and rerun all checks. A clean build alone
never promotes inferred dimensions to measured ones.

To compare another dimension without fitting to it, add an optional
`corroboration` list inside `photo_metrology`, alongside `views`.
For example, for a supplied ruler photograph with visible endpoints
and a reading uncertainty of 0.2 mm, the following synthetic example
checks a span in every view where both points appear.

```yaml
corroboration:
  - source: Owner photograph of the selected revision, ruler across the bore centres
    option: Blue
    independent: true
    span: [H1, H2]
    mm: 12.5
    error_mm: 0.2
```

Use `width` or `height` instead of a pair for bare outside dimensions.
Inspect the signed differences. A disagreement beyond the combined
reading bounds stops the check. Keep rejected readings with the reason
in `geometry_evidence`. The check never alters the fit or the classification.

### Repeated DIP-4 packages on an undimensioned board

The [four-channel optocoupler](../config/part_details/electronic_breakout_interface_isolation_optocoupler_pc817_4_channel_green_pcb_aliexpress/working.yaml)
has no exposed header row. Look for two or more well-separated DIP-4
parts with an identifiable pin 1 and four visible PCB lands each.
Check the markings and alternative lead forms in a manufacturer drawing.
Keep the estimate provisional. Avoid raised pins, screws and jumper caps
as calibration references.

1. Give the exact local IC ID in `photo_metrology.provisional.oomp`.
   Set `pitch_mm` along one row and `dip4_span_mm` between rows. Record
   the basis and limits. The calculator compares all four pad numbers
   and positions to the local through-hole footprint.
2. Use `straight_on: true`, original `bounds_px`, `points_px` and
   `dip4_groups`, a list of four-name lists in lead order. Use
   `rotate_cw` if needed to put pin 1 at top left and 4 at top right.
   Include each package. Spread checks over a third of the board height
   or more. Observe every connector and bore separately on every view.
3. The first package's 1 to 4 span gives scale. Inspect the residuals
   of all other lands in both axes, agreement between photos and clearance
   from neighbours. Record which access points are projections and what
   remains hidden. Keep all external positions drawing-only.

### Opposite face with the same bare bounds

The [MB102](../config/part_details/electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress/working.yaml)
shows a full reference column on the rear, but the solder joints of the
downward rail posts are visible on the front. For two aligned face-on
photos with the same upper edge, let the second view inherit the first
view's provisional scale. This also works for a recess when the extreme
bare edges remain visible. It does not resolve a tilted photograph.

1. Measure the first view by provisional pitch as above. Keep all its
   reference contacts and named landmarks. For the second view specify
   `image`, `source`, `option`, `face`, `error_px`, `straight_on: true`,
   `bounds_px`, `points_px` and optional `rows`. Use original pixels on
   both faces. The rear X coordinate reverses automatically.
2. In the second view put the first image name in `paired_bounds.image`,
   three or more shared names in `paired_bounds.checks`, and the reading
   limit in `paired_bounds.max_error_mm`. Spread the landmarks across
   both axes. The tool compares bare aspect ratios and checks the points
   without adjusting the scale to fit them. A tilted face, a housing
   mistaken for laminate or a mismatch between revisions can fail this
   test. Keep the failed observation and investigate the source.
3. Use solder joints on the board plane. Do not locate rail pins by their
   raised tips or link posts by their removable caps. If a shell obscures
   part of a tab, use an exposed underside joint for its centre. Record
   both flanks separately when the midpoint is only an alignment check.
4. Inspect the discrepancies and uncertainties in `photo_measure`. The
   transferred view shares the original pitch assumption. Compare other
   visible spans using `corroboration`. Keep the two-pole `cross_check`
   for views with their own visible scale row. The provisional check also
   compares relative contact locations. A point nearer another contact
   than its own is ambiguous even when the board size allowance is large.

### Angled opposite face with four exposed edges

See the [PCF8574 study](../config/part_details/electronic_breakout_interface_gpio_expander_i2c_pcf8574_blue_pcb_aliexpress/working.yaml).
Start with a straight-on provisional reference as above. When the other
face is oblique, keep `paired_bounds` and replace `straight_on` and
`bounds_px` on the second view with `edge_samples_px` at view level.
Use three or more separated points along each straight PCB edge, reaching
both ends. Stay clear of bevels and the thickness shadow. The tool fits the
four edges and projects their intersections onto the provisional rectangle.
The reference pitch remains an assumption on both faces.

Reserve at least one shared PCB-plane feature in each quadrant. Put the
names in `paired_bounds.checks`. Record the maximum acceptable error in
mm before fitting. The tool tests these landmarks after reflection, checks
their spread and carries forward the reference uncertainty plus the new
reading error and worst residual. Reject mismatched or ambiguous landmarks.
Inspect every row and keep contact clearances and pin drills unverified.

### Checking an angled component face against a straight reference

For an additional view of the **same front**, use `paired_bounds.same_face: true`
on the angled view only. Follow the four-edge procedure above. Compare every
named point in both images, including all intermediate solder joints. Keep
the chip face up in both images and use physical edge names after rotation.
No reflection applies. Require agreement in each quadrant within a limit set
from reading precision before fitting. See the [red StepStick](../config/part_details/electronic_breakout_output_motor_stepper_driver_a4988_stepstick_red_pcb_aliexpress/working.yaml).

For a supplementary reference, identify shared interface landmarks and
record any revision differences. Compare the seller's own joint spacing
and aspect separately. The transferred outline cannot prove the two boards
have identical dimensions. Retain only a provisional marker study when
the physical interface agrees, using the primary photo for placement.
Never transfer chip ratings or routing from this check.

### Straight front aspect and angled rear pitch

The [HW-504 example](../config/part_details/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress/working.yaml)
has a misleading pair of arrows, a perpendicular component face and
an oblique underside with the solder joints exposed. This method gives
**provisional locations only**. Keep the rejected measurements and
the independent source for any candidate pitch with the study.

1. Check the same board revision, four corners and four separated circular
   openings on both faces. Reject stretched images, tilted front views,
   perspective convergence on the front or uncertain correspondence.
   Reserve the openings for checking the fit. Do not use the silkscreen,
   tips or holes partially hidden by a housing.
2. Use the usual provisional candidate and one rear view. Put the complete
   solder row in `pitch_points` in component order. Enter the raw rear
   solder and bore centres in `points_px`. Use `aspect_pair.corners_px`
   clockwise from rear upper left. Set `reflect: x` for a common top edge
   or `reflect: y` for a common left edge. Set `max_error_mm` before fitting.
3. In `aspect_pair.front` record the image, option, error, `straight_on: true`,
   bare `bounds_px` and `bores_px` keyed by the same bore names. Each box
   lists left, top, right and bottom in original pixels. Use the inside rim.
   The calculator checks near-circularity and coverage of all four quadrants.
4. Review the transformed row intervals, drift, reading uncertainty, bore
   residuals, diameters and edge warnings. The rear corners map into a
   rectangle with the front aspect. Scale comes from the projected solder
   span. The four held-out checks validate correspondence only. Unknown
   pitch or distorted artwork can still change every length. Preserve the
   provisional warnings, use markers and require sample verification.

For boards with **two** widely separated bores, use the
[tactile keypad example](../config/part_details/electronic_breakout_input_keypad_matrix_4x4_tactile_green_pcb_aliexpress/working.yaml).
Retain both circular checks and measure at least two additional exposed
through-hole joints in **each** quadrant. Set `aspect_pair.front.through_joints_px`
to a mapping from landmark names to front pixel centres. Include the corresponding
rear observations in `points_px`. Reserve all ten or more checks for testing.
Keep the header out of these checks. Reject obscured leads, raised actuator
centres, duplicated landmarks and ambiguous correspondences. All checks share
the same residual limit. Report the worst discrepancy and assumed scale.

### Oblique disk with two complete rows

For a circular board with opposite parallel straight rows like the
[INMP441](../config/part_details/electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress/working.yaml),
use the provisional connector reference above and a `disk` block in
each view. Only use this fit when both rows share a pitch, line up by
column, and the surviving rim appears circular. An elliptical carrier,
a ring of arcuate contacts or a hidden row needs other evidence.

1. Keep `image`, `option`, `face`, `source`, `error_px` and `points_px`.
   Inside `disk`, list two `rows` of names in component-side order,
   upper then lower, each left to right. Each row must have the candidate's
   pad count and at least one interior centre. The four ends define the
   perspective map. Interior points independently check the projection.
2. Choose the rear `reflect` axis by comparing asymmetric landmarks outside
   the rows. Use `x` to reverse left and right or `y` to reverse top and
   bottom. Keep those landmarks in both views with matching names. A
   symmetric rim cannot resolve a half-turn. Leave labels positional if
   the rotation remains unclear.
3. Record `rim_px` on the face boundary, excluding the visible laminate
   thickness, tabs, flats, notch edges and shadow. Spread at least three
   observations across each quadrant. The fit uses the circular arcs
   to solve for row separation. Inspect the reported parent radius, rim
   residual and interior contact error for each view separately.
4. In `extrema`, give four point names at the actual bare limits in
   raw image order left, top, right, bottom after allowing for row tilt.
   A notch lip or side flat can set a limit. Trace those features separately
   in `breakout_outline`. Record openings such as the microphone port in
   `cutouts` and keep mounting holes separate. Verify all dimensions on a
   sample. The fit cannot establish true pitch, exact circularity or fit.

### Comparison coverage

For circular cutouts, name observations `C1`, `C2` and so on by position
in the complete `breakout_outline.cutouts` list, counting any intervening
slots. Use the top-left drawing frame for their centres. Keep the H-series
for mounting holes only. Compare the [voltage divider](../config/part_details/electronic_breakout_sensor_power_monitor_voltage_divider_25_volt_blue_pcb_aliexpress/working.yaml)
with its rear photograph. On a provisional scale, when using C labels,
observe every circular cutout. The STEP audit checks the location, diameter
and depth of each circular opening independently in both board exports.

For curved boards and cutouts, `photo_measure` reports the nominal web
from each mounting bore to the nearest sampled boundary. It flags a gap
within the combined X and Y reading error. This does not include diameter
uncertainty, routing tolerances, copper rings or screw head clearance.
Inspect those separately. Check H labels on both standalone and A4 plans,
especially on rounded mounting ears and beside recesses.

Read the `COVERAGE` lines from `photo_measure` after checking the option
and scale. They list shared point names across pairs of images. With no
common names the comparison establishes size agreement only. For each
pair inspect the point with the largest separation after orientation.
Check its identity and compare each view's reading error before interpreting
the difference. This distance measures how closely the two projections
agree. It cannot establish manufacturing tolerance or calibrated accuracy.
Two panels in one drawing can test orientation but share one dimensional source.

For a mixed study the count covers modelled contact and bore centres
compared with at least one observed point. Name each point by local pad
number, for example `J2.3`, or by bore order, for example `H6`. Check
both lists of unmatched names. Correct typos, explain any unmodelled
observations and cite separate evidence for any modelled centre missing
from the photo comparison. Keep useful landmarks even if they have no
CAD counterpart. A full count cannot establish that every physical
feature was observed, that signals are connected or that drills fit.

For example, the [MCP23017](../config/part_details/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/working.yaml)
records a ten-point pitch reference, two named row endpoints and two
named bores. Only four names enter the CAD comparison. Keep the raw
reference points in `reference_px`. Also include centres in `points_px`
when their individual pad identities can be established. Using those
same observations twice does not create an independent scale check.

### Comparing faces without a scale

If the scale is absent or disputed but both rectangular faces are visible,
preserve the observed locations using a separate `photo_alignment` block.
See the [HW-504 example](../config/part_details/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress/working.yaml).
Use original pixel coordinates, corners clockwise from the image upper
left and matched physical point names. Align the axes before recording
the points. If the header stays left while top and bottom swap, use
`rear_reflection: y`. If the top edge stays up, use `x`. Use two or more
well-separated shared landmarks away from the four corners. Check what
distinguishes the ends of the row even if a symmetric pattern appears to fit.

Run `py -3.12 -m kicad_agents.photo_alignment config/part_details/$id/working.yaml`.
The results describe fractions of the bare width and height. Compare
the discrepancies on each axis and inspect any disagreement. The map
forces both sets of corners onto a unit square, so it cannot test aspect,
choose between conflicting dimensions or calibrate a view. Keep the
board blocked unless a physical reference or the
[provisional method](#provisional-connector-scale) supports `photo_measure`.
Never transfer fractions directly into a CAD recipe.

### Straight-on view

For a front or rear photo with **both bare PCB dimensions** supported,
use this form. Enter the endpoints of the bare outline, excluding leads,
plugs and projecting bodies. Use the same top edge as the study. If two
dimensions disagree, inspect their arrows, option and units. Preserve both
and their difference. Prefer explicit PCB arrows over rounded prose only
when they terminate on the correct edges. Report how the alternative
scale would move the furthest contact. Never use the closest standard
pitch to pick the winning dimensions.

For the [MT3608 example](../config/part_details/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress/working.yaml),
the short dimension spans the bare width. The long dimension in the
angled view reaches down the exposed laminate wall. Both face-on aspect
checks reject the pair. Keep the rejected measurement and reason. Use
only the supported short span as `span_mm` on each face with its two
edge points in `reference_px`. Read the calculated lengths and uncertainty
before comparing the contact positions. Derive the long side from the
face-on photographs only. Never subtract sidewall pixels from a dimension
on an oblique picture to calculate a physical length. If neither axis
can be isolated, retain the scale block.

When one dimension is undisputed, independently predict the other from
the aspect of each face-on view. For example, the [INA219](../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/working.yaml)
measures about 230 pixels across and 190 to 191 high. A 20 mm width
predicts about 16.5 to 16.6 mm including the ears. The seller's 16.4 mm
description agrees better than the rounded 16 mm arrow. Retain both
readings. Use outer bounds for shaped boards, then trace the real contour
separately. Inspect the ends of each notch and the width of its opening
on enlarged views. A fit to the bounding box cannot establish the contour.

```yaml
photo_metrology:
  views:
    - image: Gallery 3 rear, 400 x 300 crop
      option: Blue
      source: Gallery 1 arrows between bare edges
      face: rear
      straight_on: true
      size_mm: [20,15]
      bounds_px: [10,20,210,170]
      error_px: 1
      points_px: {J1.1: [190,50], J1.2: [165,50], J1.3: [140,50]}
      rows:
        J1: {axis: x, points: [J1.1,J1.2,J1.3]}
```

Run the same `photo_measure` command below. This example yields X positions
2, 4.5 and 7 mm from the front left. The calculator rejects inconsistent
aspect ratios given the edge reading error. A pass alone cannot detect
perspective. Check opposing edges and row drift visually first. The optional
`rows` field works with all methods. For a single straight group, supply
every centre in physical order after mirroring. Mixed studies compare each
declared row with the complete local pad order. Leave a partial row out of
`rows` and retain its individual observations in `points_px`.
Inspect individual gaps and cross-axis spread before
using a mean. A mean across missing or irregular contacts is unsafe.
Use the actual J reference and local pad number for each observed centre
and H1, H2 etc. for the mounting order so the build compares them to CAD.

For a face-on view turned by a multiple of 90 degrees, retain the raw
`bounds_px` and points and add `rotate_cw: 90`, `180` or `270` with
`size_mm` in study orientation. The calculator rotates the crop first and
then mirrors X only for a rear view. This works for shaped boards too.
The [VL53L0X V2](../config/part_details/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/working.yaml)
uses opposite turns for the two panels in the expanded description.
Follow the extension lines past the mounting ears. Compare the full span
and the span between shoulders to the stated aspect before deciding
which one to scale. Match a corner mark and both ends of the row. Two
panels in one composite can check placement but share a single source.

For a rotated face-on rectangular board use `corners_px` **instead of**
`bounds_px` with `size_mm`. Give the four actual corners clockwise from
the image-side upper left with the chosen board edge up (TL, TR, BR, BL).
Supply points from that same frame. This removes rotation about the viewing
axis. It checks the two other corners against the top edge and rejects skew
outside the reading error. It cannot undo perspective or justify using a
covered or curved corner. See the [DRV8833 example](../config/part_details/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress/working.yaml).

For a face-on, axis-aligned photo with square pixels, add the following
top-level section. Use raw image pixel coordinates with Y increasing down.
Use a fresh pixel frame for each zoom level. Enter each consecutive observed
centre in increasing image-axis order, even on the rear.

```yaml
photo_metrology:
  views:
    - image: Gallery 2
      option: Blue
      source: Seller drawing identifies pitch on this exact row
      face: front
      straight_on: true
      axis: x
      pitch_mm: 2.5
      reference_px: [[20,30], [45,30], [70,30], [95,30]]
      bounds_px: [10,20,210,170]
      error_px: 0.5
      points_px: {J1.1: [30,50], H1: [190,150]}
```

Use the same option string as `study_review.option`. Bounds are left, top,
right, bottom. Use `axis: y` for a vertical reference. For a documented
component span, replace `pitch_mm` with `span_mm` and give exactly two
endpoints. Estimate `error_px` from the ambiguity of each edge or centre.
For rear images keep the same edge up and set `face: rear`. The tool mirrors
X once. Give the same physical feature the same name across views.

```powershell
py -3.12 -m kicad_agents.photo_measure "config/part_details/$id/working.yaml"
```

The example gives a provisional 20 × 15 mm outline, J1.1 at [2,3] mm
from the top left and H1 at [8,-5.5] mm from centre with Y up. Use
`points_mm` for connectors and `mounting_offsets_mm` for mounting holes.
The calculation uses the full observed span across N−1 intervals. Its
reading error excludes lens distortion and reference tolerances.
Document those separately. Round to supported precision. Inspect any
disagreement between photos before adopting a value. Never average
different variants or increase the error to make images agree.

### Angled view

Use only when four noncollinear coplanar controls have established physical
coordinates and an independent point or length can test the result.
Replace `straight_on`,
`axis`, `pitch_mm` and `reference_px` with `plane`. Replace the bounds with
four actual pixel points on the left, top, right and bottom extrema in
that order. The sample below illustrates syntax for a scaled plane.

```yaml
plane:
  px: [[20,20],[180,20],[180,130],[20,130]]
  mm: [[2,2],[18,2],[18,13],[2,13]]
  check_px: [100,70]
  check_mm: [10,7]
  max_error_mm: 0.15
bounds_px: [[0,60],[100,0],[200,50],[90,150]]
```

List corresponding controls clockwise in photo orientation. Spread them
across the board. Do not use unknown PCB corners as metric controls.
Choose and justify the maximum residual before fitting. The fifth point is
held out. The transformation applies to the PCB plane only. It cannot
establish the height or location of raised parts. Check residuals at both
ends of long boards and reject severe distortion or large extrapolations.

When a separate **in-plane length** is stated but its absolute position is
unknown, replace both `check_px` and `check_mm` inside `plane` with
`check_span_px: [[60,60],[90,60]]` and `check_span_mm: 3` in the synthetic
example above. Use two fresh endpoints independent of all controls. For
a documented bore, pick opposite edges of the actual drill opening on
the visible PCB plane. A copper ring, far rim through the laminate or
projecting head is unsuitable. Check more than one hole when possible.
A distance alone cannot resolve swapped axes or a wrong face. Verify
orientation with independent landmarks. Record the rejected fit and stop
if the aspect, scale or orientation is still ambiguous.

See the [L9110S example](../config/part_details/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress/working.yaml).
Two rear views are rotated relative to each other. The first corner in
each list represents the same physical corner. The two checks use
different bores. Each set of joints is projected separately. Verify the
four edge webs before using the result for mounting. The calculator flags
a rectangular board's bore-to-edge margin when it falls within the image
reading error. Retain the warning in the source and review even if the
outline passes DRC. Check any shaped contour separately.

### Checking a shared feature across two faces

The [ACS712 example](../config/part_details/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress/working.yaml)
uses two distinct photos and two explicit seller PCB dimensions. The shared
via is a check on registration. It does not independently confirm the
seller's length or width. This method only supports a provisional drawing.

1. Establish that both photos show the same layout. Pick a distinctive
   through feature visible at the board surface on both faces. Keep it out
   of the four controls in each image. A duplicate gallery image, component
   top, solder tip or unidentified dot cannot supply this check.
2. Record the original pixel size, four corners and check point for each
   face. Fit each rectangle separately. Project the front point into
   millimetres, then map it to the rear frame using physical landmarks.
   In this case the terminal stays at right, so the raw views differ by
   a vertical reflection. For the final component drawing the front is
   turned 180 degrees and the rear calculator mirrors X once.
3. Use that projected point as the rear `check_mm` and the observed rear
   centre as `check_px`. State the corner and point reading allowances.
   Check all connector positions at the board surface. If a corner is
   hidden or the board variant, scale or correspondence is ambiguous, keep
   the block. Retain the source views and uncertainty even on a pass.
4. For a single rear view with a shared via, save the front `image`,
   `corners_px`, `corners_mm`, `via_px` and `via_mm` in
   `geometry_evidence.front_reference`. Include `error_px` there if
   different from the rear reading allowance. Use the same bare rectangle
   on both faces. Record the projected coordinates to at least two decimal
   places. Choose the reflected coordinate from the connector orientation
   **before** running the check. Reflect Y for a left or right edge that
   stays in place, X for a top or bottom edge that stays in place.

   ```powershell
   py -3.12 -m kicad_agents.photo_measure "config/part_details/$id/working.yaml" --via-reflection y
   ```

   This recomputes the via on the front, checks the copied rear reference
   and reports the unrounded residual. If it disagrees, recheck landmarks
   and coordinates. Never select the reflection by picking the smaller
   residual. A near-centre via alone cannot resolve the orientation.

The [blue LM2596](../config/part_details/electronic_breakout_power_dc_to_dc_step_down_lm2596_blue_pcb_aliexpress/working.yaml)
uses an open bore as the common feature. Use the centre of the opening
at the board surface on both faces. The input moves from left to right,
so check with `--via-reflection x`. Compare the other bore and visible
corner lands as well. Record any disagreement, including the far end.
Keep the four power lands separate from the two rear pairs and the
three filled trimmer joints.

For two diagonal holes near the edges the drawing can place both centres
in a coordinate table instead of fitting offset dimensions into a narrow
margin. Check H1 and H2 in the plan and table against the source. Keep
any thin-web warning even when the table fits and DRC passes.

### One hidden corner on the component face

Use [the ULN2003 example](../config/part_details/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress/working.yaml)
when all four rear corners, three front corners and **two shared features**
are visible. Choose distinct vias or open bore centres identifiable on
both faces. Both bare dimensions must already be supported. In that example
all contacts are on the rear photo. Leave the hidden corner out of the fit.

1. Keep the same physical edge at top and confirm the reflection from a
   distinctive connector. Record the four rear corners clockwise from
   top left in both `plane.px` and `bounds_px`. Set `plane.mm` to the
   corresponding rectangle. Set `transfer_px` to the first via and
   `check_px` to the second. Keep the latter out of both fits.
2. Under `plane.paired_front` record `image`, `option`, `error_px`,
   `reflect` and `replaced_corner` (0 to 3, clockwise from top left).
   Record four `controls_px` in the same order, putting the first via
   in the hidden corner's slot. Record the second via as `check_px`.
   Use widely separated points and a convex control quadrilateral.
3. Run the normal `photo_measure` command. It transfers the first via to
   the front using the rear projection. It then predicts the second via in
   the rear frame and tests the prediction against the actual observation.
   Do not supply a separate `check_mm` or a span for this method.

When different rows are visible on each face, see the
[blue HC-SR501](../config/part_details/electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress/working.yaml).
Keep rear observations in the parent view. Add the front `points_px`
and `rows` inside `plane.paired_front`. Use `reflect: x` with the same
physical edge at top. The calculator derives the front controls and prints
a second report. Check the coverage of each row and its endpoints. In
this case the right bore is a control. Only the left bore tests alignment.
The selector uses the three rear joints. The exposed host uses the three
seats at board level. Elevated post tips are unsuitable references.

Check the physical correspondence before fitting. A small residual at one
point cannot validate the absolute scale or every other point. Each printed
reading error covers local observations and the shared discrepancy. It
excludes uncertainty propagated through the controls. Keep the limits in
the source. If either shared feature is uncertain, a rear corner is missing
or the second point fails the stated tolerance, withhold this fit.

### Registering a front view with four shared landmarks

Use the [PCA9685 example](../config/part_details/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress/working.yaml)
when one checked rear plane shows the complete outline but the component
face hides an edge. This technique needs at least six distinct landmarks
visible on both faces of the same option. It cannot supply a missing scale.

1. Measure the rear first. For rounded corners use the straight portions
   of each edge as described below. Verify an independent span such as
   three intervals inside **one** documented four-way row. Inspect other
   groups and both ends separately. The size of a pack is unrelated to
   the number of contacts.
2. In the next view record the distinct front panel, option, source,
   `face: front`, reading error and raw `points_px`. Identify four shared
   features widely distributed around the board. Put their names in
   `registration.controls`, clockwise in the **front** view. Give
   `registration.rear` the exact rear image name. The rear report has
   already applied the reflection. Do not mirror it a second time.
3. Use `registration.checks` for two or more other shared points. Set
   `registration.max_error_mm` from image resolution before fitting.
   Compare the residual for each held-out point, the visible edges and
   the direction of the connector rows. The four controls cannot count
   as independent checks. With a paired illustration, both panels may
   share the same scale error.
4. Enter front-only observations and their rows in this second view.
   Supply no front bounds or separate scale. The calculator reports the
   rear allowance plus twice the local front reading displacement and
   the worst check discrepancy. This does not bound optical distortion
   or errors caused by the control geometry. Reject a poor fit and save
   the unresolved landmarks. Keep edge warnings in the source and review.

For a checked front and a partly hidden rear, use `face: rear` and
`registration.front` in the second view. Order the controls clockwise
in the raw rear photo. The tool reflects the reference targets for
the fit and reports front coordinates. Keep the same four-control,
two-check minimum. Prefer controls that surround the feature and
reserve independent checks across the area in use. For the
[DRV8825](../config/part_details/electronic_breakout_output_motor_stepper_driver_drv8825_stepstick_purple_pcb_aliexpress/working.yaml)
the rear solder area lies between two shared features and the two
corners opposite the trimmer. Use the fully visible front solder
rows for the pins. Do not extrapolate a local fit to a hidden end.

### One hidden rear corner and shared vias

The [W5500 example](../config/part_details/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress/working.yaml) uses two jack-side
photographs. The metal shell hides a different header and a different
corner in each view. Establish both bare dimensions, a complete
controller-side rectangle and distinctive through vias on both faces.
Use this local affine method only where the sides show little convergence.
Use the perspective fit when all four corners are available.

1. Mark all four front corners clockwise from the upper left. Identify
   at least two unmistakable through features in the PCB plane. Compare
   their neighbourhoods and separation. A pin tip or housing mark cannot
   substitute for a through feature.
2. For each reverse photo align the same top edge. Number its corners
   0 to 3 clockwise in the aligned image, starting at upper left. Keep raw
   pixel coordinates. List the three visible corners in that order, skipping
   `hidden_corner`. The calculator mirrors X once. In gallery 6 this order
   begins at the raw lower right. In gallery 2 it starts at the upper left.
3. Fit three exposed corners plus one transferred via. Reserve a different
   via for checking. Independently observe a point on each visible edge
   segment. An edge point outside the photo or copied from the fit is
   invalid. Set a residual limit based on the reading uncertainty before
   fitting. Review all four edge errors and all held-out checks separately.
4. Run `py -3.12 -m kicad_agents.photo_measure config/part_details/$id/working.yaml`.
   The affine fit rejects a poorly conditioned map and contacts more than
   0.12 of a triangle altitude outside a supporting side. This limits
   extrapolation into the obscured area. Never use it to fill in an unseen
   point. When two photos expose a few of the same joints, name them
   identically and check both the location and span.

These checks establish local registration only. The reading allowance
combines pixel shifts on both views and the worst fit residual. Seller
error and lens distortion are still unknown. Preserve uncertain edge
clearances. Keep the board blocked if corresponding vias, any required
edge, contacts, orientation or usable scale remain unresolved.

When the **front** has the hidden corner, use `affine_front` with a
complete `rear` reference. See the [KY-006 study](../config/part_details/electronic_breakout_output_audio_buzzer_passive_ky_006_black_pcb_aliexpress/working.yaml).
Order both faces clockwise from their own top left with the same physical
edge at the top. The calculator reflects the rear reference once and
returns front coordinates. Use the same checks above, including a
different opening or joint for verification. Where a supplementary
rear is used, compare the spacing from the three visible front corners
alone before transferring a feature. Keep any conflicting measurements
in the source definition.

### Rounded or clipped corners on an angled rectangle

Use this method only if the seller establishes **both bare dimensions**
and all four straight sides are visible in the same PCB plane. The
intersections are virtual corners of the bounding box. Trace the real
arcs or chamfers separately. A covered side, projecting ear, unknown
overhang or unsupported assembly size invalidates this method.

Replace `plane.px` with `plane.edge_samples_px` and omit `bounds_px`.
Keep the other fields of the angled view. This synthetic example uses a
20 × 10 mm bounding box and an independent 4 mm span.

```yaml
plane:
  mm: [[0,0],[20,0],[20,10],[0,10]]
  edge_samples_px:
    top:    [[30,20],[110,20],[190,20]]
    right:  [[212,30],[220,70],[228,110]]
    bottom: [[50,120],[130,120],[210,120]]
    left:   [[12,30],[20,70],[28,110]]
  check_span_px: [[56,50],[64,90]]
  check_span_mm: 4
  max_error_mm: 0.15
```

For each side pick at least three well-separated points **on the bare
straight section**, covering the first and last fifths. Compare the
reported virtual corners to the photo. Verify the outline landmarks and
the independent point or span before adopting positions. Reject excessive
extrapolation, distortion or curvature. The reading error does not include
all uncertainty in the fitted lines. Preserve unresolved locations even
when a local span passes. A documented pitch inside one connector bank
can check a run of visible intervals there. Never extrapolate that pitch
across bank gaps, infer hidden posts or treat the check as proof of wiring.

Both build and audit compare each calibrated view against the option,
board dimensions and corresponding Jn.pad and Hn coordinates. Preserve
rejected observations separately in `geometry_evidence`. Calibration never
writes a definition or grants a verification flag.

### Two oblique faces with circular rims

Use this provisional method for a rectangular board with a complete
horizontal header row, two large circular rings visible in the PCB plane
and a separate off-centre via. See the [purple GY-BME280](../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress/working.yaml).
The assumed header pitch supplies the scale. The circular shape supplies
only the ratio of height to width. Confirm the rings appear circular by
construction. Avoid slots, partial rims, perspective views of raised
components and edges obscured by the thickness of the PCB.

1. On each face record three or more `edge_samples_px` per side spanning
   the exposed edges. Use the same physical top. Record the six or other
   observed pitch centres in component order, both ring centres and a
   separate through via in `points_px`. Give each a consistent name.
2. In `ring_aspect` name the first rim as `fit`, the second as `check`
   and the via as `via`. Under `rims_px` record at least eight separated
   points per ring around the full circumference. Preserve original
   coordinates and set the reading error before calculating.
3. The calculator maps the edges to a unit square and fits the height
   factor that makes the first rim round. The second must also be round.
   It tests the complete pitch row on each face, reflects rear X once and
   checks all centres, the via and the size within both the reading limit
   and 0.5 mm. Inspect residuals and both edge fits. Reject incompatible
   revisions and unverified registration.
4. Read any proposed bore diameter separately on the near **inner**
   edges in the board plane. An outer ring cannot establish the opening
   or its purpose. Record the raw endpoints, per-face projections, web
   uncertainties and any unresolved mounting checks. Keep the scale provisional.

## Removable panel tabs

Look for a perforated line, edge remnants and a second view showing the
finished edge. Check both possible outlines against a span left out of
the fit. Preserve the rejected endpoints, residuals and remaining fitting
uncertainty. Do not shorten the board merely to obtain a nominal pitch.
In the [SuperMini example](../config/part_details/electronic_breakout_microcontroller_esp32_c3_supermini_usb_c_black_pcb_aliexpress/working.yaml)
the tab tips extend about 2 mm beyond the perforation line. The first
gallery image also shows the USB-C overhang after separation. Measure it
separately from the PCB and keep the loose headers out of the model.

## Routed PCB outlines

For rounded or custom outlines install the geometry dependencies once
from the checkout if missing.

```powershell
py -3.12 -m pip install --target build/outline_lib -r kicad_agents/requirements.txt
```

Use `interface.kind: mixed`. Positions are in mm from the upper left of
the bare PCB bounding box. For four equal rounded corners, give the
supported radius in `corner_radius_mm` and omit `breakout_outline`.
Record whether the radius is an estimate. Check that the KiCad Edge.Cuts
layer has four quarter arcs joined by four lines. Compare both renders,
the pin guide and each mounting sheet. Check screw clearance along the
curves. A hole clear of two straight edges can still cut a corner.

For an irregular contour, set `corner_radius_mm` to zero and encode all
corners explicitly in `breakout_outline`. This path
includes chamfers, two curved ears, a U-shaped routed slot and a circular
opening.

```yaml
breakout_pcb_width: 34
breakout_pcb_height: 24
corner_radius_mm: 0
breakout_outline:
  outer:
    - [6,0]
    - [28,0]
    - [31,3]
    - [31,9]
    - {via: [34,12], to: [31,15]}
    - [31,24]
    - [3,24]
    - [3,15]
    - {via: [0,12], to: [3,9]}
    - [3,3]
  cutouts:
    - [[12,8],[13,8],[13,15],[21,15],[21,8],[22,8],[22,16],[12,16]]
    - {center: [17,11], diameter: 4}
mounting_holes: [[-14,0],[14,0]]
hole_diameter_mm: 3
```

Paths close automatically. An arc runs through `via` to `to`, starting at
the previous endpoint. Use the outside path for edge notches and forks.
Internal cutouts must be closed, disjoint and strictly inside the perimeter.
Keep mounting holes separate in centre-origin coordinates. For a ring use
`outer: {center: [10,10], diameter: 20}` with
`cutouts: [{center: [10,10], diameter: 8}]` and a 20 × 20 mm bounding box.
Omit cutouts for a solid disc. Do not invent a slot width or arc radius.

Inspect the same contour in KiCad Edge.Cuts, the A4 views, the labelled
guide, STEP and any featured Blender export. The A4 sheet gives overall
and mounting dimensions. Use CAD and the source path for the complete
contour. The bare STEP can contain just the dielectric core. In the tested
1.6 mm stack it measured 1.51 mm. Keep nominal stack thickness separate.

## Rear adapters on a shared row

When an adapter sits above the main PCB, measuring both from the same
angled picture can displace the sockets. Use separate planes. See the
[fitted LCD example](../config/part_details/electronic_breakout_output_display_character_lcd_lcd1602_i2c_blue_screen_green_pcb_aliexpress/working.yaml).

1. Establish the main front face and the actual assembled option first.
   Identify the adapter by the outline, component positions, orientation
   and shared connector. Preserve any separate-option or revision risk.
   Use a straight, aligned rear image with stated adapter dimensions.
2. Record the front view in `photo_metrology.views`. Follow it with
   the rear view using `face: rear`, `straight_on: true`, the adapter's
   `size_mm`, `bounds_px`, `error_px`, raw `points_px` and `rows`.
   Give the shared row the same name and physical order in both views.
   Include every visible joint. The top edge stays up. Leave the
   left-to-right reversal to the calculator.
3. Set `daughterboard.shared_row` to that row and
   `daughterboard.max_error_mm` to the allowable mismatch chosen before
   fitting. This must be below half the shortest parent interval.
   The check uses four or more joints. It translates the adapter using
   only the inner pair, compares all positions including both ends,
   and propagates the reading uncertainty. A rigid translation cannot
   establish drill positions hidden by a connector, stack height or pin
   length. Record which visible features each position represents.
4. Use `rear_offset_mm` on a rear surveyed contact row to locate its STEP
   markers that distance below the parent underside. Record a positive
   value and its basis alongside the adapter clearance bodies. Check the
   reverse render, the projected guide and the STEP marker heights with
   `py -3.12 -m kicad_agents.check_marker_step <oomp_id>` for a study
   with drawing-only contacts. Never place adapter drills in the host PCB.

## Connector placement

Inspect candidate symbols, machine-solder footprints and local STEP availability.

```powershell
py -3.12 -m kicad_agents.component_candidates connector header --rows 2 --pitch 2.54
py -3.12 -m kicad_agents.component_candidates connector terminal --pins 2
```

Use any ID fragments for inventory lookup. The filters inspect numeric pad
coordinates. A result is a candidate. Check actual variant, gender, pitch,
pin numbering and body clearance independently.

- For a native dual-row header use one `family: header` with its actual
  OOMP ID and `row_spacing_mm` on that connector. The local footprint must
  have two interleaved columns and the symbol must agree. Read left column
  then right at 0°/180°, or top then bottom at 90°/270°. For example, a
  2×3 header at 90° uses direction 1 and pads [2,4,6,1,3,5]. Give pad 1's
  actual centre. Use `label_edge: top` or `bottom` on a horizontal dual
  header to shorten the opposite lane's leaders. Check all six labels.
- For a missing 2×4 part keep one unmatched housing and use two explicit
  [surveyed rows](TERRA_FULL_INGEST.md#surveyed-rows) only if supported.
  A male 2×3 header cannot stand in for a female 2×4 socket.
- Use `face: rear` on a straight 2.54 mm single-row through-hole OOMP
  header or on drawing-only contact rows and individual locations. Coordinates
  and angle still follow the component-side view. Document the rear face
  in the guide orientation and survey. Verify the rear view and insertion
  direction. Other fitted rear bodies require dedicated support.
- A regular array may add the following keys to a fully specified first
  row. Supply every observed row and signal independently. The offset
  advances the pad 1 position in board coordinates. Check every centre.

```yaml
repeat_offset_mm: [0,2.5]
repeat:
  - {ref: J2, signals: [B1,B2,B3,B4], label_edge: inline}
  - {ref: J3, signals: [C1,C2,C3,C4], label_edge: bottom}
```

Use short unique aliases on dense inner rows. Verify that adjacent names,
callouts and connector references remain legible. Model removable links
as separate positions with a distinct clearance envelope when supported.
Keep selectors and their observed cap positions in evidence. Never infer
electrical continuity or invisible posts from a fitted cap.
