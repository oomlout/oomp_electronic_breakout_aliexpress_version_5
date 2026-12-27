# Supplementary research for registered boards

See [recovery](RECOVERY.md) for shared layouts and physical samples. An explicitly requested listing replacement or revision correction uses that separate procedure.

Open the exact configured AliExpress URL first in the visible in-app browser.
Read the live item number and selected option. Follow the [primary checks](../AGENT_INGEST.md#2-open-the-configured-listing-first)
for intake. Keep the original ID, URL, option, seller observations and capture
intact. A stricter user request, registration task or relay selection still applies.

For a research-only comparison, recheck the option and relevant pictures against
the existing review. Record findings in the source definition and populate.
Leave the build, review log and queue alone. A missing page can have comparison
leads only. A shared verification or access problem still requires a handoff.

## Find the missing fact

1. Name the missing feature, such as the bare PCB outline or the order of
   six pins. Zoom the actual silkscreen again. Search the model **and suffix**
   with the feature. Treat an old folder name as a search hint.
2. Prefer the maker's dimensioned drawing for this carrier. Inspect the
   drawing itself, including its title block, arrows and connector count.
   Also check specialist retailers, other AliExpress options or sellers,
   Amazon, eBay and documented CAD repositories for clearer views or
   measurements. Open the underlying source. Treat search snippets, copied
   listings and unverified library footprints as leads.
3. Establish the same face and top edge. Compare revision, colour, row count,
   pin sequence, hole pattern, socket position and asymmetric features
   such as a resistor or trimmer. Reflect the reverse once. Count duplicated
   artwork as a single observation. A shared IC or product name is insufficient.
4. Decide separately for each fact. Transfer dimensions only for a matching
   board with identifiable endpoints. Distinguish panel, carrier, assembly,
   chip and connector. Check aspect and an unused span against the primary
   image with [photo_measure](GEOMETRY.md). Record original coordinates,
   reading error and disputed values. Do not change the error to obtain a fit.
   Never average revisions. An inferred pitch stays provisional. A visible
   opening alone cannot establish mounting purpose, drill diameter or clearance.

## Record and use

Append a dated entry to `supplementary_reviews` in the source YAML. Record
`checked`, `primary`, `option`, `question`, `sources` and `next_check`.
For each source include its direct `url`, `status`, `match`, `finding` and
`use`. Use `matched` for the specified supported facts, `candidate` for
unverified correspondence and `conflict` for rejected transfers. Preserve
negative results. Store local evidence separately from primary receipts under
`parts/<id>/web_aliexpress/<date>_supplementary/` and verify Git ignores it.

Only supported values enter normal build fields. Keep conditional values
inside the review. Preserve historical notes and label any correction.
Run population and verify the reviews reached `parts_source`. In a full
intake return to [Terra's checks](TERRA_FULL_INGEST.md#physical-evidence).
The usual build, inspection and queue rules still apply. A new URL alone
never clears a block.

See the [five-board comparison](../report/supplementary_five.md) for worked examples.

## Terminal blocks hiding the joints

The [red XL4015](../config/part_details/electronic_breakout_power_dc_to_dc_step_down_xl4015_cc_cv_two_trimmer_red_pcb_aliexpress/working.yaml)
has two offset blocks. Read both contacts on the underside of each block.
Check the four corners, square and round auxiliary pair, neighbouring vias
and both inductor joints against the selected front. Record each rear in
its own image coordinates and reflect it once. Use a held-out span to
check a perspective fit. Compare the second rear independently and retain
the discrepancy between the two fits. Keep the original front centres
where they are clearer. Screw heads sit above the board and can be offset
from their solder joints. Do not scale from them.

Agreement on the terminal pattern still leaves the auxiliary functions,
trimmer assignments, ratings and solder geometry to verify. Record any
differences in coil orientation, component values and rear layout, even
when the joint positions agree.
