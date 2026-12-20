# Relay intake for Terra

Follow [AGENT_INGEST.md](AGENT_INGEST.md) and this relay recipe. Work in the AliExpress checkout. The goal is the same deliverables as the [motor study](parts/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_30_5_mm_width_26_5_mm_height_red_pcb_aliexpress/README.md). Use its [YAML](config/part_details/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_30_5_mm_width_26_5_mm_height_red_pcb_aliexpress/working.yaml) for depth of research. The relay uses its own layout below.

## Select, inspect, record

1. Run `.\make $id --plan`. Open only its exact URL in the visible in-app browser. Click the configured **Size** thumbnail even if the default looks similar. Ensure **Current Range** has the configured voltage. Read back both labels and count the actual relay cases. A new selection can reload the image, change the voltage or scroll the page. Move the mouse off the image to see the whole board. If the page, selection or images fail, pause the entire task and ask for help. Never search elsewhere.
2. Use the image that appears when selecting Size. Inspect every gallery thumbnail, option diagram, expanded seller Description and Specifications, then zoom the selected image in sections. Record the image number or option name beside each observation. Distinguish family claims, option-specific photos, and physical measurements. A coil marked 5VDC in a photo of a 12V selection is a discrepancy. Transcribe both. Do not assert delivered voltage, isolation, load ratings or safe wiring.
3. In the component-side view rotate the screw row to the **top**. Width follows that row. Height runs from screws to controls. Read both arrows, even on an angled board. In the earlier two-way trial the 39 mm arrow was parallel to the screws, the 51 mm arrow ran front to back and the legacy ID said 49 × 38. Verify again, explain any conflict and keep the original ID. Never reuse dimensions, jumper position or hole pattern between sizes.
4. Zoom every bank, including the area between relays and control pins. Read case codes, header and jumper legends, optocoupler codes, Q, D and R references, indicator labels, resistor markings, and any polarity graphics. A pin label can be legible even when its electrical function is unverified. Use a separate inventory row for each observed family. Count screws separately from three-pole blocks. Distinguish a jumper header from a shunt. Record missing views, obscured parts and open questions. Do not turn an unreadable marking into a matched part.
5. Search the local component catalogue for exact IDs for each reasonable candidate. Record why a candidate is plausible or rejected. Reject incompatible contact forms, coil voltages or packages. Keep unverified IDs as candidates. Never identify NO, NC or common by convention. The generator labels unknown positions K1_T1, K1_T2, K1_T3 etc. They indicate physical order only.

## Fill the existing working.yaml

Preserve taxonomy, URL, listing number, relay_count and listing_selection. Follow the general guide for title, variant, identity_evidence, sources, listing_review, geometry_evidence, electronics, components and open checks. Set `listing_review.selected_variant` exactly to the confirmed selection, for example `'2 Way, 12V'`. Put dated observations and conflicts in separate lists.

Use numeric `breakout_pcb_width`, `breakout_pcb_height`, `thickness_mm` and `corner_radius_mm`. Explicitly record assumptions, e.g. a 1.6 mm thick square-corner study with radius 0. Never put estimates in measurements. For visible bores use defensible estimated centres in centre-origin mm, +Y up, and the evidence for hole_diameter_mm. If centres cannot be supported, use `mounting_holes: []` with `interface.mounting_note` explicitly saying “Bores omitted from study, locations unverified”. Record the visible count in geometry_evidence. The empty array in that case describes the model only. Never drill guessed holes.

The following **synthetic two-channel example** demonstrates the schema. Adapt every observation, count, header, position and assumption. Keep all board-specific inputs in the YAML.

```yaml
interface:
  kind: relay_bank
  mask: Black
  orientation: Component side, output screws at top.
  numbering: Outputs first, each group left to right. Control headers follow in CSV order.
  row_order: Top row of screw blocks, then control and jumper headers.
  placement: Approximate clearance model, pitches and centres unverified.
  model_note: Provisional connector and relay fit study. No internal circuitry.
  mounting_note: Bores omitted from study, locations unverified.
  terminal_id: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm
  channel_spacing_mm: 16
  pad_inset_mm: 4
  body_rgb: [0.08, 0.36, 0.83]
  headers:
    - id: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin
      labels: [H1, H2, H3, H4]
      pad1_mm: [20, 48]
    - id: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin
      labels: [P1, P2, P3]
      pad1_mm: [7, 48]
  survey:
    - [Selection, '2 Way · 12V']
    - [Photo, 'Record the visible coil code here']
    - [Mounting, 'Bores omitted pending measurements']
    - [Check, 'Contact order and connector pitch']
study_geometry:
  basis: Estimated component envelopes for clearance only.
  channel_boxes:
    - [Relay, blue, 0, 18, 0, 15, 18, 15]
    - [Optocoupler, charcoal, 2, 34, 0, 4, 6, 3]
    - [Indicator, ivory, -4, 38, 0, 2, 1, 1]
components:
  - {item: Relay, quantity: 2, marking: 'Transcribe visible code', status: unmatched}
  - {item: Output block, quantity: 2, marking: '3 positions, 5 mm assumed', status: candidate, oomp: electronic_connector_terminal_block_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p5_mm}
  - {item: Control header, quantity: 1, marking: '4 pins, pitch assumed', status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_4_pin}
  - {item: Jumper header, quantity: 1, marking: '3 pins, pitch assumed', status: candidate, oomp: electronic_connector_header_2_54_mm_pitch_through_hole_3_pin}
```

- The terminal recipe places one candidate 3 × 5 mm pitch block per relay, centred as a bank. The minimum spacing of 16 mm accounts for catalogue courtyards. Width must cover 15 + (count − 1) × spacing. Label this approximation in placement. Numbering runs left to right by board position. Local terminal pad 1 is on the right because these connectors face up. Supply `output_labels` only with evidence, one list of three unique strings per block.
- Confirm header pin count by zoom. Use the catalogue ID ending in the actual count, e.g. `_6_pin`, and repeat it in components with status candidate. Use actual left-to-right legends wherever visible. Use H1, H2 etc. only for unreadable positions. Coordinates for pad1_mm start at the PCB upper left, X right and Y down. The next pad is 2.54 mm to the right. Keep each row inside the board and away from bores. For a missing jumper remove its header and BOM row. Use headers: [] only when no header positions can be supported and document why.
- Each channel_boxes row gives name, colour, X **offset from that channel's centre**, Y from the top, base Z, width, depth and height in mm. It repeats once per relay. Model the cases and visible smaller parts. Remove unsupported example rows. Use boxes for individual nonrepeating shapes with absolute X. Colours include blue, red, turquoise, green, silver, amber, ivory, charcoal and graphite. Treat the shapes as approximate, with no implied electrical connectivity.

## Finish each ID

Run `.\make $id --plan`, resolve every missing field, then `.\make $id` and `.\make $id --check`. Never change the code, weaken verification or substitute a worksheet. If the geometry truly cannot be represented, report the specific gap. Inspect survey.png, the one-page PDF, drawing, pinout and BOM CSVs, both READMEs, original manifest, KiCad project, bare and interface STEP, matching report, DRC and ERC. Check that the front, back and angled renders show the right count, the control side and all edges. Compare the BIP39 phrase and MD5-6 with parts/<id>/working.yaml. Report candidly which dimensions, contacts and components still need physical confirmation. Show each survey and report all requested IDs separately.
