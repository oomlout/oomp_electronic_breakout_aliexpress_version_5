<!-- oomp:readme:start -->
# MH-M18 Bluetooth stereo audio receiver · AI notes

Part ID `electronic_breakout_wireless_bluetooth_audio_receiver_mh_m18_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/01533e](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_bluetooth_audio_receiver_mh_m18_black_pcb_aliexpress) · BIP39 **access okay nation desert** · MD5-6 `01533E`

[Exact item](https://www.aliexpress.com/item/1005012967387276.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_wireless_bluetooth_audio_receiver_mh_m18_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_wireless_bluetooth_audio_receiver_mh_m18_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 16 × 23 mm

[Taxonomy record](../../navigation/electronic/breakout/wireless/bluetooth/audio_receiver/mh_m18/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_wireless_bluetooth_audio_receiver_mh_m18_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_wireless_bluetooth_audio_receiver_mh_m18_black_pcb_aliexpress`.

## Evidence and checks

Selected M18. Gallery 7 IC reads MH-M18 1826 and description 19 reverse reads MH-M18. Six castellations, four auxiliary pads and printed antenna distinguish the M18 from USB M28/M38 boards and serial radio modules.

**Source** · Seller gallery 7 gives nominal 16 x 23 mm, contact pitch 2.45 mm and indicated hole diameter 0.9 mm.

**Estimate** · Bottom contact first centre about x 1.5 mm and y 22.5 mm. Right-side four pad centres about x 15.3 mm, starting y 13.4 mm at approximately 2.45 mm spacing, estimated from angled photo. Thickness and corner radius illustrative. Verify pitch, castellation profiles and side-pad positions on a sample.

Component face, antenna up and six-contact edge down; X right Y down from upper left.

### Connector study · 2026-12-29 · M18

WAVGAT M18 selected; enlarged gallery 7 shows MH-M18 marking, 16 x 23 mm outline, six lower-edge contacts and four unlabelled pads along right side. Excludes USB M28/M38 variants.

### Physical checks

- Establish actual castellation spacing, end offsets, side-pad functions, PCB thickness, RF keepout, output levels and mute behaviour.

Bottom left to right and right side top to bottom; bottom row mirrors labelled underside. Component face with antenna up and six contacts at bottom. KEY MUTE VCC GND L R; four unidentified side contacts. Location markers only, no contact copper or castellated profile.

Selected MH-M18 with printed antenna; family 5 W claims are not established for this option. Four side pad functions, RF keepout, supply range, output levels and mute logic remain unverified.

### Seller gallery

- Description 4–6 give a six-pin table and external key network. No mechanical holes visible. Gallery 7 states 0.9 g.

### Discrepancies

- Family power and amplifier claims cover multiple products. M18 diagram shows external amplification. Verify the unusual 2.45 mm annotation independently.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
