# AliExpress breakout boards

[Open the local board checklists](http://127.0.0.1:5703/breakouts/) · [Add a board](http://127.0.0.1:5703/add?family=breakout) · [Definition format](config/part_details/README.md)

## Arduino Nano compatible · AYWHP V3.0

[Reference package](parts/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/oomp_normalized/README.md) · [Source record](config/part_details/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/working.yaml) · [Printable contact sheet](parts/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf)

[![Nano header study](parts/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/oomp_normalized/presentation/contact_sheet.png)](parts/electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress/oomp_normalized/presentation/contact_sheet.png)

This study covers the external 30-pin interface. The [variant manual](https://manuals.plus/ae/1005006783113375) describes more than one USB option. Check the exact Mini-B sample, the bridge marking and the PCB revision before relying on its geometry. The pin names use the [classic Arduino pinout](https://docs.arduino.cc/resources/pinouts/A000005-full-pinout.pdf). The mounting holes follow the optional KiCad Nano pattern. The headers face upwards to illustrate the fit. No internal traces have been inferred.

The separate [Easyduino Nano comparison](references/easyduino/README.md) includes a full USB-C / CP2102N circuit. Keep its parts list, layout and netlist separate from the Mini-B / CH340G evidence.

## Workflow

1. Start the local server from this folder with `py -3.12 -m flask --app webserver.app run --host 127.0.0.1 --port 5703`. Choose **Breakouts → Add breakout**. Taxonomy creates the stable ID. Use a new variant for a different PCB.
2. Open a checklist row, enter a value and save. Structured fields take YAML. Follow the Nano definition for the two header rows, dimensions in millimetres and top view coordinates. State which dimensions are estimates. An entered field indicates availability only.
3. Attach top, bottom and side views with a scale, measurements, component observations and continuity checks. Upload native KiCad files from a single-sheet project as they become available. The uploader records relative paths and SHA-256 hashes beside the definition. Use the same orientation and identify the exact sample in the review fields.
4. Choose **Populate & generate this board**. A minimal definition can be populated before CAD exists. The current drawing recipe supports rectangular boards with two diagonal or four corner holes. The interface recipe models two straight equal-length header rows with a compatible OOMP footprint. Supply the same field structure as the Nano, including a component survey, before running it. Verify any other shape separately.
5. Review the generated package. Native uploads go to `original` and `original_converted` on rebuild. Until then a generated interface snapshot is explicitly identified in `source_manifest.yaml`. The OOMP header study is independent of the incoming circuit. The build protects edited outputs. Keep authored data in config.
6. Record continuity evidence for each net, inspect ambiguous markings, compare PCB and schematic netlists, review DRC and ERC, and record what was verified. A generated drawing, a matched connector and a verified physical sample are separate milestones.

The Nano can also be rebuilt directly.

```powershell
py -3.12 action_generate_breakout.py electronic_breakout_microcontroller_arduino_nano_v3_ch340g_mini_usb_aliexpress
```

Tested with Python 3.12, Flask 3.1, PyYAML, Pillow, Inkscape on PATH and KiCad 10.99 with its 3D libraries. Set `KICAD_ROOT` to the KiCad installation folder if needed. The existing OOMP setup uses neighbouring checkouts of `oomlout_oomp_version_5`, `oomlout_roboclick` and `oomp_electronic_version_5`. Use this local editing server only on a trusted machine.
