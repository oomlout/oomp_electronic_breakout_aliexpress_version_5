# Five geometry recovery cases

Reviewed 23 December 2026 using only the configured AliExpress items. Each source definition retains the observations, orientation and limitations. The contact counts below refer to drawing markers. The studies assume a 1.6 mm board. Measure a specimen before making a fixture or wiring the module.

[Terra instructions](../kicad_agents/TERRA_FULL_INGEST.md#metrology-goal) · [Measurement guide](../kicad_agents/GEOMETRY.md) · [Full queue](terra_studies.md)

## 53 · MCP23017

The 38 × 23 mm drawing fixes the port spacing and mounting bores. The rotated rear legends distinguish the exposed row from the socket tails. Check the cable, address bridges and electrical continuity on a specimen.

[Item 1005008105806886](https://www.aliexpress.com/item/1005008105806886.html) · [Source YAML](../config/part_details/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/README.md) · [Print survey](../parts/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [CSV](../parts/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/oomp_normalized/presentation/pinout.csv)

32 drawing-only contacts. No DRC violations or ERC errors. 32 isolated pin labels in the unwired schematic.

![Survey for MCP23017](../parts/electronic_breakout_interface_gpio_expander_i2c_mcp23017_16_channel_blue_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## 84 · DRV8833

The six positions on each side can be read in the rotated face-on image. Using the 18.4 mm text instead of the 18.5 mm arrows moves the right row about 0.09 mm. The rear labels are recorded separately. Check which end is up and confirm ULT and EEP before wiring.

[Item 1005012665166822](https://www.aliexpress.com/item/1005012665166822.html) · [Source YAML](../config/part_details/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress/README.md) · [Print survey](../parts/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [CSV](../parts/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress/oomp_normalized/presentation/pinout.csv)

12 drawing-only contacts. No DRC violations or ERC errors. 12 isolated pin labels in the unwired schematic.

![Survey for DRV8833](../parts/electronic_breakout_output_motor_dc_driver_drv8833_dual_channel_black_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## 88 · L9110S

Two rear views agree on four motor joints, six control joints and four bores. Checks against a stated 3 mm bore differ by 0.24 and 0.39 mm. The estimated 0.6 mm minimum edge web is smaller than the reading uncertainty. Verify 28 × 21 mm versus 29.2 × 23 mm and measure before drilling.

[Item 1005011874313792](https://www.aliexpress.com/item/1005011874313792.html) · [Source YAML](../config/part_details/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress/README.md) · [Print survey](../parts/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [CSV](../parts/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress/oomp_normalized/presentation/pinout.csv)

10 drawing-only contacts. No DRC violations or ERC errors. 10 isolated pin labels in the unwired schematic.

![Survey for L9110S](../parts/electronic_breakout_output_motor_dc_driver_l9110s_dual_channel_blue_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## 40 · INA219

Both faces favour 16.4 mm over the 16 mm graphic at 20 mm width. The mounting ears, two notches and centre tongue are photo estimates. Check socket retention, plug order, terminal polarity and shunt rating.

[Item 1005007039602344](https://www.aliexpress.com/item/1005007039602344.html) · [Source YAML](../config/part_details/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/README.md) · [Print survey](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [CSV](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/oomp_normalized/presentation/pinout.csv)

14 drawing-only contacts. No DRC violations or ERC errors. 14 isolated pin labels in the unwired schematic.

![Survey for INA219](../parts/electronic_breakout_sensor_power_monitor_current_voltage_ina219_dual_side_connector_red_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## 37 · VL53L0X V2

The dimension extension lines and the FRONT and BACK panel support a 25 mm tip-to-tip span. The two views give a mean interval of 2.55 mm. Check the estimated 3.4 mm bores, the roots of both ears, optical clearance and actual signal levels.

[Item 1005008119148487](https://www.aliexpress.com/item/1005008119148487.html) · [Source YAML](../config/part_details/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/README.md) · [Print survey](../parts/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [CSV](../parts/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/oomp_normalized/presentation/pinout.csv)

6 drawing-only contacts. No DRC violations or ERC errors. 6 isolated pin labels in the unwired schematic.

![Survey for VL53L0X V2](../parts/electronic_breakout_sensor_distance_time_of_flight_vl53l0x_v2_purple_pcb_aliexpress/oomp_normalized/presentation/survey.png)
