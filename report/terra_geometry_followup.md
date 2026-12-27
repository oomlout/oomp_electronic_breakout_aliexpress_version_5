# Geometry follow-up after the full retry

On 26 December 2026 I matched all 52 items in the
[full plan](../kicad_agents/full_retries.csv) to their previous block
timestamps in the [review log](terra_study_reviews.json). All 52 had
subsequent blocks. Fifty were recorded at metrology and two at listing
access. The 35 reviewed queue studies and 13 earlier studies were outside
that retry. See the [live results](terra_studies.md) for current counts.

## Decisions to revisit

| Prior case | Check on the exact option | Remaining reason to withhold a study |
| --- | --- | --- |
| [95, RCWL-0516](../config/part_details/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress/working.yaml) | Confirm the dimension arrows, compare the two faces by shared landmarks and count the auxiliary positions separately. Resolve the role of each perimeter opening. | A disputed contact count, uncertain position, unsupported scale or mismatch between faces. Unknown voltage limits remain open even if the geometry passes. |
| [85, XL4015](../config/part_details/electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress/working.yaml) | Check whether a reverse view locates the actual terminal tails and identifies the extra holes on the same red board. | A passing aspect test cannot locate joints hidden on both faces. |

The [new checks](../kicad_agents/TERRA_FULL_INGEST.md#dimensioned-views-and-unidentified-holes)
separate dimensioned drawings from perspective fits. The helper supports
five and six equal bores where evidenced. The synthetic six-hole drawing
and KiCad export establish software support only.

## Follow-up on 26 December

After verification on the same item, the 10pcs listing opened. The
[RCWL-0516 study](../parts/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress/README.md)
now includes the five labelled contacts, the separate CDS pair and
three adjustment pairs on the rear. Of 19 modelled centres, 13 could
be compared between the two panels. The six rear pads were visible
only on that face. The apertures are estimates with uncertain edge
clearance. Do not use this drawing as a drilling template.

The enlarged gallery and the first worksheet had different pixel
origins. Always record bounds and points from the same capture. When
the connector stays at the right on both faces, identify the correct
top edge before mirroring. This case required a 180-degree turn on the
rear followed by one horizontal reflection.

See the [printable board reference](../parts/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress/oomp_normalized/presentation/board_reference.pdf) and the [pinout with signal descriptions](../parts/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf).

![RCWL-0516 survey with estimated hole locations](../parts/electronic_breakout_sensor_motion_microwave_radar_rcwl_0516_green_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## ACS712 study, 26 December 2026

The signed-in listing opened on 5 A. Selecting 20 A changed the option
label while the shared photo still showed a 30 A marking. The
[source record](../config/part_details/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress/working.yaml)
keeps these observations separate. Confirm the actual device and terminal
direction on a sample.

The two independent corner fits put the same via within 0.14 mm after
reflecting Y. The seller gives a 31 × 13 mm PCB for all three ranges.
The five solder joint centres support a provisional drawing. The three
header centres are about 1.1 mm from the edge, within the 1.21 mm reading
allowance. No lead drill, copper pattern, mounting bore or fitted body
was modelled. Use the [shared via check](../kicad_agents/GEOMETRY.md#checking-a-shared-feature-across-two-faces)
and review all centre warnings before using this method again.

The resumed build passed schematic parity and reported zero DRC violations.
Five single-pin labels account for all five ERC warnings. Inspect the
[survey](../parts/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf)
and [pin guide](../parts/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf)
alongside the original photos before using the layout.

## ULN2003 stepper kit, 26 December 2026

The listing defaulted to the driver alone after reload. The product
selector confirmed `1set` after selection. Review text also mentioned
that option while a different option was active, so searching the entire
page for the option name would have accepted the wrong selection.

The [source](../config/part_details/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress/working.yaml) records
four visible rear corners and 23 joints in four separate groups. The
header hides a corner on the component face. Transferring one via and
checking the other gave a 0.03 mm discrepancy, with about 0.93 mm
reading allowance on the reverse. Keep the extra uncertainty from the
front controls separate. The tiny discrepancy does not imply submillimetre
physical accuracy. See the [procedure](../kicad_agents/GEOMETRY.md#one-hidden-corner-on-the-component-face).

The [survey](../parts/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf)
and [guide](../parts/electronic_breakout_output_motor_stepper_driver_uln2003_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf)
show estimated centres. The five white socket tails have local names,
and each shunt post remains independent. Measure the connector geometry
and verify the wiring and link on a physical sample.

The browser bundle missed the full-size board views. The
[direct save procedure](../kicad_agents/CAPTURE.md#when-an-enlarged-gallery-photo-is-missing)
recovered both. Two description panels were readable in the listing but
missing from the saved capture. The generic manual had no model number.

## HC-SR501 motion sensor, 26 December 2026

On the [blue option](../config/part_details/electronic_breakout_sensor_motion_pir_hc_sr501_blue_pcb_aliexpress/working.yaml) the white
dome hides the host contacts on one face and the yellow cap hides two
selector posts on the other. Using both photos together gives a position
for each. The green diagram cannot establish the blue header signals.
The [paired fit](../kicad_agents/GEOMETRY.md#one-hidden-corner-on-the-component-face)
uses the right bore as a control and the left bore as a check. The 0.11 mm
residual describes registration. The two nominal 0.4 mm edge webs are
smaller than the photo reading allowances. Verify the holes before use.

The first build spent 88 seconds rendering and 81 seconds checking PCB
rules and schematic parity before the old dimensioner rejected two holes
below the centre line. The generator now checks both drawing layouts
before rendering. Keep the actual offsets and use the coordinate table.
Inspect the J references as well as the labels. On this board the first
guide placed a reference on a bore and another beside an adjacent name.

The browser exported a gallery thumbnail but delivered both full blue
views as 1000-pixel AVIFs. One download kept the original JPG suffix.
The other had a browser-assigned AVIF suffix. Check the delivered type
and dimensions, keep the partial capture, and review missing roles in
the live listing.

## PCA9685 servo controller, 26 December 2026

The [1 PCS option](https://www.aliexpress.com/item/1005010267049791.html)
shows a blue HW-170. The capture missed enlarged views and some description
images. After one reload and reselection, the two 800 × 800 gallery images
could be saved directly. The dimension arrows in image 3 were read on screen.
Use the original coordinates of both panels of image 5 in the
[source worksheet](../config/part_details/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress/working.yaml).

The rear edge samples give the virtual corners. Three intervals in a servo
bank span 7.65 mm against the seller's 7.62 mm. The four bores locate the
front panel. The six open end contacts were kept out of that fit and agreed
to within 0.21 mm. The reading allowances are still about 1.16 mm on the
rear and 2.07 mm on the front, before scale uncertainty. Verify the outer
rows, address links, estimated 3.3 mm bores and corner radii on hardware.

The [pin guide](../parts/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf)
indexes the 74 markers in 17 rows. Follow the row key with the terminal
at the top. Keep each group of four channels separate. Do not infer
electrical continuity or address bit order from the
[survey](../parts/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf).

The full build took 261 seconds, including 116 seconds for three renders
and 70 seconds for PCB checks with schematic parity. Moving the H3 label
clear of the coordinate list took a 31-second presentation refresh.
CAD, schematic and render hashes stayed unchanged. Use this route only
when the geometry and all other mounting sheet content still match.

## KY-023 joystick, 26 December 2026

Rechecked the [1pcs option](https://www.aliexpress.com/item/1005008086523681.html).
The seller's first description panel was missing from two exports.
Saving it directly gave the 836 × 576 original. The arrows exclude the
projecting header. The PCB spans 461 × 363 pixels. Its 35 mm arrow
predicts a 27.56 mm height, while the 32 mm arrow predicts 40.64 mm
width. The four bore positions agree across views within about one
percentage point on each axis. That checks orientation only.

The [source](../config/part_details/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress/working.yaml)
preserves all five joint observations, four bores and provisional
legends. Measure both bare edges or supply a calibrated underside view
before modelling the board. No CAD was built.

## W5500 Lite Ethernet board, 26 December 2026

The [W5500, 1 Pcs listing](https://www.aliexpress.com/item/1005013701038947.html)
has two useful angles of the jack. Gallery 2 shows J2 and gallery 6 shows
J1. Both rows run from the square ground candidate by the jack opening.
Gallery 3 shows the complete opposite side. The seller specifies a 25 mm
length along the rows and 23 mm across. Keep the 28.5 mm overall length
and 24 mm assembly height separate.

The [worksheet](../config/part_details/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress/working.yaml) uses three visible
corners and a through via for each rear fit. The via beside V455 held
out in one image becomes a control in the other. The worst check was
0.16 mm. The second view independently places the two common jack
feet within 0.21 mm. The [method](../kicad_agents/GEOMETRY.md#one-hidden-rear-corner-and-shared-vias)
does not predict contacts behind the shield. The seller's tolerance
is unknown and reading allowances reach 1.37 mm. Both end rows and
the jack tails need edge checks on a sample.

Each six-way row spans about 12.72 mm. The two compatible local header
lengths remain candidates. T1 to T12 describe solder feet. Their order
does not define a plug pinout. Inspect the two separate shield tabs and
both occupied openings. The first build exposed two unmirrored text
warnings on the rear fabrication layer. Keep the visible tab labels
mirrored on that face and check the full DRC after rebuilding.

The [survey](../parts/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf)
and [pin guide](../parts/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf)
cover all 26 positions. The rebuilt PCB has zero DRC findings. Its 26
isolated labels represent individual contact locations with no wiring.

| Stage on 26 December | Observed time in London | What the time covers |
| --- | --- | --- |
| Listing and capture | 20:27 to 20:31 | Active selection, seven seller panels, one reload, direct saves and import |
| Analysis and YAML | 20:31 to 20:36 | Includes development of the new fit and print layout, so this is not a routine research time |
| First build | 20:36:39 to 20:41:36 | 297 s including 174 s rendering and 15 s PCB checks |
| Rebuild after fixing tab labels | 20:43:09 to 20:50:21 | 433 s including 161 s rendering and 100 s PCB checks |
| Review recorded | 20:51:41 | After checking both faces, contacts, outputs and links |

## Blue USB-C socket board, 26 December 2026

The [BLUE 1pcs option](https://www.aliexpress.com/item/1005009015653966.html)
has eight holes. The description text describes a red finish. Comparing
the whole sequence of 15 seller panels recovered the blue dimensions in
panel 9, between green and red groups. Panels 10 and 11 show both faces.
One reload and reselection recovered the full panels. Two decorative
strips were rejected on import. Preserve their numbers. Gallery 3 was
saved separately. The [capture helper](../kicad_agents/CAPTURE.md) now reads
a single unambiguous visible text block when the description disappears
from the accessibility summary. It recovered the same paragraph on this
listing. Compare that text to the pictures before assigning dimensions.

The [source](../config/part_details/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress/working.yaml)
records a 20.2 × 14 mm outline. The projected row spans 17.84 and 17.89 mm
between the outer centres. The largest disagreement across twelve shared
points is 0.123 mm at CC1. A six-pixel allowance gives about 0.29 mm per
axis before seller tolerance or distortion. Check the rounded edges,
both nominal 2.6 mm openings and screw clearance on hardware.

Read the [pin guide](../parts/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf)
with the mouth up and CC2 at bottom left. J2 through J4 group the twelve
visible toes of one socket by spacing. T1 to T12 describe their physical
order only. J5 through J8 mark four shield anchors on the rear. The guide
allocates extra width to the long rows next to the short ones. Keep the
eight-hole row intact. The [survey](../parts/electronic_breakout_interface_usb_c_socket_breakout_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf)
leaves the USB role, mating pin assignment and performance unverified.

The first build took 410 seconds, including 178 for rendering and 162 for
PCB checks. The A4 sheet had rounded corners while the first KiCad export
was square. Rebuilding the shared rounded outline took 419 seconds,
including 269 for rendering and 32 for PCB checks. The revised audit
checks the pin guide, both mounting SVGs and the actual KiCad arcs.
The bare STEP exports the 1.51 mm dielectric of the assumed 1.6 mm stack.
Its measured volume of 404.137 mm³ agrees with the rounded outline less
the two holes. The interface export contains an additional 24 position
markers. DRC was clear and all 24 ERC warnings concern isolated labels.
Neither check establishes copper or drill clearance.

## MAX98357AEWL (86), 26 December 2026

The [unsoldered BGA board](../config/part_details/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress/working.yaml)
and the assembled TQFN board share a listing. Only the TQFN has dimension
arrows in gallery 7. The manual does not establish the BGA size. Retired
the inherited scale and dependent connector coordinates from active input.
The plan now requests measurements. Seven inputs, two speaker holes and two
mounting bores agree across faces to within 0.9% of each axis. Measure both
bare dimensions or provide a calibrated view to put them in millimetres.

## MAX4466 (99), 26 December 2026

The [source study](../config/part_details/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress/working.yaml)
uses the 13.8 × 20.8 mm PCB arrows in gallery 4. The seller text only
calls the module compact. Both oblique photos show enough straight edge
to fit the four corners of the bounding box independently. The microphone
hides most of the upper left bore. Use its centre from the rear.
After reflecting the back, H2 and all three contacts agree within
0.162 mm. Both views depend on the same seller dimensions.

Only the three front positions OUT, GND and VCC have signal legends.
Two rear joints and a gold disc are surveyed separately. Check the very
thin estimated 0.35 mm web at H2, mounting hardware, actual header pitch
and clearance on both faces before use. The two gallery photos absent
from the initial bundle were recoverable in the enlarged viewer. The
capture helper now handles the verified single module without a selector.

The [pin guide](../parts/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf)
uses local front numbering. The [survey](../parts/electronic_breakout_sensor_sound_microphone_amplifier_adjustable_gain_max4466_purple_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf)
shows the rear positions on the reverse. Both STEP solids match the
rounded outline with the two provisional bores. The interface file adds
six illustrative markers. The PCB check passed on its automatic retry.
The six schematic warnings are isolated contact labels.

The build took 897.5 seconds. Rendering the three views took 440 seconds.
PCB checks took 232.9 seconds including the 180-second timeout. Together
they accounted for 75% of the build. Inkscape took 116.2 seconds,
schematic checks 22.4 and KiCad exports 4.9. The remaining 81.2 seconds
include other build work. These times exclude listing review, source
preparation, final visual inspection and catalogue regeneration.

## MT3608 (93), 26 December 2026

On the [one-piece listing](../config/part_details/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress/working.yaml)
the title advertises ten and the text mentions micro-USB. Every pictured
quantity uses the same four-pad layout. The outer page reported no
description images. Once the Description section loaded, both scoped
browser locators found 16. Capture 20261226T225619795481Z preserves all
14 product panels in order. Two decorative banners and gallery 1 were
reviewed on screen. Four description images share gallery files.

The last picture shows a 16 mm short span across the PCB. The 37 mm
extent ends at the bottom of the near sidewall. Both face-on views
reject the pair as a bare rectangle. Scaling the front and back by
the 16 mm span gives lengths of 35.30 and 35.58 mm. The study uses
their mean of 35.44 mm with around 1 mm reading uncertainty plus any
seller error. A 37 mm length reference would shift the front VIN−
estimate by about 1.7 mm. Measure both sides before using the outline.

Output is left on the front with both positive legends at the top.
The input pair sits slightly lower. The largest difference after reflecting
the back was 0.228 mm at VIN+. The three filled joints beneath the trimmer
are separate survey locations. None has a verified electrical assignment.
No dedicated mounting holes were visible. Verify contact openings, edge
clearance, plating, screw access and installed height on hardware.

The [guide](../parts/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf)
and [survey](../parts/electronic_breakout_power_dc_to_dc_step_up_mt3608_adjustable_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf)
show the four front contacts and three rear joint locations. The bare
STEP core measured 35.44 × 16 × 1.51 mm. Both STEP files passed solid
and volume checks. The PCB check passed on retry. All seven electrical
warnings concern isolated labels. No internal circuit is modelled.

The full build took 695.6 seconds. PCB checks took 284.3 seconds
including the first 180-second timeout. The three renders took 213.6
seconds and Inkscape took 104.8. For this board the PCB check was the
longest step. See the earlier builds below for the variation.

## Where build time went, 26 December 2026

These are measured seconds in the local command logs, rounded after
summing all three views. The PCB column includes schematic parity.
Each row is a separate attempt. Reading photos, preparing the source
and visually checking the result are outside these tool times.

| Board and attempt | 3D renders | PCB checks | Schematic checks | Inkscape | KiCad exports | Outcome |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| HC-SR501 first | 88 | 81 | 10 | 7 | 2 | Hole layout rejected after rendering |
| HC-SR501 second | 106 | 16 | 9 | 34 | 2 | Reviewed |
| PCA9685 full | 116 | 70 | 8 | 27 | 3 | Label moved in a separate print refresh |
| W5500 first | 174 | 15 | 19 | 51 | 4 | Two rear text warnings |
| W5500 second | 161 | 100 | 30 | 71 | 4 | Reviewed |

Rendering led each of these five attempts. The PCB checks varied by
over a minute even between builds of the same board. Earlier ACS712
and RCWL checks also reached the 180-second retry threshold. Keep failed
attempts in the time budget. Use the [Terra timing instructions](../kicad_agents/TERRA_FULL_INGEST.md)
for new work. This small set of recoveries cannot predict the time
needed to obtain missing measurements.

## Listing access, 26 December 2026

Neither the NEO-6M (59) nor the MCP2515 (60) displayed a product in the
signed-in session. Both retained the configured item number but returned
page-not-found text. Keep them blocked until that item or evidence from
the exact option becomes available. Other listings worked in this session.

## Provisional scale pilot, 26–27 December 2026

The [MAX98357AEWL definition](../config/part_details/electronic_breakout_output_audio_amplifier_i2s_max98357aewl_purple_pcb_aliexpress/working.yaml)
keeps the earlier rejected outline. The 18 × 19 mm arrows belong to the
TQFN option. Gallery 7 shows the selected unsoldered BGA at left and
gallery 8 shows its underside. The selected strip and the observed
seven-hole row support testing a candidate 2.54 mm header.

| Conditional result | Component side | Reverse |
| --- | ---: | ---: |
| Bare width | 17.14 mm | 17.26 mm |
| Bare height | 18.48 mm | 18.54 mm |
| Speaker centre spacing | 3.53 mm | 3.54 mm |

These projections share the same pitch assumption. The speaker pair is
consistent with a separate 3.5 mm terminal candidate. Neither confirms
the actual scale. The largest disagreement over eleven corresponding
centres is 0.174 mm at Vin. The rear uncertainty extends past the nearest
edge at both ends of the strip. Verify these edges and the two upper
mounting holes before designing a holder.

The [provisional retry plan](../kicad_agents/provisional_retries.csv) records
the remaining 42 blocks at their original timestamps. Preview and resume
with the [Terra procedure](../kicad_agents/TERRA_FULL_INGEST.md#provisional-geometry-retry).
Use the machine index field `geometry_status: provisional` to distinguish
assumed connector pitch from the status of the generated files.

## Round board retry, 27 December 2026

The [INMP441](../config/part_details/electronic_breakout_sensor_sound_microphone_inmp441_black_pcb_aliexpress/working.yaml)
has two three-hole rows and a loose six-pin strip. Between the four corner
contacts the photos have different perspective. Fitting the surviving rim
arcs gives parent radii of 6.90 and 6.92 mm and row separations of 7.71 and
7.75 mm under the same provisional 2.54 mm pitch. Interior hole discrepancies
were under 0.03 mm. Reading allowances for overall dimensions are around
0.8 mm before allowing for pitch error.

Three off-centre dots place the L/R, WS and SCK row above the microphone
when the 441 marking is upright. Reverse the rear photograph vertically for
that orientation. The central aperture serves the microphone. Preserve the
notched outline and keep this hole out of the mounting pattern. Check the
pitch, flats, notches, opening and orientation on a physical sample.

## MB102 HW-131 breadboard supply, 27 December 2026

The [source record](../config/part_details/electronic_breakout_power_breadboard_supply_mb102_hw_131_black_pcb_aliexpress/working.yaml) pairs the
exposed rail joints in gallery image 3 with the selector, auxiliary and
port joints in image 5. The rail pins project towards the camera in the
rear view. Use their solder centres on the other face. The USB shell hides
part of each tab in the front view, so use its centreline to check alignment
and measure both joints separately on the rear. Five shared landmarks agree
within 0.31 mm at the assumed scale.

Three intervals on the auxiliary header span 77 pixels. Assuming 2.54 mm
pitch gives a provisional 51.9 × 30.8 mm stepped PCB. The seller's 55 × 35 mm
arrows extend beyond the board. With a short reference like this, the
reading uncertainty alone can exceed the distance between adjacent pins.
Check that each measured centre is closest to its own marker before
accepting the layout. Measure both feet, rail spacing, selector clearances
and jack position on a sample. Verify polarity and jumper wiring separately.

The three renders took 330.6 seconds. Schematic parity took 582.6 seconds
including a timeout at 270 seconds. The retry finished with zero violations.
Allow the same 360 seconds on the first attempt to give slow checks time
to finish. Only timeouts qualify for a retry.

## Resume

Leave the queue unchanged during a shared access problem. Run
`py -3.12 -m kicad_agents.study_queue next` and resume any pending ID.
When idle, use the [single retry procedure](../kicad_agents/TERRA_FULL_INGEST.md#blocked-boards)
for the case with new evidence or a relevant fix. Preserve the old findings.
Do not reset the full plan or count the pre-existing photo worksheet as
a new inspection.
