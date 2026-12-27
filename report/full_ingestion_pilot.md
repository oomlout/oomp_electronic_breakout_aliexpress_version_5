# Four breakout interface studies

22 December 2026 · [Terra instructions and two-board trial](../kicad_agents/TERRA_FULL_INGEST.md#two-board-terra-trial) · [Catalogue gallery](../presentation/README.md) · [A4 dimension book](../presentation/dimensions.pdf)

These studies document external connections and clearance estimates from each configured AliExpress item. They include candidate footprints, connector schematics, STEP models, component inventories and printable guides. Internal circuits, fit, continuity and operating limits still need physical verification.

| Rank | Board | Pass | Provisional PCB, mm | Size evidence | Contacts | Board code |
| --- | --- | --- | --- | --- | ---: | --- |
| 002 | [HC-SR04 ultrasonic module](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/README.md) | Pilot | 45 × 20 | Module envelope | 4 | `4f81dd` |
| 003 | [SSD1306 white OLED](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/README.md) | Pilot | 27.5 × 27.8 | Seller drawing | 4 | `c770bb` |
| 004 | [TM1637 four-digit display](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/README.md) | Test | 40 × 23 | Photo scale | 4 | `fbcdbe` |
| 005 | [L298N dual motor driver](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/README.md) | Test | 43 × 43 | Module envelope | 17 | `bfd657` |

Each build passed the single-ID check and the [study audit](../kicad_agents/check_breakout_study.py). KiCad reported zero DRC violations and zero ERC errors. The 29 isolated pin label warnings correspond to 29 external contacts with no internal circuitry asserted. These checks test consistency between files. They cannot confirm a seller's claims.

## 002 · HC-SR04 ultrasonic module

[AliExpress 1005007252904201](https://www.aliexpress.com/item/1005007252904201.html) · [Source YAML](../config/part_details/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/README.md) · [Evidence](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/README_AI.md)

The 1pcs Module photo shows the bent contact row. The model keeps a straight header land pattern and separate bent-pin clearance solids. Check the 42 × 17 mm mounting grid, transducer spacing, mode links and signal levels on a sample.

[Survey PDF](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [Pin CSV](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/oomp_normalized/presentation/pinout.csv) · [Mounting drawing](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/oomp_normalized/presentation/images/dimensions_a4.pdf) · [Component inventory](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/oomp_normalized/presentation/bom.csv) · [STEP](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/oomp_normalized/oomp/interface.step)

![HC-SR04 ultrasonic module survey](../parts/electronic_breakout_sensor_distance_ultrasonic_hc_sr04_blue_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## 003 · SSD1306 white OLED

[AliExpress 1005006141235306](https://www.aliexpress.com/item/1005006141235306.html) · [Source YAML](../config/part_details/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/README.md) · [Evidence](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/README_AI.md)

White 1pcs uses round mounting holes. The drawing gives the strongest mounting evidence of this trial, with 23.5 × 23.8 mm centres. The rectangular envelope encloses the lower flex recess. Verify the rear header and leave room for the ribbon.

[Survey PDF](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [Pin CSV](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/oomp_normalized/presentation/pinout.csv) · [Mounting drawing](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/oomp_normalized/presentation/images/dimensions_a4.pdf) · [Component inventory](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/oomp_normalized/presentation/bom.csv) · [STEP](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/oomp_normalized/oomp/interface.step)

![SSD1306 white OLED survey](../parts/electronic_breakout_output_display_oled_ssd1306_i2c_blue_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## 004 · TM1637 four-digit display

[AliExpress 1005007038100614](https://www.aliexpress.com/item/1005007038100614.html) · [Source YAML](../config/part_details/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/README.md) · [Evidence](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/README_AI.md)

With the digits facing you, the right edge reads CLK, DIO, VCC, GND from top to bottom. Board pin 1 is local pad 4. The size estimate depends on a 2.54 mm pitch assumption. Only the 2.2 mm mounting hole diameter comes from seller text. Measure the outline before designing a holder.

[Survey PDF](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [Pin CSV](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/oomp_normalized/presentation/pinout.csv) · [Mounting drawing](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/oomp_normalized/presentation/images/dimensions_a4.pdf) · [Component inventory](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/oomp_normalized/presentation/bom.csv) · [STEP](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/oomp_normalized/oomp/interface.step)

![TM1637 four-digit display survey](../parts/electronic_breakout_output_display_seven_segment_tm1637_4_digit_blue_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## 005 · L298N dual motor driver

[AliExpress 1005006208083845](https://www.aliexpress.com/item/1005006208083845.html) · [Source YAML](../config/part_details/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/README.md) · [Evidence](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/README_AI.md)

The full L298N module has OUT4 above OUT3 at the right. Two enable links and a third pair behind the supply each have two separate contacts. AUXA, AUXB, LNK1 and LNK2 are location names. Check the shunt wiring, +5V direction, terminal pitch, fins and bare outline on the actual board. The Mini option has different dimensions.

[Survey PDF](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [Pin CSV](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/oomp_normalized/presentation/pinout.csv) · [Mounting drawing](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/oomp_normalized/presentation/images/dimensions_a4.pdf) · [Component inventory](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/oomp_normalized/presentation/bom.csv) · [STEP](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/oomp_normalized/oomp/interface.step)

![L298N dual motor driver survey](../parts/electronic_breakout_output_motor_dc_driver_l298n_dual_h_bridge_red_pcb_aliexpress/oomp_normalized/presentation/survey.png)
