# Terra review of the five-board trial

On 23 December 2026 Terra completed one interface study and logged four
specific blocks. The trial advanced through all five IDs. I compared the
five definitions with the populated records and the queue history, then
rechecked the INA226 against the selected no-welding item. The four
remaining decisions below use Terra's saved evidence.

| Board and source definition | Result | Follow-up |
| --- | --- | --- |
| [PCA9685](../config/part_details/electronic_breakout_output_motor_servo_controller_pca9685_pwm_16_channel_blue_pcb_aliexpress/working.yaml) | Blocked | The recorded 0.1 inch servo spacing is a potential independent check within a bank. Verify the bare sides, the end contacts and the four banks. Preserve the six address links separately. |
| [MAX3232](../config/part_details/electronic_breakout_interface_serial_rs232_ttl_max3232_db9_female_blue_pcb_aliexpress/working.yaml) | Blocked | Four TTL joints and nine staggered DB9 tails are visible. The 31.3 × 28 mm claim may include the shell. Establish the bare outline before scaling. |
| [INA226](../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/working.yaml) | Reviewed with corrections | The bare rear and dimensioned artwork agree on VIN, GND, GND, VOUT. The two bores share the 16 mm axis. |
| [W5500](../config/part_details/electronic_breakout_interface_ethernet_spi_w5500_rj45_green_pcb_aliexpress/working.yaml) | Blocked | The PCB and assembly have separate stated sizes. The jack hides one row of tails and part of the outline. A view that locates both rows is still needed. |
| [ACS712 20 A](../config/part_details/electronic_breakout_sensor_current_hall_effect_acs712_20a_blue_pcb_aliexpress/working.yaml) | Blocked | All five joints are visible on the rear. A generic image may show a different range. Confirm a matching board and a scale for the angled photo. |

## INA226 review

[Selected item](https://www.aliexpress.com/item/1005010311920166.html) · [Overview](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/README.md) · [Print survey](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [Pin CSV](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/oomp_normalized/presentation/pinout.csv)

The square ALERT pad and the two mounting holes orient the rear photo.
The guide shows all nine printed names. Each ground has an independent
schematic label pending continuity checks. The 27 × 20 mm outline uses
seller artwork. The gallery differs by 0.1 mm and the shunt reads R010
in the photo versus R10 in the artwork. Confirm the shunt, power path,
VBUS connection, copper, drills and actual dimensions on a sample.

![INA226 survey](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina226_cjmcu_226_red_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## Next pass

The shared OOMP checkout became unavailable during verification. A
local connector-only copy in `build/oomp_connector_check` uses OOMP
revision `627a0ac991ab799115f15324e6882b0e05a86f4c`. The 13 referenced
connector symbols and footprints matched their manifests after line
ending normalization. The shared checkout is available again and passed
the [library check](../kicad_agents/TERRA_FULL_INGEST.md#local-oomp-library)
for all 13 sets. Terra can use the default path.

The [full retry plan](../kicad_agents/full_retries.csv) covers 52
outstanding blocks. Follow the [full retry goal](../kicad_agents/TERRA_FULL_INGEST.md#full-retry-goal).
The [live results](terra_studies.md) change as Terra records each review.
