<!-- oomp:readme:start -->
# USB-C PD trigger board with voltage selection · AI notes

Part ID `electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/811014](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress) · BIP39 **library level bonus short** · MD5-6 `811014`

[Exact item](https://www.aliexpress.com/item/1005008115495704.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 23 × 11.5 mm

[Taxonomy record](../../navigation/electronic/breakout/power/usb_c_pd_trigger/selectable_voltage/black_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_power_usb_c_pd_trigger_selectable_voltage_black_pcb_aliexpress`.

## Evidence and checks

Seller title identifies a 12 V USB-C PD/QC trigger; board image shows 9 V, 12 V, 15 V and 20 V selection markings by small solder pads.

**Scale** · Recheck supersedes the Dec 23 visibility assessment. Gallery 2 at 800 px shows exposed black board corners flanking the socket at y644, grey wall to y651. Long arrow tips about y186 and 642 agree with the board top plane y183 to 644. No measurable extra length from shell. Width arrow spans bare board but only states 1.2 cm. Both seller sources give 23 mm length. Bare aspect predicts 11.63 mm in 2 and 11.38 in 3 vs text 11.5 and rounded diagram 12. Use 11.5. At 12 the minus centre in 3 would move 0.46 mm down. Reading allowances about 0.41 and 0.29 mm exclude lens, rounding and production error. Both photos share seller. No independent calibration. Stock 1 mm assumed in 4 mm assembly, square corners assumed. Material and tolerances unknown.

**Check** · Unused output centre span 206 px in 3 and 196 px in 2 gives 9.67 mm in both. Selector row spacing and lower via agree after rotation. Gallery 3 shows 12 individual toes at x311. From top the outer two gaps are 18 and 19 px, steps to inner bank 14 px and inner gaps about 11 px each. Use three separate groups. Gallery 2 shows both pairs of flank tabs. Gallery 6 confirms the upper pair partly hidden in 3. Verify metal edges, actual toe pitch and joints on underside.

**Contact limits** · Each output is one continuous visible silver rectangle about 58 x 26 px in 3 with two bright dimples. Centres about x580 and 611 on each. Use 2.70 x 1.22 mm display outlines. Nominal right gap 0.37 and lower gap 0.28 mm are near reading uncertainty. No board mounting bore identified. Check dimples, clearances, continuity and selector links.

Component face, USB opens left, plus upper right. X right and Y down from top left in mm.

### Connector study · 2026-12-27 · Sole pictured five-piece trigger board

Ba Ga Ya Lu Store 1005008115495704, no variant control. Specifications LOTHYE. Gallery 1 five pieces, 2 dimensioned face, 3 USB joints, 4 angled face, 5 same face as 2, 6 opposite angle. Expanded panels 1 to 3 repeat gallery 2 to 4. No underside. Linked S47d019993ad346dea54110d3b0f1dc29u.pdf generic, no footprint. Black board with two output lands, four selector pairs and one USB-C socket. Dot beside ten-lead IC at lower left, 473 upper left by glass package, chip capacitor below, possible indicator by mouth. Four fitted resistor positions beside four small selection lands. Thin line at 12V could be a link. No default or connectivity inferred.

Check actual rear, bare length and width, shell projection, tab slots, joints, output perforations and selector state. Verify polarity, voltage, charger negotiation and current on hardware before use.

### Physical checks

- Confirm 12 V selector wiring, default configuration, supported PD and QC profiles, fallback voltage, output limits and board dimensions.

USB tails down, tabs and selectors across, outputs down. Components up. USB opens left. Plus upper right. Three groups of USB joints, two pairs of shell tabs, four selector pairs and two output lands. Read from front only. T1 nearest upper edge. R at resistor end and P by voltage text.

Plug approaches from left. Output plus upper right, minus lower right. No wiring inferred. Local OOMP USB-C generic 12, TYPEC31M12 and Shou Han 16pin 2MD 073 lack local machine footprints. No tab or pin mapping accepted. T1 to T12 are exposed solder ends only. S1 to S4 are shell attachment sites. Selector R marks resistor end and P the adjacent pad. Check continuity. IC marking, default link, output dimples, actual profiles, thermal and current limits, via functions and underside.

### Seller gallery

- Photo shows voltage-labelled solder selection pads and USB-C receptacle at one end.
- Seller calls the board a boost converter; voltage is requested from a compatible source and actual behaviour must be tested.
- Seller description gives overall module dimensions 23 x 11.5 x 4 mm; image says 23 x 12 mm. Bare PCB versus socket overhang is not independently established.
- Seller describes shorting the 9/12/15/20 V pads, claims fallback to a supported lower voltage and a maximum of 5 A; operation and ratings are unverified.
- Photograph shows USB-C input and two large output lands marked plus and minus.

### Discrepancies

- Selector default and behaviour if a source lacks the requested profile are not established by the listing.
- Seller text gives 11.5 mm width while dimensioned image gives 12 mm.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
