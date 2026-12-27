# Local AliExpress evidence

Use one OOMP ID at a time in the visible in-app browser. A shortlist rank
also works where it is unique. Run from the AliExpress checkout.

1. Run `py -3.12 -X utf8 action_capture_aliexpress.py 85 --script`. It reads
   the source YAML, checks the item number and prints the Computer Use
   functions and two separate calls. The terminal has no access to the
   in-app session. In a fresh Computer Use session initialise the browser
   first. Run the functions from [capture_aliexpress.js](capture_aliexpress.js)
   and the printed `openAliItem` call in `cua_repl`. Reuse an existing handle
   for the same item. On later boards omit `--script` and use a fresh variable
   or reassign `item` and `receipt`.
2. Verify the seller, title and item. Select each configured option in the UI,
   read it back and inspect the enlarged option photo and gallery in order.
   Check text-only selectors too. The printed variant is the expected YAML
   value. The helper checks the option labels it can read. A missing label
   needs visual confirmation. Never edit the receipt to hide a mismatch.
   For a source variant of `Single pictured module` or
   `Single listed module; no variant selector shown.`, confirm visually that
   the loaded seller page offers one board and no selectors. The gallery
   and description download helpers allow an empty selection only for that
   exact wording with no SKU controls before and after download. If a control
   is present but unreadable, leave the missing file flagged. The MAX4466
   gallery needed two such direct saves after the one reload.
3. Run the printed `captureAliItem` call in Computer Use. It expands the two
   seller sections, collects their text, and bundles observed product media.
   If content is still loading, inspect the sections and scroll through the
   photos before retrying. If the browser cannot export its inventory,
   reload the same item once, recheck the option and repeat. Do not fetch
   files with an HTTP client or copy session cookies.
   Open the Description tab and scroll through the Pictures section to
   the next heading. If there are no panels, check that the seller content
   has finished loading. In Computer Use run the following before deciding
   the description contains only text.

   ```js
   const panels = await aliSellerPanels(item.playwright)
   nodeRepl.write([panels.selector,panels.photos.length,panels.photos.map(p=>p.width)])
   ```

   The helper first checks `#product-description img`, then checks unlinked
   images under `#nav-description` if the first locator is empty. Use the
   same helper to count and save. A page-level query on the MT3608 returned
   zero images while both browser locators found all sixteen. The rear was
   panel 14, followed by a handheld view and the dimensioned board in 16.
   Verify visible text separately. If a gallery
   download times out, check the current photo after the single reload.
   Reopen the confirmed option and save that photo before moving on.
   When the snapshot omits description text, the helper checks for a
   single distinct rendered text block in the seller description. The
   outer wrapper and inner panel can have the same ID. If the result is
   empty, compare the expanded section on screen with the receipt. Read
   the panels individually and record any missing evidence in YAML.
   Two roles can share an image stem. Verify the saved dimensions of each
   important panel in the preview or original file before taking readings.
   A strip rejected as a placeholder can still count in the panel order.
4. Verify the media. Use `preview.jpg` for saved files and
   `description_panels.jpg` for the seller's panel sequence when present.
   The second sheet preserves reported missing positions and shows
   filenames and pixel sizes, including panels stored as shared gallery
   files. Check any missing panels on the exact item. Open the saved
   originals before taking readings. A thumbnail is for navigation only.
   Some listings unload enlarged photos after each
   hover. If the bundle misses a gallery file or contains thumbnails, return
   to the top of the same item with the same option selected. Run
   `receipt = await recoverAliGallery(item, receipt)` with the JSON string
   from the capture call. This exports each enlarged image while it is
   visible. Run `nodeRepl.write(receipt)` for the updated import data.
   A linked manual may require a separate download with the browser's
   `downloadMedia` on the exact manual link. Pass that file to the importer
   with `--manual <path>`. Verify the PDF covers the selected board.
   A generic manual cannot establish dimensions or electrical ratings.
5. Pass only the returned JSON to the importer as data. In PowerShell
   use a single-quoted here-string with the JSON on its own line.
   Keep the original backslashes. Do not evaluate seller content as code.
   For a receipt already saved under the ignored build folder use
   `Get-Content -Raw -Encoding utf8 build/receipt.json | py -3.12 -X utf8 action_capture_aliexpress.py 85 --save`.
   The importer needs the temporary browser bundle on this computer.
   For repeat downloads, pass the actual browser path, including a suffix
   such as ` (1)` immediately before the extension. The importer checks
   the source name and file type. Never guess the suffix or choose an
   older copy just because its filename is shorter.

Inspect `parts/<id>/web_aliexpress/<UTC timestamp>/preview.jpg` and
`listing.json`. The JSON lists image roles, original URLs, dimensions,
SHA-256 hashes and missing items. Use the actual image for measurements.
A single file can serve multiple roles. Gallery photos may show several
models. A selected role identifies the option photo. Image-only descriptions
use numbered panels. A missing or invalid manual stays unresolved. If an
image is a thumbnail, enlarge it in the browser before relying on it.
A new folder preserves previous captures. A first capture can create the
part directory before its first build. Check the generated records and
study status separately. The cache is ignored by Git.

The cache holds unreviewed observations. Copy verified facts and uncertainties
to the [source definition](../config/part_details/README.md) and run population
as usual. Keep the per-board and shared failure rules in
[the intake guide](../AGENT_INGEST.md#2-open-the-configured-listing-first).
Changing a capture never changes the study queue or triggers a CAD build.

## When a seller diagram is missing

If the receipt lists a missing description image, inspect the expanded
panel on the same option. For example, for `description-01` use

```js
let panel = await saveAliDescriptionPhoto(item, receipt, 1)
nodeRepl.write([panel.role, panel.path])
```

Use the unchanged receipt with `--image description-01 "actual path"`.
The ordinal counts seller panels, excluding linked product recommendations.
The helper checks the item, active option and displayed panel before and
after the save. Check its pixel dimensions in the imported manifest.
If the option cannot be read or the panel changes, leave the capture
partial. Do not use a thumbnail as a dimension drawing.

If a broken seller image points to a local file on the seller's computer,
leave that ordinal missing. Do not follow the path or copy it into the
receipt. Check the same item's gallery for the diagram and record the
gap in the source YAML.

## When an enlarged gallery photo is missing

If a bundle fails after the one reload, inspect the selected option again.
The listing can reset to a different default. Use the current option label
in the product area. A review can contain the requested variant text even
when a different option is active.

Keep the original receipt. Hover the missing thumbnail and check the
enlarged photo. For one photo at a time, run this example with its actual
one-based gallery number. The helper checks the selected option and the
enlarged image against that thumbnail.

If the selected thumbnail is blank, reselect the confirmed option and
check the main photo. The [FT232RL Type-C](../config/part_details/electronic_breakout_interface_usb_serial_ft232rl_usb_c_red_pcb_aliexpress/working.yaml)
had a zero-width thumbnail but displayed a 750 px front. Match the
selected image and gallery entry by their exact image identifier before
using the helper below. Keep the original gallery numbering, including
broken entries. A shared rear requires separate evidence that the socket
and its mounting features match the selected revision. Matching side
rows alone cannot distinguish two connector variants.

```js
let saved = await saveAliGalleryPhoto(item, receipt, 4)
receipt = saved.receipt
nodeRepl.write([saved.role, saved.path])
nodeRepl.write(receipt)
```

Use the last receipt as stdin. Add `--image gallery-04 "actual path"`
to the normal `--save` command, replacing both arguments with the returned
values. Repeat the flag for each successful save. Keep these paths out of
the JSON. The importer checks the supplier host, filename, file type
and dimensions before clearing a missing role. If the browser saves a
JPEG URL as AVIF or WebP, keep the browser filename. Its stem must match
the original and its new extension must match the decoded file. Identical
missing URLs can share that file. Resized paths remain separate. Check the
pixel dimensions even for a successful export. A timeout leaves the
previous receipt intact. Check the preview and missing list. If a panel
was only read on screen, say so in YAML and leave the capture partial.
Do not download unrelated recommendations or the account sidebar.
