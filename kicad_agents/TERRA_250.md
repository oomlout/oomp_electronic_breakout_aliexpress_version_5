# Terra prepares the YAML, Astra handles open questions

Use this pass when asked to draft the registered N001–N250 boards. Work from
the AliExpress repository root. [AGENTS.md](../AGENTS.md), the
[source guide](../config/part_details/README.md), [intake](../AGENT_INGEST.md)
and [study techniques](TERRA_FULL_INGEST.md) still apply. This page sets the
stopping point and queue commands for the draft pass.

Run `.\terra_250.bat next` to start or resume. The launcher shows the first
pending board in rank order. Terra does the research and writes the definition.
The launcher checks inputs and tracks progress. Use one writer at a time.
Leave earlier blocks, duplicates and reviewed studies alone.

## One board at a time

1. Set `$rank` to the returned N-number and `$id` to the parent folder name of
   the printed YAML. Read that file first and run `.\make $id --plan`.
   Preserve existing work, including the registration evidence and manual overrides.
2. Open the exact AliExpress item first in the **visible in-app browser** at
   normal browsing speed. Check the selected variant, gallery, both faces,
   expanded description and specifications following [intake](../AGENT_INGEST.md).
   Reuse a [capture](CAPTURE.md) for measurement after matching the live images.
   Keep the original option and URL. For a relay use [the relay guide](../AGENT_RELAY.md).
3. Write the dated `study_review` in the same YAML. Quote the ISO date. Use the
   registered `variant` as `option` once confirmed. Record any alternate displayed
   wording and the photo references under `evidence`. Keep the original labels.
4. Complete the useful details before chasing gaps. Establish the view, outline,
   scale, connector positions in physical order, mounting evidence and visible
   components. Record `geometry_evidence`, the calibration where applicable,
   `electronics`, `components`, `interface`, descriptions for every contact and
   supported `study_geometry`. Use [geometry methods](GEOMETRY.md) and
   [mixed connectors](TERRA_FULL_INGEST.md#make-an-interface-study).
   Good structural examples include [one header](../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_gas_bme680_purple_pcb_aliexpress/working.yaml),
   [two rows](../config/part_details/electronic_breakout_microcontroller_esp32_c3_supermini_usb_c_black_pcb_aliexpress/working.yaml)
   and [provisional scale](../config/part_details/electronic_breakout_sensor_power_monitor_voltage_divider_25_volt_blue_pcb_aliexpress/working.yaml).
   Derive all values from the current board.
5. If a material fact is missing, do one focused [supplementary search](SUPPLEMENTARY.md)
   and try the applicable recovery method. Save useful partial findings in the
   source even when geometry is impossible. End the search when further results
   repeat the same evidence. Move on after one supported correction of a failed
   check unless new evidence changes the diagnosis.

## Decide small differences locally

Use the best-supported reading for the same physical board. Keep one short
note giving the competing value, chosen value and reason beside the field.
Do not send Astra a question just for the following differences.

| Observation | Terra's decision |
| --- | --- |
| A seller rounds a 22.3 mm edge to 22 mm | Keep the calibrated estimate and the seller's nominal size. For overall outline comparisons, about 0.5 mm or 2% of the span, whichever is larger, is a useful guide when the same endpoints and layout agree. |
| A photo has a different colour cast, logo, silk abbreviation or unimportant package suffix | Keep the selected board's markings, preserve aliases and describe the likely function with a qualifier. |
| Passives are unreadable or an exact library match is missing | Record visible families and unmatched parts. Omit unsupported values. Use approximate envelopes or location-only contacts where supported. |
| A known contact has an uncertain function | Keep a distinct position and describe what is visible and how to verify it. Avoid inferring continuity between contacts. |

The outline guide is a research heuristic only. Keep the actual reading error
and all geometry checks. It never sets a manufacturing tolerance or permits
moving a hole, changing pitch, averaging revisions or borrowing dimensions
from a different carrier. A case dimension cannot establish the bare PCB.
Leave voltage, polarity, isolation, current limits and fit unverified without
evidence. A missing optional detail can stay unknown.

## Save the outcome and keep going

For a complete draft run `.\terra_250.bat ready $rank`. This checks identity,
study evidence, worksheet gaps, photo calibration when supplied, pin descriptions
and the in-memory drawing plan. It populates and checks only this board's metadata.
Read the result. A failed check leaves this board pending.

Send Astra only issues that materially affect the study, such as a changed
option, hidden PCB outline, incompatible pin order, missing scale, unsupported
geometry or a persistent validator error. Save partial evidence first. Keep
the YAML parseable and correct syntax errors before moving on. Replace the
three strings with actual findings.

```powershell
.\terra_250.bat ask $rank --stage "Geometry" --reason "Housing hides PCB edges" --evidence "Selected gallery view shows the case and header only" --needed "Obtain a scaled open-case photo matching this revision"
```

The command checks partial metadata and records any diagnostic alongside the
question. Both successful commands print the next board. Continue immediately
in the same session. Never repeat a saved question. If authentication, a shared
outage or a missing common dependency prevents further work, leave the board
pending and pause for help. Follow the browser handoff for verification.

Checkpoints live in `report/terra_250.json` from the first outcome. Run
`.\terra_250.bat next` after interruption to reconstruct the [report](../report/terra_250.md).
An edited ready source reopens automatically. End when no pending drafts remain.
Report ready drafts, Astra questions and earlier blocks separately. Leave the
full intake log unchanged. No rendering, Make All, commit or push.

## Astra follow-up and later builds

When asked, work through **Questions for Astra** in the report. Read the YAML
and answer the specific question. Follow the same primary and supplementary
rules. Save the correction, then run `.\terra_250.bat resolve $rank`. The
same ready checks apply. An unresolved question remains on the list. Earlier
blocks belong to [the original queue](NEXT_250.md) and retain their recovery requirements.

Only after a separate build request, use the current ready list and the
[full build and visual review](TERRA_FULL_INGEST.md#build-and-review) one ID
at a time. Use the [original N-series commands](NEXT_250.md#queue-procedure)
in their own order for final reviews and unresolved blocks. A draft never
counts as a reviewed study.
