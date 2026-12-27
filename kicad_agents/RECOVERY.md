# Recover a blocked registration

Start with the current source YAML and open the exact registered item first
in the visible in-app browser. Check the selected option at normal browsing
speed. Leave a shared verification or access failure to the user. For routine
work follow [supplementary research](SUPPLEMENTARY.md) and
[queue blocks](TERRA_FULL_INGEST.md#blocked-boards). Preserve the current
registration unless the user has requested a replacement or correction.

## Replacing an inaccessible item or correcting a revision

Finish the pending queue before applying one migration. Confirm the original
item and reason in the blocked log. A regional restriction affects that
location only. Choose an accessible primary with matching function, model,
PCB colour and layout. Check the actual variant, both faces, labels, fitted
parts, channel count, option photos, specifications, expanded description
and any manual. Record differences such as the HW-184 seven-pin row. Treat
the replacement as a fresh study. Do not claim interchangeability.

Write a request in the ignored build directory. This example describes the
CAN change and is historical. Use live values from the current registration.

```yaml
old_id: electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress
original: https://www.aliexpress.com/item/1005012221661652.html
url: https://www.aliexpress.com/item/1005010305862869.html
checked: '2026-12-27'
option: 1PCS MCP2515
seller: Shop1105166501 Store
reason: Original item reports page not found.
comparison: Blue SPI CAN carrier with MCP2515 and TJA1050. Seven host pins.
evidence: Both faces show the seven positions and four mounting bores.
conflicts: [Old report mentioned eight pins. Check wiring independently.]
```

For a misread revision, keep the same item URL and verify its actual
silkscreen. The block stage must be `variant`. Include the following
additional fields, using the corrected name and observations.

```yaml
revision: {field: taxonomy_7, before: xy_mos_v2_1, after: xy_mos_v921}
title: XY-MOS V921 MOSFET trigger switch
description: Blue module with four power contacts and two control patterns.
```

```powershell
py -3.12 -m kicad_agents.recover_listing build/request.yaml
py -3.12 -m kicad_agents.recover_listing build/request.yaml --apply
py -3.12 -m kicad_agents.study_queue next
```

Inspect the preview ID before applying. The helper archives the old listing
in `registration_history`, updates the queue and moves any part directories
together. It rejects an occupied destination, an existing study or a changed
original. Keep the dated observations and previous captures for comparison.
Refresh the open questions. Capture the new primary under the current ID.
Use fresh evidence for the geometry and distinguish any previous attempts.
Populate, check `parts_source`, then follow the normal one-ID build and
visual review. A migration creates a pending board only. Record a success
or log the specific block before moving on.

## Comparing a shared PCB in a different kit

A soil probe kit can show the reverse of a rain kit controller. Compare
the controller independently of the probe. Orient both images with the same
physical top, reflect the reverse once, and compare the exact silk, contact
order, trimmer end, indicator positions, component groups, bores and at
least one asymmetric via or trace. For an array check the entire perimeter,
end rows, intermediate joints and individual bores. Do not tile a single
module to fill hidden areas. Record the URL, observed agreement, conflicts,
and the facts that can be used in the source YAML. Distinguish repeated
photos from independent observations. Require a scale and a held-out check
on the registered board under [geometry](GEOMETRY.md). Reject ambiguous
revisions and transfers based on the controller chip alone.

## Measuring a specimen

Copy the [PM1B form](specimens/pm1b.yaml) or [YL38 form](specimens/yl38.yaml) to the ignored build directory.
Use a verified sample of the selected option. Identify the instrument,
reading error, source and orientation. Measure outside edges, thickness,
each bore and all solder centres in mm. Use front top left, X right and
Y down, even for rear measurements. Measure component heights separately
above and below the PCB. Include a straight-on photo with an in-plane rule
and record the signal order independently.

```powershell
py -3.12 -m kicad_agents.specimen "config/part_details/$id/working.yaml" build/sample.yaml
```

The command prints a proposal without editing the definition. Recheck
orientation, contact IDs and count, bore sizes, edge clearance, protrusions
and measurements against the photos. Resolve different bore diameters
individually. Copy reviewed inputs and uncertainty into the source YAML,
including any required CAD overrides. Use the [normal retry and audit](TERRA_FULL_INGEST.md#blocked-boards).
Do not assign signal names from mechanical measurements alone.

## Decisions from the seven-board review

| Board | Evidence used | Physical check still needed |
| --- | --- | --- |
| [NEO-6M GPS](../config/part_details/electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress/working.yaml) | New primary. Four mounting bores and a separate fifth opening. | Bore sizes, thin webs, antenna clearance and four unidentified rear patches. |
| [MCP2515 CAN](../config/part_details/electronic_breakout_interface_can_bus_spi_mcp2515_tja1050_blue_pcb_aliexpress/working.yaml) | New primary. Both sides show seven host contacts on HW-184. | Terminal order, header edge clearance and link wiring. |
| [MQ-2](../config/part_details/electronic_breakout_sensor_gas_mq_2_flying_fish_blue_pcb_aliexpress/working.yaml) | New primary. First and third views agree on two shared bores. | Confirm board colour, supply, bent strip reach and heights on both faces. |
| [XY-MOS V921](../config/part_details/electronic_breakout_output_switch_mosfet_pwm_trigger_xy_mos_v921_blue_pcb_aliexpress/working.yaml) | Corrected revision from readable rear marks. Both groups of power contacts are visible. | Check fitted terminals and bore clearances before mounting. |
| [MAX7219 display](../config/part_details/electronic_breakout_output_display_led_matrix_max7219_four_module_red_led_blue_pcb_aliexpress/working.yaml) | Registered input tile compared with [a complete rear view](https://createlabz.store/products/40-008). | Confirm the remote end, all sixteen bores, intermediate bridges and tile clearances. |
| [Rain interface](../config/part_details/electronic_breakout_sensor_rain_comparator_interface_analog_digital_blue_pcb_aliexpress/working.yaml) | The soil kit comparison showed the controller front only. | [Measure the six joints](specimens/yl38.yaml) and openings on the correct revision. |
| [PM1B tester](../config/part_details/electronic_breakout_input_remote_control_servo_tester_purple_pcb_aliexpress/working.yaml) | The converter has four extra edge contacts. The fitted tester obscures the second face. | [Measure the checker](specimens/pm1b.yaml) including the knob and bent header. |

The [live review report](../report/terra_studies.md) records which packages passed
the catalogue checks. None of these comparisons certifies the electrical design
or the physical fit of a delivered unit.
