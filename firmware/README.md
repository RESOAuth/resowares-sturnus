# XIAO nRF52840

[SturnusPower.h](SturnusPower.h) is an untested power-control example for the native Nordic HAL with the SoftDevice disabled. The example covers the switch and System OFF. The display, ADC, user interface and RF calibration still need firmware.

| XIAO | Assignment |
| --- | --- |
| D0, D1 | A0 forward and A1 reflected, both scaled by 6.8 / 11.5 |
| D2 | P0.28, high for ON, external 100 kΩ pull-down |
| D4, D5 | SDA and SCL |
| D6, D9, D8, D7 | Left, right, OK and back. Each closes to ground |
| D3, D10, 5V | Unused |

Call SturnusPower::begin() and read D2 before peripheral setup on every boot, including USB wake. If D2 is low, arm wake and sleep again. If high, debounce and wait for the switched rails to settle.

Select an SSD1306 or SH1106 driver for the fitted 128 × 64 I²C display. Verify the I²C address on the fitted module. A shared address cannot distinguish controllers. Use bounded transfers and check the switch between updates.

SW1 removes the RF and display supplies immediately. Stop peripherals and disable pull-ups before calling sleepIfOff(). A wake from [System OFF](https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/power.html) resets the MCU. Check the [Seeed battery guidance](https://wiki.seeedstudio.com/battery_charging_considerations/) for P0.14. The XIAO stays connected to the battery so charging can continue in OFF. Measure residual current on hardware.
