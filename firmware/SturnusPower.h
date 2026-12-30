// RESOWares Sturnus v0.1 - power-management example for the standard XIAO nRF52840.
// Uses native nRF52840 pin numbers, not Arduino D-numbers.
// Requires the Nordic nrf_gpio.h HAL, bare-metal or SoftDevice disabled.
// Call begin() before starting any peripherals, including on USB/reset.
// Before sleepIfOff(), stop I2C and SAADC, stop DMA, release the keys,
// and shut down USB data, radio and other active peripherals. The hardware
// charger runs independently. A wake is a reset. No display or RF driver here.
#pragma once
#include <nrf.h>
#include <nrf_gpio.h>
namespace SturnusPower {
constexpr unsigned sense = 28;   // D2, P0.28. R10 pulls low between positions.
constexpr unsigned divider = 14; // Seeed battery-monitor divider, active low
inline void begin() {
    nrf_gpio_pin_clear(divider);
    nrf_gpio_cfg_output(divider);
    nrf_gpio_cfg_input(sense, NRF_GPIO_PIN_NOPULL);
}
inline bool requestedOn() { return nrf_gpio_pin_read(sense) != 0; }
inline bool sleepIfOff() {
    if (requestedOn()) return false;
    // The two signal paths can no longer source current into a dead rail.
    nrf_gpio_cfg_default(2);  // D0
    nrf_gpio_cfg_default(3);  // D1
    nrf_gpio_cfg_default(4);  // SDA
    nrf_gpio_cfg_default(5);  // SCL
    nrf_gpio_cfg_sense_input(sense, NRF_GPIO_PIN_NOPULL, NRF_GPIO_PIN_SENSE_HIGH);
    if (requestedOn()) {  // switch changed while arming wake
        nrf_gpio_cfg_input(sense, NRF_GPIO_PIN_NOPULL);
        return true; // caller must reinitialise peripherals
    }
    __DSB();
    NRF_POWER->SYSTEMOFF = 1;
    __DSB();
    for (;;) { __WFE(); }  // emulated System OFF with a debugger attached
}
}
