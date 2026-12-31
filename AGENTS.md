# Part definitions

For user-requested replacement of an unavailable listing or correction of a revision, follow [recovery](kicad_agents/RECOVERY.md). Preserve the original registration and verify the new primary separately.

For connector studies, include the signal descriptions and check the labelled outline and adjacent table using the [intake guide](AGENT_INGEST.md#connector-drawing). Follow the OOBB print style. The visible `oom.lt/<code>` links to this board. Keep any holder link separate.

Keep breakout dimensions in `breakout_pcb_width` and `breakout_pcb_height` in millimetres. Omit board sizes from taxonomy fields and folder names. Retain the board colour when known, such as `red_pcb`, and a separate channel count for relay variants.

For AliExpress intake, follow [AGENT_INGEST.md](AGENT_INGEST.md). Open the exact configured item in the visible in-app browser first. For gaps in registered boards, use [supplementary sources](kicad_agents/SUPPLEMENTARY.md) after the primary check. Keep the original item and option as the identity anchor. For a single intake, pause and ask for help when evidence fails. For the [Terra catalogue queue](kicad_agents/TERRA_FULL_INGEST.md#blocked-boards), log any unresolved board-specific failure and immediately continue with the next pending ID. Pause the batch only for a shared blocker. Build only the requested IDs, one at a time, with `.\make <oomp_id>`. For a relay, follow [AGENT_RELAY.md](AGENT_RELAY.md) and require the full connector study.

Keep paired `README.md` and `README_AI.md` files in the project root and generated part folders. Put the purpose, main image, AI origin and finished-file links in the short overview. Keep provenance, reproducible commands, assumptions and open checks in the AI guide. Link existing assets in `oomp_normalized/` directly when present. Run `python action_generate_readmes.py` for a documentation-only refresh and keep manual notes outside the generated markers.

After updating drawings, run `action_documentation_regenerate.bat` to refresh the gallery, paired READMEs and navigation. Use `action_documentation_regenerate_all.bat` when the featured boards or their drawings change. It also rebuilds the packed Blender scene. Keep each board's complete dimensioned A4 sheet beneath its model; do not assemble a combined book. See [catalogue maintenance](README_AI.md#catalogue-maintenance).

Create and maintain one [source definition](config/part_details/README.md) per part in
`config/part_details/<oomp-id>/working.yaml`. Read it before starting work on that part.

- Whenever you discover or correct a part detail, update that YAML in the same task. Record dimensions, units, tolerances, hole centres, clearances, material, identifiers, references and any other inputs needed for later builds. Keep the evidence and any uncertainty with the values. Preserve unrelated fields and existing notes.
- Keep part-specific values in the definition. Pass them into reusable Python recipes, drawings, labels and helpers. Use the field names and units expected by the consumer. Check for existing `oobb_details` overrides before changing a dimension.
- Treat `parts_source/` and `parts/` as generated output. Never leave a discovery only in a generated file, a Python constant, a helper example, a research note or chat. The root `working_manual.yaml` is for older projects.
- Run `python working_oomp_populate.py` from the project root. Confirm that the new values reach `parts_source/<oomp-id>/working.yaml` and, for CAD, its `oobb_details`. Check the affected output when possible.
