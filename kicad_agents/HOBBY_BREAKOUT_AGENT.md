# Hobby breakout intake agent

For a full study of an already registered board, use
[Terra full ingestion](TERRA_FULL_INGEST.md) with its exact OOMP ID.

Work from the AliExpress repository root. Read [AGENTS.md](../AGENTS.md),
[AGENT_INGEST.md](../AGENT_INGEST.md) and the [source definition guide](../config/part_details/README.md).
Use the [shortlist](../report/hobby_breakouts.md) to identify the requested items.
Register new boards and skip boards already in the catalogue. Report skips
separately from verified populated records. Leave unresolved CAD work
for detailed ingestion. Relays require the full study below.

## Terra goal for the first fifteen

```text
/goal Reread kicad_agents/HOBBY_BREAKOUT_AGENT.md. Resume ranks 001–015 using next-target --through 15. Skip existing boards including 001 without editing them or stopping. Continue with 002. Verify each new item in the visible in-app browser, register and populate it, then check its plan. Pause and ask if listing evidence fails. Complete the 014 relay study. Run catalogue --through 15 --require-accounted and report populated, skipped and unresolved ranks separately. Stop before 016. No Make All, commit or push.
```

## Start or resume

Use PowerShell with Python 3.12, PyYAML and the project's usual sibling OOMP
repositories. Run the helper as a module from this checkout.

```powershell
function Invoke-BreakoutIntake {
    py -3.12 -m kicad_agents.hobby_breakout_agent @args
    if ($LASTEXITCODE -ne 0) { throw "Breakout intake failed. Review this rank." }
}
Invoke-BreakoutIntake catalogue --through 15
Invoke-BreakoutIntake next-target --through 15
$rank = '002'  # Set this to the returned target on each iteration.
```

1. Run `next-target --through 15` again after each completed or skipped
   rank. The first pending target after 001 is 002, HC-SR04. Skip lines
   require no browser visit, source changes, population or build. Never
   replace a skipped rank with one past 015. Keep the three digits in a
   quoted string. Read the matching [draft](../report/hobby_breakouts/) when
   present. Rank 015 comes directly from the report even without a draft.
   Use drafts to identify questions. A staged draft never satisfies registration.
2. Read any matching source YAML before working on that part. For a registered
   ID set `$id` to the source folder name and run `.\make $id --plan`.
   Check the exact item and selected option. Reuse an already verified current
   record on resume. Recheck its plan and any required relay outputs.
   If only population is stale and the evidence is current, repopulate it.
   If evidence needs review, reopen the configured listing before editing.
3. Preserve existing definitions, generated files and manual notes. The
   [skip list](hobby_existing.yaml) maps a quoted shortlist item number to
   an existing OOMP ID. The helper only honours it while that ID exists.
   Rank 001 is explicitly skipped because the user already has an LM2596.
   Its seller item differs. Never transfer evidence between listings.
4. If a proposed ID already exists, read its source, log the skip in
   [hobby_existing.yaml](hobby_existing.yaml) using the same format and
   **continue immediately**. Do not populate that ID or invent a suffix.
   A shared chip alone is insufficient. Keep distinct variants separate,
   especially the 5 V relay and the existing 12 V relay. Investigate ambiguous
   records and pause for actual listing or option conflicts.

## Review the exact item

For a new registration the **AliExpress URL printed by target** is the configured
item from that rank's saved report row. For an existing definition use its
`webpage_aliexpress` and require agreement with the target. The first page
opened must be that exact URL in the **visible in-app browser**. Follow
[the evidence procedure](../AGENT_INGEST.md#2-open-the-configured-listing-first).
Verify the numeric item ID, actively select the intended variant and read
back the labels. Check the selected image, every gallery thumbnail, zoomed
markings, expanded description and specifications. Separate seller claims
from observations. For a kit, identify the actual breakout PCB.

**Pause the entire run immediately** if the page, evidence, selection or
images fail, the requested variant conflicts, or sign-in or verification
intervenes. Keep the tab available and ask the user for help with the exact
URL. Resume at the same rank. No edits, builds, skipping ahead, other
listings, Amazon, external CAD, searches or direct network requests while
blocked. Follow the intake guide for user-supplied screenshots. A hidden
individual marking on an otherwise usable image may be recorded as unknown.

## Register one reviewed board

For a new item, write a temporary UTF-8 YAML file at
`build/hobby_breakouts/<rank>.yaml` after review. Create that directory as
needed. Replace every placeholder. Use 2–11 lowercase taxonomy tokens for
levels 3–13. Follow the [seven catalogue branches](../config/part_details/README.md#breakout-taxonomy).
Choose `input`, `interface`, `microcontroller`, `output`, `power`, `sensor` or
`wireless`. Use separate fields for each level, such as
`[output, motor, stepper, driver, <model>, <colour>_pcb]`. Group displays
and audio under output, clocks under interface, and physical measurements
under sensor. When the helper suggests a corrected path, fix the temporary
taxonomy and retry that rank with the same evidence. Keep the PCB colour
last when known. The helper supplies the electronic, breakout and aliexpress
tokens, rank, item number, URL and listing reference.

```yaml
taxonomy: ['<function>', '<family>', '<model>', '<colour>_pcb']
title: '<concise board name>'
description: '<purpose, protocol and distinguishing features in one or two sentences>'
variant: '<specific board or option within the listing>'
identity_evidence: '<image number and visible features that identify this board>'
listing_review:
  checked: 'YYYY-MM-DD'
  item: '<exact numeric item ID as quoted text>'
  store: '<seller name>'
  selected_variant: '<exact option labels or single-option description>'
  source: '<origin of the reviewed evidence>'
  observations:
    - '<image or seller section and observation>'
  conflicts: []
open_questions:
  - '<specific check for the detailed ingestion agent>'
```

Include any further supported part details in the source definition. Use
`breakout_pcb_width` and `breakout_pcb_height` in mm, never board sizes in
taxonomy or folder names. Record orientation, uncertainty and supporting
evidence in `geometry_evidence`. Preserve existing `oobb_details` overrides.
Use `interface` only for a structured connector mapping. Put simple protocol
text in the description. Use `listing_selection` only when the page supplies
both Size and Current Range, with quoted `size` and `current_range` values.
Keep other option text in `listing_review.selected_variant`.

```powershell
Invoke-BreakoutIntake define --rank $rank --input "build/hobby_breakouts/$rank.yaml"
```

Copy the actual folder name printed by the helper into `$id`. Read the new
canonical YAML. Make all further corrections there, including new evidence
and unresolved details. Never run `define` over an existing record.

```powershell
$id = '<actual OOMP ID>'
Get-Content -Encoding UTF8 -LiteralPath "config/part_details/$id/working.yaml"
.\make $id --plan
if ($LASTEXITCODE -ne 0) { throw "Review the plan for $id" }
Invoke-BreakoutIntake populate --rank $rank
```

Confirm the plan prints the reviewed URL and selectors. The helper calls
`working_oomp_populate.main(only_part=...)` from the project root and verifies
the saved fields in `parts_source/<id>/working.yaml`, including CAD overrides
when applicable. Never edit generated records. For ordinary registrations
record the plan's missing study inputs and defer drawing and fabrication
work. A missing CAD input is acceptable for metadata registration.

## First batch checks

- **001** Skip the existing LM2596 and proceed to 002.
- **003–004** Check the actual display controller, connector and selected size.
- **006** Check USB-C and the protection circuit or separate load pads.
- **009** Verify that both sensor devices belong to the selected board.
- **013** Register the ULN2003 driver PCB in the kit. Keep motor details separate.
- **014** Read [AGENT_RELAY.md](../AGENT_RELAY.md) before opening the listing.
  Verify a 5 V single-channel optocoupler board. Require both confirmed
  selectors, integer `relay_count: 1`, separate `output`, `relay`, `1_channel`
  taxonomy tokens, and PCB colour when known. Never assume the existing
  12 V option's dimensions, contact order or wiring. If the exact selection
  cannot be established, pause and ask. Complete the full connector study
  from this option's evidence. Save changes in its YAML, rerun population
  and the plan, then run `.\make $id` and `.\make $id --check` for this ID.
  Require **Mode: interface study**. Inspect the labelled outline, signal
  descriptions, adjacent pin table, contact sheet, model, exports, checks and
  paired READMEs. Follow the repository's documentation refresh instructions
  for changed drawings. A worksheet leaves this rank incomplete.
- **015** Verify the KY-040 module and its encoder and push-switch connections.

## Close the batch

```powershell
Invoke-BreakoutIntake catalogue --through 15 --require-accounted
```

Report populated, skipped and unresolved ranks separately. With just 001
skipped the expected result is 14 populated, 1 skipped and 0 unresolved.
The stricter `--require-populated` requires all 15 and will fail on a skip.
Include each rank and OOMP ID, links to source and populated
YAML, plan gaps and outstanding questions. Report the relay study separately
with its contact sheet, pin guide, PDFs and verification result. The catalogue
check compares saved metadata. It cannot verify a browser session, prove CAD
accuracy or certify a build. If paused, identify the blocking rank, its URL
and the last completed rank. Stop before 016. Do not run Make All, commit or push.

## Separate research-only mode

Use this mode only when asked to stage offline drafts. Keep config and both
generated trees untouched. `status`, `next`, `run` and `check` operate on
research drafts. They do not advance the registration count.

1. Run `python -m kicad_agents.hobby_breakout_agent status` and
   `python -m kicad_agents.hobby_breakout_agent next`. Read the **whole**
   next row. If a requested rank already exists, check it and leave it
   intact. Stop if the next pending rank falls outside the requested set.
2. Choose one question that will help the next agent identify the right
   variant or draw it correctly. Use a second only for a separate uncertainty.
   A kit needs a specific PCB. A mixed listing needs a specific model or
   option. The sold count covers the whole listing.
3. When the row has `compare_with`, use `--comparison-note` to identify a
   concrete difference or the feature that still needs comparison. A vendor
   board can share a controller yet have different connectors. If the report
   has no comparison, omit the option. A similar function alone is weak
   evidence. Do not search for a substitute to fill an empty field.
4. Stage with the **explicit rank**, replacing the example text with the
   board-specific question. The helper preserves the report description,
   URLs, references and listing type. It labels the draft
   `listing_evidence: shortlist_only` and `status: needs_ingestion`.

   ```powershell
   python -m kicad_agents.hobby_breakout_agent run --rank 005 --question "Where do the heatsink and motor terminals extend beyond the PCB outline?"
   ```

   Repeat `--question` for a second check. For 006, distinguish a protected
   USB-C carrier with separate load pads from a charge-only version.
   For 013, focus on the ULN2003 driver PCB in the motor kit. For 014,
   keep the 5 V single-channel optocoupler target distinct from other
   relay options. Its sales figure covers the mixed listing.
5. Run `python -m kicad_agents.hobby_breakout_agent check --ranks 005` for
   the rank you just staged. Read the result before moving on. A failed check
   needs attention at that rank. Never delete an existing draft to rerun it.

Run `check --ranks` with the staged ranks to require the handoff notes.
Use `check` without ranks for a general audit that also accepts earlier
description-only drafts. For a specifically requested bulk copy, `run --limit N`
or `run --all` copies raw descriptions without the annotated review. HTML
review controls do not change the queue.

## Examples from the first Terra run

- [003 SSD1306](../report/hobby_breakouts/003_ssd1306_0_96_oled.yaml)
  has a footprint with four numbered pads. It does not identify which pad
  carries VCC or GND. Keep that question open.
- [004 TM1637](../report/hobby_breakouts/004_tm1637_four_digit_display.yaml)
  mentions a larger HT16K33 design. Treat this as a comparison only.
  The actual module PCB is unresolved. Future drafts can omit such a distant
  comparison entirely.

## Optional CAD references

Only when the user requests a separate CAD pass, use a supplied GitHub file
permalink pinned to a 40-character commit. Add these options to the same
single-rank command **before** staging.

```text
--source RANK "GITHUB_FILE_PERMALINK" --note "What the file shows and what remains uncertain."
```

A `.kicad_pcb` or `.brd` is a PCB candidate. A `.kicad_mod` or `.mod` is a
footprint only. The helper checks the header and caches the file under
`build/hobby_breakouts/<sha256><extension>`. A failed download leaves the
rank pending. Use `--source-search "What was checked and why it was excluded"`
only for an actual unsuccessful search. Omit both options when no search
was made. Never use a CAD file, a host board or Amazon to replace missing
AliExpress evidence.
