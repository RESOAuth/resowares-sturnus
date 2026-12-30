# Assembly

[Top views](native/Top.pdf) · [Schematic](native/Schematic.pdf) · [BOM](native/BOM.csv) · [Placement datums](parts.csv) · [Pin map](pinout.csv)

## Display socket J5

Fit the four-way vertical female socket on the component side. Disconnect the cell and USB and remove RF before changing displays. Check the printed pin order on the module. Some put VCC first, which would reverse the supply.

| Pin from left | Connection |
| --- | --- |
| 1, square pad | GND |
| 2 | Switched 3.3 V |
| 3 | SCL, XIAO D5 |
| 4 | SDA, XIAO D4 |

![Socket locations with both removable modules unplugged](../docs/renders/sockets.png)

Both models use a centred top header on 2.54 mm pitch. The row is 25 mm below the board's top edge. The switch bodies begin at 59.25 mm. Measure from the centre of the display header to the lowest point of the module, including any protruding glass or flex. Subtract that distance from **34.25 mm** to find the nominal clearance to the switches.

| Model | Board width × height | Header from top | Below header | Gap to switches |
| --- | --- | --- | --- | --- |
| SSD1306 | 27 × 27 mm | 1.30 mm | 25.70 mm | 8.55 mm |
| SH1106 | 35.4 × 33.5 mm | 2.00 mm | 31.50 mm | 2.75 mm |

These are [model dimensions](../verification/display-fit.txt). Confirm polarity, header position, glass, flex, keycaps and case cut-out on the actual parts. The models assume a module underside 10.85 mm above the main PCB. The larger module overhangs low-profile parts on the right. Check TP4 and TP5 before plugging it in. Check clearance to C28 and C29 at the top if fitted. Do not use the module's corner holes as drilling guides for the main board.

J5 has two display models. In KiCad, open its footprint properties and use **3D Models** to show only OLED-096 or OLED-130. Keep the socket model visible. The small outline is on User.Drawings and the large outline on User.Comments. Neither is printed on the board.

Use a 3.3 V compatible I²C display with a matching driver. Omit R7 and R8 if the module already provides suitable pull-ups. Keep all bus pull-ups on the switched OLED supply.

## Assembly sequence

1. Review the [fabrication notes](../manufacturing/). Reflow the QFN, 0201 parts and other SMD parts, then inspect U1 and the SMA launches.
2. Fit the switch, socket strips and connectors. SW1 is an E-Switch EG2219. Confirm its pole mapping by continuity test. SW2 to SW5 have 6 mm bodies and 7.3 mm actuators. The button centres are at X = 22.5, 37.5, 52.5 and 67.5 mm, Y = 62.25 mm from the upper left.
3. Use the standard [XIAO nRF52840](https://wiki.seeedstudio.com/XIAO_BLE/) with USB-C facing left. J3 and J4 are seven-way sockets on 15.24 mm centres. J7 requires two wires to BAT+ and BAT− under the XIAO. Allow slack for removing the module.
4. Use a protected single-cell LiPo with a compatible charge rating. J6 pin 1 is positive. Confirm the plug polarity with a meter and follow the [bench checks](../verification/) before connecting a cell.
5. Fit one OLED after the supply checks. The display examples in the renders are illustrative.

## Optional averaging capacitors

Leave C28 and C29 empty for the baseline build. C28 parallels C11 on the reflected channel and C29 parallels C12 on the forward channel. Both existing capacitors are 1 nF. The holes use 2.50 mm pitch and 0.80 mm drills. The nominal disc body is 3 × 1.6 mm. Ground is on the left in each pair.

Fit equal non-polarised ceramics with short leads. Check settling against the shortest packet of interest. These parts change detector averaging. Operation at 50 kHz would require separate coupling and offset capacitor work and testing.

## Parts files

The BOM includes the optional DNP capacitors. Source the display, XIAO, mating headers, battery, wires and hardware separately. The [SMD position export](native/Placement.csv) uses KiCad's absolute coordinates. It includes J1 and J2. Agree manual or machine placement with the assembler. The [full datum list](parts.csv) uses the board's upper-left corner as its origin and includes through-hole parts, mounting holes and test points. A dash in the pin map means intentionally unused.
