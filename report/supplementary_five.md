# Supplementary research on five AliExpress boards

27 December 2026 · [Terra procedure](../kicad_agents/SUPPLEMENTARY.md) · [Catalogue status](terra_studies.md)

The extra sources supplied a nominal carrier drawing for one board and
helped distinguish physical features on four others. This was a research
trial. All five remain in the paused queue. No new build or review was claimed.

| Board | Useful evidence | Remaining check |
| --- | --- | --- |
| [#43 TFT](#43-display) | Carrier dimensions, mounting pattern, seven-pin order | Bare width and bore diameter on VER 1.1 |
| [#28 Joystick](#28-joystick) | Header span supports a roughly 26 mm short side | R5 is on a different face. Measure width on the correct revision |
| [#39 Environmental sensor](#39-environmental-sensor) | Labelled reverse view of the six-pin family | Actual reverse legends, device identity and bore positions |
| [#41 Stepper driver](#41-stepper-driver) | Matching three-hole triangle and two eight-pin rows | Independent scale, clearances and auxiliary functions |
| [#59 GPS](#59-gps) | Comparison board shows the extra opening on both faces | Primary item still missing. Mounting diameters conflict |

## 43 Display

[AliExpress · 2.0 TFT Black](https://www.aliexpress.com/item/1005006423066286.html) · [Source YAML](../config/part_details/electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress/working.yaml)

Two rear pictures read **GMT020-02 VER 1.1**. The original GHT spelling
survives in the folder ID to preserve existing references. A search using
the actual marking led to [GoldenMorning's carrier drawing](https://goldenmorninglcd.com/wp-content/uploads/2023/08/Drawing2.0-inch-TFT.webp)
and [seven-pin chart](https://goldenmorninglcd.com/wp-content/uploads/2023/08/Pin-Assignment2.0-inchTFTPins-7P.webp).
The drawing puts the four hole centres on a 28 × 58 mm pattern on a
37.25 × 62 mm PCB. Thickness is 1.2 mm. The manufacturer specifies
±0.20 mm on each outline dimension. [Toppop](https://toppoplcd.com/productdetails_5632923.html)
gives 37.5 mm width. Retain the drawing nominal and verify the difference.
Page 4 of the [linked PDF](https://goldenmorninglcd.com/wp-content/uploads/2023/08/GMT020-02.pdf)
describes a panel with a 22-contact flex. Its outline belongs to that panel.

Using the front and rear images in gallery 3, the largest difference
between the corresponding four centres was 0.199 mm. The largest offset
from the drawing was 0.611 mm at the lower left on the reflected rear.
This comparison uses the same nominal scale for both faces. The front row
spans 15.29 mm against the drawing's 15.24 mm. The apparent opening
diameters of roughly 2.8–2.9 mm warrant checking against the drawing's
2.50 mm. No finished drill size was adopted. Do not use these estimates
as a drilling template.

## 28 Joystick

[AliExpress · 1pcs](https://www.aliexpress.com/item/1005008086523681.html) · [Source YAML](../config/part_details/electronic_breakout_input_joystick_dual_axis_ky_023_black_pcb_aliexpress/working.yaml)

[Hobby Robotics](https://hobbyrobotics.am/en/products/dual-axis-joystick/)
shows R5 on the component side. The primary HW-504 shows R5 on the reverse.
The alternate 34 × 26 mm outline and the seller's 35 × 32 mm both fail
the original image aspect test. Using 26 mm for the short edge, the
rectified first and last solder joints span 10.13 mm. Four intervals at
the candidate 2.54 mm would give 10.16 mm. That is useful evidence for
checking the short edge. It cannot determine the other edge.

## 39 Environmental sensor

[AliExpress · BME280-3.3v](https://www.aliexpress.com/item/1005008728942141.html) · [Source YAML](../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_gy_bme280_3_3_purple_pcb_aliexpress/working.yaml)

The listing default was BMP280. After selecting BME280 the gallery still
showed a shared board design. The [OKYSTAR sheet, page 1](https://agelectronica.lat/pdfs/textos/O/OKY3259-2.PDF)
shows the candidate row on the labelled back. With the row at the top
it reads VCC, GND, SCL, SDA, CSB, SDO from left to right. Reflect once
when comparing the other face. A matching layout cannot distinguish the
delivered chip. Keep the labels provisional until the exact board is checked.

## 41 Stepper driver

[AliExpress · TMC2209 V2.0 Module](https://www.aliexpress.com/item/1005010646278731.html) · [Source YAML](../config/part_details/electronic_breakout_output_motor_stepper_driver_tmc2209_v2_0_black_pcb_aliexpress/working.yaml)

The [TwoTrees reverse view](https://cdn.shopify.com/s/files/1/0928/2859/8586/files/Motor_driver_TT_TMC2209_V2.0_5.webp?v=1773193563)
shows the entire RP1 face. Aligning the ends of the two eight-pin rows
places each of the three auxiliary holes within one pixel of the selected
option image. The [V2.0 pin map](https://cdn.shopify.com/s/files/1/0928/2859/8586/files/Motor_driver_TT_TMC2209_V2.0_4.webp?v=1773193562)
leaves those three holes unnamed. Preserve their separate positions.
The alignment establishes relative placement only.

## 59 GPS

[AliExpress · unavailable](https://www.aliexpress.com/item/1005010581779247.html) · [Source YAML](../config/part_details/electronic_breakout_wireless_gps_receiver_neo_6m_gy_neo6mv2_blue_pcb_aliexpress/working.yaml)

The configured GPS page still reports a missing item.
[Plusivo's front](https://static.plusivo.ph/525-large_default/gy-neo6mv2-gps-module.jpg)
and [reverse](https://static.plusivo.ph/524-large_default/gy-neo6mv2-gps-module.jpg)
both show a fifth opening opposite the signal row. [Plusivo](https://www.plusivo.ph/gps/136-gy-neo6mv2-gps-module.html)
and [Open Impulse](https://www.openimpulse.com/blog/products-page/product-category/gy-neo6mv2-gps-module/)
quote 3 mm mounting holes. The original listing said 2 mm. These sellers
may share a specification. Neither establishes the fifth opening's purpose
on the original option.

## Recheck

Each source YAML contains a dated `supplementary_reviews` entry. The
display worksheet can be rerun from the project root without browser
captures or changes to the queue.

```powershell
py -3.12 -m kicad_agents.photo_measure config/part_details/electronic_breakout_output_display_tft_lcd_spi_st7789v_240x320_ght020_02_black_pcb_aliexpress/working.yaml
```
