# AliExpress breakout boards · AI guide

[Project overview](README.md) · [Part definitions](config/part_details/README.md) · [Nano handoff](parts/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/README_AI.md)

This repository is largely AI-generated and primarily intended for further AI-assisted work. A generated file confirms that a tool ran. Physical evidence establishes whether a specific board matches it.

## Ingest one AliExpress item

Follow [the single-board agent instructions](AGENT_INGEST.md). For relay counts use the [relay study recipe](AGENT_RELAY.md). Select both saved listing options and confirm the board count before recording observations. Start with `.\make <id> --plan`, then open the exact configured item in the visible in-app browser. If it fails, pause and ask the user for help. Never substitute another source. After recording the evidence use `.\make <id>`, then review the printed contact sheet path. See the [terminal example](config/part_details/electronic_breakout_output_motor_dc_5_to_35_volt_5_amp_red_pcb_aliexpress/working.yaml).

## Read and edit

1. Use `config/part_details/<id>/working.yaml` as the source of truth. See the [Nano example](config/part_details/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/working.yaml). Preserve existing fields and evidence. The taxonomy determines the folder name.
2. Match a listing to the connector, IC markings, layout and revision. Store alternative PCB layouts under separate IDs. The [Easyduino comparison](references/easyduino/README.md) uses USB-C and a CP2102N. Its nets and footprints cannot verify the Mini-B / CH340G variant.
3. Record provenance for every dimension and component. Keep unknowns open. Attach scaled photos of both faces and the side, measurements, component observations and continuity logs beside the definition. The checklist records uploaded paths and SHA-256 hashes.
4. Inspect the board's `README_AI.md` for model assumptions, missing evidence, matches and check reports. The web prompt is a request for research only. Review its proposed YAML before saving.

## Build one board

From the repository root, start the local editor or build a saved definition directly.

```powershell
py -3.12 -m flask --app webserver.app run --host 127.0.0.1 --port 5703
py -3.12 action_generate_breakout.py electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress
```

The first command runs the [local checklist](http://127.0.0.1:5703/breakouts/). Use a separate terminal for the second. Dependencies include Python 3.12, Flask 3.1, PyYAML, Pillow, Inkscape on PATH and KiCad 10.99 with its 3D libraries. Set `KICAD_ROOT` for a different installation directory. Keep `oomlout_oomp_version_5`, `oomlout_roboclick` and `oomp_electronic_version_5` alongside this checkout.

The [build](action_generate_breakout.py) populates `parts_source` and `parts` before publishing a staged `oomp_normalized` directory. It checks for edited outputs against `generated.json`. Save authored changes under config. Run `py -3.12 action_generate_readmes.py` to refresh documentation alone. Handwritten notes belong outside the generated markers.

## Interpret the package

Each board gets a landscape A4 PDF at `presentation/board_reference.pdf`. Early records get a measuring worksheet with space for notes and a supplied top photograph when available. A complete header study replaces the worksheet with the rendered board, dimensions and counterclockwise pin diagram. The separate two-page survey includes the underside, schematic and components.

| Path inside `oomp_normalized` | Meaning |
| --- | --- |
| `original/source_manifest.yaml` | Check origin first. In the absence of native uploads, this may be a generated interface snapshot. |
| `original_converted/` | Native KiCad inputs copied under standard filenames. |
| `oomp/` | Independent header study, project-local symbols, footprints, STEP models, match IDs and ERC/DRC reports. |
| `presentation/` | A4 reference, summary PNG and, where available, the survey, drawings, pin map and candidate BOM. |
| `definition.sha256` | Compare with the source YAML before reusing outputs. |

## Pin numbering and checks

Connector studies produce `presentation/images/pinout.svg`, `.png` and `.pdf` from the same inventory as `presentation/pinout.csv`. See the [connector instructions](AGENT_INGEST.md#connector-drawing) for signal names, descriptions and evidence. Install PyPDF2 3.0.1 for the PDF links. Board labels point to this repository and holder links point to a separate catalogue.

For dual headers use a top view. Keep J1 (upper) and J2 (lower) arrays in physical left-to-right order. [The interface generator](breakout_interface.py) starts at the upper right, counts counterclockwise along J1, then continues along J2. For N contacts per row, board pin N+1 is J2 pad 1. The diagram turns this view 90° counterclockwise, putting pin 1 at the upper left. Use the CSV to translate board pins to local OOMP pads.

The [drawing helper](helper/dimension/breakout_board/reference.md) supports rectangular outlines with four grid holes, two diagonal holes or two holes along one horizontal edge. Convert centre-origin, Y-up coordinates to the drawing's upper-left, Y-down frame. Confirm actual holes, pitch, thickness and overhangs. The interface recipe accepts equal-length dual headers or one bottom-edge screw terminal. Both require a compatible catalogue footprint, symbol and component survey. The optional clearance solids require the dependency listed in the agent guide.

Compare pin labels, connector pad identities and physical positions after edits. Read both the DRC unconnected pads section and ERC warnings. A clean geometry check cannot verify routing or solderability. Keep circuit completion and sample sign-off open until supported by measurements and continuity evidence.
