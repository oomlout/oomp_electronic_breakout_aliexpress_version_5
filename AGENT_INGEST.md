# Ingest one AliExpress breakout

For a blocked board, see [recovery](kicad_agents/RECOVERY.md) for matching shared PCBs, checking measurements or carrying out an explicitly requested registration change.

Give Terra just this instruction, replacing the bracketed ID.

> Read AGENT_INGEST.md and ingest <oomp_id>. Show the contact sheet.

Work in this checkout. Use PowerShell. Do one board at a time. Never process an unrequested ID. For the [Terra catalogue queue](kicad_agents/TERRA_FULL_INGEST.md#blocked-boards), either verify the current ID or log its unresolved block and continue to the next pending ID. The agent gathers evidence. The local build reads saved YAML and does no supplier research.

## 1. Find the record

```powershell
$id = '<oomp_id>'
Get-Content -Encoding UTF8 -LiteralPath "config/part_details/$id/working.yaml"
.\make $id --plan
```

**If the YAML contains relay_count, read [AGENT_RELAY.md](AGENT_RELAY.md) now.** It covers the evidence, accepted contact maps and the scope for a fresh mixed-connector implementation. A worksheet alone is an incomplete relay intake.

Copy the exact ID from the request. The plan prints the definition, URL and missing model inputs. If the definition is absent or the ID differs, ask for the correct ID. Keep the existing taxonomy and any manual fields.

## 2. Open the configured listing first

1. Use the **in-app browser**. Open the exact `webpage_aliexpress` from the YAML in a visible tab. In Computer Use, use `cua.createBrowserTab("iab", url, {visible:true})` with that URL. Reuse the exact item tab if already open. For this primary check use the configured item directly. After checking it, follow [supplementary research](kicad_agents/SUPPLEMENTARY.md) for missing facts about registered boards.
2. Check the live URL still contains the configured numeric item ID. For a multi-option listing, actively select and read back each configured option before deciding there is a mismatch. Use the option names shown on that listing. Size and Current Range apply only when present. A title can advertise unavailable options. Confirm the product title, selected variant, gallery and description actually belong to that item. A page title by itself is insufficient. A country home page or a page of recommendations is a failure. Dismiss an optional overlay with its close control if necessary.
3. **Stop the build** if the URL is missing, the item or photos fail to load or the variant conflicts. In the Terra queue log the block and continue with the next ID. For a single intake, or if sign-in, verification or a shared outage prevents further work, leave the tab available, follow the browser's handoff instructions and ask for help. For a missing item in a research trial, record comparison leads separately. Never bypass access controls or use a substitute to clear a block.
4. When help is needed, adapt this message to the actual issue.

> I can’t verify AliExpress item <number> in the in-app browser because <reason>. Please open <exact URL> there, clear any prompt and tell me when the product and photos are visible, or send screenshots from that item.

5. After the user replies, check the same tab and item again or use their supplied evidence with its origin recorded. If still blocked, stay paused. If the page works but an individual marking is hidden, record it as unknown. Never substitute a similar module.

### Local listing capture

Use [the capture helper](kicad_agents/CAPTURE.md) when collecting web details.
Keep each item's seller images and text in its ignored `parts/<id>/web_aliexpress/`
folder. Check the selected option in the visible listing before capture.
Record decisions and evidence in the source YAML so builds remain reproducible
without these local files.

## 3. Read the evidence before editing

- Inspect each gallery thumbnail in order. Hover to zoom into markings. Read the expanded seller **Description** and **Specifications**. Ignore the AI overview, reviews and related products. Save concise observations with the image number, seller, selected option, date and conflicts. Distinguish a pack count from a per-board count. Leave live prices out.
- Zoom the selected option itself, even if it duplicates a gallery thumbnail. Record observed text verbatim, including header labels, silk references and part codes. Keep selected voltage, photographed markings and confirmed hardware separate. Add the manual URL if shown, with review status.
- Fix one component-side orientation. Follow arrows parallel to each edge. With the screws along the top, width is parallel to the row and height is perpendicular. Never sort the two numbers by size. Name the edge with the main connector. Read both faces. Mirror the reverse once when the same edge stays at the top. Distinguish large mounting holes from connector pads, vias and panel bushings. Count holes on both faces. Keep dimensions out of the taxonomy. Preserve the PCB colour token and any relay channel count. Put dimensions in breakout_pcb_width and breakout_pcb_height and explain conflicting evidence in geometry_evidence.
- For photo estimates prefer a straight-on view with a known outline. Scale X and Y separately. For a documented pitch or span, a calibrated angled image, multiple views or a nonrectangular PCB, use the [measurement and outline guide](kicad_agents/GEOMETRY.md). Record the reference span and calculation, confidence and open checks. Never claim an estimate as a measurement. For a top-left point (u, v) on a W by H PCB, store the hole at [u − W/2, H/2 − v] in mm. Leave tolerances, materials, exact part numbers, current limits and unseen traces unresolved without evidence.
- Use the local electronic catalogue to identify **component** IDs and test [provisional pitch assumptions](kicad_agents/GEOMETRY.md#provisional-connector-scale). Check each proposed ID exists, with compatible pitch and package. A visually similar model is a candidate. Keep unmatched rows. Do not use the catalogue to replace the listing evidence.

```powershell
py -3.12 -m kicad_agents.oomp_library
py -3.12 -m kicad_agents.component_candidates connector terminal block
```

## 4. Edit only the selected source

Edit `config/part_details/<id>/working.yaml`. No duplicate keys. Never edit populated records or generated CAD. Keep URLs and item IDs as strings. Use the examples for field shapes only. Never copy their facts.

| Field | What to write |
| --- | --- |
| title, part_number_aliexpress, variant, identity_evidence | Short board name, quoted listing number, distinguishing features and confirmation of the item |
| sources, listing_review | Primary listing URL, observations and conflicts. Preserve the configured option. |
| supplementary_reviews | Dated comparison records, direct links, matches, conflicts, permitted uses and open checks. Keep candidate values separate from build inputs. |
| breakout_pcb_width, breakout_pcb_height, thickness_mm, corner_radius_mm, hole_diameter_mm | Bare PCB in mm as numbers. Any explicit study assumptions go in geometry_evidence |
| photo_metrology.provisional | When using inferred pitch, record the local connector candidate, conditional pitch, visual basis, limits and any second connector check. Use named observed centres, drawing-only markers and the provisional review procedure. |
| mounting_holes, coordinate_system, geometry_evidence | Centre-origin pairs, +Y up. Mixed studies support up to sixteen equal bores. For seven or more use two separated rows on a wide rectangular carrier. Follow the [bore and contact checks](kicad_agents/TERRA_FULL_INGEST.md#dimensioned-views-and-unidentified-holes) before modelling them. |
| electronics | Function, placement_assumption, matching_notes and unknowns |
| components | One mapping per component group with item, quantity if known, marking, status and optional oomp. Use candidate, unmatched or matched with evidence |
| interface | Choose the supported physical layout below |
| study_geometry | Optional estimated clearance solids. Box rows use name, colour, centre X, centre Y, base Z, width, depth, height. Shaft rows use name, colour, X, start Y, centre Z, radius, length towards −Y. Coordinates in mm from upper left, +Y down, Z above the PCB |
| measurements, connections and verification fields | Leave open until physical evidence is supplied. Preserve existing reviews |

**Two equal header rows** follow the [Nano layout](config/part_details/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/working.yaml). Use header_id, pitch_mm, row_spacing_mm and J1 (top) and J2 (bottom) arrays, each left to right. The generator numbers counterclockwise from upper right.

**One screw terminal row** follows the [motor controller layout](config/part_details/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress/working.yaml). Set kind to screw_terminal, terminal_id to a local OOMP ID, pitch_mm, pad_inset_mm from the lower edge and J1 left to right. Add orientation, numbering, row_order, model_note, a legend per pin and up to four short survey pairs. The connector is centred. A candidate model is unverified. Quote unusual labels. Use T1, T2 and so on for genuinely unknown labels if positions are known.

**Relay boards** follow [the relay guide](AGENT_RELAY.md). Preserve accepted contact names. A fresh dual run includes the required generator work for mixed connectors.

**Single or independent rows** can use the explicit mixed connector recipe.
See [Terra full ingestion](kicad_agents/TERRA_FULL_INGEST.md) for orientation,
candidate land patterns, clearance solids and the additional audit.

**Visible positions with unknown functions** can support a physical study.
Use the [evidence checklist and photo calculator](kicad_agents/TERRA_FULL_INGEST.md#physical-evidence).
For a dimensioned face, save the [calibration and observed rows](kicad_agents/GEOMETRY.md#straight-on-view)
and run `py -3.12 -m kicad_agents.photo_measure "config/part_details/$id/working.yaml"`
before building. Check the rear for exposed tails when a socket hides its
mating contacts. Label the tails explicitly and keep unverified plug order,
jumper state and polarity out of the wiring claims.
Before using positional aliases, check both faces and any PCB artwork
in the expanded description. Match asymmetric features such as a square
pad and a bore pattern. Use explicit dimension arrows in preference to
pixel estimates. Keep H1, H2 etc. for mounting bores. Give repeated
legends unique signal IDs and use `interface.pin_names` for display.
Check the survey, pin table and CSV agree on every label.
For a regular connector row with identifiable centres but no supported land
pattern see [surveyed rows](kicad_agents/TERRA_FULL_INGEST.md#surveyed-rows).
Keep the fitted connector in the inventory. Never substitute solder lands
for a header or omit known copper to clear a DRC error.

**Independent solder contacts** require a separate evidence check for position,
copper and drill. When only the positions are supported, follow the
[contact drawing procedure](kicad_agents/TERRA_FULL_INGEST.md#solder-contact-locations)
before blocking a board. Preserve every position, label, size estimate and
uncertainty. Never shift contacts, shrink copper or relax KiCad rules to pass.

**Other layouts or insufficient evidence** can produce a worksheet only after the listing evidence loads. For a [full study run](kicad_agents/TERRA_FULL_INGEST.md#remaining-catalogue-run), implement and test the missing layout support. A worksheet remains incomplete. Never force a board into the wrong layout, invent holes or create unsupported pins. For mixed studies with no located bores, use an explicit empty `mounting_holes` list, explain why in `interface.mounting_note` and omit an unknown diameter. Keep supplier CAD and hand-traced designs separate from the generated interface. Do not infer a full circuit from appearance.

### Connector drawing

Use straight leaders with short 45-degree bends as in the
[five-board pinout sheet](report/pinout_examples/contact_sheet.png).
Follow each coloured line from the numbered marker to its name. Check
the neighbouring pin and the matching pad, signal and description in
the table. Keep the marker at the measured position. For close rows
check that the inner labels are legible and clear of other contacts.
See [layout-only refreshes](kicad_agents/TERRA_FULL_INGEST.md#pin-guide-layout).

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

- A failed build is incomplete. Check the first error. Correct supported source values or generator defects, then rerun the same ID. If still blocked in the Terra queue, record the exact failure and action needed with `study_queue block` and continue. If a generated file was edited, preserve it and report its path. Never delete generated.json or clear the board to force a run.
- Use Python 3.12 with PyYAML and Pillow, Inkscape on PATH, KiCad with STEP models and the sibling repositories in [README_AI.md](README_AI.md). For clearance solids the local dependency is `py -3.12 -m pip install --target build/cadlib cadquery-ocp-novtk==7.9.3.1.1`. The ignored build folder holds this optional dependency.
- A missing library, unsupported footprint or unhandled geometry needs a generator change. Describe the issue and preserve the record. Never replace the requested board with an example.
