# Add or update a part

Keep breakout dimensions in `breakout_pcb_width` and `breakout_pcb_height` in millimetres. Omit board sizes from taxonomy fields and folder names. Retain the board colour when known, such as `red_pcb`, and a separate channel count for relay variants.

Each part starts in `config/part_details/<oomp-id>/working.yaml`. Use **Add Item** in the web app or create the folder and file yourself. Make All discovers each file on every run.

For optional `photo_metrology`, `breakout_outline`, repeated rows, dual headers
and rear contacts, see [measurement and outline examples](../../kicad_agents/GEOMETRY.md).
Keep raw observations with the source. Use the bounding box of the bare
PCB for width and height. Mounting holes retain their own centre origin.

## Breakout taxonomy

Start with `electronic / breakout`. Use one field per level, with the branch in
`taxonomy_3`. Follow the [catalogue tree](../../navigation/electronic/breakout/)
for the family and subtype. Put the model and distinguishing options after the
family, the PCB colour last when known, and `aliexpress` in `taxonomy_14`.
Leave unused levels empty. A slash below means a new field. Underscores stay
inside a single field.

| Branch | Group by | Examples of levels after the branch |
| --- | --- | --- |
| `input` | Controls operated by a person | `touch / capacitive`, `joystick / dual_axis`, `rotary_encoder` |
| `interface` | Data, conversion, expansion and clocks | `rfid / reader`, `gpio_expander / i2c`, `timekeeping / rtc` |
| `microcontroller` | Processor board family | `arduino / nano_v3` |
| `output` | Display, sound, movement and switching | `display / oled`, `audio / amplifier`, `motor / dc / driver`, `relay / 1_channel` |
| `power` | Supply, conversion and charging | `dc_to_dc / step_down`, `dc_to_dc / step_up`, `battery_charger` |
| `sensor` | Physical quantity or phenomenon | `environmental / temperature_humidity`, `distance / ultrasonic`, `motion / pir` |
| `wireless` | Radio or positioning function | `bluetooth / serial`, `rf_transceiver`, `gps_receiver` |

Under `output / motor`, use `dc / driver`, `dc / controller`,
`stepper / driver` or `servo / controller` as appropriate. The previously
published DC speed controller retains its rating immediately after `dc`
to preserve its printed code and holder link. For new drivers put the model
before variant details such as `dual_channel`. Store the relay channel count
in its own level. Separate levels can give the same flattened ID as a single
combined field, so check the path as well as the folder name.

## Definition format

For example, save this mapping in `config/part_details/oobb_part_plate_3x3/working.yaml`.

```yaml
taxonomy_1: oobb
taxonomy_2: part
taxonomy_3: plate
taxonomy_4: 3x3
oobb_type: plate
width: 3        # OOBB grid units
height: 3       # OOBB grid units
depth: 3        # mm
run_scad: true
run_solidcraft: working_scad
```

Use one mapping per file. Start with `taxonomy_1`, then add up to `taxonomy_15`. Use lowercase letters, digits and single underscores. Quote numeric tokens and YAML keywords such as `"on"`. Join the non-empty tokens in order with underscores to get the folder name. A non-CAD part can omit `oobb_type` and the build switches.

## Keep discoveries with the part

Update the same file as soon as you learn more. Keep every part-specific dimension, tolerance, hole position, rating, material, supplier code, drawing reference and helper choice there. Record units and sources. Distinguish measured values from estimates. Supporting documents can live beside the YAML.

Use the names that the recipe reads. For a CAD part, population copies top-level fields into `oobb_details`. A recipe receives `depth` as `kwargs["depth"]`. A group such as `dimensions_mm: {pitch: 2.54}` stays nested and is available as `kwargs["dimensions_mm"]["pitch"]`. Explicit `oobb_details` fields override matching top-level fields for CAD. Define each value once unless that override is intentional. Helpers can read the original fields with `helper.catalogue.lookup(part_id)`.

## Verify the result

Run `python working_oomp_populate.py` from the project root. Check the values in `parts_source/<oomp-id>/working.yaml`. Run `python action_make_all.py` for the full build. See [CAD building](../../CAD_BUILDING.md#part-definitions) for recipe selection.

Population reads the source files without rewriting them. Changes made only in generated `parts_source/` or `parts/` files can disappear on the next build. Renaming or removing an input leaves any old generated folders on disk.

Older projects can still supply entries in the root `working_manual.yaml`. To migrate one, copy its fields to the new definition with the same taxonomy, then remove that entry from the old list. A duplicate ID in both locations stops population before output is written.
