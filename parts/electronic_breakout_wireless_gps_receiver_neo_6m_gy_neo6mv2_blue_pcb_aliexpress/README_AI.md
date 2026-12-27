<!-- oomp:readme:start -->
# NEO-6M GPS receiver carrier with ceramic antenna · AI notes

Part ID `electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/76eeb6](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress) · BIP39 **ivory interest retire general** · MD5-6 `76EEB6`

[Exact item](https://www.aliexpress.com/item/1005013551770988.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 25 × 35 mm

[Taxonomy record](../../navigation/electronic/breakout/wireless/gps_receiver/neo_6m/gy_neo6mv2/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress`.

## Evidence and checks

Blue GY-NEO6MV2, VCC RX TX GND, separate wired patch, four corner holes and a fifth opening opposite the row. Rejected black five-pin alternative 1005013110344503.

**Front reference** · {&#x27;image&#x27;: &#x27;Gallery 3 front 800 square. Hold out fifth opening.&#x27;, &#x27;corners_px&#x27;: &#91;&#91;110, 305&#93;, &#91;398, 112&#93;, &#91;705, 492&#93;, &#91;414, 699&#93;&#93;, &#x27;corners_mm&#x27;: &#91;&#91;0, 0&#93;, &#91;25, 0&#93;, &#91;25, 35&#93;, &#91;0, 35&#93;&#93;, &#x27;via_px&#x27;: &#91;515, 578&#93;, &#x27;via_mm&#x27;: &#91;10.68, 32.24&#93;, &#x27;error_px&#x27;: 3}

**Scale** · Selected carrier dimensions in description. Gallery 3 and 4 match on corner layout, fifth hole and square VCC pad. Reflect rear X once. Allow 0.5 mm cross-face residual for two 3 px readings at about 0.075 mm per pixel. Recheck with --via-reflection x. Assume 1.6 mm thickness and square corners. Unknown material and tolerances.

**Check** · Gallery 3 VCC to GND at &#91;221,249&#93; &#91;250,230&#93; &#91;279,211&#93; &#91;309,191&#93; span 7.59 mm. Rear span 7.50 versus 7.62 on candidate strip. Front bore centres &#91;154,309&#93; &#91;391,151&#93; &#91;420,655&#93; &#91;660,485&#93;. All nine common features within 0.17 mm. Use rear centres.

**Holes** · Rear inner widths imply 3.41 to 3.52 mm for four corners, fifth opening 4.25 mm. Front widths x126 to 181 at y309, 365 to 417 at 151, 392 to 449 at 655 and 633 to 688 at 485 suggest 3.67 to 3.85 mm including uncertain rims. Fifth x483 to 547 at 578 gives 4.35 mm. Model rear estimates. Neither seller 3 mm claim nor old item 2 mm used. Minimum web about 0.35 mm. Check before mounting.

**Contacts** · Four unpopulated contacts. Represent four rear rectangles as unidentified patches, no continuity assumed. Upper left rear patch in front coordinates from pixels &#91;539,368&#93; &#91;611,318&#93; &#91;644,359&#93; &#91;565,411&#93;, roughly 3.8 by 6.9 mm. Other patches similar.

**Clearance** · Front shield near &#91;412,400&#93;, antenna connector &#91;607,513&#93;, cell &#91;196,370&#93; and eight-lead device &#91;304,508&#93;. Approximate envelopes. Verify height and allow cable and external patch clearance.

Header up on front. Millimetres right and down from upper left. Bores right and up from centre.

### Connector study · 2026-12-27 · GY-NEO6MV2

- GUXINWAY Store 1005013551770988. Selected GY-NEO6MV2. Gallery 1 repeated in 7 shows a separate ceramic patch, lead, loose straight strip and four open contacts.
- Gallery 2 and 4 show the rear with four exposed rectangles. Gallery 3 has GY-NEO6MV2, apparent NEO-6M-0-001, VCC RX TX GND left to right. Gallery 5 and 6 show the assembly from other angles.
- Description panels 1 to 6 repeat gallery. Panel 7 store message. Seller calls it GY-GPS6MV2 and gives 25 by 35 mm, 3 mm mounting aperture, separate 25 mm square antenna, EEPROM, battery, LED, 9600 baud and 3 to 5 V. Generic Logic ICs fields. No manual seen.

Confirm shield, connector type, power and serial levels, opening diameters, thin edges, fifth opening purpose and rear patch construction.

### Physical checks

- Confirm the additional circular feature and its diameter, location and whether it is a through hole; confirm all four corner hole centres and board dimensions against a measured specimen.
- Verify antenna connector family and clearance, and receiver marking before CAD modelling.

Header left to right then rear patches across each row. Shield up. Header at top. Rear patches projected through board. VCC RX TX GND and four rear positions. Rear reflected once. Square pad at left on front.

Shield on front. Antenna socket at lower right. OOMP straight four-position 2.54 mm strip has symbol, footprint and model. Check fit. No local NEO-6M match. Net assignments of rear patches, receiver suffix, antenna type and logic voltage.

### Seller gallery

- Gallery 1 and 7 selected kit, 2 rear, 3 close front, 4 underside, 5 and 6 angled fronts. Seller says 25 by 35 mm and 3 mm mounting aperture.

### Discrepancies

- Description names GY-GPS6MV2. Use selected marking GY-NEO6MV2. Earlier item claimed 2 mm mounting holes. Do not transfer.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)

### Previous registration · 2026-12-27

[Item 1005010581779247](https://www.aliexpress.com/item/1005010581779247.html) · 1 PCS NEO-6M option

Original item still returned page not found. Re-registered against a live selected kit. Blue GY-NEO6MV2, VCC RX TX GND, separate wired patch, four corner holes and a fifth opening opposite the row. Rejected black five-pin alternative 1005013110344503.
<!-- oomp:readme:end -->
