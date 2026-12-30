# RESOWares Sturnus v0.1

A handheld directional RF power meter for a 50 Ω line. Sturnus pairs an [ADL5920](https://www.analog.com/en/products/adl5920.html) with a Seeed XIAO nRF52840 to measure forward and reflected power and estimate VSWR. The first test target is 868 MHz LoRa at up to 500 mW.

[KiCad project](design/) · [Schematic](assembly/native/Schematic.pdf) · [Display options](assembly/native/Top.pdf) · [Parts](assembly/parts.csv) · [Copper layers](docs/routing/Copper.pdf) · [Fabrication drawing](manufacturing/native/Fabrication.pdf)

<img src="docs/renders/assembly.png" width="71%" alt="Sturnus v0.1 with a 1.3-inch OLED, XIAO, SMA connectors and four buttons">

**Prototype for review.** The [KiCad checks](verification/) pass. Hardware testing, display integration, calibration and meter firmware are outstanding. The readings in the renders are examples. Never connect a 20 W transmitter directly or transmit through the board while it is off.

## One socket, two display sizes

| 0.96″ SSD1306 | 1.3″ SH1106 |
| --- | --- |
| [![Sturnus with a 0.96-inch display](docs/renders/oled-096.png)](docs/renders/oled-096.png) | [![Sturnus with a 1.3-inch display](docs/renders/oled-130.png)](docs/renders/oled-130.png) |
| 27 × 27 mm module | 35.4 × 33.5 mm module |
| 8.55 mm nominal gap to switch bodies | 2.75 mm nominal gap to switch bodies |

J5 takes one 3.3 V, 128 × 64 I²C module on a four-pin 2.54 mm header. Viewed from the front with the SMAs at the top, the pins run **GND, 3V3, SCL, SDA** from left to right. Check the module markings and [mechanical limits](assembly/) before fitting. Use the driver for the fitted controller.

[Socket view](docs/renders/sockets.png) · [Rear view](docs/renders/rear.png) · [Pin map](assembly/pinout.csv) · [Power control example](firmware/) · [Build and checks](docs/development.md)

## Board

- 90 × 68 mm, four copper layers, four M2.5 mounting holes.
- J1 takes the transmitter on the left. J2 goes to a suitable 50 Ω load or antenna on the right.
- A two-pole switch cuts the measurement and OLED supplies and signals the XIAO to sleep. The charger remains connected.
- Left, right, OK and back use through-hole switches on 15 mm centres. C28 and C29 provide optional through-hole detector averaging.

Read the [assembly notes](assembly/), [fabrication review](manufacturing/) and [bench checks](verification/) before ordering parts or applying power.

## Why Sturnus?

The RESOWares names draw on birds found in the UK. The [starling, *Sturnus vulgaris*](https://www.rspb.org.uk/birds-and-wildlife/starling), is a gifted mimic, picking up other birds’ calls and weaving them into its own song.

## Licence

© 2026 RESOAuth. The original design, documentation and project files are licensed under [CC BY-SA 4.0](LICENSE). Credit [RESOAuth, RESOWares Sturnus v0.1](https://github.com/RESOAuth/resowares-sturnus/tree/v0.1), link the [licence](https://creativecommons.org/licenses/by-sa/4.0/) and identify changes when sharing adaptations. See [credits](docs/development.md#credits) for artwork and third-party material.
