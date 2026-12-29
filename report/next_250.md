# Next 250 hobby boards

**Research queue · 28–29 December 2026 · AliExpress and Amazon UK**

[Interactive checklist](next_250.html) · [CSV for intake](next_250.csv) · [How the ranking works](#how-the-ranking-works) · [One-board handoff](#one-board-handoff)

Start at **N001** for the overall order. To sample all seven branches, start with the first pick in each row below. For raw demand, open the downloaded HTML file and sort by UK ratings, recent UK purchases or AliExpress sold. Each number belongs to one listing.

| Branch | Picks | First choice | What it adds |
| --- | ---: | --- | --- |
| Microcontroller | 26 | N001 · Raspberry Pi Pico RP2040 | Long dual-row MicroPython host and PIO reference. |
| Output | 57 | N004 · LCD1602 with I²C backpack | Two-line menus and readouts. Model the assembled display separately from the existing loose backpack. |
| Interface | 52 | N005 · CD74HC4067 multiplexer | Read sixteen switches or analogue sensors from a shared input. |
| Sensor | 65 | N007 · HLK-LD2410C presence radar | Stationary occupancy detection complements the existing PIR and motion radar. |
| Wireless | 10 | N010 · HM-10 BLE carrier | Adds BLE UART to the Bluetooth range. Confirm firmware and actual module. |
| Input | 12 | N011 · RAMPS mechanical endstop | Reference switch for motion axes, lids and homing fixtures. |
| Power | 28 | N016 · ZK-4KX bench regulator | Adjustable bench source with a display and front controls. |

## One-board handoff

Use the **N** prefix. These are independent of the [original 100](hobby_breakouts.md) and the existing Terra queue. All entries start open. Use this prompt with an approved ID and replace N001 as needed.

> Read AGENTS.md and report/next_250.csv. Research N001 only. Use the named board as the target and open ali_url in the visible in-app browser first. Check the exact option and both faces against the current catalogue. Report a duplicate, unavailable listing or ambiguous option and stop before creating a part. Otherwise show the proposed part, listing and evidence for approval. Do not advance to another row.

For intake after approval, follow [the intake guide](../AGENT_INGEST.md) and [source definition rules](../config/part_details/README.md). Check the original shortlist and current YAML again for aliases, common layouts and revisions. Relays require [the full connector study](../AGENT_RELAY.md). These suggestions have no issued OOMP IDs. The existing rank parser reads the earlier shortlist.

## How the ranking works

- The 250 distinct AliExpress references and 250 distinct Amazon UK product IDs were compared with the original shortlist and 100 source definitions at baseline `64ec20e`. I excluded previously deferred targets. A different function, connector arrangement or assembled carrier can qualify even if a chip is shared. The family labels are browsing aids.
- **Matched** means a corresponding model or board type appeared on both marketplaces (213). **Related** means a broader comparison (37), such as a different revision, carrier, bundle, channel layout or specification. A title match leaves the exact PCB, configuration, continued availability and authenticity unverified.
- I used AliExpress search cards for 18 entries. For 232, I used indexed Pricearchive item records after AliExpress requested verification. Follow **record** to the indexed title and **Ali** to the original item. Archive pages can be localised or stale. A star flags a potentially mixed or bundled Ali lead (48). Additional variants may appear on opening a page.
- Amazon UK product cards supplied 180 rating counts and 9 recorded past-month purchase badges. A dash means unrecorded. Ratings accumulate over time, sometimes across variants. Purchase badges are lower bounds. Ali sold counts can pool options. None is a total across sellers.
- **Score out of 90** = 5 × reuse (1–9) + 5 × breadth (1–3) + cross-market evidence (12 matched, 6 related) + 2 × demand band (0–9). Reuse runs from specialised to a common project building block. Breadth favours a missing capability (3) over a useful variation (2) or minor change (1). Both are editorial judgements. Ties favour reuse, then demand, then name.
- Demand takes the highest band observed. Count thresholds met for UK ratings (1, 5, 15, 30, 75, 150, 300, 600, 1000), UK purchases in the last month (1, 5, 10, 20, 30, 50, 100, 200, 500) or Ali sold (1, 50, 100, 250, 500, 1000, 2000, 5000, 10000). Deduct two bands from a mixed Ali count. Missing observations add no points. Coverage favours boards with published counts. The independent numeric sorts let you inspect that bias.
- This is a shortlist for investigation. Check ratings, electrical behaviour and mechanical fit independently. Gas and optical projects are experimental. No safety or medical suitability is implied.

## Ranked checklist

[1–25](#n001-to-n025) · [26–50](#n026-to-n050) · [51–75](#n051-to-n075) · [76–100](#n076-to-n100) · [101–125](#n101-to-n125) · [126–150](#n126-to-n150) · [151–175](#n151-to-n175) · [176–200](#n176-to-n200) · [201–225](#n201-to-n225) · [226–250](#n226-to-n250)

### N001 to N025

- [ ] **N001 · Raspberry Pi Pico RP2040** · 90/90 · microcontroller / development<br>
  Long dual-row MicroPython host and PIO reference.<br>
  [Ali](https://www.aliexpress.com/item/1005005617180169.html) 10K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B09X33TBY3) matched · 266 ratings
- [ ] **N002 · ESP32 DevKitC 38-pin CP2102** · 86/90 · microcontroller / development<br>
  A Wi-Fi and Bluetooth host for sensor nodes. Check both header rows and choose the 32D option.<br>
  [Ali](https://www.aliexpress.com/item/1005007820190456.html) ★ 20K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B0CJHR8SMK) matched · 30 ratings · 50+ bought last month
- [ ] **N003 · ESP32-S3 N16R8 44-pin** · 86/90 · microcontroller / development<br>
  More room for displays and audio buffers. Select N16R8 and check USB placement.<br>
  [Ali](https://www.aliexpress.com/item/1005006418608267.html) ★ 40K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B0CLD4QKT1) matched · 119 ratings · 100+ bought last month
- [ ] **N004 · LCD1602 with I²C backpack** · 86/90 · output / display<br>
  Two-line menus and readouts. Model the assembled display separately from the existing loose backpack.<br>
  [Ali](https://www.aliexpress.com/item/32763867041.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/32763867041) · [Amazon UK](https://www.amazon.co.uk/dp/B0B76Z83Y4) matched · 463 ratings
- [ ] **N005 · CD74HC4067 multiplexer** · 84/90 · interface / gpio expander<br>
  Read sixteen switches or analogue sensors from a shared input.<br>
  [Ali](https://www.aliexpress.com/item/1005013760303966.html) [record](https://ro.pricearchive.org/aliexpress.com/item/1005013760303966) · [Amazon UK](https://www.amazon.co.uk/dp/B07PPKRVGW) matched · 168 ratings
- [ ] **N006 · ESP32-C3 SuperMini** · 84/90 · microcontroller / development<br>
  Compact wireless controller for battery sensors and tight enclosures.<br>
  [Ali](https://www.aliexpress.com/item/1005012631245655.html) 1K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B0F65P46HZ) matched · — ratings
- [ ] **N007 · HLK-LD2410C presence radar** · 84/90 · sensor / motion<br>
  Stationary occupancy detection complements the existing PIR and motion radar.<br>
  [Ali](https://www.aliexpress.com/item/1005013772673692.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013772673692) · [Amazon UK](https://www.amazon.co.uk/dp/B0F25WTY1W) matched · 37 ratings · 50+ bought last month
- [ ] **N008 · ILI9341 SPI touch TFT** · 84/90 · output / display<br>
  Colour menus with resistive touch and card storage on the same board.<br>
  [Ali](https://www.aliexpress.com/item/1005008012525962.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005008012525962) · [Amazon UK](https://www.amazon.co.uk/dp/B07YTWRZGR) matched · 168 ratings · 50+ bought last month
- [ ] **N009 · Uno Rev3 ATmega328P** · 84/90 · microcontroller / development<br>
  Standard shield reference for classroom and bench builds.<br>
  [Ali](https://www.aliexpress.com/item/1005008698494258.html) 1K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B008GRTSV6) matched · — ratings
- [ ] **N010 · HM-10 BLE carrier** · 83/90 · wireless / serial<br>
  Adds BLE UART to the Bluetooth range. Confirm firmware and actual module.<br>
  [Ali](https://www.aliexpress.com/item/1005008852247588.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005008852247588) · [Amazon UK](https://www.amazon.co.uk/dp/B06WGZB2N4) matched · 736 ratings
- [ ] **N011 · RAMPS mechanical endstop** · 83/90 · input / position<br>
  Reference switch for motion axes, lids and homing fixtures.<br>
  [Ali](https://www.aliexpress.com/item/1005007505331720.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005007505331720) · [Amazon UK](https://www.amazon.co.uk/dp/B07VWRS24K) matched · 813 ratings
- [ ] **N012 · GC9A01 circular TFT** · 81/90 · output / display<br>
  Round dials and gauge enclosures. Confirm the controller.<br>
  [Ali](https://www.aliexpress.com/item/1005012726166144.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012726166144) · [Amazon UK](https://www.amazon.co.uk/dp/B0DM569VDT) matched · 70 ratings · 100+ bought last month
- [ ] **N013 · Pro Micro ATmega32U4 USB-C** · 81/90 · microcontroller / development<br>
  Native USB for keyboards and control panels. Select the 5 V board.<br>
  [Ali](https://www.aliexpress.com/item/1005008130823088.html) 3K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B0D69JLJ97) matched · — ratings
- [ ] **N014 · ST-Link V2 SWD probe** · 81/90 · interface / programmer<br>
  Complements the STM32 family with a programming header.<br>
  [Ali](https://www.aliexpress.com/item/1005009250090701.html) [record](https://sv.pricearchive.org/aliexpress.com/item/1005009250090701) · [Amazon UK](https://www.amazon.co.uk/dp/B07YJPDDKQ) matched · 356 ratings
- [ ] **N015 · USB logic analyser 24 MHz** · 81/90 · interface / programmer<br>
  Eight-channel digital timing capture for bench troubleshooting.<br>
  [Ali](https://www.aliexpress.com/item/1005013298820470.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013298820470) · [Amazon UK](https://www.amazon.co.uk/dp/B077LSG5P2) matched · 570 ratings
- [ ] **N016 · ZK-4KX bench regulator** · 81/90 · power / dc to dc<br>
  Adjustable bench source with a display and front controls.<br>
  [Ali](https://www.aliexpress.com/item/1005012572182723.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012572182723) · [Amazon UK](https://www.amazon.co.uk/dp/B08P37TKHY) matched · 323 ratings
- [ ] **N017 · ESP8266 D1 Mini** · 80/90 · microcontroller / development<br>
  Opens the stackable D1 shield family. Check USB revision.<br>
  [Ali](https://www.aliexpress.com/item/32630518881.html) 3K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B0GBQ4ZCBH) related · — ratings
- [ ] **N018 · BME680 four-in-one** · 80/90 · sensor / environmental<br>
  Combines pressure, humidity, temperature and gas response in one weather node.<br>
  [Ali](https://www.aliexpress.com/item/1005010502150748.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005010502150748) · [Amazon UK](https://www.amazon.co.uk/dp/B07K1CGQTJ) matched · 70 ratings
- [ ] **N019 · CH341A EEPROM programmer** · 79/90 · interface / programmer<br>
  ZIF socket for removable serial memories. Exclude the clip.<br>
  [Ali](https://www.aliexpress.com/item/1005013336282661.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005013336282661) · [Amazon UK](https://www.amazon.co.uk/dp/B08HQB1VL8) matched · 276 ratings · 50+ bought last month
- [ ] **N020 · CNC Shield V3** · 79/90 · interface / expansion<br>
  Brings existing StepStick carriers together for a multi-axis machine.<br>
  [Ali](https://www.aliexpress.com/item/1005008093295336.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005008093295336) · [Amazon UK](https://www.amazon.co.uk/dp/B08KXNQVQP) matched · 214 ratings
- [ ] **N021 · ESP32-2432S028R touch display** · 79/90 · microcontroller / development<br>
  One-board dashboard combining an ESP32 and resistive touchscreen.<br>
  [Ali](https://www.aliexpress.com/item/1005009291140081.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009291140081) · [Amazon UK](https://www.amazon.co.uk/dp/B0CQX9Q68P) matched · 15 ratings · 50+ bought last month
- [ ] **N022 · LCD2004 with I²C backpack** · 79/90 · output / display<br>
  Four text rows for multi-sensor panels.<br>
  [Ali](https://www.aliexpress.com/item/1873368596.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1873368596) · [Amazon UK](https://www.amazon.co.uk/dp/B0B76VGXYH) matched · 215 ratings
- [ ] **N023 · Waveshare 2.13-inch e-paper HAT** · 79/90 · output / display<br>
  Persistent labels for Pi hosts. Check the HAT revision.<br>
  [Ali](https://www.aliexpress.com/item/1005009775360157.html) [record](https://da.pricearchive.org/aliexpress.com/item/1005009775360157) · [Amazon UK](https://www.amazon.co.uk/dp/B07Q5PZMGT) matched · 294 ratings
- [ ] **N024 · DC 0–25 V divider module** · 78/90 · sensor / power monitor<br>
  Simple passive analogue voltage sensing for battery projects.<br>
  [Ali](https://www.aliexpress.com/item/1005010450692318.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005010450692318) · [Amazon UK](https://www.amazon.co.uk/dp/B07YC89B8F) matched · 28 ratings
- [ ] **N025 · 4×4 tactile matrix keypad PCB** · 77/90 · input / keypad<br>
  Sixteen physical buttons for codes and menu entry. Exclude membrane-only pads.<br>
  [Ali](https://www.aliexpress.com/item/1005011765155077.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005011765155077) · [Amazon UK](https://www.amazon.co.uk/dp/B07DK57KVM) matched · 80 ratings

### N026 to N050

- [ ] **N026 · IRF520 driver module** · 77/90 · output / switch<br>
  Widely used switching tutorial board. Check gate drive before application.<br>
  [Ali](https://www.aliexpress.com/item/4001177031942.html) [record](https://www.pricearchive.org/aliexpress.com/item/4001177031942) · [Amazon UK](https://www.amazon.co.uk/dp/B06XHH1TQM) matched · 103 ratings
- [ ] **N027 · LM317 adjustable linear board** · 77/90 · power / voltage regulator<br>
  Simple adjustable linear supply for analogue experiments.<br>
  [Ali](https://www.aliexpress.com/item/1005013158374651.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013158374651) · [Amazon UK](https://www.amazon.co.uk/dp/B07DK73B7C) matched · 94 ratings
- [ ] **N028 · PC817 four-channel optocoupler** · 77/90 · interface / isolation<br>
  Bridges groups of externally powered digital inputs.<br>
  [Ali](https://www.aliexpress.com/item/1005007822538373.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005007822538373) · [Amazon UK](https://www.amazon.co.uk/dp/B07HC5VV5X) matched · 90 ratings
- [ ] **N029 · RP2040-Zero** · 77/90 · microcontroller / development<br>
  Compact USB peripheral host with edge pads.<br>
  [Ali](https://www.aliexpress.com/item/1005010768723373.html) 977 sold · [Amazon UK](https://www.amazon.co.uk/dp/B0H3ZXGPP2) matched · — ratings
- [ ] **N030 · STM32F103C8T6 Blue Pill** · 77/90 · microcontroller / development<br>
  Adds an inexpensive Arm target with SWD. Resolve C6 versus C8 first.<br>
  [Ali](https://www.aliexpress.com/item/1005009717969232.html) ★ 3K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B0C9PKJF2T) matched · — ratings
- [ ] **N031 · WS2812 8×8 matrix** · 77/90 · output / display<br>
  Full-colour pixel graphics on a rigid square board.<br>
  [Ali](https://www.aliexpress.com/item/1005013013728169.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005013013728169) · [Amazon UK](https://www.amazon.co.uk/dp/B0DDPWTH83) matched · 103 ratings
- [ ] **N032 · NodeMCU V3 ESP8266** · 76/90 · microcontroller / development<br>
  Full-length Wi-Fi host for breadboard tutorials.<br>
  [Ali](https://www.aliexpress.com/item/1005008485713481.html) 2K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B09Z6T2XS4) matched · — ratings
- [ ] **N033 · Raspberry Pi Pico W** · 76/90 · microcontroller / development<br>
  Wireless Pico carrier. Keep antenna space visible in a future model.<br>
  [Ali](https://www.aliexpress.com/item/1005007393927221.html) ★ 30K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B0BN5YT8W6) matched · 125 ratings
- [ ] **N034 · USBasp AVR ISP** · 76/90 · interface / programmer<br>
  Programs AVR boards without a serial bootloader.<br>
  [Ali](https://www.aliexpress.com/item/4000631663299.html) [record](https://da.pricearchive.org/aliexpress.com/item/4000631663299) · [Amazon UK](https://www.amazon.co.uk/dp/B07Y3B8H91) matched · 527 ratings
- [ ] **N035 · Heltec WiFi LoRa 32 V3** · 75/90 · wireless / rf transceiver<br>
  Integrated ESP32, OLED and LoRa for portable network nodes. The Ali lead names 915 MHz. Confirm region and revision.<br>
  [Ali](https://www.aliexpress.com/item/1005012465277597.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012465277597) · [Amazon UK](https://www.amazon.co.uk/dp/B0F1CXG94J) related · 581 ratings · 100+ bought last month
- [ ] **N036 · A4988 or DRV8825 socket carrier** · 75/90 · output / motor / stepper / driver<br>
  One-axis breakout with a removable driver. Select the empty adapter.<br>
  [Ali](https://www.aliexpress.com/item/1005009193077232.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009193077232) · [Amazon UK](https://www.amazon.co.uk/dp/B07NSVN9BR) matched · 70 ratings
- [ ] **N037 · ESP32-CAM OV2640** · 75/90 · microcontroller / development<br>
  Camera trap or time-lapse host. Retain the camera carrier only.<br>
  [Ali](https://www.aliexpress.com/item/1005006861114206.html) ★ 1K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B08X3GRK22) matched · — ratings
- [ ] **N038 · GY-906 MLX90614** · 75/90 · sensor / temperature<br>
  Single-point contactless surface temperature readings.<br>
  [Ali](https://www.aliexpress.com/item/1005005995826372.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005005995826372) · [Amazon UK](https://www.amazon.co.uk/dp/B07YKNQQ7P) matched · 45 ratings
- [ ] **N039 · GY-9960 APDS9960** · 75/90 · sensor / optical<br>
  Gesture control and proximity for touchless menus.<br>
  [Ali](https://www.aliexpress.com/item/1005012674109402.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012674109402) · [Amazon UK](https://www.amazon.co.uk/dp/B01NACU412) matched · 54 ratings
- [ ] **N040 · INA3221** · 75/90 · sensor / power monitor<br>
  Monitor three supply rails from one I²C board.<br>
  [Ali](https://www.aliexpress.com/item/1005006386402576.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006386402576) · [Amazon UK](https://www.amazon.co.uk/dp/B091FHXTMB) matched · 32 ratings
- [ ] **N041 · ISD1820 recorder** · 75/90 · output / audio<br>
  Direct record and replay with local buttons.<br>
  [Ali](https://www.aliexpress.com/item/1005009100487864.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009100487864) · [Amazon UK](https://www.amazon.co.uk/dp/B07Y1QQBSW) matched · 59 ratings
- [ ] **N042 · MAX31865 RTD interface** · 75/90 · sensor / temperature<br>
  Brings platinum resistance probes into the catalogue. Select PT100.<br>
  [Ali](https://www.aliexpress.com/item/1005008555269766.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005008555269766) · [Amazon UK](https://www.amazon.co.uk/dp/B091FH3L9P) matched · 52 ratings
- [ ] **N043 · SN65HVD230 CAN transceiver** · 75/90 · interface / bus<br>
  Direct connection for a host with its own CAN controller.<br>
  [Ali](https://www.aliexpress.com/item/1005012588695876.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012588695876) · [Amazon UK](https://www.amazon.co.uk/dp/B0B1WW5XHV) matched · 35 ratings
- [ ] **N044 · TM1638 LED and key panel** · 75/90 · output / display<br>
  Combines numeric output and physical buttons. Pick the eight-key version.<br>
  [Ali](https://www.aliexpress.com/item/1005010659969620.html) ★ [record](https://vi.pricearchive.org/aliexpress.com/item/1005010659969620) · [Amazon UK](https://www.amazon.co.uk/dp/B07Y9QB74M) matched · 38 ratings
- [ ] **N045 · Water level trace board** · 75/90 · sensor / liquid<br>
  Simple immersion-depth demonstrations using exposed tracks.<br>
  [Ali](https://www.aliexpress.com/item/1005009887964542.html) [record](https://no.pricearchive.org/aliexpress.com/item/1005009887964542) · [Amazon UK](https://www.amazon.co.uk/dp/B07DJ5FZ31) matched · 70 ratings
- [ ] **N046 · Waveshare 2.9-inch e-paper module** · 75/90 · output / display<br>
  Wider battery-powered signs using a separate SPI board.<br>
  [Ali](https://www.aliexpress.com/item/1005007907871888.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005007907871888) · [Amazon UK](https://www.amazon.co.uk/dp/B07Q5PZQ9F) matched · 66 ratings
- [ ] **N047 · XD-204 Uno data logger** · 75/90 · interface / expansion<br>
  Combines removable storage and timekeeping on one shield.<br>
  [Ali](https://www.aliexpress.com/item/1005012641224402.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012641224402) · [Amazon UK](https://www.amazon.co.uk/dp/B07F6XTXZ6) matched · 36 ratings
- [ ] **N048 · Uno R4 WiFi** · 75/90 · microcontroller / development<br>
  Adds a matrix and wireless connectivity to the shield format.<br>
  [Ali](https://www.aliexpress.com/item/1005010441693428.html) 2 sold · [Amazon UK](https://www.amazon.co.uk/dp/B0C8V88Z9D) matched · 2311 ratings · 200+ bought last month
- [ ] **N049 · ADuM3160 USB isolator** · 74/90 · interface / isolation<br>
  Separates USB grounds during bench testing.<br>
  [Ali](https://www.aliexpress.com/item/1005009623362596.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009623362596) · [Amazon UK](https://www.amazon.co.uk/dp/B093LKN3YH) matched · 243 ratings
- [ ] **N050 · Mega 2560 screw shield** · 74/90 · interface / expansion<br>
  Makes high-pin-count installations serviceable with terminal blocks.<br>
  [Ali](https://www.aliexpress.com/item/1005013284747849.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013284747849) · [Amazon UK](https://www.amazon.co.uk/dp/B01N2N7LZA) matched · 288 ratings

### N051 to N075

- [ ] **N051 · RAMPS 1.4** · 74/90 · interface / expansion<br>
  Mega-based printer controller with removable motor drivers.<br>
  [Ali](https://www.aliexpress.com/item/1005003358359245.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005003358359245) · [Amazon UK](https://www.amazon.co.uk/dp/B06XZ46PDJ) matched · 155 ratings
- [ ] **N052 · 1S LED capacity indicator** · 73/90 · power / battery management<br>
  Panel-mounted battery status without a host processor.<br>
  [Ali](https://www.aliexpress.com/item/1005012418318503.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012418318503) · [Amazon UK](https://www.amazon.co.uk/dp/B0F59VLYTH) matched · 17 ratings
- [ ] **N053 · CN3065 solar charger** · 73/90 · power / battery charger<br>
  Panel-powered outdoor sensor nodes.<br>
  [Ali](https://www.aliexpress.com/item/1005013139397007.html) [record](https://sv.pricearchive.org/aliexpress.com/item/1005013139397007) · [Amazon UK](https://www.amazon.co.uk/dp/B08C521Y3P) matched · 28 ratings
- [ ] **N054 · HC-12 UART radio** · 73/90 · wireless / serial<br>
  Transparent sub-GHz serial link for remote sensors.<br>
  [Ali](https://www.aliexpress.com/item/1005012000106568.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012000106568) · [Amazon UK](https://www.amazon.co.uk/dp/B07YJDRW6V) matched · 17 ratings
- [ ] **N055 · KY-005 IR emitter** · 73/90 · output / infrared<br>
  Completes the existing infrared receiver with a transmitter.<br>
  [Ali](https://www.aliexpress.com/item/1005012641724829.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005012641724829) · [Amazon UK](https://www.amazon.co.uk/dp/B0F9L3SZ97) matched · 17 ratings
- [ ] **N056 · Mega 2560 R3** · 73/90 · microcontroller / development<br>
  Large I/O host for automation and printer shields. Exclude kit accessories.<br>
  [Ali](https://www.aliexpress.com/item/1005008973924627.html) ★ 529 sold · [Amazon UK](https://www.amazon.co.uk/dp/B06XKHN62M) matched · — ratings
- [ ] **N057 · Sensor Shield V5** · 73/90 · interface / expansion<br>
  Fans out Uno pins into three-wire servo and sensor rows.<br>
  [Ali](https://www.aliexpress.com/item/1005009288638202.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009288638202) · [Amazon UK](https://www.amazon.co.uk/dp/B079DJPP54) matched · 27 ratings
- [ ] **N058 · USB-C PD source board** · 73/90 · power / dc to dc<br>
  Provides a negotiated output to complement the existing sink trigger. Verify direction.<br>
  [Ali](https://www.aliexpress.com/item/1005010763555470.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010763555470) · [Amazon UK](https://www.amazon.co.uk/dp/B0FK54SF74) matched · 29 ratings
- [ ] **N059 · WT32-ETH01** · 73/90 · microcontroller / development<br>
  Wired ESP32 projects without a separate network shield.<br>
  [Ali](https://www.aliexpress.com/item/1005012775853335.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012775853335) · [Amazon UK](https://www.amazon.co.uk/dp/B0BVQLYVTM) matched · 24 ratings
- [ ] **N060 · LM2596 buck with voltmeter** · 72/90 · power / dc to dc<br>
  Integrated display for bench use. Require a distinct PCB from the plain buck.<br>
  [Ali](https://www.aliexpress.com/item/1005012316923687.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012316923687) · [Amazon UK](https://www.amazon.co.uk/dp/B07VMLMLFN) matched · 133 ratings
- [ ] **N061 · 3S Li-ion protection board** · 72/90 · power / battery management<br>
  Three-cell pack and balance connections. Confirm exact board variant.<br>
  [Ali](https://www.aliexpress.com/item/1005004438764933.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005004438764933) · [Amazon UK](https://www.amazon.co.uk/dp/B0CD753437) matched · 113 ratings
- [ ] **N062 · L293D motor shield** · 72/90 · interface / expansion<br>
  Multi-motor robot base with stacked Uno headers.<br>
  [Ali](https://www.aliexpress.com/item/1005013803999419.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013803999419) · [Amazon UK](https://www.amazon.co.uk/dp/B07DK4NHRW) matched · 131 ratings
- [ ] **N063 · LM386 mono board** · 72/90 · output / audio<br>
  Through-hole audio lessons and signal tracing.<br>
  [Ali](https://www.aliexpress.com/item/1005013036053599.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005013036053599) · [Amazon UK](https://www.amazon.co.uk/dp/B07XKZ3GX7) matched · 82 ratings
- [ ] **N064 · MQ-135 comparator board** · 72/90 · sensor / gas<br>
  Air quality experiments alongside the existing MQ-2.<br>
  [Ali](https://www.aliexpress.com/item/1005012968399645.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012968399645) · [Amazon UK](https://www.amazon.co.uk/dp/B07L73VTTY) matched · 98 ratings
- [ ] **N065 · Micro-USB five-pin breakout** · 72/90 · interface / connector<br>
  Adds the legacy data connector alongside USB-C.<br>
  [Ali](https://www.aliexpress.com/item/1005012459018419.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012459018419) · [Amazon UK](https://www.amazon.co.uk/dp/B08ZML34CK) matched · 123 ratings
- [ ] **N066 · TEA5767 FM receiver** · 72/90 · output / audio<br>
  Tunable broadcast receiver for microcontroller radios.<br>
  [Ali](https://www.aliexpress.com/item/1005009048098261.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009048098261) · [Amazon UK](https://www.amazon.co.uk/dp/B07VBVDNLL) matched · 88 ratings
- [ ] **N067 · Uno screw terminal shield** · 72/90 · interface / expansion<br>
  Panel wiring for shield-format hosts.<br>
  [Ali](https://www.aliexpress.com/item/1005009533049057.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005009533049057) · [Amazon UK](https://www.amazon.co.uk/dp/B092LQXSLG) matched · 136 ratings
- [ ] **N068 · Nano V3 terminal carrier** · 71/90 · interface / expansion<br>
  Breaks out the registered Nano for screw wiring.<br>
  [Ali](https://www.aliexpress.com/item/1005012825100753.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012825100753) · [Amazon UK](https://www.amazon.co.uk/dp/B0D7ZXD5Z6) related · 79 ratings
- [ ] **N069 · 1602 LCD keypad shield** · 71/90 · input / keypad<br>
  Stackable menu display with an integrated button row.<br>
  [Ali](https://www.aliexpress.com/item/1005008258017183.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005008258017183) · [Amazon UK](https://www.amazon.co.uk/dp/B093SN328Z) matched · 12 ratings
- [ ] **N070 · LTC3780 buck-boost board** · 71/90 · power / dc to dc<br>
  Regulates across changing battery voltages. Verify both operating modes.<br>
  [Ali](https://www.aliexpress.com/item/1005005301470472.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005005301470472) · [Amazon UK](https://www.amazon.co.uk/dp/B093WS446W) matched · 10 ratings
- [ ] **N071 · TP5100 selectable charger** · 71/90 · power / battery charger<br>
  Adds a two-cell charging option. Verify the board configuration.<br>
  [Ali](https://www.aliexpress.com/item/1005013762437255.html) ★ [record](https://ms.pricearchive.org/aliexpress.com/item/1005013762437255) · [Amazon UK](https://www.amazon.co.uk/dp/B0G1313BM3) matched · 8 ratings
- [ ] **N072 · TTP229 sixteen-key panel** · 71/90 · input / touch<br>
  Serial touch keyboard for PIN entry and macros.<br>
  [Ali](https://www.aliexpress.com/item/32764970884.html) [record](https://ro.pricearchive.org/aliexpress.com/item/32764970884) · [Amazon UK](https://www.amazon.co.uk/dp/B07YJD4FRS) matched · 5 ratings
- [ ] **N073 · US-100 ultrasonic board** · 71/90 · sensor / distance<br>
  A serial ranging option alongside trigger and echo. Confirm mode jumper.<br>
  [Ali](https://www.aliexpress.com/item/1005010810266680.html) [record](https://vi.pricearchive.org/aliexpress.com/item/1005010810266680) · [Amazon UK](https://www.amazon.co.uk/dp/B07BFPB7FQ) matched · 11 ratings
- [ ] **N074 · SH1106 128×64 OLED** · 70/90 · output / display<br>
  Adds a different controller and mounting pattern to monochrome displays.<br>
  [Ali](https://www.aliexpress.com/item/1005006099414855.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006099414855) · [Amazon UK](https://www.amazon.co.uk/dp/B0DFCH21S2) matched · 73 ratings
- [ ] **N075 · Auto-direction TTL to RS485** · 70/90 · interface / bus<br>
  Saves a direction-control line on UART bridges. Verify automatic control.<br>
  [Ali](https://www.aliexpress.com/item/1005003954816954.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005003954816954) · [Amazon UK](https://www.amazon.co.uk/dp/B0F7LFVM6Q) matched · 42 ratings

### N076 to N100

- [ ] **N076 · CN3791 solar controller** · 70/90 · power / battery charger<br>
  Alternative panel inputs for solar logging. Choose one input variant.<br>
  [Ali](https://www.aliexpress.com/item/1005012217950914.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012217950914) · [Amazon UK](https://www.amazon.co.uk/dp/B083GSC44X) matched · 31 ratings
- [ ] **N077 · DRV8871 single bridge** · 70/90 · output / motor / dc / driver<br>
  Single brushed motor with current regulation.<br>
  [Ali](https://www.aliexpress.com/item/1005010191916956.html) [record](https://vi.pricearchive.org/aliexpress.com/item/1005010191916956) · [Amazon UK](https://www.amazon.co.uk/dp/B06Y4VRXN4) matched · 38 ratings
- [ ] **N078 · Digispark ATtiny85** · 70/90 · microcontroller / development<br>
  Tiny USB-powered button and indicator projects.<br>
  [Ali](https://www.aliexpress.com/item/1005013490501862.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013490501862) · [Amazon UK](https://www.amazon.co.uk/dp/B07ML2SJZN) matched · 71 ratings
- [ ] **N079 · MAX7219 eight-digit display** · 70/90 · output / display<br>
  Long numeric counters with a serial interface.<br>
  [Ali](https://www.aliexpress.com/item/1005010254471499.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010254471499) · [Amazon UK](https://www.amazon.co.uk/dp/B086GKV958) matched · 40 ratings
- [ ] **N080 · Pro Mini ATmega328P 3.3 V** · 70/90 · microcontroller / development<br>
  Low-power AVR projects with an external serial programmer. Check clock option.<br>
  [Ali](https://www.aliexpress.com/item/1005006389719750.html) ★ [record](https://da.pricearchive.org/aliexpress.com/item/1005006389719750) · [Amazon UK](https://www.amazon.co.uk/dp/B01DUSDQQ8) matched · 62 ratings
- [ ] **N081 · RDM6300 reader** · 70/90 · interface / rfid / reader<br>
  Adds 125 kHz tag reading with an external coil.<br>
  [Ali](https://www.aliexpress.com/item/32351392187.html) [record](https://www.pricearchive.org/aliexpress.com/item/32351392187) · [Amazon UK](https://www.amazon.co.uk/dp/B07DK78757) matched · 67 ratings
- [ ] **N082 · USB-A female breakout** · 70/90 · interface / connector<br>
  Accessible host connector for panel and test fixtures.<br>
  [Ali](https://www.aliexpress.com/item/1005013459574366.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005013459574366) · [Amazon UK](https://www.amazon.co.uk/dp/B07YDQ6GPQ) matched · 63 ratings
- [ ] **N083 · XH-M609 disconnect board** · 70/90 · power / battery management<br>
  Digital low-voltage cutoff controller. Check relay contacts. Require the full relay connector study.<br>
  [Ali](https://www.aliexpress.com/item/1005012437842356.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012437842356) · [Amazon UK](https://www.amazon.co.uk/dp/B08BCMH1FY) matched · 56 ratings
- [ ] **N084 · XL4016 step-down converter** · 70/90 · power / dc to dc<br>
  Larger heatsink and terminal geometry for workshop supplies.<br>
  [Ali](https://www.aliexpress.com/item/1005010587740999.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010587740999) · [Amazon UK](https://www.amazon.co.uk/dp/B07Z75JD7Z) matched · 46 ratings
- [ ] **N085 · 18650 Battery Shield V3** · 69/90 · power / battery charger<br>
  Replaceable cell holder plus supply rails for portable prototypes.<br>
  [Ali](https://www.aliexpress.com/item/1005006626726176.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006626726176) · [Amazon UK](https://www.amazon.co.uk/dp/B09Q4ZMNLW) related · 56 ratings
- [ ] **N086 · BNO055 orientation board** · 69/90 · sensor / motion<br>
  On-board fusion simplifies robot heading and tilt.<br>
  [Ali](https://www.aliexpress.com/item/1005011877767338.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005011877767338) · [Amazon UK](https://www.amazon.co.uk/dp/B0FT3DK7FP) matched · 1 ratings
- [ ] **N087 · KY-012 active buzzer** · 69/90 · output / audio<br>
  Simple on-off signalling alongside the passive buzzer.<br>
  [Ali](https://www.aliexpress.com/item/1005009534810058.html) [record](https://no.pricearchive.org/aliexpress.com/item/1005009534810058) · [Amazon UK](https://www.amazon.co.uk/dp/B0H3P65LCG) matched · 1 ratings
- [ ] **N088 · SOIC-8 to DIP-8 adapter** · 69/90 · interface / connector<br>
  Use surface-mount devices in breadboard prototypes.<br>
  [Ali](https://www.aliexpress.com/item/1005010504796247.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005010504796247) · [Amazon UK](https://www.amazon.co.uk/dp/B0DQKVT6WB) matched · 2 ratings
- [ ] **N089 · L298P shield** · 69/90 · output / motor / dc / driver<br>
  Stacks motor control directly onto an Uno.<br>
  [Ali](https://www.aliexpress.com/item/1005008722238555.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005008722238555) · [Amazon UK](https://www.amazon.co.uk/dp/B01LVXM0JS) matched · 242 ratings
- [ ] **N090 · STM32F411CEU6 Black Pill** · 69/90 · microcontroller / development<br>
  Faster control and signal processing on a distinct header layout.<br>
  [Ali](https://www.aliexpress.com/item/1005009581155973.html) 1K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B0H7BG6J3H) matched · — ratings
- [ ] **N091 · AD620 amplifier** · 68/90 · output / signal<br>
  Amplifies differential bridge signals before digitisation.<br>
  [Ali](https://www.aliexpress.com/item/1005009829423718.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009829423718) · [Amazon UK](https://www.amazon.co.uk/dp/B098D7FRNQ) matched · 22 ratings
- [ ] **N092 · AD9833 waveform generator** · 68/90 · output / signal<br>
  Programmable sine and triangle source for instrument tests.<br>
  [Ali](https://www.aliexpress.com/item/1005006690938965.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006690938965) · [Amazon UK](https://www.amazon.co.uk/dp/B07DJT8Z49) matched · 27 ratings
- [ ] **N093 · AT24C256 EEPROM** · 68/90 · interface / storage<br>
  Stores configuration and calibration data over I²C.<br>
  [Ali](https://www.aliexpress.com/item/1005013513856475.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005013513856475) · [Amazon UK](https://www.amazon.co.uk/dp/B07XLGJPMJ) matched · 25 ratings
- [ ] **N094 · Five-key analogue keypad** · 68/90 · input / keypad<br>
  Several navigation keys share one ADC input.<br>
  [Ali](https://www.aliexpress.com/item/1005010181873599.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010181873599) · [Amazon UK](https://www.amazon.co.uk/dp/B07QM7VBP1) matched · 28 ratings
- [ ] **N095 · IRF540 four-channel switch** · 68/90 · output / switch<br>
  Multi-load control with four screw-terminal outputs.<br>
  [Ali](https://www.aliexpress.com/item/1005008697781906.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005008697781906) · [Amazon UK](https://www.amazon.co.uk/dp/B07MPB52GC) matched · 22 ratings
- [ ] **N096 · LIS3DH accelerometer** · 68/90 · sensor / motion<br>
  Event and tap sensing for portable projects.<br>
  [Ali](https://www.aliexpress.com/item/1005012341609214.html) [record](https://uk.pricearchive.org/aliexpress.com/item/1005012341609214) · [Amazon UK](https://www.amazon.co.uk/dp/B075V1JMQB) matched · 16 ratings
- [ ] **N097 · LM358 gain module** · 68/90 · output / signal<br>
  Adjusts weak analogue signals before an ADC.<br>
  [Ali](https://www.aliexpress.com/item/1005012276373029.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005012276373029) · [Amazon UK](https://www.amazon.co.uk/dp/B07D1VXRDL) matched · 23 ratings
- [ ] **N098 · MH-M18 Bluetooth audio** · 68/90 · output / audio<br>
  Add a wireless stereo input to an existing amplifier.<br>
  [Ali](https://www.aliexpress.com/item/1005012967387276.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012967387276) · [Amazon UK](https://www.amazon.co.uk/dp/B07PRNN8FC) matched · 19 ratings
- [ ] **N099 · OV7670 camera** · 68/90 · sensor / measurement<br>
  Parallel video capture on an external microcontroller. Check FIFO option.<br>
  [Ali](https://www.aliexpress.com/item/1005010184102596.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010184102596) · [Amazon UK](https://www.amazon.co.uk/dp/B08D7DFK18) matched · 15 ratings
- [ ] **N100 · PCF8591 ADC and DAC** · 68/90 · interface / adc<br>
  Combines analogue inputs with one output for feedback demonstrations.<br>
  [Ali](https://www.aliexpress.com/item/1005009869799762.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005009869799762) · [Amazon UK](https://www.amazon.co.uk/dp/B07DJ4NVRK) matched · 29 ratings

### N101 to N125

- [ ] **N101 · Piezo vibration module** · 68/90 · sensor / measurement<br>
  Captures taps and flexing through a piezo element.<br>
  [Ali](https://www.aliexpress.com/item/1005012560966923.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012560966923) · [Amazon UK](https://www.amazon.co.uk/dp/B081JP8HGP) matched · 28 ratings
- [ ] **N102 · Si5351A clock generator** · 68/90 · output / signal<br>
  Multiple tunable clocks for radio and logic experiments.<br>
  [Ali](https://www.aliexpress.com/item/1005008589351483.html) [record](https://no.pricearchive.org/aliexpress.com/item/1005008589351483) · [Amazon UK](https://www.amazon.co.uk/dp/B09698D3K4) matched · 26 ratings
- [ ] **N103 · TEMT6000** · 68/90 · sensor / ambient light<br>
  Analogue ambient light for automatic dimmers.<br>
  [Ali](https://www.aliexpress.com/item/1005012756987059.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012756987059) · [Amazon UK](https://www.amazon.co.uk/dp/B08SM32DJL) matched · 21 ratings
- [ ] **N104 · W25Q64 SPI flash** · 68/90 · interface / storage<br>
  Local storage for assets and firmware images.<br>
  [Ali](https://www.aliexpress.com/item/1005013801627555.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013801627555) · [Amazon UK](https://www.amazon.co.uk/dp/B07PNDXGXW) matched · 28 ratings
- [ ] **N105 · Leonardo R3** · 68/90 · microcontroller / development<br>
  Native USB HID with full Uno-style shield headers.<br>
  [Ali](https://www.aliexpress.com/item/1005007125126264.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005007125126264) · [Amazon UK](https://www.amazon.co.uk/dp/B008A36R2Y) matched · 838 ratings
- [ ] **N106 · ESP32 38-pin screw carrier** · 67/90 · interface / expansion<br>
  Makes DevKitC wiring removable in permanent builds.<br>
  [Ali](https://www.aliexpress.com/item/1005013492119171.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005013492119171) · [Amazon UK](https://www.amazon.co.uk/dp/B0DZ26SPDJ) related · 24 ratings
- [ ] **N107 · VL53L1X ranger** · 67/90 · sensor / distance<br>
  Adjustable region of interest for narrow targets. Check silicon against VL53L0X.<br>
  [Ali](https://www.aliexpress.com/item/1005007564138333.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005007564138333) · [Amazon UK](https://www.amazon.co.uk/dp/B0D12NXJGD) related · 21 ratings
- [ ] **N108 · CH340G USB to TTL** · 67/90 · interface / usb serial<br>
  General UART access with separate voltage options. Exclude ESP-01 sockets.<br>
  [Ali](https://www.aliexpress.com/item/1005012641462096.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012641462096) · [Amazon UK](https://www.amazon.co.uk/dp/B09Z2GZVZY) matched · — ratings
- [ ] **N109 · Five-channel TCRT5000 array** · 67/90 · sensor / distance<br>
  A line-following robot can measure position across a strip.<br>
  [Ali](https://www.aliexpress.com/item/1005012056969863.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012056969863) · [Amazon UK](https://www.amazon.co.uk/dp/B0H298HSR9) matched · — ratings
- [ ] **N110 · HLK-LD2450 tracking radar** · 67/90 · sensor / motion<br>
  Adds position tracking for room zones.<br>
  [Ali](https://www.aliexpress.com/item/1005006053111325.html) [record](https://pl.pricearchive.org/aliexpress.com/item/1005006053111325) · [Amazon UK](https://www.amazon.co.uk/dp/B0H75HQ2HK) matched · — ratings
- [ ] **N111 · IP5306 power bank module** · 67/90 · power / battery charger<br>
  Combined charging and boosted output for portable devices.<br>
  [Ali](https://www.aliexpress.com/item/1005012994502719.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012994502719) · [Amazon UK](https://www.amazon.co.uk/dp/B0HVMX3V5N) matched · — ratings
- [ ] **N112 · KY-001 DS18B20** · 67/90 · sensor / temperature<br>
  On-board 1-Wire sensor to complement the existing remote probe adapter.<br>
  [Ali](https://www.aliexpress.com/item/1005013400777029.html) [record](https://ro.pricearchive.org/aliexpress.com/item/1005013400777029) · [Amazon UK](https://www.amazon.co.uk/dp/B0HGBL4BPM) matched · — ratings
- [ ] **N113 · KY-004 push button** · 67/90 · input / keypad<br>
  Basic momentary input with a ready-made connector.<br>
  [Ali](https://www.aliexpress.com/item/1005012773377383.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012773377383) · [Amazon UK](https://www.amazon.co.uk/dp/B0H15FPYCQ) matched · — ratings
- [ ] **N114 · MAX17048 fuel gauge** · 67/90 · power / battery management<br>
  Software-readable state of charge via I²C.<br>
  [Ali](https://www.aliexpress.com/item/1005012636085678.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012636085678) · [Amazon UK](https://www.amazon.co.uk/dp/B0GXJLXR2Y) matched · — ratings
- [ ] **N115 · PCM5102A I²S DAC** · 67/90 · output / audio<br>
  Stereo line output for external amplifiers.<br>
  [Ali](https://www.aliexpress.com/item/1005013419686940.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013419686940) · [Amazon UK](https://www.amazon.co.uk/dp/B0FCG4JQ81) matched · — ratings
- [ ] **N116 · Rotary potentiometer module** · 67/90 · input / position<br>
  Continuous analogue setting for speed or brightness.<br>
  [Ali](https://www.aliexpress.com/item/1005011897805317.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005011897805317) · [Amazon UK](https://www.amazon.co.uk/dp/B0DLWHVHYQ) matched · — ratings
- [ ] **N117 · SX1278 Ra-02 LoRa** · 67/90 · wireless / rf transceiver<br>
  Adds a compact SPI spread-spectrum module. Confirm carrier and antenna connection.<br>
  [Ali](https://www.aliexpress.com/item/1005009604699434.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009604699434) · [Amazon UK](https://www.amazon.co.uk/dp/B0GN329L5H) matched · — ratings
- [ ] **N118 · W1209 single relay thermostat** · 67/90 · output / relay<br>
  Standalone temperature control with probe and front-panel buttons. Require the full relay connector study.<br>
  [Ali](https://www.aliexpress.com/item/1005007901643802.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005007901643802) · [Amazon UK](https://www.amazon.co.uk/dp/B0FP2HZYNS) matched · — ratings
- [ ] **N119 · nRF52840 SuperMini** · 67/90 · microcontroller / development<br>
  BLE controller for split keyboards and wireless input devices.<br>
  [Ali](https://www.aliexpress.com/item/1005013770165931.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005013770165931) · [Amazon UK](https://www.amazon.co.uk/dp/B0HXL8GVLG) matched · — ratings
- [ ] **N120 · Tiny RTC DS1307** · 67/90 · interface / timekeeping<br>
  Common clock and EEPROM stack for older logger designs.<br>
  [Ali](https://www.aliexpress.com/item/1005013816690556.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013816690556) · [Amazon UK](https://www.amazon.co.uk/dp/B07DJ4YD6V) matched · 116 ratings
- [ ] **N121 · SIM800L GSM breakout** · 67/90 · wireless / serial<br>
  Legacy cellular telemetry where 2G service is available.<br>
  [Ali](https://www.aliexpress.com/item/1005004418116269.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005004418116269) · [Amazon UK](https://www.amazon.co.uk/dp/B01DLIJM2E) matched · 136 ratings
- [ ] **N122 · ESP32 DevKit V1 30-pin CH340** · 66/90 · microcontroller / development<br>
  Fits narrower carriers. Count the pins before separating it from the 38-pin version.<br>
  [Ali](https://www.aliexpress.com/item/1005012049775045.html) ★ 4K+ sold · [Amazon UK](https://www.amazon.co.uk/dp/B0D7MGPBD1) related · 139 ratings
- [ ] **N123 · 1S Li-ion protection board** · 66/90 · power / battery management<br>
  Compact single-cell pack footprint. Verify terminals and chemistry.<br>
  [Ali](https://www.aliexpress.com/item/1005012683640316.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012683640316) · [Amazon UK](https://www.amazon.co.uk/dp/B093V44JLL) related · 143 ratings
- [ ] **N124 · QC3 USB-A buck module** · 66/90 · power / dc to dc<br>
  Converts a DC rail into a charging outlet. Confirm port count.<br>
  [Ali](https://www.aliexpress.com/item/1005006849723085.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006849723085) · [Amazon UK](https://www.amazon.co.uk/dp/B0B5D46JXJ) related · 109 ratings
- [ ] **N125 · USB to CAN analyser** · 66/90 · interface / usb serial<br>
  Desktop diagnostics for existing CAN nodes. Select an exposed PCB.<br>
  [Ali](https://www.aliexpress.com/item/1005011664566215.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005011664566215) · [Amazon UK](https://www.amazon.co.uk/dp/B0BMQ8GCQC) related · 91 ratings

### N126 to N150

- [ ] **N126 · DC backup power board** · 66/90 · power / battery charger<br>
  Battery-backed supply for unattended nodes. Select one output option.<br>
  [Ali](https://www.aliexpress.com/item/1005012805967999.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012805967999) · [Amazon UK](https://www.amazon.co.uk/dp/B0BQXMTYSQ) matched · 7 ratings
- [ ] **N127 · GUVA-S12SD UV** · 66/90 · sensor / ambient light<br>
  Adds an analogue ultraviolet channel to weather stations.<br>
  [Ali](https://www.aliexpress.com/item/1005010022028049.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010022028049) · [Amazon UK](https://www.amazon.co.uk/dp/B0CJY36S1G) matched · 7 ratings
- [ ] **N128 · KY-018 photoresistor** · 66/90 · sensor / ambient light<br>
  Basic light-dependent voltage divider for teaching.<br>
  [Ali](https://www.aliexpress.com/item/1005006112921624.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006112921624) · [Amazon UK](https://www.amazon.co.uk/dp/B0D44V1MDP) matched · 9 ratings
- [ ] **N129 · LAN8720 Ethernet PHY** · 66/90 · interface / ethernet<br>
  Adds an RMII interface for hosts with a MAC.<br>
  [Ali](https://www.aliexpress.com/item/1005012551427168.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012551427168) · [Amazon UK](https://www.amazon.co.uk/dp/B098CZ6RR9) matched · 9 ratings
- [ ] **N130 · LIS3MDL magnetometer** · 66/90 · sensor / motion<br>
  Standalone compass option with a named sensor family.<br>
  [Ali](https://www.aliexpress.com/item/1005010279889278.html) [record](https://ru.pricearchive.org/aliexpress.com/item/1005010279889278) · [Amazon UK](https://www.amazon.co.uk/dp/B085F3VW8F) matched · 12 ratings
- [ ] **N131 · MB85RC256V FRAM** · 66/90 · interface / storage<br>
  Frequently updated counters and event logs.<br>
  [Ali](https://www.aliexpress.com/item/1005006166129846.html) [record](https://sv.pricearchive.org/aliexpress.com/item/1005006166129846) · [Amazon UK](https://www.amazon.co.uk/dp/B0CJY3J7BM) matched · 7 ratings
- [ ] **N132 · MLX90640 thermal array** · 66/90 · sensor / temperature<br>
  Build a 32 by 24 thermal map. Verify the lens option.<br>
  [Ali](https://www.aliexpress.com/item/1005008953270500.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005008953270500) · [Amazon UK](https://www.amazon.co.uk/dp/B0BFX2W1JG) matched · 5 ratings
- [ ] **N133 · NAU7802 bridge ADC** · 66/90 · sensor / measurement<br>
  I²C load-cell interface to complement the HX711.<br>
  [Ali](https://www.aliexpress.com/item/1005011531954896.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005011531954896) · [Amazon UK](https://www.amazon.co.uk/dp/B0CTGR5499) matched · 9 ratings
- [ ] **N134 · SSD1331 colour OLED** · 66/90 · output / display<br>
  Small colour status graphics with no backlight.<br>
  [Ali](https://www.aliexpress.com/item/1005004166227174.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005004166227174) · [Amazon UK](https://www.amazon.co.uk/dp/B07YKPHTHP) matched · 8 ratings
- [ ] **N135 · TRRS audio jack breakout** · 66/90 · interface / connector<br>
  Prototype headset and panel wiring with a four-contact jack.<br>
  [Ali](https://www.aliexpress.com/item/1005011791008085.html) [record](https://vi.pricearchive.org/aliexpress.com/item/1005011791008085) · [Amazon UK](https://www.amazon.co.uk/dp/B0BTHYW3Z4) matched · 10 ratings
- [ ] **N136 · W5100 Ethernet shield** · 66/90 · interface / expansion<br>
  Plug-in network and SD host for Uno or Mega.<br>
  [Ali](https://www.aliexpress.com/item/1005012118911457.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012118911457) · [Amazon UK](https://www.amazon.co.uk/dp/B07XYYJXM3) matched · 12 ratings
- [ ] **N137 · XY-LPWM generator** · 66/90 · output / signal<br>
  Display and buttons for repeatable duty-cycle tests.<br>
  [Ali](https://www.aliexpress.com/item/1005009718608121.html) [record](https://ro.pricearchive.org/aliexpress.com/item/1005009718608121) · [Amazon UK](https://www.amazon.co.uk/dp/B0793QC3XY) matched · 6 ratings
- [ ] **N138 · 2S protection board** · 65/90 · power / battery management<br>
  Two-cell pack connection pattern with a midpoint tap.<br>
  [Ali](https://www.aliexpress.com/item/1005005825869227.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005005825869227) · [Amazon UK](https://www.amazon.co.uk/dp/B08SM2ZS59) matched · 65 ratings
- [ ] **N139 · MAX3485 RS485** · 65/90 · interface / bus<br>
  Differential serial alternative. Resolve the 5 V title against the actual IC and supply.<br>
  [Ali](https://www.aliexpress.com/item/1005013023575574.html) [record](https://uk.pricearchive.org/aliexpress.com/item/1005013023575574) · [Amazon UK](https://www.amazon.co.uk/dp/B08HQMDKGR) matched · 54 ratings
- [ ] **N140 · Analogue TDS interface** · 64/90 · sensor / liquid<br>
  Connects a conductivity probe to water monitoring projects.<br>
  [Ali](https://www.aliexpress.com/item/1005007511446508.html) [record](https://no.pricearchive.org/aliexpress.com/item/1005007511446508) · [Amazon UK](https://www.amazon.co.uk/dp/B086GX2539) related · 30 ratings
- [ ] **N141 · Dual-output slide potentiometer** · 64/90 · input / position<br>
  Linear fader for control panels. Check the taper.<br>
  [Ali](https://www.aliexpress.com/item/1005013400534460.html) [record](https://ro.pricearchive.org/aliexpress.com/item/1005013400534460) · [Amazon UK](https://www.amazon.co.uk/dp/B07Z3DFLGD) related · 35 ratings
- [ ] **N142 · Inductive 5 V receiver** · 64/90 · power / wireless<br>
  Cable-free power transfer through an enclosure. Select the receiver PCB.<br>
  [Ali](https://www.aliexpress.com/item/1005013056953212.html) ★ [record](https://no.pricearchive.org/aliexpress.com/item/1005013056953212) · [Amazon UK](https://www.amazon.co.uk/dp/B0897KLDB3) related · 59 ratings
- [ ] **N143 · KY-010 slotted interrupter** · 64/90 · sensor / motion<br>
  Detect wheel slots and flags in mechanisms.<br>
  [Ali](https://www.aliexpress.com/item/1005012350597018.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012350597018) · [Amazon UK](https://www.amazon.co.uk/dp/B09TK2H9NY) related · 46 ratings
- [ ] **N144 · RJ45 8P8C breakout** · 64/90 · interface / connector<br>
  Custom cable wiring and continuity testing.<br>
  [Ali](https://www.aliexpress.com/item/1005013011724832.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013011724832) · [Amazon UK](https://www.amazon.co.uk/dp/B07ZB62MFJ) related · 41 ratings
- [ ] **N145 · TPA3116D2 stereo board** · 64/90 · output / audio<br>
  Larger class-D amplifier for desktop speakers. Verify terminal arrangement.<br>
  [Ali](https://www.aliexpress.com/item/1005013559316663.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013559316663) · [Amazon UK](https://www.amazon.co.uk/dp/B07DK4VLW2) related · 36 ratings
- [ ] **N146 · 74HC595 shift register board** · 64/90 · interface / gpio expander<br>
  Daisy-chain digital outputs for lights and status panels.<br>
  [Ali](https://www.aliexpress.com/item/1005012970157722.html) [record](https://uk.pricearchive.org/aliexpress.com/item/1005012970157722) · [Amazon UK](https://www.amazon.co.uk/dp/B0GCM6YZ5V) matched · 1 ratings
- [ ] **N147 · ADS1256 acquisition board** · 64/90 · interface / adc<br>
  Multi-channel precision logging over SPI.<br>
  [Ali](https://www.aliexpress.com/item/1005013053827216.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013053827216) · [Amazon UK](https://www.amazon.co.uk/dp/B09Z2FQJL2) matched · 4 ratings
- [ ] **N148 · E32-433T20D LoRa** · 64/90 · wireless / rf transceiver<br>
  UART alternative to an SPI-controlled radio.<br>
  [Ali](https://www.aliexpress.com/item/1005003527231688.html) [record](https://da.pricearchive.org/aliexpress.com/item/1005003527231688) · [Amazon UK](https://www.amazon.co.uk/dp/B0CMXFD217) matched · 1 ratings
- [ ] **N149 · IP5328P dual USB board** · 64/90 · power / battery charger<br>
  Multi-port power bank layout with negotiated outputs.<br>
  [Ali](https://www.aliexpress.com/item/1005012847614138.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012847614138) · [Amazon UK](https://www.amazon.co.uk/dp/B0FMR3MPGP) matched · 4 ratings
- [ ] **N150 · MCP4728 quad DAC** · 64/90 · output / signal<br>
  Four independent analogue control voltages.<br>
  [Ali](https://www.aliexpress.com/item/1005009420344428.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009420344428) · [Amazon UK](https://www.amazon.co.uk/dp/B0DJLNQ6L1) matched · 2 ratings

### N151 to N175

- [ ] **N151 · TPS63020 buck-boost** · 64/90 · power / dc to dc<br>
  Small regulated rail for a single-cell project. Choose one output version.<br>
  [Ali](https://www.aliexpress.com/item/1005012956353844.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012956353844) · [Amazon UK](https://www.amazon.co.uk/dp/B09V4SHLTJ) matched · 2 ratings
- [ ] **N152 · TSL2591** · 64/90 · sensor / ambient light<br>
  Wide-range lux logging for day and night projects.<br>
  [Ali](https://www.aliexpress.com/item/1005012939693194.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012939693194) · [Amazon UK](https://www.amazon.co.uk/dp/B0FKSHWVKV) matched · 3 ratings
- [ ] **N153 · TTP224 four-key panel** · 64/90 · input / touch<br>
  Adds a small bank of independent capacitive switches.<br>
  [Ali](https://www.aliexpress.com/item/1005011913171008.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005011913171008) · [Amazon UK](https://www.amazon.co.uk/dp/B0GL2H32DZ) matched · 2 ratings
- [ ] **N154 · PAM8610 stereo amplifier** · 63/90 · output / audio<br>
  Stereo speaker projects using an external supply.<br>
  [Ali](https://www.aliexpress.com/item/1005013550211445.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013550211445) · [Amazon UK](https://www.amazon.co.uk/dp/B07XZ32GX3) matched · 25 ratings
- [ ] **N155 · SGP30 air quality** · 63/90 · sensor / environmental<br>
  VOC trend and estimated CO₂ demonstrations. Keep distinct from direct CO₂ sensors.<br>
  [Ali](https://www.aliexpress.com/item/1005008709547410.html) [record](https://pl.pricearchive.org/aliexpress.com/item/1005008709547410) · [Amazon UK](https://www.amazon.co.uk/dp/B0CJY2QKLL) matched · 15 ratings
- [ ] **N156 · AMG8833 thermal grid** · 62/90 · sensor / temperature<br>
  Simpler eight by eight heat mapping for occupancy experiments.<br>
  [Ali](https://www.aliexpress.com/item/1005006574741252.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006574741252) · [Amazon UK](https://www.amazon.co.uk/dp/B0F13TTM89) matched · — ratings
- [ ] **N157 · DRV2605L** · 62/90 · output / haptic<br>
  Programmable vibration feedback for handheld controls.<br>
  [Ali](https://www.aliexpress.com/item/1005012580566952.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012580566952) · [Amazon UK](https://www.amazon.co.uk/dp/B0G8RP4GNK) matched · — ratings
- [ ] **N158 · GY-61 ADXL335** · 62/90 · sensor / motion<br>
  Three analogue outputs for tilt experiments without a digital bus.<br>
  [Ali](https://www.aliexpress.com/item/1005008638017597.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005008638017597) · [Amazon UK](https://www.amazon.co.uk/dp/B09Z27RN5C) matched · — ratings
- [ ] **N159 · HX710B pressure board** · 62/90 · sensor / measurement<br>
  Pneumatic pressure measurement with a hose port.<br>
  [Ali](https://www.aliexpress.com/item/1005012408575051.html) [record](https://es.pricearchive.org/aliexpress.com/item/1005012408575051) · [Amazon UK](https://www.amazon.co.uk/dp/B0GYJSN3FS) matched · — ratings
- [ ] **N160 · ICM-20948 IMU** · 62/90 · sensor / motion<br>
  Alternate nine-axis sensor for motion tracking.<br>
  [Ali](https://www.aliexpress.com/item/1005011922428259.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005011922428259) · [Amazon UK](https://www.amazon.co.uk/dp/B0HSXNRM4M) matched · — ratings
- [ ] **N161 · INA260** · 62/90 · sensor / power monitor<br>
  Integrated shunt option for current and voltage logging.<br>
  [Ali](https://www.aliexpress.com/item/1005009749471993.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009749471993) · [Amazon UK](https://www.amazon.co.uk/dp/B0H5QZF9KX) matched · — ratings
- [ ] **N162 · KY-016 RGB LED** · 62/90 · output / display<br>
  Three independent PWM channels for teaching colour mixing.<br>
  [Ali](https://www.aliexpress.com/item/1005009235505823.html) [record](https://es.pricearchive.org/aliexpress.com/item/1005009235505823) · [Amazon UK](https://www.amazon.co.uk/dp/B0DPKKZGJR) matched · — ratings
- [ ] **N163 · LM35D analogue board** · 62/90 · sensor / temperature<br>
  Straightforward voltage-output temperature logging.<br>
  [Ali](https://www.aliexpress.com/item/1005009984545630.html) [record](https://vi.pricearchive.org/aliexpress.com/item/1005009984545630) · [Amazon UK](https://www.amazon.co.uk/dp/B0GGBLNT6R) matched · — ratings
- [ ] **N164 · MAX30102 optical sensor** · 62/90 · sensor / optical<br>
  Capture reflective optical waveforms for education.<br>
  [Ali](https://www.aliexpress.com/item/1005010646216333.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010646216333) · [Amazon UK](https://www.amazon.co.uk/dp/B0H22Z4Y59) matched · — ratings
- [ ] **N165 · MH-CD42 power bank module** · 62/90 · power / battery charger<br>
  Compact charge and boost board for enclosed builds.<br>
  [Ali](https://www.aliexpress.com/item/1005010379511942.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010379511942) · [Amazon UK](https://www.amazon.co.uk/dp/B0BZVXMJJN) matched · — ratings
- [ ] **N166 · NE555 adjustable pulse board** · 62/90 · output / signal<br>
  Standalone test pulses without firmware.<br>
  [Ali](https://www.aliexpress.com/item/2043481368.html) [record](https://www.pricearchive.org/aliexpress.com/item/2043481368) · [Amazon UK](https://www.amazon.co.uk/dp/B0BWMWYN9B) matched · — ratings
- [ ] **N167 · PH4502C pH interface** · 62/90 · sensor / liquid<br>
  BNC electrode front end for tank logging. Model the interface only.<br>
  [Ali](https://www.aliexpress.com/item/1005012842330749.html) ★ [record](https://ro.pricearchive.org/aliexpress.com/item/1005012842330749) · [Amazon UK](https://www.amazon.co.uk/dp/B0FKZ7KYJR) matched · — ratings
- [ ] **N168 · TP5000 charger** · 62/90 · power / battery charger<br>
  Selectable chemistry projects. Identify the solder link and option.<br>
  [Ali](https://www.aliexpress.com/item/1005012584313116.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012584313116) · [Amazon UK](https://www.amazon.co.uk/dp/B0HKYMTYF6) matched · — ratings
- [ ] **N169 · VL53L5CX depth array** · 62/90 · sensor / distance<br>
  Multi-zone depth sensing for robot obstacle maps.<br>
  [Ali](https://www.aliexpress.com/item/1005012700930131.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012700930131) · [Amazon UK](https://www.amazon.co.uk/dp/B0HP99ZZ4P) matched · — ratings
- [ ] **N170 · XY-J02 single relay timer** · 62/90 · output / relay<br>
  Delay and cycle control from a local display. Require the full relay connector study.<br>
  [Ali](https://www.aliexpress.com/item/1005010760426137.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010760426137) · [Amazon UK](https://www.amazon.co.uk/dp/B0C18LL49L) matched · — ratings
- [ ] **N171 · HC-SR505 mini PIR** · 62/90 · sensor / motion<br>
  Common fixed-delay motion module. Compare lens and pin positions with AM312.<br>
  [Ali](https://www.aliexpress.com/item/1005012353861330.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012353861330) · [Amazon UK](https://www.amazon.co.uk/dp/B07MY2TYC3) matched · 129 ratings
- [ ] **N172 · Mega 2560 Pro Embed** · 62/90 · microcontroller / development<br>
  Compact pin-header option for high I/O embedded builds.<br>
  [Ali](https://www.aliexpress.com/item/1005006400071265.html) 560 sold · [Amazon UK](https://www.amazon.co.uk/dp/B07HBTSLCF) matched · 73 ratings
- [ ] **N173 · Raspberry Pi T-cobbler 40-pin** · 61/90 · interface / expansion<br>
  Routes a Pi ribbon cable to breadboard rows.<br>
  [Ali](https://www.aliexpress.com/item/1005003222353618.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005003222353618) · [Amazon UK](https://www.amazon.co.uk/dp/B0HGBNKDW6) related · — ratings
- [ ] **N174 · SCD40 CO₂ carrier** · 61/90 · sensor / environmental<br>
  Adds direct CO₂ measurement to the air monitoring range. Check for an actual carrier.<br>
  [Ali](https://www.aliexpress.com/item/1005010621571588.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005010621571588) · [Amazon UK](https://www.amazon.co.uk/dp/B0H2F3PKHX) related · — ratings
- [ ] **N175 · USB to RS485 terminal adapter** · 61/90 · interface / usb serial<br>
  Links desktop tools to a differential bus. Check the board inside the cover.<br>
  [Ali](https://www.aliexpress.com/item/1005013568444502.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005013568444502) · [Amazon UK](https://www.amazon.co.uk/dp/B09SB85W3J) related · — ratings

### N176 to N200

- [ ] **N176 · ESP-01S Wi-Fi module** · 61/90 · microcontroller / development<br>
  Complements the existing programmer with the removable eight-pin radio board.<br>
  [Ali](https://www.aliexpress.com/item/1005008186664169.html) 697 sold · [Amazon UK](https://www.amazon.co.uk/dp/B07DJ4C6TQ) related · — ratings
- [ ] **N177 · ESP32-C6 development board** · 61/90 · microcontroller / development<br>
  Adds a radio platform for Thread and Zigbee projects.<br>
  [Ali](https://www.aliexpress.com/item/1005009494694247.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009494694247) · [Amazon UK](https://www.amazon.co.uk/dp/B0CKR4R5VM) related · 87 ratings
- [ ] **N178 · ACS758 Hall current carrier** · 61/90 · sensor / power monitor<br>
  Extends the Hall sensor family to a different package. Check the 050B option.<br>
  [Ali](https://www.aliexpress.com/item/1005010429092255.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005010429092255) · [Amazon UK](https://www.amazon.co.uk/dp/B08397KMBJ) matched · 14 ratings
- [ ] **N179 · GY-31 TCS3200** · 61/90 · sensor / optical<br>
  Read colour as a pulse frequency for sorting projects.<br>
  [Ali](https://www.aliexpress.com/item/1005013038259219.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013038259219) · [Amazon UK](https://www.amazon.co.uk/dp/B08F7GYCZJ) matched · 5 ratings
- [ ] **N180 · LR7843 isolated switch** · 61/90 · output / switch<br>
  Compare the optocoupler input with the existing XY-MOS board. Resolve transistor marking.<br>
  [Ali](https://www.aliexpress.com/item/1005009178927930.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005009178927930) · [Amazon UK](https://www.amazon.co.uk/dp/B0BTHXS62P) matched · 10 ratings
- [ ] **N181 · MAX7219 single 8×8 tile** · 61/90 · output / display<br>
  Compact dot display. Compare its PCB against the existing four-tile assembly.<br>
  [Ali](https://www.aliexpress.com/item/1005005960448709.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005005960448709) · [Amazon UK](https://www.amazon.co.uk/dp/B06XDRSW4Z) matched · 13 ratings
- [ ] **N182 · Sixteen-channel 5 V relay board** · 61/90 · output / relay<br>
  Extends the relay range beyond eight channels for large control panels. Require the full relay connector study.<br>
  [Ali](https://www.aliexpress.com/item/1005012882627551.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012882627551) · [Amazon UK](https://www.amazon.co.uk/dp/B0FVLQJ2S9) matched · 12 ratings
- [ ] **N183 · VS1053B audio shield** · 61/90 · output / audio<br>
  Hardware audio decoding for small AVR systems.<br>
  [Ali](https://www.aliexpress.com/item/1005008964009203.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005008964009203) · [Amazon UK](https://www.amazon.co.uk/dp/B07DJZ8HCL) related · 91 ratings
- [ ] **N184 · KY-025 reed comparator** · 60/90 · sensor / motion<br>
  Magnet-operated door and lid detection.<br>
  [Ali](https://www.aliexpress.com/item/1005005240752465.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005005240752465) · [Amazon UK](https://www.amazon.co.uk/dp/B07548RZW5) related · 11 ratings
- [ ] **N185 · Nextion NX3224K024** · 60/90 · output / display<br>
  Serial touch interface that runs its own menu logic.<br>
  [Ali](https://www.aliexpress.com/item/1005004740369257.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005004740369257) · [Amazon UK](https://www.amazon.co.uk/dp/B0B9GT4TSD) related · 6 ratings
- [ ] **N186 · 74HC4051 multiplexer** · 60/90 · interface / gpio expander<br>
  Eight-way analogue selection for smaller instruments.<br>
  [Ali](https://www.aliexpress.com/item/1005009921649058.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009921649058) · [Amazon UK](https://www.amazon.co.uk/dp/B07MPB4VZL) matched · 55 ratings
- [ ] **N187 · ESP-01 breadboard adapter** · 60/90 · interface / expansion<br>
  Converts the two-row ESP socket to a breadboard footprint.<br>
  [Ali](https://www.aliexpress.com/item/1005012705859822.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012705859822) · [Amazon UK](https://www.amazon.co.uk/dp/B07DK8Q6XK) matched · 30 ratings
- [ ] **N188 · GY-68 BMP180** · 60/90 · sensor / environmental<br>
  Supports older pressure and altitude tutorials.<br>
  [Ali](https://www.aliexpress.com/item/1005007935373624.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005007935373624) · [Amazon UK](https://www.amazon.co.uk/dp/B0CDQMFX7S) matched · 41 ratings
- [ ] **N189 · HC-06 four-pin carrier** · 60/90 · wireless / serial<br>
  Simpler serial peripheral than the six-pin HC-05. Check for shared PCB.<br>
  [Ali](https://www.aliexpress.com/item/1005006483572858.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006483572858) · [Amazon UK](https://www.amazon.co.uk/dp/B07MFR75BS) matched · 61 ratings
- [ ] **N190 · PAM8302A mono board** · 60/90 · output / audio<br>
  Small portable speaker with analogue input.<br>
  [Ali](https://www.aliexpress.com/item/1005012652875661.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005012652875661) · [Amazon UK](https://www.amazon.co.uk/dp/B07YJLNVVD) matched · 36 ratings
- [ ] **N191 · TMC2208 StepStick** · 60/90 · output / motor / stepper / driver<br>
  Legacy quiet driver for printer upgrades.<br>
  [Ali](https://www.aliexpress.com/item/1005012897573250.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012897573250) · [Amazon UK](https://www.amazon.co.uk/dp/B081JNK7VQ) matched · 73 ratings
- [ ] **N192 · TPA3118 mono amplifier** · 60/90 · output / audio<br>
  Separate mono channel for modular speaker systems.<br>
  [Ali](https://www.aliexpress.com/item/1005009582364647.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009582364647) · [Amazon UK](https://www.amazon.co.uk/dp/B07YBT9624) matched · 32 ratings
- [ ] **N193 · XL6019 step-up converter** · 60/90 · power / dc to dc<br>
  Boost-only board option. Confirm topology before naming.<br>
  [Ali](https://www.aliexpress.com/item/1005009476437304.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009476437304) · [Amazon UK](https://www.amazon.co.uk/dp/B0CJY3SXKG) matched · 40 ratings
- [ ] **N194 · TMC5160 breakout** · 59/90 · output / motor / stepper / driver<br>
  SPI-controlled motion for more demanding axes. Check carrier versus StepStick layout.<br>
  [Ali](https://www.aliexpress.com/item/1005012041940583.html) [record](https://da.pricearchive.org/aliexpress.com/item/1005012041940583) · [Amazon UK](https://www.amazon.co.uk/dp/B07Q1HRN17) related · 35 ratings
- [ ] **N195 · MPU9250 nine-axis IMU** · 59/90 · sensor / motion<br>
  Common robot orientation design. Verify the magnetometer before registration.<br>
  [Ali](https://www.aliexpress.com/item/1005012817833198.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012817833198) · [Amazon UK](https://www.amazon.co.uk/dp/B07VJ15M5N) matched · 4 ratings
- [ ] **N196 · G3MB-202P one-channel SSR** · 59/90 · output / relay<br>
  Solid-state switching layout. Verify channel count and input option. Require the full relay connector study.<br>
  [Ali](https://www.aliexpress.com/item/1005012758007192.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012758007192) · [Amazon UK](https://www.amazon.co.uk/dp/B0834YP861) related · 47 ratings
- [ ] **N197 · PS2 joystick and button shield** · 59/90 · input / position<br>
  Handheld control surface combining stick and buttons on one shield.<br>
  [Ali](https://www.aliexpress.com/item/1005013820135629.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005013820135629) · [Amazon UK](https://www.amazon.co.uk/dp/B07B3Q5T76) related · 33 ratings
- [ ] **N198 · DB9 terminal breakout** · 59/90 · interface / connector<br>
  Passive access to nine contacts without a serial transceiver.<br>
  [Ali](https://www.aliexpress.com/item/1005009453226850.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009453226850) · [Amazon UK](https://www.amazon.co.uk/dp/B09N6WNW62) matched · 4 ratings
- [ ] **N199 · Turbidity sensor interface** · 59/90 · sensor / liquid<br>
  Connects an optical probe for water clarity comparisons.<br>
  [Ali](https://www.aliexpress.com/item/1005009317379325.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009317379325) · [Amazon UK](https://www.amazon.co.uk/dp/B081JNPMVW) matched · 4 ratings
- [ ] **N200 · XH-M203 water level relay** · 59/90 · output / relay<br>
  Tank controller with separate level probe inputs. Require the full relay connector study.<br>
  [Ali](https://www.aliexpress.com/item/1005013108772817.html) [record](https://da.pricearchive.org/aliexpress.com/item/1005013108772817) · [Amazon UK](https://www.amazon.co.uk/dp/B0FZJPHZ22) matched · 2 ratings

### N201 to N225

- [ ] **N201 · AHT10** · 58/90 · sensor / environmental<br>
  Simple two-variable indoor monitoring without a pressure sensor.<br>
  [Ali](https://www.aliexpress.com/item/1005010417669799.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005010417669799) · [Amazon UK](https://www.amazon.co.uk/dp/B09PR278XN) matched · 24 ratings
- [ ] **N202 · GY-BMI160** · 58/90 · sensor / motion<br>
  Compact six-axis tracking on wearables.<br>
  [Ali](https://www.aliexpress.com/item/1005006982538047.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006982538047) · [Amazon UK](https://www.amazon.co.uk/dp/B07DJ3TTZV) matched · 20 ratings
- [ ] **N203 · MAX31855 K-type carrier** · 58/90 · sensor / temperature<br>
  Adds a second thermocouple interface with fault reporting.<br>
  [Ali](https://www.aliexpress.com/item/1005006209059594.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005006209059594) · [Amazon UK](https://www.amazon.co.uk/dp/B09SQ1XYMG) matched · 16 ratings
- [ ] **N204 · MQ-7 comparator board** · 58/90 · sensor / gas<br>
  Demonstrates heater-cycle sensing in a lab setup.<br>
  [Ali](https://www.aliexpress.com/item/32851835474.html) [record](https://www.pricearchive.org/aliexpress.com/item/32851835474) · [Amazon UK](https://www.amazon.co.uk/dp/B08QHN6QFD) matched · 24 ratings
- [ ] **N205 · ST7920 graphical LCD** · 58/90 · output / display<br>
  Retro graphical controller for machines and instruments. Confirm driver.<br>
  [Ali](https://www.aliexpress.com/item/1005012742185201.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012742185201) · [Amazon UK](https://www.amazon.co.uk/dp/B07Y4RFLZ5) matched · 22 ratings
- [ ] **N206 · SX1308 boost converter** · 58/90 · power / dc to dc<br>
  Compact voltage lift with a separate trim control.<br>
  [Ali](https://www.aliexpress.com/item/1005011973968747.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005011973968747) · [Amazon UK](https://www.amazon.co.uk/dp/B07DK853R3) matched · 29 ratings
- [ ] **N207 · MX1508 dual driver** · 57/90 · output / motor / dc / driver<br>
  Compact twin drive for small wheeled robots. Verify the IC on boards sold as Mini L298N.<br>
  [Ali](https://www.aliexpress.com/item/1005005881688848.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005005881688848) · [Amazon UK](https://www.amazon.co.uk/dp/B09VSF8XNW) matched · — ratings
- [ ] **N208 · SHT40** · 57/90 · sensor / environmental<br>
  Newer humidity sensor option for compact loggers. Select SHT40.<br>
  [Ali](https://www.aliexpress.com/item/1005012865543976.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012865543976) · [Amazon UK](https://www.amazon.co.uk/dp/B0HJW2BTFW) matched · — ratings
- [ ] **N209 · AS608 optical reader** · 57/90 · input / biometric<br>
  Serial fingerprint input for interactive demonstrations. Identify the controller PCB.<br>
  [Ali](https://www.aliexpress.com/item/1005013087200012.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013087200012) · [Amazon UK](https://www.amazon.co.uk/dp/B0DLWHXTW1) matched · — ratings
- [ ] **N210 · CH376S USB host** · 57/90 · interface / storage<br>
  Adds removable USB drive access to small controllers.<br>
  [Ali](https://www.aliexpress.com/item/1005007582284920.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005007582284920) · [Amazon UK](https://www.amazon.co.uk/dp/B0C4SSP966) matched · — ratings
- [ ] **N211 · DR21A01 single DPDT relay** · 57/90 · output / relay<br>
  One coil operates two changeover contact groups. Require the full relay connector study.<br>
  [Ali](https://www.aliexpress.com/item/1005012761154644.html) [record](https://da.pricearchive.org/aliexpress.com/item/1005012761154644) · [Amazon UK](https://www.amazon.co.uk/dp/B0CFHXXHH5) matched · — ratings
- [ ] **N212 · DY-SV5W voice playback** · 57/90 · output / audio<br>
  Trigger sound clips from switches or serial commands.<br>
  [Ali](https://www.aliexpress.com/item/1005012936718530.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012936718530) · [Amazon UK](https://www.amazon.co.uk/dp/B0H75TLCTS) matched · — ratings
- [ ] **N213 · HB100 Doppler board** · 57/90 · sensor / motion<br>
  Analogue Doppler experiments with an external amplifier.<br>
  [Ali](https://www.aliexpress.com/item/1005012906989933.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012906989933) · [Amazon UK](https://www.amazon.co.uk/dp/B0F4XYC91C) matched · — ratings
- [ ] **N214 · PT2399 echo board** · 57/90 · output / audio<br>
  Analogue audio delay experiments with physical controls.<br>
  [Ali](https://www.aliexpress.com/item/1005013248151472.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013248151472) · [Amazon UK](https://www.amazon.co.uk/dp/B0HKFYDHSX) matched · — ratings
- [ ] **N215 · BNO085 motion processor** · 56/90 · sensor / motion<br>
  Rotation-vector output for tracking controllers. Check BNO variant.<br>
  [Ali](https://www.aliexpress.com/item/1005009898088463.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009898088463) · [Amazon UK](https://www.amazon.co.uk/dp/B0GXZNT84M) related · — ratings
- [ ] **N216 · CC2530 Zigbee core board** · 56/90 · wireless / rf transceiver<br>
  Mesh networking experiments using a dedicated radio board.<br>
  [Ali](https://www.aliexpress.com/item/1005009299352892.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009299352892) · [Amazon UK](https://www.amazon.co.uk/dp/B0CKS1BQ5T) related · — ratings
- [ ] **N217 · Uno ProtoShield** · 56/90 · interface / expansion<br>
  Reusable shield footprint for custom circuits and a mini breadboard.<br>
  [Ali](https://www.aliexpress.com/item/1005010572780782.html) [record](https://no.pricearchive.org/aliexpress.com/item/1005010572780782) · [Amazon UK](https://www.amazon.co.uk/dp/B0BN1M2SNG) related · — ratings
- [ ] **N218 · ENC28J60 SPI Ethernet** · 56/90 · interface / ethernet<br>
  Compact wired interface for smaller hosts. Compare the module to full shields.<br>
  [Ali](https://www.aliexpress.com/item/1005009295453103.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009295453103) · [Amazon UK](https://www.amazon.co.uk/dp/B07XTFL7Q7) matched · 10 ratings
- [ ] **N219 · MQ-3 ethanol board** · 56/90 · sensor / gas<br>
  Adds a different sensing element for vapour experiments.<br>
  [Ali](https://www.aliexpress.com/item/1005013332361990.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013332361990) · [Amazon UK](https://www.amazon.co.uk/dp/B089SPWL85) matched · 5 ratings
- [ ] **N220 · PCF8563 clock** · 56/90 · interface / timekeeping<br>
  Alternative clock board for low-power scheduling.<br>
  [Ali](https://www.aliexpress.com/item/1005013725741002.html) [record](https://ro.pricearchive.org/aliexpress.com/item/1005013725741002) · [Amazon UK](https://www.amazon.co.uk/dp/B07PPKR1R1) matched · 12 ratings
- [ ] **N221 · VEML7700** · 56/90 · sensor / ambient light<br>
  I²C light measurement for outdoor brightness control.<br>
  [Ali](https://www.aliexpress.com/item/1005009267990830.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009267990830) · [Amazon UK](https://www.amazon.co.uk/dp/B0C3VC5H6M) matched · 13 ratings
- [ ] **N222 · AS5048A shaft encoder** · 55/90 · sensor / motion<br>
  Digital shaft-angle feedback. Resolve A versus B and bus before use.<br>
  [Ali](https://www.aliexpress.com/item/1005011535590731.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005011535590731) · [Amazon UK](https://www.amazon.co.uk/dp/B08NV7RR7C) related · 6 ratings
- [ ] **N223 · ADuM1201 serial isolator** · 54/90 · interface / isolation<br>
  Splits a two-way digital link across power domains.<br>
  [Ali](https://www.aliexpress.com/item/1005009578757783.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005009578757783) · [Amazon UK](https://www.amazon.co.uk/dp/B0HFBVHQQ7) matched · 2 ratings
- [ ] **N224 · DS1302 clock module** · 54/90 · interface / timekeeping<br>
  Three-wire timekeeping independent of the I²C bus.<br>
  [Ali](https://www.aliexpress.com/item/1005006627321251.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005006627321251) · [Amazon UK](https://www.amazon.co.uk/dp/B099DHMXPD) matched · 3 ratings
- [ ] **N225 · HLK-LD2410B radar** · 54/90 · sensor / motion<br>
  Alternative narrow carrier for constrained cases. Compare headers with the C.<br>
  [Ali](https://www.aliexpress.com/item/1005010525480177.html) [record](https://ru.pricearchive.org/aliexpress.com/item/1005010525480177) · [Amazon UK](https://www.amazon.co.uk/dp/B0GFX9F6RM) matched · 4 ratings

### N226 to N250

- [ ] **N226 · BN-220 GNSS** · 53/90 · wireless / gps receiver<br>
  Integrated antenna option for mobile tracking. Confirm BN-220 rather than BN-880.<br>
  [Ali](https://www.aliexpress.com/item/1005012053037416.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012053037416) · [Amazon UK](https://www.amazon.co.uk/dp/B0H83KMC1K) related · 1 ratings
- [ ] **N227 · ILI9488 SPI TFT** · 53/90 · output / display<br>
  Larger 480 by 320 dashboard option.<br>
  [Ali](https://www.aliexpress.com/item/1005012980425318.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012980425318) · [Amazon UK](https://www.amazon.co.uk/dp/B0GJ54N9RX) related · 1 ratings
- [ ] **N228 · CCS811 air quality** · 53/90 · sensor / environmental<br>
  Legacy VOC sensing for earlier indoor monitors. Resolve the ENS160 option.<br>
  [Ali](https://www.aliexpress.com/item/1005013657697012.html) ★ [record](https://cs.pricearchive.org/aliexpress.com/item/1005013657697012) · [Amazon UK](https://www.amazon.co.uk/dp/B07RGLMS1J) matched · 15 ratings
- [ ] **N229 · ADS1220 converter** · 52/90 · interface / adc<br>
  Low-level differential sensor readout for instrumentation.<br>
  [Ali](https://www.aliexpress.com/item/1005013325612861.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005013325612861) · [Amazon UK](https://www.amazon.co.uk/dp/B0HR4FN4GG) matched · — ratings
- [ ] **N230 · ATGM336H GNSS carrier** · 52/90 · wireless / gps receiver<br>
  Dual-constellation receiver with a different antenna layout. Verify the IC.<br>
  [Ali](https://www.aliexpress.com/item/1005012373253106.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012373253106) · [Amazon UK](https://www.amazon.co.uk/dp/B0HHWVSRR9) matched · — ratings
- [ ] **N231 · BMP388 altimeter** · 52/90 · sensor / environmental<br>
  Fine altitude tracking for portable loggers.<br>
  [Ali](https://www.aliexpress.com/item/1005012067734269.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012067734269) · [Amazon UK](https://www.amazon.co.uk/dp/B0HDBQH2SV) matched · — ratings
- [ ] **N232 · INA228** · 52/90 · sensor / power monitor<br>
  Higher resolution power and energy monitoring. Verify the INA228 option.<br>
  [Ali](https://www.aliexpress.com/item/1005013710404951.html) ★ [record](https://ms.pricearchive.org/aliexpress.com/item/1005013710404951) · [Amazon UK](https://www.amazon.co.uk/dp/B0H4ZKPWX2) matched · — ratings
- [ ] **N233 · JQ6500 voice module** · 52/90 · output / audio<br>
  USB-loaded sound effects for button panels.<br>
  [Ali](https://www.aliexpress.com/item/1005013270116543.html) ★ [record](https://ro.pricearchive.org/aliexpress.com/item/1005013270116543) · [Amazon UK](https://www.amazon.co.uk/dp/B092676LCG) matched · — ratings
- [ ] **N234 · KY-020 tilt switch** · 52/90 · input / position<br>
  Binary orientation input without an IMU.<br>
  [Ali](https://www.aliexpress.com/item/1005013524111289.html) [record](https://ro.pricearchive.org/aliexpress.com/item/1005013524111289) · [Amazon UK](https://www.amazon.co.uk/dp/B096ZWXK5V) matched · — ratings
- [ ] **N235 · KY-026 infrared detector** · 52/90 · sensor / distance<br>
  IR response and comparator experiments on a four-pin board.<br>
  [Ali](https://www.aliexpress.com/item/1005006910473428.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005006910473428) · [Amazon UK](https://www.amazon.co.uk/dp/B0HGBRTWTM) matched · — ratings
- [ ] **N236 · KY-028 thermistor comparator** · 52/90 · sensor / temperature<br>
  Compare an analogue reading to a trimmer threshold.<br>
  [Ali](https://www.aliexpress.com/item/1005012201589791.html) [record](https://no.pricearchive.org/aliexpress.com/item/1005012201589791) · [Amazon UK](https://www.amazon.co.uk/dp/B0HV7633YD) matched · — ratings
- [ ] **N237 · Nokia 5110 LCD carrier** · 52/90 · output / display<br>
  Low-power monochrome display for legacy projects.<br>
  [Ali](https://www.aliexpress.com/item/1005003638145694.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005003638145694) · [Amazon UK](https://www.amazon.co.uk/dp/B0DP61GX98) matched · — ratings
- [ ] **N238 · PCA9555 I²C expander** · 52/90 · interface / gpio expander<br>
  Adds sixteen remote GPIOs on a different register family. Confirm the chip.<br>
  [Ali](https://www.aliexpress.com/item/1005012952698485.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005012952698485) · [Amazon UK](https://www.amazon.co.uk/dp/B0GQ4Y3YQD) matched · — ratings
- [ ] **N239 · SSD1351 colour OLED** · 52/90 · output / display<br>
  Square 128 by 128 graphics for portable panels.<br>
  [Ali](https://www.aliexpress.com/item/1005013819198874.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005013819198874) · [Amazon UK](https://www.amazon.co.uk/dp/B0GLSCCPW1) matched · — ratings
- [ ] **N240 · TJA1050 standalone CAN board** · 52/90 · interface / bus<br>
  Separate transceiver for 5 V designs. Exclude MCP2515 combination boards.<br>
  [Ali](https://www.aliexpress.com/item/1005012979326190.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005012979326190) · [Amazon UK](https://www.amazon.co.uk/dp/B0HLF51W9F) matched · — ratings
- [ ] **N241 · TMP117 digital thermometer** · 52/90 · sensor / temperature<br>
  Precision contact-temperature logging. Exclude TMP119.<br>
  [Ali](https://www.aliexpress.com/item/1005013683687449.html) ★ [record](https://ms.pricearchive.org/aliexpress.com/item/1005013683687449) · [Amazon UK](https://www.amazon.co.uk/dp/B0H2Z7L8GK) matched · — ratings
- [ ] **N242 · VEML6075 UV** · 52/90 · sensor / ambient light<br>
  Compare digital UVA and UVB channels.<br>
  [Ali](https://www.aliexpress.com/item/1005013697574577.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005013697574577) · [Amazon UK](https://www.amazon.co.uk/dp/B0HDTV8GTP) matched · — ratings
- [ ] **N243 · CH32V003 minimum system** · 51/90 · microcontroller / development<br>
  Low-cost RISC-V target for small dedicated controllers.<br>
  [Ali](https://www.aliexpress.com/item/1005007639289248.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005007639289248) · [Amazon UK](https://www.amazon.co.uk/dp/B0GXPSYYJH) related · — ratings
- [ ] **N244 · MQ-4 gas module** · 51/90 · sensor / gas<br>
  Methane response experiments. Confirm the fitted can and carrier.<br>
  [Ali](https://www.aliexpress.com/item/1005012880919821.html) [record](https://ms.pricearchive.org/aliexpress.com/item/1005012880919821) · [Amazon UK](https://www.amazon.co.uk/dp/B089SQ81HP) matched · 5 ratings
- [ ] **N245 · 40-way FFC adapter** · 49/90 · interface / connector<br>
  Bring a display ribbon onto accessible test pins. Confirm contact side.<br>
  [Ali](https://www.aliexpress.com/item/1005003715760993.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005003715760993) · [Amazon UK](https://www.amazon.co.uk/dp/B0BZ4YGRQP) matched · 1 ratings
- [ ] **N246 · AD9850 DDS module** · 49/90 · output / signal<br>
  Alternative synthesiser for a bench frequency source.<br>
  [Ali](https://www.aliexpress.com/item/1005013588004285.html) ★ [record](https://ms.pricearchive.org/aliexpress.com/item/1005013588004285) · [Amazon UK](https://www.amazon.co.uk/dp/B0CG7HTSRZ) matched · 1 ratings
- [ ] **N247 · KY-031 knock switch** · 49/90 · sensor / measurement<br>
  Basic mechanical impact input for interactive toys.<br>
  [Ali](https://www.aliexpress.com/item/1005001688030454.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005001688030454) · [Amazon UK](https://www.amazon.co.uk/dp/B096ZXS8W5) matched · 2 ratings
- [ ] **N248 · 4S LiFePO4 protection board** · 46/90 · power / battery management<br>
  Adds a different pack chemistry and cell count.<br>
  [Ali](https://www.aliexpress.com/item/1005004409373463.html) [record](https://www.pricearchive.org/aliexpress.com/item/1005004409373463) · [Amazon UK](https://www.amazon.co.uk/dp/B0DPWN947T) related · — ratings
- [ ] **N249 · TPS61088 boost board** · 46/90 · power / dc to dc<br>
  Alternative switcher for portable supply designs.<br>
  [Ali](https://www.aliexpress.com/item/1005012956781508.html) [record](https://cs.pricearchive.org/aliexpress.com/item/1005012956781508) · [Amazon UK](https://www.amazon.co.uk/dp/B0HKYS5SX2) related · — ratings
- [ ] **N250 · PL2303HX USB to TTL board** · 41/90 · interface / usb serial<br>
  Alternative serial bridge for legacy equipment. Select the exposed header PCB.<br>
  [Ali](https://www.aliexpress.com/item/1005001935278011.html) ★ [record](https://www.pricearchive.org/aliexpress.com/item/1005001935278011) · [Amazon UK](https://www.amazon.co.uk/dp/B0DKWWS7GM) related · — ratings
