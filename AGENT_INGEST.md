# Ingest one AliExpress breakout

Give Terra just this instruction, replacing the bracketed ID.

> Read AGENT_INGEST.md and ingest <oomp_id>. Show the contact sheet.

Work in this checkout. Use PowerShell. Do one board at a time. For a requested list, finish and verify each ID before starting the next. Never process an unrequested ID. A blocked listing pauses the batch. The agent gathers evidence. The local build reads saved YAML and does no supplier research.

## 1. Find the record

```powershell
$id = '<oomp_id>'
.\make $id --plan
Get-Content -Encoding UTF8 -LiteralPath "config/part_details/$id/working.yaml"
```

**If the YAML contains relay_count, read [AGENT_RELAY.md](AGENT_RELAY.md) now.** It covers the evidence, accepted contact maps and the scope for a fresh mixed-connector implementation. A worksheet alone is an incomplete relay intake.

Copy the exact ID from the request. The plan prints the definition, URL and missing model inputs. If the definition is absent or the ID differs, ask for the correct ID. Keep the existing taxonomy and any manual fields.

## 2. Open only this listing

1. Use the **in-app browser**. Open the exact `webpage_aliexpress` from the YAML in a visible tab. In Computer Use, use `cua.createBrowserTab("iab", url, {visible:true})` with that URL. Reuse the exact item tab if already open. Do not use a search tool, HTTP client, archive, mirror, related listing, alternate seller or external browser.
2. Check the live URL still contains the configured numeric item ID. For a multi-option listing, actively select both values in `listing_selection` before deciding there is a mismatch. Read Size and Current Range back from the page. A title can advertise unavailable options. Confirm the product title, selected variant, gallery and description actually belong to that item. A page title by itself is insufficient. A country home page or a page of recommendations is a failure. Dismiss an optional overlay with its close control if necessary.
3. **If the URL is missing, the item or photos fail to load, the variant conflicts, or AliExpress asks for verification or sign-in, pause the task immediately.** Leave the tab available. Follow the browser's handoff instructions if manual interaction is needed. Ask the user for help and wait. No searching elsewhere, guessing, bypasses, worksheet builds or edits while blocked.
4. Use this message, adapted to the actual issue.

> I can’t verify AliExpress item <number> in the in-app browser because <reason>. Please open <exact URL> there, clear any prompt and tell me when the product and photos are visible, or send screenshots from that item.

5. After the user replies, check the same tab and item again or use their supplied evidence with its origin recorded. If still blocked, stay paused. If the page works but an individual marking is hidden, record it as unknown. Never substitute a similar module.

## 3. Read the evidence before editing

- Inspect each gallery thumbnail in order. Hover to zoom into markings. Read the expanded seller **Description** and **Specifications**. Ignore the AI overview, reviews and related products. Save concise observations with the image number, seller, selected option, date and conflicts. Distinguish a pack count from a per-board count. Leave live prices out.
- Zoom the selected option itself, even if it duplicates a gallery thumbnail. Record observed text verbatim, including header labels, silk references and part codes. Keep selected voltage, photographed markings and confirmed hardware separate. Add the manual URL if shown, with review status.
- Fix one component-side orientation. Follow arrows parallel to each edge. With the screws along the top, width is parallel to the row and height is perpendicular. Never sort the two numbers by size. Name the edge with the main connector. Read both faces. Mirror the reverse once when the same edge stays at the top. Distinguish large mounting holes from connector pads, vias and panel bushings. Count holes on both faces. Keep dimensions out of the taxonomy. Preserve the PCB colour token and any relay channel count. Put dimensions in breakout_pcb_width and breakout_pcb_height and explain conflicting evidence in geometry_evidence.
- For photo estimates use a straight-on view with a known outline. Scale X and Y separately. Record the reference span and calculation, confidence and open checks. Never claim an estimate as a measurement. For a top-left point (u, v) on a W by H PCB, store the hole at [u − W/2, H/2 − v] in mm. Leave tolerances, materials, exact part numbers, current limits and unseen traces unresolved without evidence.
- Use the local electronic catalogue only to identify **component** IDs. Check each proposed ID exists, with compatible pitch and package. A visually similar model is a candidate. Keep unmatched rows. Do not use the catalogue to replace the listing evidence.

```powershell
Get-ChildItem ..\oomp_electronic_version_5\parts -Name -Filter 'electronic_connector_terminal_block_*'
```

## 4. Edit only the selected source

Edit `config/part_details/<id>/working.yaml`. No duplicate keys. Never edit populated records or generated CAD. Keep URLs and item IDs as strings. Use the examples for field shapes only. Never copy their facts.

| Field | What to write |
| --- | --- |
| title, part_number_aliexpress, variant, identity_evidence | Short board name, quoted listing number, distinguishing features and confirmation of the item |
| sources, listing_review | Exact listing URL, observations and conflicts. No substitute evidence |
| breakout_pcb_width, breakout_pcb_height, thickness_mm, corner_radius_mm, hole_diameter_mm | Bare PCB in mm as numbers. Any explicit study assumptions go in geometry_evidence |
| mounting_holes, coordinate_system, geometry_evidence | Centre-origin pairs, +Y up. Four grid holes, two diagonal holes or a left/right pair in one row |
| electronics | Function, placement_assumption, matching_notes and unknowns |
| components | One mapping per component group with item, quantity if known, marking, status and optional oomp. Use candidate, unmatched or matched with evidence |
| interface | Choose the supported physical layout below |
| study_geometry | Optional estimated clearance solids. Box rows use name, colour, centre X, centre Y, base Z, width, depth, height. Shaft rows use name, colour, X, start Y, centre Z, radius, length towards −Y. Coordinates in mm from upper left, +Y down, Z above the PCB |
| measurements, connections and verification fields | Leave open until physical evidence is supplied. Preserve existing reviews |

**Two equal header rows** follow the [Nano layout](config/part_details/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/working.yaml). Use header_id, pitch_mm, row_spacing_mm and J1 (top) and J2 (bottom) arrays, each left to right. The generator numbers counterclockwise from upper right.

**One screw terminal row** follows the [motor controller layout](config/part_details/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress/working.yaml). Set kind to screw_terminal, terminal_id to a local OOMP ID, pitch_mm, pad_inset_mm from the lower edge and J1 left to right. Add orientation, numbering, row_order, model_note, a legend per pin and up to four short survey pairs. The connector is centred. A candidate model is unverified. Quote unusual labels. Use T1, T2 and so on for genuinely unknown labels if positions are known.

**Relay boards** follow [the relay guide](AGENT_RELAY.md). Preserve accepted contact names. A fresh dual run includes the required generator work for mixed connectors.

**Other layouts or insufficient evidence** get a worksheet. Never force a board into the wrong layout, invent holes or create unsupported pins. Report what prevents a full study. Keep supplier CAD and hand-traced designs separate from the generated interface. Do not infer a full circuit from appearance.

### Connector drawing

Keep board dimensions in geometry fields. Keep known PCB colour and variant in taxonomy. The size of a seller option stays in the evidence.

Add `interface.pin_descriptions` keyed by each connector signal. Describe the observed function in a short phrase. Identify unknown positions by location. Use `pin_names` for silk aliases, `port_label` for a documented port and `pinout_note` for a short verification note. For two parallel headers store J1 and J2 in physical left-to-right order. The generator counts counterclockwise from the upper right, then turns the drawing so pin 1 is at the upper left. Keep unlocated connectors separate.

Review `presentation/images/pinout.pdf` and the PNG and SVG beside it. Compare each leader, pin name, pad and description with `presentation/pinout.csv`. Follow the [OOBB print style](https://github.com/oomlout/oomlout_oobb_version_5/blob/main/presentation/STYLE.md) with one title, a white page, fine teal leaders and yellow at pin 1. Keep the outline and table side by side. Omit slide banners, cards and breadcrumb headings.

Display the board link as `oom.lt/<six lowercase MD5 digits>` and target this repository’s `parts/<id>` folder. Check the four BIP39 words and MD5-6. Link a verified OOBB holder separately. Preserve legacy holder folder names in `config/holder_links.yaml` and flag fit discrepancies. Do not claim a public redirect has been registered.

## 5. Build and review

```powershell
.\make $id --plan
.\make $id
```

In cmd.exe use `make <oomp_id>`. This runs population, staging, CAD, renders, STEP, checks, drawings, CSVs, printable pages, thumbnails and both READMEs for one definition when its inputs support a study. It refreshes the root index. Wait for the exit code. A worksheet is a partial result. The script prints the output mode and verifies records and hashes. To check again without rebuilding use `.\make $id --check`.

1. Open the printed contact sheet. Check the knob or connectors are fully visible, the mounting count and dimensions agree, and the top and reverse sides mirror correctly. Compare the numbered labels to pinout.csv and the actual gallery.
2. Open the part README. Verify the candidate links, unresolved inventory and source notes. Inspect working.kicad.drc and working.kicad.erc under oomp_normalized/oomp. Count and explain warnings. An isolated label can be expected on a connector-only schematic. Never suppress it to claim success.
3. Report the exact item, outputs, verification result, remaining uncertainties and links to the YAML, README and printable PDF. Embed `parts/<id>/oomp_normalized/presentation/survey.png` for a study or `contact_sheet.png` for a worksheet using its absolute path. Check the oom.lt link, four BIP39 words and six hexadecimal MD5 characters against the generated record. Do not commit or push. Continue only with the next requested ID.

## Recovery

- A failed build is not a completed intake. Check the first error. Correct only supported source values, then rerun the same ID. If a generated file was edited, preserve it and report its path. Never delete generated.json or clear the board to force a run.
- Use Python 3.12 with PyYAML and Pillow, Inkscape on PATH, KiCad with STEP models and the sibling repositories in [README_AI.md](README_AI.md). For clearance solids the local dependency is `py -3.12 -m pip install --target build/cadlib cadquery-ocp-novtk==7.9.3.1.1`. The ignored build folder holds this optional dependency.
- A missing library, unsupported footprint or unhandled geometry needs a generator change. Describe the issue and preserve the record. Never replace the requested board with an example.
