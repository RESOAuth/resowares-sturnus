# Verification

KiCad 10.0.9, prototype v0.1. The reported checks pass for the saved project. The checks do not establish RF performance or physical fit.

| Check | Result |
| --- | --- |
| [Schematic ERC](erc.rpt) | 0 errors, 0 warnings |
| [Saved board](drc-saved.rpt) and [refilled board](drc.rpt) | 0 violations, 0 unconnected pads, 0 schematic parity issues |
| [Display fit](display-fit.txt) | 69 datums checked, 8.55 mm and 2.75 mm nominal switch gaps |
| [Native exports](exports.txt) | 9 Gerbers, 189 plated holes, 4 unplated holes and 46 matching paste and placement references |

The custom schematic symbols use passive pins. ERC checks connectivity and cannot validate pin function, polarity or the operating limits of each IC. The report files list KiCad's ignored checks.

## Bench checks still required

1. Review the [ADL5920 pinout and reference circuit](https://www.analog.com/media/en/technical-documentation/data-sheets/ADL5920.pdf), component ratings, SW1 continuity and charge wiring. Inspect the assembled board for shorts.
2. Start with no USB, cell, OLED or RF attached. Use a current-limited 3.7 V supply at J6. In ON check the boost at TP6, 5 V at TP4 and 3.3 V at TP5, referenced to TP7. In OFF verify both outputs fall. Disconnect power before fitting modules.
3. Check charging with the correct protected cell. Verify D2, sleep, wake, standby current, I²C release and absence of back-powering. Measure ripple with each display active.
4. Check through loss and return loss with a calibrated VNA. Terminate J2 with a suitable 50 Ω load. Use a low-level source on J1, then calibrate both detector channels at the operating frequency. Check TP1 temperature and TP2/TP3 detector outputs. Compare display-on and display-off noise.
5. For packet signals, sample both channels during the same packet. Assess directivity and the reflected-power noise floor before reporting VSWR. The first target is 868 MHz at up to 500 mW. No frequency range or power rating has been validated.

SW1 leaves the through line physically connected. Do not transmit through an unpowered meter. Keep 20 W off these ports. Use a separate bridge rated for the transmitter for high-power in-line work.
