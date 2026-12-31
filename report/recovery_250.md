# Recovery of earlier blocks

[Terra status](terra_250.md) · [Queue](next_250_progress.md) · [Instructions](../kicad_agents/TERRA_250.md#recovering-earlier-blocks)

Each blocked rank appears once. Live checks and reviews of saved evidence are counted separately. Both leave the original block intact.

| Work | Blocked | Live check | Saved evidence only | To assess |
|---|---:|---:|---:|---:|
| Check the physical carrier (`carrier`) | 1 | 1 | 0 | 0 |
| Recheck the original URL (`access`) | 29 | 29 | 0 | 0 |
| Regional availability (`region`) | 3 | 3 | 0 | 0 |
| Missing or conflicting option (`variant`) | 4 | 1 | 3 | 0 |
| Concealed PCB (`housing`) | 5 | 0 | 5 | 0 |
| Wrong product or loose component (`product`) | 3 | 0 | 3 | 0 |
| PCB geometry and printing (`geometry`) | 2 | 0 | 2 | 0 |
| Relay geometry (`relay`) | 2 | 0 | 2 | 0 |

**49 blocked** · 10 cleared earlier blocks · 10 YAML ready.

- [N010 · HM-10 BLE carrier](https://www.aliexpress.com/item/1005008852247588.html) — ready · [YAML](../config/part_details/electronic_breakout_wireless_bluetooth_serial_ac_bt_v4_black_pcb_aliexpress/working.yaml)
- [N083 · XH-M609 disconnect board](https://www.aliexpress.com/item/1005012437842356.html) — ready · [YAML](../config/part_details/electronic_breakout_output_relay_1_channel_low_voltage_disconnect_xh_m609_blue_pcb_aliexpress/working.yaml)
- [N120 · Tiny RTC DS1307](https://www.aliexpress.com/item/1005013816690556.html) — ready · [YAML](../config/part_details/electronic_breakout_interface_timekeeping_rtc_tiny_rtc_aa124_blue_pcb_aliexpress/working.yaml)
- [N134 · SSD1331 colour OLED](https://www.aliexpress.com/item/1005004166227174.html) — ready · [YAML](../config/part_details/electronic_breakout_output_display_oled_ssd1331_spi_rgb_v2_0_aliexpress/working.yaml)
- [N177 · ESP32-C6 development board](https://www.aliexpress.com/item/1005009494694247.html) — ready · [YAML](../config/part_details/electronic_breakout_microcontroller_esp32_c6_kitc_a_v1_0_dual_usb_c_black_pcb_aliexpress/working.yaml)
- [N180 · LR7843 isolated switch](https://www.aliexpress.com/item/1005009178927930.html) — ready · [YAML](../config/part_details/electronic_breakout_output_switch_mosfet_pwm_hw_532_black_pcb_aliexpress/working.yaml)
- [N195 · MPU9250 nine-axis IMU](https://www.aliexpress.com/item/1005012817833198.html) — ready · [YAML](../config/part_details/electronic_breakout_sensor_motion_imu_zy_mpu9250_blue_pcb_aliexpress/working.yaml)
- [N211 · DR21A01 single DPDT relay](https://www.aliexpress.com/item/1005012761154644.html) — ready · [YAML](../config/part_details/electronic_breakout_output_relay_1_channel_dpdt_dr21a01_5_volt_green_pcb_aliexpress/working.yaml)
- [N230 · ATGM336H GNSS carrier](https://www.aliexpress.com/item/1005012373253106.html) — ready · [YAML](../config/part_details/electronic_breakout_wireless_gps_receiver_gnss_five_pad_black_pcb_aliexpress/working.yaml)
- [N241 · TMP117 digital thermometer](https://www.aliexpress.com/item/1005013683687449.html) — ready · [YAML](../config/part_details/electronic_breakout_sensor_temperature_i2c_tmp11x_v1_0_green_pcb_aliexpress/working.yaml)

## Check the physical carrier

Separate a uniquely pictured PCB from unverified firmware, IC suffix or sensor capability. Record a neutral identity only when the target board is supported.

- [N246 · AD9850 DDS module](https://www.aliexpress.com/item/1005013588004285.html) — Seller names AD9850 and AD9851 with no selector. Cannot identify the fitted chip.
  - Live check · 2026-12-31 · BETTERSHENGSUN SHENGSUN Store still has no selector. G1 Sdfbb3ee7ff3 native 500 x 664 shows a populated plug hiding control pins, a barrel jack hiding joints and four upright coax jacks. Even a generic DDS study would need an unobstructed header count, joint positions and PCB size confirmation. No matching view found.
  - Obtain a legible U1 marking or seller confirmation that this exact assembly ships with AD9850 and identify the clock oscillator.

## Recheck the original URL

Use one visible tab. A missing item needs a new primary if it remains unavailable. Search results and cached photos cannot verify a listing.

- [N016 · ZK-4KX bench regulator](https://www.aliexpress.com/item/1005012572182723.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same ZK-4KX item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N031 · WS2812 8×8 matrix](https://www.aliexpress.com/item/1005013013728169.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same WS2812 8×8 matrix item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N041 · ISD1820 recorder](https://www.aliexpress.com/item/1005009100487864.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same ISD1820 recorder item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N042 · MAX31865 RTD interface](https://www.aliexpress.com/item/1005008555269766.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same MAX31865 PT100 item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N044 · TM1638 LED and key panel](https://www.aliexpress.com/item/1005010659969620.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same eight-key TM1638 panel item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N070 · LTC3780 buck-boost board](https://www.aliexpress.com/item/1005005301470472.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same LTC3780 buck-boost with both conversion modes item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N073 · US-100 ultrasonic board](https://www.aliexpress.com/item/1005010810266680.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same US-100 ultrasonic board including mode jumper item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N091 · AD620 amplifier](https://www.aliexpress.com/item/1005009829423718.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same AD620 amplifier item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N099 · OV7670 camera](https://www.aliexpress.com/item/1005010184102596.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same OV7670 camera including FIFO status for the selected item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N100 · PCF8591 ADC and DAC](https://www.aliexpress.com/item/1005009869799762.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same PCF8591 ADC and DAC item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N102 · Si5351A clock generator](https://www.aliexpress.com/item/1005008589351483.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same Si5351A clock generator item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N118 · W1209 single relay thermostat](https://www.aliexpress.com/item/1005007901643802.html) — The exact W1209 page is unavailable in the signed-in UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the same listing or supply authenticated same-item option evidence with voltage, one legible relay case, probe and power interface, contact diagram, both faces and dimension views. Complete relay study needed before acceptance.
- [N128 · KY-018 photoresistor](https://www.aliexpress.com/item/1005006112921624.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same KY-018 photoresistor item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N147 · ADS1256 acquisition board](https://www.aliexpress.com/item/1005013053827216.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same ADS1256 acquisition board item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N151 · TPS63020 buck-boost](https://www.aliexpress.com/item/1005012956353844.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same TPS63020 buck-boost item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N157 · DRV2605L](https://www.aliexpress.com/item/1005012580566952.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same DRV2605L item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N160 · ICM-20948 IMU](https://www.aliexpress.com/item/1005011922428259.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same ICM-20948 IMU item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N163 · LM35D analogue board](https://www.aliexpress.com/item/1005009984545630.html) — AliExpress reports page not found in the current UK session.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the same LM35D analogue board item or provide dated same-item screenshots including the selected product, both faces and specifications. A different primary needs a separate replacement review.
- [N165 · MH-CD42 power bank module](https://www.aliexpress.com/item/1005010379511942.html) — AliExpress reports page not found for the MH-CD42 item.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore access to the exact item or authorise a replacement for independent identity review. Verify MH-CD42 markings and compare both PCB faces, pad order and switch position against N111 before registration.
- [N183 · VS1053B audio shield](https://www.aliexpress.com/item/1005008964009203.html) — The exact VS1053B audio shield page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm VS1053B audio shield markings, option and PCB layout before registration.
- [N186 · 74HC4051 multiplexer](https://www.aliexpress.com/item/1005009921649058.html) — The exact 74HC4051 multiplexer page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm 74HC4051 multiplexer markings, option and PCB layout before registration.
- [N191 · TMC2208 StepStick](https://www.aliexpress.com/item/1005012897573250.html) — The exact TMC2208 StepStick page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm TMC2208 StepStick markings, option and PCB layout before registration.
- [N201 · AHT10](https://www.aliexpress.com/item/1005010417669799.html) — The exact AHT10 page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm AHT10 markings, option and PCB layout before registration.
- [N204 · MQ-7 comparator board](https://www.aliexpress.com/item/32851835474.html) — The exact MQ-7 comparator board page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm MQ-7 comparator board markings, option and PCB layout before registration.
- [N214 · PT2399 echo board](https://www.aliexpress.com/item/1005013248151472.html) — The exact PT2399 echo board page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm PT2399 echo board markings, option and PCB layout before registration.
- [N227 · ILI9488 SPI TFT](https://www.aliexpress.com/item/1005012980425318.html) — The exact ILI9488 SPI TFT page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm ILI9488 SPI TFT markings, option and PCB layout before registration.
- [N237 · Nokia 5110 LCD carrier](https://www.aliexpress.com/item/1005003638145694.html) — The exact Nokia 5110 LCD carrier page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm Nokia 5110 LCD carrier markings, option and PCB layout before registration.
- [N242 · VEML6075 UV](https://www.aliexpress.com/item/1005013697574577.html) — The exact VEML6075 UV sensor page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm VEML6075 UV sensor markings, option and PCB layout before registration.
- [N244 · MQ-4 gas module](https://www.aliexpress.com/item/1005012880919821.html) — The exact MQ-4 gas module including fitted can page could not be found.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports page not found. No option or board images available.
  - Restore the exact listing or authorise separate replacement verification. Confirm MQ-4 gas module including fitted can markings, option and PCB layout before registration.

## Regional availability

Preserve the location restriction. Check for restored access or request a separately reviewed replacement.

- [N061 · 3S Li-ion protection board](https://www.aliexpress.com/item/1005004438764933.html) — AliExpress reports this 3S item is unavailable in the current UK location.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports this item unavailable in this location.
  - Same-item evidence from an available region with selected 3S variant, current option, both PCB faces and labelled balance connections, or a separately approved primary replacement.
- [N135 · TRRS audio jack breakout](https://www.aliexpress.com/item/1005011791008085.html) — AliExpress states the item is currently unavailable in this location.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports this item unavailable in this location.
  - Restore access or provide same-item dated screenshots with the selected four-contact TRRS board, markings, front and back and seller specifications.
- [N222 · AS5048A shaft encoder](https://www.aliexpress.com/item/1005011535590731.html) — This item is unavailable in the current location.
  - Live check · 2026-12-31 · Exact item rechecked in the single in-app tab. AliExpress still reports this item unavailable in this location.
  - Accessible primary page or exact-item screenshots showing selected AS5048A, chip suffix, SPI labels and both board faces. Do not substitute AS5048B.

## Missing or conflicting option

Look for a changed selector, readable device marking or seller correction. Do not trade one model, pinout or memory size for another.

- [N037 · ESP32-CAM OV2640](https://www.aliexpress.com/item/1005006861114206.html) — The only option is the download base. The intended ESP32-CAM carrier with OV2640 is absent.
  - Saved evidence · 2026-12-31 · The HW-381 is the programming base. Its twin sockets cannot establish the camera board or OV2640 module.
  - A selectable camera carrier option showing ESP32 and OV2640 on the original item, or a separately reviewed replacement listing for that carrier.
- [N062 · L293D motor shield](https://www.aliexpress.com/item/1005013803999419.html) — Only the compact HW-310 is pictured. No stackable Uno L293D shield option.
  - Saved evidence · 2026-12-31 · The AA348 compact driver has no stacking rows. A shared L293D family name cannot supply the missing shield geometry.
  - Same-item option and photographs confirming the four-motor Uno shield with stacking headers and servo connectors, or a reviewed replacement for the shield.
- [N093 · AT24C256 EEPROM](https://www.aliexpress.com/item/1005013513856475.html) — Title advertises AT24C256 but the only pictured product is populated with 24C02N.
  - Saved evidence · 2026-12-31 · The pictured IC and package text both specify a lower-density part. No AT24C256 selection connects the intended device to this PCB.
  - Obtain an explicit same-item AT24C256 option and legible matching chip photo with both board faces, or separately review a replacement listing.
- [N174 · SCD40 CO₂ carrier](https://www.aliexpress.com/item/1005010621571588.html) — SCD40 choice cannot be tied to one of two different carrier layouts.
  - Live check · 2026-12-31 · SCD40 selected. All 16 ratings offer zero purchase photos, and the two-board image still lacks model labels. The contact names match but neither colour nor length is uniquely supported.
  - Option-specific SCD40 carrier photograph or seller mapping to the blue or purple board, with identifying marks and rear view.

## Concealed PCB

Obtain an open unit with the same connectors and revision. Housing dimensions do not establish PCB edges.

- [N014 · ST-Link V2 SWD probe](https://www.aliexpress.com/item/1005009250090701.html) — Enclosure hides the bare PCB, mounting pattern and board-side joints. Two different case codes.
  - Saved evidence · 2026-12-31 · The two enclosure codes give no single PCB revision. Neither external length nor socket count can establish USB and header joint centres.
  - Identify the delivered PCB revision. Obtain scaled top and bottom board images out of the case or matching board CAD showing edges, bores, socket joints, USB entry, markings and pin 1.
- [N015 · USB logic analyser 24 MHz](https://www.aliexpress.com/item/1005013298820470.html) — Enclosed unit hides board perimeter and terminations. Two incompatible labels, including CLK versus ground.
  - Saved evidence · 2026-12-31 · The housing and the disagreement over CLK versus a second ground are independent problems. Both need a matched case-off view and label check.
  - Obtain marked, scaled front and rear PCB photos of the supplied 1pc version, a keyed connector end view and verified continuity identifying the disputed CLK or ground and channel order.
- [N125 · USB to CAN analyser](https://www.aliexpress.com/item/1005011664566215.html) — Only an enclosed UTC-T01 is offered. The target requires an exposed USB to CAN board.
  - Saved evidence · 2026-12-31 · The terminal labels identify a CAN adapter. They do not locate the PCB inside the UTC-T01 shell.
  - Obtain a same-item bare board option with case-off photos, model and terminal details or review a replacement exposed board separately.
- [N175 · USB to RS485 terminal adapter](https://www.aliexpress.com/item/1005013568444502.html) — No internal PCB visible for CH340 and no photo explicitly tied to this choice.
  - Saved evidence · 2026-12-31 · Only the outside of the dongle is visible. Other chipset options cannot establish the CH340 board or wire-entry positions.
  - Exact CH340 option with cover removed showing board marking, bridge, terminal legends and layout on both faces.
- [N209 · AS608 optical reader](https://www.aliexpress.com/item/1005013087200012.html) — The AS608 optical reader is identified but the controller PCB and revision are concealed.
  - Saved evidence · 2026-12-31 · The separate USB adapter cannot establish the embedded AS608 controller or its cable socket.
  - An Option 1 rear or disassembly photograph exposing the board, its revision, cable socket and markings. Do not use the housing dimensions or six-pin round-reader pinout.

## Wrong product or loose component

Require an actual breakout of the requested design. A different product requires separate review.

- [N196 · G3MB-202P one-channel SSR](https://www.aliexpress.com/item/1005012758007192.html) — The exact listing offers a bare four-lead SIP solid-state relay, no assembled board.
  - Saved evidence · 2026-12-31 · The 5V marking identifies the packaged SSR. Component drawings supply no assembled breakout dimensions or control terminals.
  - A confirmed same-item one-channel assembled carrier option, or separately authorised replacement listing for a breakout PCB.
- [N219 · MQ-3 ethanol board](https://www.aliexpress.com/item/1005013332361990.html) — Only a loose MQ-3 metal can sensor is offered, with no comparator breakout board.
  - Saved evidence · 2026-12-31 · The visible six leads are sensor leads. No comparator or output header exists in the option evidence.
  - A verified MQ-3 carrier option or authorised replacement listing with fitted sensor, PCB and output headers visible.
- [N228 · CCS811 air quality](https://www.aliexpress.com/item/1005013657697012.html) — Only the ENS160 is pictured and described despite CCS811 in the title.
  - Saved evidence · 2026-12-31 · The ENS160 identification is consistent across the photos and manual. CCS811 appears only in the title.
  - An exact CCS811 option with confirming PCB and chip photos or separately authorised replacement listing. Do not transfer the ENS160 dimensions.

## PCB geometry and printing

Check outline, rear contacts and drawing capacity independently. Use calibrated paired views and enlarged details where supported.

- [N019 · CH341A EEPROM programmer](https://www.aliexpress.com/item/1005013336282661.html) — Seller mixes rounded and faceted ends. No black PCB rear to verify socket joints, pad array or hole layout.
  - Saved evidence · 2026-12-31 · Nominal length and width agree closely enough for a sketch. The extra opening on the comparison board and hidden socket bases prevent a complete position study.
  - Matched overhead pair of delivered revision with measured reference, USB, both headers, socket, extra pad array, jumper and hole details.
- [N020 · CNC Shield V3](https://www.aliexpress.com/item/1005008093295336.html) — Terminal solder face unconfirmed and lower bore near Z housing differs in clearance. 35 groups fail A4 schematic capacity and 196 entries exceed two guide columns.
  - Saved evidence · 2026-12-31 · A longer guide alone cannot settle the terminal positions, Uno rows or bore clearance. Retain the 196-position map. Pair the solder face before extending multi-page output.
  - Verify joints, lower web and fitted Uno rows on a calibrated rear. Add readable multi-page schematic and guide with shared numbering.

## Relay geometry

Use the same listing only. Require the terminal and control joints, hole pattern and relay study checks.

- [N170 · XY-J02 single relay timer](https://www.aliexpress.com/item/1005010760426137.html) — HW-521 selected face hides the terminal joints and possible ground bridge. The annotated alternate board cannot establish contact count or centres.
  - Saved evidence · 2026-12-31 · The rear photo is a different revision. Similar corner offsets leave the HW-521 terminal count and bridge unresolved.
  - Scaled HW-521 Micro USB rear showing terminal joints, link pads and USB area. Confirm corresponding front and bare dimensions.
- [N182 · Sixteen-channel 5 V relay board](https://www.aliexpress.com/item/1005012882627551.html) — Four angled fronts hide the board-plane terminal and header joints. No confirmed dimensions or PCB-plane reference for even a provisional study.
  - Saved evidence · 2026-12-31 · The 48 switch contacts are mapped, but different terminal pitches still fit the oblique fronts. No solder-side control or independent scale for placement.
  - Scaled 5v underside with all connector joints, control header spacing and complete outline. Confirm bores and missing legends.
