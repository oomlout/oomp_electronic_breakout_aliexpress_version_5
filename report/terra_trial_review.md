# Terra two-board review

[Full ingestion guide](../kicad_agents/TERRA_FULL_INGEST.md#remaining-catalogue-run) · [Remaining IDs](../kicad_agents/remaining_studies.csv) · [Catalogue](../presentation/README.md) · [A4 book](../presentation/dimensions.pdf)

Both builds passed the single-ID check and the extended study audit. The review used Terra’s saved evidence and generated files. The seller listings were not independently revisited. The results establish file consistency and orientation relative to the recorded observations. Physical fit, the fitted components and electrical operation remain unverified.

| Rank | Configured item and option | Contacts | DRC violations | ERC errors | Isolated labels |
| --- | --- | ---: | ---: | ---: | ---: |
| 007 | [1005006144976719](https://www.aliexpress.com/item/1005006144976719.html) · RC522 | 8 | 0 | 0 | 8 |
| 009 | [1005007702473893](https://www.aliexpress.com/item/1005007702473893.html) · Module | 4 | 0 | 0 | 4 |

Each isolated label belongs to one external contact in the connector schematic. Both studies passed checks for 66 generated files each. Each mounting sheet occurs once in the 13-page A4 book. Both loose headers are represented by candidate land patterns with no installed header body.

## 007 · RC522

The guide shows 3.3V at the left as board pin 1 and J1.8. The square SDA pad at the right is board pin 8 and J1.1. The PCB, CSV and table agree. The guide distinguishes the silk label SDA from its unconfirmed function in SPI mode.

The 40 × 60 mm outline is a seller claim. The four estimated holes form a staggered pattern. The KiCad board and A4 schedule preserve the different offsets. The controller and resonator are simplified solids. The inventory mentions the antenna and passives but the model omits their detail. No antenna keepout or rear routing has been validated. Check the bare outline, holes, header and antenna clearance on a sample.

[Source YAML](../config/part_details/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/README.md) · [Evidence](../parts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/README_AI.md) · [Survey PDF](../parts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [Pin CSV](../parts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/oomp_normalized/presentation/pinout.csv) · [Mounting drawing](../parts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/oomp_normalized/presentation/images/dimensions_a4.pdf)

![RC522 survey](../parts/electronic_breakout_interface_rfid_reader_mfrc522_spi_blue_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## 009 · AHT20 and BMP280

The guide preserves VDD, SDA, GND, SCL from left to right. Square VDD is J1.1. The 15 mm square drawing is the provisional basis. The 1.5 mm text claim is smaller than the assumed 7.62 mm span of the four contacts. The two sources and conflicting voltage claims remain visible in the record.

The mounting plan shows the two estimated 2.8 mm holes, with only about 0.4 mm between the assumed bore and the nearest side edge. Measure that clearance before relying on it. The simplified model represents two metal packages and omits three small passives. Device assignment and airflow clearance still need checking.

[Source YAML](../config/part_details/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/working.yaml) · [Overview](../parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/README.md) · [Evidence](../parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/README_AI.md) · [Survey PDF](../parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/oomp_normalized/presentation/contact_sheet.pdf) · [Pin guide](../parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/oomp_normalized/presentation/images/pinout.pdf) · [Pin CSV](../parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/oomp_normalized/presentation/pinout.csv) · [Mounting drawing](../parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/oomp_normalized/presentation/images/dimensions_a4.pdf)

![AHT20 and BMP280 survey](../parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_aht20_bmp280_i2c_purple_pcb_aliexpress/oomp_normalized/presentation/survey.png)

## Remaining scope

The 100 registered records include 13 studies and 87 listing-only records. The frozen queue contains 85 ranked records, the unranked servo tester and the unranked LM2596. It excludes unregistered shortlist entries. In particular the original LM2596 shortlist URL differs from the current definition, which retains its own item number.
