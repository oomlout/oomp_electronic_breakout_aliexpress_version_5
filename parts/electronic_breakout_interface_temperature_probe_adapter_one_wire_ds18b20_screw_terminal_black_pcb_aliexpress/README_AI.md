<!-- oomp:readme:start -->
# DS18B20 probe terminal adapter · AI notes

Part ID `electronic_breakout_interface_temperature_probe_adapter_one_wire_ds18b20_screw_terminal_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/b543c8](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_interface_temperature_probe_adapter_one_wire_ds18b20_screw_terminal_black_pcb_aliexpress) · BIP39 **relief bundle cart glue** · MD5-6 `B543C8`

[Exact item](https://www.aliexpress.com/item/1005008029184485.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_interface_temperature_probe_adapter_one_wire_ds18b20_screw_terminal_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_interface_temperature_probe_adapter_one_wire_ds18b20_screw_terminal_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23.4 × 20.3 mm

[Taxonomy record](../../navigation/electronic/breakout/interface/temperature_probe_adapter/one_wire/ds18b20/screw_terminal/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_interface_temperature_probe_adapter_one_wire_ds18b20_screw_terminal_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_interface_temperature_probe_adapter_one_wire_ds18b20_screw_terminal_black_pcb_aliexpress`.

## Evidence and checks

Seller selected DS18B20 Adapter option image shows a black adapter board with green three-way terminal, resistor and three-pin header; the sensor probe is a separate listing option.

**Seller** · Gallery dimensioned image labels board 23.4 x 20.3 mm. The photo appears to dimension the bare outline; verify on sample.

**Estimate** · Front image spans x 532..798 and y 157..389 px; hole centres about x 767 y 190 and 359. Reverse spans x 532..798 and y 421..660; mirrored terminal solder centres x 722 y 501,543,585 and header centres x 557 y 514,543,572. Separate scales give front holes x 20.7, y 2.9 and 17.7, reverse terminal x 6.7, y 6.8,10.4,13.9 and header x 21.2, y 7.9,10.4,12.8. Round and assume nominal 3.5 and 2.54 mm pitches; two independently photographed faces and image resampling may introduce errors.

**Limits** · Hole diameter 3.2 mm is a visual estimate; square corners and 1.6 mm thickness are assumptions. Photo suggests rounded corners, omitted from rectangular PCB study. Connector heights, polarity continuity and actual centre coordinates require physical measurement.

Component face up, terminal at left, three-pin header at right. Connector coordinates from upper left (+Y down); holes relative to board centre (+Y up), mm.

### Connector study · 2026-12-23 · DS18B20 Adapter

- Dimensioned gallery image shows 23.4 x 20.3 mm, two bores at right and three-position terminal on left; header on right.
- Component face labels both terminal and header DAT VCC GND top to bottom. Reverse shows three solder joints per connector; labels do not prove continuity.
- Probe and cable are separate options; image also shows two small passive components with unreadable markings.

Verify PCB geometry, solder pitches, bore diameter and coordinates, terminal/header continuity, resistor values and safe voltage on a physical sample.

### Physical checks

- Verify pull-up resistance and wiring, screw terminal and header signal labels, hole centres and PCB dimensions before connector modelling.
- Confirm both connector orders and continuity, bore dimensions, nominal 3.5/2.54 mm pitch, and fitted passive values.

Top to bottom on each connector; local pad numbers assigned for study, not verified. Component face up, terminal left, header right. Terminal DAT VCC GND; header DAT VCC GND, top to bottom. Seller 23.4 x 20.3 mm outline, positions estimated from front and mirrored rear photographs.

Component face up, terminal left and header right, both labelled DAT VCC GND top to bottom. Local 3.5 mm three-position terminal and 2.54 mm three-pin header are candidates based on approximate photo spacing, both pads-only. Terminal-to-header continuity not assumed. Native terminal STEP is unavailable in the installed KiCad library, so the candidate body is omitted and a separate approximate clearance box is used. Actual terminal wire entry, copper, connections, fitted passive values and probe electrical limits require confirmation.

### Seller gallery

- Adapter-only option is distinct from cable and adapter kits.
- Photograph shows two mounting holes and an onboard resistor; resistor value and circuit function need confirmation.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
