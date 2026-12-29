<!-- oomp:readme:start -->
# Raspberry Pi Pico RP2040 with Micro-USB

AI-generated CAD images and instructions. Errors possible.

## Summary

RP2040 micro

49 contact markers only. Castellated profile and four bores. No contact drilling, copper or routing.

[AI notes](README_AI.md) · [Project overview](../../README.md) · [Navigation](../../navigation/electronic/breakout/microcontroller/raspberry_pi/pico/rp2040/micro_usb/green_pcb/aliexpress/) · [AliExpress listing](https://www.aliexpress.com/item/1005005617180169.html)

## Details

[oom.lt/3baead](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_microcontroller_raspberry_pi_pico_rp2040_micro_usb_green_pcb_aliexpress) · BIP39 **desert install leader shoot** · MD5-6 `3BAEAD`

PCB outline · 51 × 21 mm<br>
[Part folder](./) · `electronic_breakout_microcontroller_raspberry_pi_pico_rp2040_micro_usb_green_pcb_aliexpress`

<details>
<summary>Source record</summary>

```yaml
taxonomy_1: electronic
taxonomy_2: breakout
taxonomy_3: microcontroller
taxonomy_4: raspberry_pi
taxonomy_5: pico
taxonomy_6: rp2040
taxonomy_7: micro_usb
taxonomy_8: green_pcb
taxonomy_14: aliexpress
intake_queue_id: N001
webpage_aliexpress: https://www.aliexpress.com/item/1005005617180169.html
part_number_aliexpress: '1005005617180169'
sources: {listing: 'https://www.aliexpress.com/item/1005005617180169.html'}
title: Raspberry Pi Pico RP2040 with Micro-USB
description: Green castellated microcontroller board with two unpopulated edge rows, a debug connection and
  a BOOTSEL switch.
variant: RP2040 micro
identity_evidence: Selected Color RP2040 micro matches gallery 4 and 12. Green PCB, Micro-USB, unpopulated
  edge holes, no wireless shield. Description panel 4 reads Raspberry Pi Pico © 2020 and RP2-B1.
listing_review:
  checked: '2026-12-29'
  item: '1005005617180169'
  store: Advanced Tech
  selected_variant: RP2040 micro
  source: Visible AliExpress item, selected Color photo, 18 gallery and option images, expanded specifications
    and five description panels.
  observations: ['Default Only shell no module excluded. Gallery 5 and 8 show Type-C, 6 shows a shielded wireless
      variant, 13 has soldered headers. These are separate options.', 'Selected photo repeats gallery 4 with
      length 51.2 mm and width across the short end 21 mm. Four apparent mounting holes, one partially hidden
      by the port. Description panel 5 confirms four.', 'Description panels 1–4 show component side and 5 shows
      rear. Panel 4 has USB, LED, BOOTSEL, DEBUG, Raspberry Pi Pico © 2020 and package marking RP2-B1. Rear
      has six test lands and edge signal legends.', 'Seller specifies castellations, 0.1 inch header pitch,
      USB, PIO and 2 MB flash. Actual parts and memory unverified.']
  conflicts: [Description lists 264 KB SRAM and 26 multifunction GPIO but introduction says 256 KB RAM and
      30 GPIO. Neither memory nor functional counts verified on hardware., Specifications classify this as
      a Voltage Regulator under SIMPLE ROBOT. Seller title says Official. Authenticity not established.]
breakout_pcb_width: 51
breakout_pcb_height: 21
geometry_evidence: {registration: 'Selected photo and gallery 4 dimension arrows along the bare board with
    Micro-USB left and DEBUG right, component side up. Seller nominal mm only. Verify outline independently
    before CAD. Header pitch claim 0.1 inch (2.54 mm). Thickness, tolerances, bore sizes and centres unmeasured.',
  reference: 'Use Pico Rev3 nominal 51 × 21 mm based on both maker files. Corners R0.5 and 43 half holes R0.5
    encoded in outer contour. Outer row notch axes inset 0.01 mm as in STEP. Header pitch 2.54, occupied span
    48.26. Half of remaining length is 1.37 mm at each end. Figure 3 typical end legend is rounded. Bare row
    drilling nominal 1 mm recorded separately from unverified land and plating construction. No fabrication
    pattern.', method: 'Use D4 front and D5 back, raw pixels before mirroring. Four end pad centres control
    each plane. Hold out 11.4 mm transverse mounting span at debug end. Allow 0.36 mm for two rim picks at
    about 14 px/mm with oblique holes. Bound picks use exposed edges. Image reading allowance 3 px front and
    4 px softer rear. No heights derived from the perspective views.', result: 'D4 50.744 × 20.772 mm, D5 50.774
    × 20.963 mm. Conservative reading errors 0.594 and 0.769 mm. Holdout residuals 0.030 and 0.029 mm. Largest
    difference across 46 common points 0.358 mm. Debug pitches 2.553 and 2.547 mm. The images cannot resolve
    51 versus 51.2. Use maker reference length with seller discrepancy open.', limits: 'Reference bores 2.1
    ±0.05 mm per maker. Other tolerances, mounting hardware clearance, laminate composition, plating and actual
    copy unknown. Verify before fit.', bore_web: All four nominal bores have 0.95 mm minimum web to the routed
    profile including edge scallops. Check on hardware before drilling or clamping.}
observed_interface: {reference: 'Description panel 5, rear view with USB at right. Read left to right before
    mirroring. Check small legends at USB end.', upper: GP16 GP17 GND GP18 GP19 GP20 GP21 GND GP22 RUN GP26_A0
    GP27_A1 AGND GP28_A2 ADC_VREF 3V3 3V3_EN GND VSYS VBUS, lower: GP15 GP14 GND GP13 GP12 GP11 GP10 GND GP9
    GP8 GP7 GP6 GND GP5 GP4 GP3 GP2 GND GP1 GP0, left_top_to_bottom: SWDIO GND SWCLK, test_lands: TP1 through
    TP6 near USB area. Verify individual positions and functions., seller_reference: 'https://pico.raspberrypi.org/getting-started/',
  reference_review: Link printed in seller description. Not yet reviewed.}
open_questions: ['Check 51 versus 51.2 mm, bore and edge tolerances, thickness, PCB material and actual plated
    holes on a sample.', 'Verify port and BOOTSEL clearance, revision, flash, copper lands and continuity.
    Test points 4 and 5 are reserved. No signal-level tests performed.']
study_review: {checked: '2026-12-29', option: RP2040 micro, evidence: 'Advanced Tech 1005005617180169. Changed
    case-only default to RP2040 micro. Checked 18 gallery positions and all five expanded photos. G4 and G12
    repeat the selected green bare Pico. D4 shows RP2-B1, BOOTSEL, LED, DEBUG, Micro-B at left and © 2020.
    D5 reverse has GP0 by USB, SWDIO near GP16, six test lands and four shell anchors. The mounting hole behind
    USB is clearer on D5. The black and purple alternatives, Type-C, wireless and headed boards were excluded.
    No linked item manual. Photos cannot establish authenticity, lot, electrical ratings or continuity.'}
supplementary_reviews:
- checked: '2026-12-29'
  primary: https://www.aliexpress.com/item/1005005617180169.html
  option: RP2040 micro
  question: Resolve length, holes, power and GPIO labels, debug and underside lands, and USB envelope.
  sources:
  - {url: 'https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008307-DS-3-pico-datasheet.pdf',
    status: matched, match: 'Pico Rev3 non-wireless, Micro-B, BOOTSEL, 20+20+3 bare contacts, mounting pattern,
      GP and power sequence and six underside TPs agree with G4 and D4/D5.', finding: 'Sections 1 and 2, figures
      2–5. Nominal 51 × 21 × 1 mm, 2.1 ±0.05 mm fixing drills, 2.54 mm grid and 17.78 mm between rows. Six
      test points distinct from four USB shell joints. Reference Pico has 264 KB SRAM and 26 exposed GPIO.',
    use: Reference pin functions and mechanical dimensions. Seller length 51.2 retained as discrepancy. No
      assumption of genuine silicon or a verified unit.}
  - {url: 'https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008311-DS-1-Pico-R3-step.zip',
    status: matched, match: 'Pico-R3.step, 17 solids. USB, switch, regulator, 7 mm processor, crystal, side
      notches and debug-end shape match D4.', finding: 'Open Cascade solid bounds and cylinder inspection.
      51 × 21 × 1 mm. Edge position holes 1 mm, first centre 1.37 mm from end. Corner arcs R0.5. Four mounting
      centres 2 mm from short and 4.8 mm from long edges. Micro-B lip reaches 1.3 mm past left edge.', use: 'Reference
      outline, placement and clearance bounds. Transform STEP coordinates (X,Y,Z) to board (51+Z,21-X,Y-0.5)
      mm. Same design authority as datasheet. Not an independent measurement of stock.'}
  next_check: Measure an actual unit including laminate, bore and shell tolerances, edge drilling and underside
    pad construction. Check flash, debug and voltage legends before connection.
thickness_mm: 1
corner_radius_mm: 0
hole_diameter_mm: 2.1
mounting_holes:
- [-23.5, 5.7]
- [23.5, 5.7]
- [23.5, -5.7]
- [-23.5, -5.7]
coordinate_system: Component face with USB to left. For contacts and bodies use mm from upper left, X right
  and Y down. Mounting centres use PCB centre, X right and Y up. Rear projected once.
photo_metrology:
  views:
  - image: Description 04, 1360 square
    option: RP2040 micro
    face: front
    source: Pico Rev3 Fig 3. Outer positions of two 20-way rows at 2.54 mm pitch, 17.78 mm apart. Check debug-end
      mounting span independently.
    error_px: 3
    plane:
      px:
      - [297, 412]
      - [1200, 680]
      - [1089, 931]
      - [160, 647]
      mm:
      - [1.37, 1.61]
      - [49.63, 1.61]
      - [49.63, 19.39]
      - [1.37, 19.39]
      check_span_px:
      - [1168, 718]
      - [1096, 878]
      check_span_mm: 11.4
      max_error_mm: 0.36
    bounds_px:
    - [283, 388]
    - [580, 472]
    - [1232, 665]
    - [667, 825]
    points_px:
      H2: [1168, 718]
      H3: [1096, 878]
      H4: [197, 607]
      J1.1: [160, 647]
      J1.2: [208, 662]
      J1.3: [256, 677]
      J1.4: [304, 692]
      J1.5: [352, 707]
      J1.6: [400, 722]
      J1.7: [449, 737]
      J1.8: [497, 752]
      J1.9: [546, 766]
      J1.10: [594, 781]
      J1.11: [643, 796]
      J1.12: [692, 811]
      J1.13: [741, 826]
      J1.14: [790, 841]
      J1.15: [839, 856]
      J1.16: [889, 871]
      J1.17: [939, 886]
      J1.18: [989, 901]
      J1.19: [1039, 916]
      J1.20: [1089, 931]
      J2.1: [297, 412]
      J2.2: [343, 426]
      J2.3: [390, 440]
      J2.4: [437, 454]
      J2.5: [484, 468]
      J2.6: [530, 482]
      J2.7: [577, 496]
      J2.8: [624, 510]
      J2.9: [671, 524]
      J2.10: [719, 538]
      J2.11: [766, 553]
      J2.12: [813, 567]
      J2.13: [861, 581]
      J2.14: [909, 595]
      J2.15: [957, 609]
      J2.16: [1005, 623]
      J2.17: [1054, 637]
      J2.18: [1103, 652]
      J2.19: [1152, 666]
      J2.20: [1200, 680]
      J3.1: [1157, 766]
      J3.2: [1141, 802]
      J3.3: [1125, 838]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16, J1.17, J1.18, J1.19, J1.20]
      J2:
        axis: x
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15,
          J2.16, J2.17, J2.18, J2.19, J2.20]
      J3:
        axis: y
        points: [J3.1, J3.2, J3.3]
  - image: Description 05, 1360 square
    option: RP2040 micro
    face: rear
    source: Pico Rev3 Fig 3. Outer positions of two 20-way rows at 2.54 mm pitch, 17.78 mm apart. Check debug-end
      mounting span independently.
    error_px: 4
    plane:
      px:
      - [289, 419]
      - [1206, 671]
      - [1099, 924]
      - [155, 656]
      mm:
      - [1.37, 1.61]
      - [49.63, 1.61]
      - [49.63, 19.39]
      - [1.37, 19.39]
      check_span_px:
      - [277, 462]
      - [193, 614]
      check_span_mm: 11.4
      max_error_mm: 0.36
    bounds_px:
    - [274, 395]
    - [627, 489]
    - [1237, 658]
    - [669, 829]
    points_px:
      H1: [1174, 710]
      H2: [277, 462]
      H3: [193, 614]
      H4: [1105, 870]
      J1.1: [1099, 924]
      J1.2: [1048, 910]
      J1.3: [997, 895]
      J1.4: [947, 881]
      J1.5: [896, 866]
      J1.6: [845, 851]
      J1.7: [795, 837]
      J1.8: [745, 823]
      J1.9: [696, 809]
      J1.10: [646, 795]
      J1.11: [596, 781]
      J1.12: [547, 767]
      J1.13: [498, 753]
      J1.14: [448, 739]
      J1.15: [399, 725]
      J1.16: [350, 711]
      J1.17: [301, 698]
      J1.18: [253, 684]
      J1.19: [204, 670]
      J1.20: [155, 656]
      J2.1: [1206, 671]
      J2.2: [1155, 658]
      J2.3: [1106, 644]
      J2.4: [1057, 631]
      J2.5: [1008, 617]
      J2.6: [959, 603]
      J2.7: [910, 590]
      J2.8: [861, 576]
      J2.9: [813, 563]
      J2.10: [764, 549]
      J2.11: [716, 536]
      J2.12: [668, 523]
      J2.13: [620, 510]
      J2.14: [572, 497]
      J2.15: [525, 484]
      J2.16: [478, 471]
      J2.17: [430, 458]
      J2.18: [383, 445]
      J2.19: [336, 432]
      J2.20: [289, 419]
      J3.1: [246, 503]
      J3.2: [227, 537]
      J3.3: [208, 571]
      J4.1: [1091, 778]
      J5.1: [1163, 782]
      J6.1: [1151, 810]
      J7.1: [1007, 794]
      J8.1: [957, 780]
      J9.1: [909, 766]
    rows:
      J1:
        axis: x
        points: [J1.1, J1.2, J1.3, J1.4, J1.5, J1.6, J1.7, J1.8, J1.9, J1.10, J1.11, J1.12, J1.13, J1.14, J1.15,
          J1.16, J1.17, J1.18, J1.19, J1.20]
      J2:
        axis: x
        points: [J2.1, J2.2, J2.3, J2.4, J2.5, J2.6, J2.7, J2.8, J2.9, J2.10, J2.11, J2.12, J2.13, J2.14, J2.15,
          J2.16, J2.17, J2.18, J2.19, J2.20]
      J3:
        axis: y
        points: [J3.1, J3.2, J3.3]
reference_features:
  header_bore_nominal_mm: 1.0
  mounting_hole_tolerance_mm: 0.05
  corner_radius_mm: 0.5
  underside_point_corner_radius_mm: 0.3
  usb_shell_centres_mm:
    A: [1.5, 13.225]
    B: [1.5, 7.775]
    C: [4.53, 12.925]
    D: [4.53, 8.075]
  basis: Figure 5 mapped from lower left coordinates (u,v) to (51-v,21-u). Shell points are mechanical solder
    joints, not four additional connector pins. TP extents shown square in guide. Verify actual rounding and
    finish.
breakout_outline:
  outer:
  - [0.5, 0]
  - [0.8701, 0]
  - via: [1.37, 0.51]
    to: [1.8699, 0]
  - [3.4101, 0]
  - via: [3.91, 0.51]
    to: [4.4099, 0]
  - [5.9501, 0]
  - via: [6.45, 0.51]
    to: [6.9499, 0]
  - [8.4901, 0]
  - via: [8.99, 0.51]
    to: [9.4899, 0]
  - [11.0301, 0]
  - via: [11.53, 0.51]
    to: [12.0299, 0]
  - [13.5701, 0]
  - via: [14.07, 0.51]
    to: [14.5699, 0]
  - [16.1101, 0]
  - via: [16.61, 0.51]
    to: [17.1099, 0]
  - [18.6501, 0]
  - via: [19.15, 0.51]
    to: [19.6499, 0]
  - [21.1901, 0]
  - via: [21.69, 0.51]
    to: [22.1899, 0]
  - [23.7301, 0]
  - via: [24.23, 0.51]
    to: [24.7299, 0]
  - [26.2701, 0]
  - via: [26.77, 0.51]
    to: [27.2699, 0]
  - [28.8101, 0]
  - via: [29.31, 0.51]
    to: [29.8099, 0]
  - [31.3501, 0]
  - via: [31.85, 0.51]
    to: [32.3499, 0]
  - [33.8901, 0]
  - via: [34.39, 0.51]
    to: [34.8899, 0]
  - [36.4301, 0]
  - via: [36.93, 0.51]
    to: [37.4299, 0]
  - [38.9701, 0]
  - via: [39.47, 0.51]
    to: [39.9699, 0]
  - [41.5101, 0]
  - via: [42.01, 0.51]
    to: [42.5099, 0]
  - [44.0501, 0]
  - via: [44.55, 0.51]
    to: [45.0499, 0]
  - [46.5901, 0]
  - via: [47.09, 0.51]
    to: [47.5899, 0]
  - [49.1301, 0]
  - via: [49.63, 0.51]
    to: [50.1299, 0]
  - [50.5, 0]
  - via: [50.853553, 0.146447]
    to: [51, 0.5]
  - [51, 7.46]
  - via: [50.5, 7.96]
    to: [51, 8.46]
  - [51, 10.0]
  - via: [50.5, 10.5]
    to: [51, 11.0]
  - [51, 12.54]
  - via: [50.5, 13.04]
    to: [51, 13.54]
  - [51, 20.5]
  - via: [50.853553, 20.853553]
    to: [50.5, 21]
  - [50.1299, 21]
  - via: [49.63, 20.49]
    to: [49.1301, 21]
  - [47.5899, 21]
  - via: [47.09, 20.49]
    to: [46.5901, 21]
  - [45.0499, 21]
  - via: [44.55, 20.49]
    to: [44.0501, 21]
  - [42.5099, 21]
  - via: [42.01, 20.49]
    to: [41.5101, 21]
  - [39.9699, 21]
  - via: [39.47, 20.49]
    to: [38.9701, 21]
  - [37.4299, 21]
  - via: [36.93, 20.49]
    to: [36.4301, 21]
  - [34.8899, 21]
  - via: [34.39, 20.49]
    to: [33.8901, 21]
  - [32.3499, 21]
  - via: [31.85, 20.49]
    to: [31.3501, 21]
  - [29.8099, 21]
  - via: [29.31, 20.49]
    to: [28.8101, 21]
  - [27.2699, 21]
  - via: [26.77, 20.49]
    to: [26.2701, 21]
  - [24.7299, 21]
  - via: [24.23, 20.49]
    to: [23.7301, 21]
  - [22.1899, 21]
  - via: [21.69, 20.49]
    to: [21.1901, 21]
  - [19.6499, 21]
  - via: [19.15, 20.49]
    to: [18.6501, 21]
  - [17.1099, 21]
  - via: [16.61, 20.49]
    to: [16.1101, 21]
  - [14.5699, 21]
  - via: [14.07, 20.49]
    to: [13.5701, 21]
  - [12.0299, 21]
  - via: [11.53, 20.49]
    to: [11.0301, 21]
  - [9.4899, 21]
  - via: [8.99, 20.49]
    to: [8.4901, 21]
  - [6.9499, 21]
  - via: [6.45, 20.49]
    to: [5.9501, 21]
  - [4.4099, 21]
  - via: [3.91, 20.49]
    to: [3.4101, 21]
  - [1.8699, 21]
  - via: [1.37, 20.49]
    to: [0.8701, 21]
  - [0.5, 21]
  - via: [0.146447, 20.853553]
    to: [0, 20.5]
  - [0, 0.5]
  - via: [0.146447, 0.146447]
    to: [0.5, 0]
electronics: {function: 'RP2040 development module with flash, USB, two GPIO rows and SWD debug.', placement_assumption: 'G4
    bare castellated PCB, no post strips. Use reference solids for clearance only.', matching_notes: 'OOMP
    electronic_connector_header_2_54_mm_pitch_through_hole_20_pin and electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
    have matching pitch and available symbols, footprints and models. Reject fitted and pads-only headers because
    integral castellated lands differ. No castellated connector candidate found. Neither electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329
    nor electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb has a matching local machine-solder
    footprint. RP2040 candidate symbol and QFN machine footprint have 56 perimeter contacts at 0.4 mm and a
    thermal land. Reference only. Internal circuit outside study.', unknowns: 'Flash variant, regulator and
    passive values, port insert, copper finish, plating, material, trace continuity and assembly tolerances.'}
components:
- {item: Castellated contact rows, quantity: 3, marking: Two twenty-way rows and three DEBUG contacts, status: unmatched}
- {item: Solder lands, quantity: 6, marking: TP1 through TP6 underside, status: unmatched}
- {item: Micro-B socket, quantity: 1, marking: USB with four shell joints, status: unmatched}
- {item: Processor, quantity: 1, marking: 'RP2-B1, RP2040 family', status: unmatched, candidate_oomp_id: electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040}
- {item: QSPI flash, quantity: 1, marking: 2 MB seller claim, status: unmatched}
- {item: Crystal, quantity: 1, marking: Metal package beside processor, status: unmatched}
- {item: Switch, quantity: 1, marking: BOOTSEL, status: unmatched}
- {item: Indicator, quantity: 1, marking: LED, status: unmatched}
- {item: Regulator section, quantity: 1, marking: 'IC, inductor and capacitors by USB', status: unmatched}
- {item: Surface passives, marking: 'Multiple sizes, values unknown', status: unmatched}
interface:
  kind: mixed
  mask: Green
  guide_layout: indexed_rows
  key_columns: 1
  key_wrap: 10
  wide_outline: true
  orientation: USB left, components up. Rear pads projected.
  numbering: Study order. J1 is Pico 1–20. J2 reads 40–21. J3 reads D3 to D1. J4–J9 are TP1–TP6.
  row_order: Lower then upper row, left to right. Debug top to bottom. Test pads in TP order.
  placement: Unpopulated edge positions. Match the USB end to GP0 and VBUS. Rear test pads shown through PCB.
  land_location_note: Figure 5 gives carrier mating geometry, D5 confirms six test positions. Actual copper
    and mask unverified. Square markers omit corner rounds.
  model_note: 49 contact markers only. Castellated profile and four bores. No contact drilling, copper or routing.
  pinout_note: Study IDs. J1 = Pico 1–20, J2 = 40–21. J3 debug. J4–J9 rear. Verify hardware before use.
  connectors:
  - ref: J1
    family: contact_row
    id: study_contact_row_20
    inventory_item: Castellated contact rows
    location_only: true
    location_basis: D4 and mirrored D5 with Rev3 Figures 3–4. Castellated, no header. Confirm actual copper
      and plated hole construction.
    face: front
    pad1_mm: [1.37, 19.39]
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    signals: [GP0, GP1, G3, GP2, GP3, GP4, GP5, G8, GP6, GP7, GP8, GP9, G13, GP10, GP11, GP12, GP13, G18, GP14,
      GP15]
  - ref: J2
    family: contact_row
    id: study_contact_row_20
    inventory_item: Castellated contact rows
    location_only: true
    location_basis: D4 and mirrored D5 with Rev3 Figures 3–4. Castellated, no header. Confirm actual copper
      and plated hole construction.
    face: front
    pad1_mm: [1.37, 1.61]
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 90
    direction: 1
    pads: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    signals: [VBUS, VSYS, G38, EN, V3, VREF, GP28, AGND, GP27, GP26, RUN, GP22, G28, GP21, GP20, GP19, GP18,
      G23, GP17, GP16]
  - ref: J3
    family: contact_row
    id: study_contact_row_3
    inventory_item: Castellated contact rows
    location_only: true
    location_basis: D4 and mirrored D5 with Rev3 Figures 3–4. Castellated, no header. Confirm actual copper
      and plated hole construction.
    face: front
    pad1_mm: [49.4, 7.96]
    pitch_mm: 2.54
    marker_mm: 1.4
    angle: 0
    direction: 1
    pads: [1, 2, 3]
    signals: [SWDIO, GD, SWCLK]
  - ref: J4
    family: solder_land
    id: study_solder_land
    face: rear
    location_only: true
    outline: rect
    size_mm: [1.5, 1.5]
    pad1_mm: [4.5, 10.5]
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads: [1]
    signals: [TP1]
  - ref: J5
    family: solder_land
    id: study_solder_land
    face: rear
    location_only: true
    outline: rect
    size_mm: [1.5, 1.5]
    pad1_mm: [1.2, 9.5]
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads: [1]
    signals: [TP2]
  - ref: J6
    family: solder_land
    id: study_solder_land
    face: rear
    location_only: true
    outline: rect
    size_mm: [1.5, 1.5]
    pad1_mm: [1.2, 11.5]
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads: [1]
    signals: [TP3]
  - ref: J7
    family: solder_land
    id: study_solder_land
    face: rear
    location_only: true
    outline: rect
    size_mm: [1.5, 1.5]
    pad1_mm: [8, 13]
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads: [1]
    signals: [TP4]
  - ref: J8
    family: solder_land
    id: study_solder_land
    face: rear
    location_only: true
    outline: rect
    size_mm: [1.5, 1.5]
    pad1_mm: [10.5, 13]
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads: [1]
    signals: [TP5]
  - ref: J9
    family: solder_land
    id: study_solder_land
    face: rear
    location_only: true
    outline: rect
    size_mm: [1.5, 1.5]
    pad1_mm: [13, 13]
    pitch_mm: 1.5
    angle: 0
    direction: 1
    pads: [1]
    signals: [TP6]
  pin_names: {EN: 3V3_EN, V3: 3V3, VREF: VREF, SWDIO: SWDIO, SWCLK: SWCLK, G3: GND, G8: GND, G13: GND, G18: GND,
    G38: GND, G28: GND, G23: GND, GD: GND}
  pin_descriptions: {VBUS: USB bus supply, VSYS: System supply, EN: Regulator enable, V3: Regulated 3.3 V,
    VREF: ADC reference, AGND: Analogue ground, RUN: Reset when low, SWDIO: Debug data, SWCLK: Debug clock,
    TP1: Rear USB ground, TP2: Rear USB D−, TP3: Rear USB D+, TP4: 'SMPS mode, reserved', TP5: 'LED drive,
      reserved', TP6: Rear BOOTSEL, GP0: Digital I/O 0, GP1: Digital I/O 1, G3: 'Ground, Pico pin 3', GP2: Digital
      I/O 2, GP3: Digital I/O 3, GP4: Digital I/O 4, GP5: Digital I/O 5, G8: 'Ground, Pico pin 8', GP6: Digital
      I/O 6, GP7: Digital I/O 7, GP8: Digital I/O 8, GP9: Digital I/O 9, G13: 'Ground, Pico pin 13', GP10: Digital
      I/O 10, GP11: Digital I/O 11, GP12: Digital I/O 12, GP13: Digital I/O 13, G18: 'Ground, Pico pin 18',
    GP14: Digital I/O 14, GP15: Digital I/O 15, G38: 'Ground, Pico pin 38', GP28: Digital I/O 28 or ADC2, GP27: Digital
      I/O 27 or ADC1, GP26: Digital I/O 26 or ADC0, GP22: Digital I/O 22, G28: 'Ground, Pico pin 28', GP21: Digital
      I/O 21, GP20: Digital I/O 20, GP19: Digital I/O 19, GP18: Digital I/O 18, G23: 'Ground, Pico pin 23',
    GP17: Digital I/O 17, GP16: Digital I/O 16, GD: Debug ground}
  survey:
  - [Main, 'J1 1–20, J2 40–21 on Pico']
  - [Debug, 'SWDIO, ground, SWCLK']
  - [Rear, TP1–TP6 projected]
  - [Scope, '49 locations, no wiring']
study_geometry:
  contact_relief_mm: 0.04
  basis: Axis-aligned clearance boxes for all 16 non-board solids of Pico-R3.step. Shell lip projects 1.3 mm.
    Names inferred by D4 position. Switch, USB and component shapes simplified. Contact discs 1.4 mm and relief
    0.04 mm for display only. Rear squares use published mating extents.
  boxes:
  - [USB, silver, 1.8, 10.5, 0.0, 5.0, 7.58, 2.52]
  - [BOOTSEL, graphite, 12.0, 14.0, 0.0, 4.25, 3.2, 2.5]
  - [RP2040, charcoal, 26.0, 10.5, 0.0, 7.0, 7.0, 0.9]
  - [Lip, silver, -1.0, 10.5, 2.18, 0.6, 6.4, 0.55]
  - [Mouth, silver, -1.0, 10.5, -0.21, 0.6, 5.2, 0.55]
  - [Cap1, ivory, 8.4, 7.6, 0.0, 1.25, 2.0, 1.25]
  - [Cap2, ivory, 13.4, 7.6, 0.0, 1.25, 2.0, 1.25]
  - [Inductor, graphite, 10.9, 4.5, 0.0, 2.5, 2.0, 1.2]
  - [Crystal, silver, 34.55, 12.8, 0.0, 2.5, 3.2, 0.6]
  - [Regulator, charcoal, 10.9, 7.6, 0.0, 2.5, 2.5, 0.75]
  - [Diode, charcoal, 6.6, 4.5, 0.0, 3.6, 1.65, 0.95]
  - [Passive, ivory, 18.3, 4.1, 0.0, 0.8, 1.6, 0.8]
  - [Flash, charcoal, 19.1, 14.3, 0.0, 3.0, 2.0, 0.6]
  - [LED, amber, 4.8, 16.2, 0.0, 0.8, 1.6, 0.6]
  - [Tab1, silver, -1.0, 6.775, 1.2, 0.6, 0.55, 0.92]
  - [Tab2, silver, -1.0, 14.225, 1.2, 0.6, 0.55, 0.92]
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
| Castellated contact rows · Two twenty-way rows and three DEBUG contacts | unmatched |
| Solder lands · TP1 through TP6 underside | unmatched |
| Micro-B socket · USB with four shell joints | unmatched |
| Processor · RP2-B1, RP2040 family | unmatched |
| QSPI flash · 2 MB seller claim | unmatched |
| Crystal · Metal package beside processor | unmatched |
| Switch · BOOTSEL | unmatched |
| Indicator · LED | unmatched |
| Regulator section · IC, inductor and capacitors by USB | unmatched |
| Surface passives · Multiple sizes, values unknown | unmatched |

[Package notes](oomp_normalized/README.md)

## Assembly

Check the board revision, connectors and clearances on a sample before fitting. The CAD describes the external interface. Internal wiring remains unverified.
<!-- oomp:readme:end -->
