# Terra intake for N001–N250

For a **YAML-only pass with Astra follow-up**, use [Terra drafts](TERRA_250.md)
and `.\terra_250.bat next`. The draft queue leaves these full review checkpoints intact.

Run from the AliExpress checkout. Read [AGENTS.md](../AGENTS.md), [registration](HOBBY_BREAKOUT_AGENT.md), [source definitions](../config/part_details/README.md), [intake](../AGENT_INGEST.md) and [full ingestion](TERRA_FULL_INGEST.md). For this batch use the commands here in place of the historical numeric rank commands and fixed study queue. The user authorised both stages. Continue past individual failures as in the Terra batch rules.

[Targets](../report/next_250.csv) · [Progress](../report/next_250_progress.md) · [State](../report/next_250_state.json)

```powershell
function Invoke-Next250 {
    py -3.12 -X utf8 -m kicad_agents.next_250 @args
    if ($LASTEXITCODE -ne 0) { throw "Check the current board before advancing" }
}
Invoke-Next250 next
```

The CSV is the ordered input. Its initial status and the optional HTML shortlist decisions are separate from ingestion. Each successful outcome replaces the JSON checkpoint atomically. Run `next` after interruption or a report write failure to reconstruct the report and see the first unfinished target. Never edit a log or CSV to force advancement.

## Level of detail for this pass

Aim for a useful first reference. Once the exact board is established, choose the best supported interpretation and keep going. Minor disagreements about labels, passive values, package suffixes or rounded dimensions alone do not block a study.

- Prefer the selected variant's readable silk and photos, then matching maker material, then a comparable layout. For example, if the exact board projects to 22.3 × 52.8 mm and a related reference gives 23 × 53 mm, use the photo estimate with its scale and record the other value once in the YAML.
- Keep the original observation, estimate and short reason together in `working.yaml`. When the most likely signal is useful, give it in the pin description with a brief qualifier such as “likely”. Preserve the printed label separately. Omit unsupported optional details. Avoid repeated warnings for the same uncertainty.
- Use contact markers and approximate component envelopes where the study allows them. Keep provisional scale notices and all validation checks. Do not assume a safe voltage, polarity, isolation rating, drill size or manufactured fit. If a critical assignment is unclear, label the physical position and explain the check once. Continue with the other supported details.

## Queue procedure

1. Work only on the returned N-number. Read any existing source and check the plan. For relays including timers and controller boards with a relay, follow [the relay instructions](../AGENT_RELAY.md). Open the exact printed AliExpress URL first in the visible in-app browser. Check the live ID, options, zoomed selection, all gallery images and expanded seller sections. Follow [capture](CAPTURE.md) with the OOMP ID once known. An archive or Amazon result cannot verify the primary.
2. Check physical identity against the current catalogue. If the same design and option are already represented, read the existing definition and use `Invoke-Next250 duplicate N001 --id $existingId --evidence "..." ` with the actual match evidence. Never skip solely on chip name.
3. For a verified new board, use the reviewed YAML format in the registration guide. Supply real evidence, questions and separate taxonomy levels. Use `Invoke-Next250 define N001 --input build/next_250/N001.yaml` once. The helper assigns intake_queue_id and the listing. Read the saved source and correct it there. If already created, resume from that definition. Run `Invoke-Next250 register N001` to check the single-board plan and populate and verify the selected metadata. A relay stays pending until full review.
4. For a relay, registration saves the populated source checkpoint and returns the same N-number in the study phase. After an interruption, resume its study without registering it again. Follow [the relay instructions](../AGENT_RELAY.md) and use only that listing. For other boards, start studies once all registrations are accounted for and use [supplementary research](SUPPLEMENTARY.md) after the live primary check. Preserve the initial review. Build with `.\make $id`, run `.\make $id --check` and the study audit. Check the drawings, contact map, renders, STEP, reports and paired READMEs. Use `Invoke-Next250 review N001 --review "..."` with actual endpoint, visual, warning and uncertainty notes. The command repeats package verification and records the source and manifest hashes. Changes reopen the review.
5. Attempt supported recovery for board-specific problems. Log any unresolved failure with `Invoke-Next250 block N001 --stage "..." --reason "..." --evidence "..." --needed "..."` and continue immediately. For a shared failure such as site verification, leave the board pending and follow the browser handoff. Never substitute items or repeatedly retry blocks.
6. After drawings change, refresh catalogue documentation under AGENTS.md. When no targets remain, run `Invoke-Next250 finish` to recheck reviewed boards, gallery, navigation and individual A4 sheets. Report blocks and recovery needs separately. No Make All, commit or push.
