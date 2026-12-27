<!-- oomp:readme:start -->
# MAX6675 K-type thermocouple amplifier · AI notes

Part ID `electronic_breakout_sensor_temperature_thermocouple_spi_max6675_terminal_block_blue_pcb_aliexpress`

[Part overview](README.md) · [Project workflow](../../README_AI.md)

[oom.lt/539c98](https://github.com/oomlout/oomp_electronic_breakout_aliexpress_version_5/tree/main/parts/electronic_breakout_sensor_temperature_thermocouple_spi_max6675_terminal_block_blue_pcb_aliexpress) · BIP39 **fatal tooth abstract trophy** · MD5-6 `539C98`

[Exact item](https://www.aliexpress.com/item/1005008743977083.html) · Open in the in-app browser. If it fails to load, pause and ask for help.

Edit the [source definition](../../config/part_details/electronic_breakout_sensor_temperature_thermocouple_spi_max6675_terminal_block_blue_pcb_aliexpress/working.yaml). Preserve taxonomy, evidence and unrelated fields.

[Populated record](../../parts_source/electronic_breakout_sensor_temperature_thermocouple_spi_max6675_terminal_block_blue_pcb_aliexpress/working.yaml) · [Generated record](working.yaml) · [Output hashes](oomp_normalized/generated.json)

**Catalogue status** · Interface study · 15.5 × 32 mm

[Taxonomy record](../../navigation/electronic/breakout/sensor/temperature/thermocouple/spi/max6675/terminal_block/blue_pcb/aliexpress/) · [Local checklist](http://127.0.0.1:5703/breakouts/electronic_breakout_sensor_temperature_thermocouple_spi_max6675_terminal_block_blue_pcb_aliexpress)

## Source and build

[Manifest](oomp_normalized/original/source_manifest.yaml) · [Original PCB](oomp_normalized/original/working.kicad_pcb) · [Converted PCB](oomp_normalized/original_converted/working.kicad_pcb) · [OOMP project](oomp_normalized/oomp/working.kicad_pro) · [Matches](oomp_normalized/oomp/matches.json) · [Footprint table](oomp_normalized/oomp/fp-lib-table) · [Library licence](oomp_normalized/oomp/libraries/LICENSE.md)

Source origin — generated mixed connector interface. OOMP project is a separate interface study. No supplier CAD or verified internal circuit implied.

Rebuild from the repository root with `.\make electronic_breakout_sensor_temperature_thermocouple_spi_max6675_terminal_block_blue_pcb_aliexpress`.

## Evidence and checks

Seller selected MAX6675 option and images show the terminal-block board.

**Scale** · Primary 6 rear, bare plane excluding pale wall. Start at minus corner and reflect X once. Apply Jin Hua PCB dimensions. Four pixels for edges and joint bases, roughly 0.30 mm per end plus corner uncertainty for a 0.75 mm span test. Conservative calculator allowance 1.18 mm excludes source uncertainty and distortion. No verified tolerances, material or thickness. Assume square corners and 1.6 mm laminate.

**Aspect** · Trace near edge of opening A to L in gallery 6. Projected extents 3.91 by 3.89 mm, radii 1.93 to 2.10 mm around H1. Estimate 4 mm diameter. Outer ring spans about 6.5 mm. No plating assumption. Allow room for fastener head and isolation from nearby circuitry.

**Contacts** · Header intervals about 2.51, 2.63, 2.60 and 2.43 mm. Outer span 10.17 vs 10.16 candidate, Y 30.57 to 30.74. Straighten at 30.65 with rounded 2.54 pitch. Terminal span 7.57 with 0.10 Y drift. Use mean Y 2.08. Confirm spacing, 1.35 mm header edge clearance, pad shape and drill centres. Do not take the raised tail tips as holes.

**Clearance** · Estimate bent lead extension about 6 mm beyond header edge. Assume block height 12.4 above board from comparison 14 overall. Check the larger assembly claim, wire access, tool clearance and overhang.

Terminal above header, plus left. Millimetres right and down from top left. Opening right and up from centre.

### Connector study · 2026-12-27 · MAX6675

Realpoy Module Wholesale Store 1005008743977083. Changed Color from Cable to MAX6675 and read back. Gallery 9 is the selected board, repeated in 2. Gallery 1 and 8 include accessories, 7 is the probe. Gallery 3 to 5 show the terminal, central plated-looking opening, eight leads, one chip passive, bent pins and both polarity marks. With terminal up and pins down, gallery 9 reads GND VCC SCK CS SO from left. Plus at left by screw block, minus at right. Rear 6 has MAX6675 K type text, plus on GND side and square pad at SO. Case appears to read MAX6675 ISA, suffix uncertain. One expanded description image repeats the module and claims SPI, DC 5 V, 50 mA, 4 g, 0.25 degree C steps, accuracy +/-1.5 degrees C and -200 to 1300 degrees C versus test range 0 to 1023 degrees C. Storage claim -50 to 150 degrees C. No use of these as limits. Specifications list Voltage Regulator and replace values with Temperature sensor. Generic two-page manual lacks a model number.

Check actual PCB size, centre opening, connector spacing, polarity, ground paths and drive levels on a sample. No cable in selected option.

### Physical checks

- Verify PCB and terminal dimensions, polarity, five-pin signal labels and MAX6675 package marking.

Left to right on header then left to right at terminal. Terminal up, plus left, header down. GND VCC SCK CS SO then TC_P TC_N. Rear solder bases projected to front. SO has square pad.

Cable entry toward top, screw access from above. Header projects beyond lower edge. Short and long OOMP five-pin bent header models both have 2.54 mm grid, symbol and STEP. Exact reach and drills unknown. Two-pole OOMP terminals at 3.5 and 5 mm conflict with 7.57 mm estimate. No local 7.5 or 7.62 mm two-pole candidate or exact MAX6675 found. Thermocouple continuity, polarity, logic levels, IC suffix, range, passive value and connector ratings.

### Seller gallery

- Blue PCB has a green two-position screw terminal at one end and five-pin header at the other.
- Seller separately offers a cable and a complete set.

[Pin guide](oomp_normalized/presentation/images/pinout.pdf) · [Vector drawing](oomp_normalized/presentation/images/pinout.svg) · [Pin numbers and local pads](oomp_normalized/presentation/pinout.csv) · [Component evidence](oomp_normalized/presentation/bom.csv) · [Board checks](oomp_normalized/oomp/working.kicad.drc) · [Electrical checks](oomp_normalized/oomp/working.kicad.erc)
<!-- oomp:readme:end -->
