# Relay intake for Terra

Follow [AGENT_INGEST.md](AGENT_INGEST.md) and this relay recipe. Work in the AliExpress checkout. The goal is the same deliverables as the [motor study](parts/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress/README.md). Use its [YAML](config/part_details/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress/working.yaml) for depth of research. Build from the evidence for this option. No relay generator or prior package is included.

## Select, inspect, record

For a single N-queue product with no SKU controls, confirm that the product has fully loaded, the specifications and description agree on the board and the gallery shows a single design. Record `listing_selection.single: Single pictured module` and the same exact variant in the review and capture. Document the absence of controls in `selector_evidence`, count cases and record `coil_evidence`. Do not use this route when a requested voltage needs verification by selector, or when selection failed.

When an N-queue seller uses only **Model Number**, use the same single-selector procedure as Color below, with `listing_selection.model_number` instead of `listing_selection.color`. Match any voltage in the target to the selected value. Count each physical relay case and compare all legible coil codes independently.

For a new N-queue item with **only Color**, click the exact Color option in step 1 and use that selection for step 2. Save its literal value in `listing_selection.color`, `variant` and `listing_review.selected_variant`. Describe the available choices, absence of Size and Current Range and the readback in `selector_evidence`. Record visible case count and `coil_evidence` separately. Never manufacture a voltage selector from a USB or supply rating. Keep the two-selector checks below for the original shortlist and voltage-specific single relay targets.

1. Run `.\make $id --plan`. Open only its exact URL in the visible in-app browser. Click the configured **Size** thumbnail even if the default looks similar. Ensure **Current Range** has the configured voltage. Read back both labels and count the actual relay cases. A new selection can reload the image, change the voltage or scroll the page. Move the mouse off the image to see the whole board. If the page, selection or images fail, follow the [Terra queue block procedure](kicad_agents/TERRA_FULL_INGEST.md#blocked-boards) for a queue run. Otherwise pause and ask for help. Never search elsewhere.
2. Use the image that appears when selecting Size. Inspect every gallery thumbnail, option diagram, expanded seller Description and Specifications, then zoom the selected image in sections. Record the image number or option name beside each observation. Distinguish family claims, option-specific photos, and physical measurements. Record any conflicts between the selector and the markings. Do not assert delivered voltage, isolation, load ratings or safe wiring.
3. In the component-side view rotate the screw row to the **top**. Width follows that row. Height runs from screws to controls. Read both arrows, even on an angled board. Record dimensions only in the geometry fields. Preserve the channel count and PCB colour in the existing ID. Never reuse dimensions, jumper position or hole pattern between sizes.
4. Zoom every bank, including the area between relays and control pins. Read case codes, header and jumper legends, optocoupler codes, Q, D and R references, indicator labels, resistor markings, and any polarity graphics. A pin label can be legible even when its electrical function is unverified. Use a separate inventory row for each observed family. Count screws separately from three-pole blocks. Distinguish a jumper header from a shunt. Record missing views, obscured parts and open questions. Do not turn an unreadable marking into a matched part.
5. Search the local component catalogue for exact IDs for each reasonable candidate. Record why a candidate is plausible or rejected. Reject incompatible contact forms, coil voltages or packages. Keep unverified IDs as candidates. Check the switch symbols on the board in the listing video. Keep each physical terminal separate from the local footprint pad number.

## Contact names

Read `contact_map` in the selected definition first. Preserve an accepted map. The two-channel board has an accepted order based on the symbols at 00:07–00:08 in the listing video. With the component side up and the screws at the top, read the left block as **NC1, COM1, NO1** and the right block as **NC2, COM2, NO2**. Copy its descriptions into `interface.pin_descriptions`. Use these six distinct names in the labelled outline, table, CSV, KiCad nets and README. Keep the same physical order if the footprint's local pad numbering is reversed.

| Terminal | What it does |
| --- | --- |
| NC, normally closed | Connected to COM while the coil is at rest. The connection opens when the coil energises. |
| COM, common | The moving contact. It switches from NC to NO when the coil energises and returns to NC when released. Each block has its own common. |
| NO, normally open | Disconnected from COM at rest. The connection closes when the coil energises. |

Keep control ground separate from the switching contacts. Block numbering describes left and right position. Check which input operates each block independently. Do not claim a continuity test or transfer the order to other variants without evidence.

## Fresh build

1. Record the selected variant, references, observed labels, matched and unmatched components, connector groups, pin descriptions, outline and evidence in the requested `working.yaml`. Distinguish estimates from measurements. Keep any unsupported hole locations out of the drawing.
2. The current generator supports paired headers and a single terminal row. The dual needs mixed connectors. For the fresh dual run, implement the minimum reusable support for the observed layout from explicit YAML. Keep board-specific positions and dimensions out of Python. Use the local OOMP catalogue and keep unconfirmed footprints as candidates. Check placement, pitch, pin count and rotated pad order. Preserve the Nano and motor paths. Add regression tests. Never restore generated files or an old recipe from history.
3. Run `.\make $id --plan`, `.\make $id`, then `.\make $id --check`. Require interface study mode. A worksheet is incomplete. Verify the populated records, normalized KiCad files, matches, STEP, images, printed sheets, pin and BOM CSVs, DRC and ERC, and both READMEs. Compare contacts across all outputs and check the model against the option image.
4. Show the contact sheet and pin guide. Link the source and PDFs. Report what remains unverified. Leave other boards alone. Do not commit or push.
