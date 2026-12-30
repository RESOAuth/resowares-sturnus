# Working on Sturnus

Open [RESOWares-Sturnus.kicad_pro](../design/RESOWares-Sturnus.kicad_pro) with KiCad 10. Install the standard footprint and 3D libraries. Keep the project symbol table, library, artwork and 3D folders together. The PCB and schematic are the editable sources.

## Rebuild

Use Python 3.9 or newer with kicad-cli on PATH. Run the targets from the repository root.

| Target | Output |
| --- | --- |
| make open | Open the project |
| make check | ERC, saved and refilled DRC, schematic parity and module fit |
| make previews | Fitted, socket and rear renders, using temporary model selections |
| make exports | Schematic PDF, grouped BOM, SMD positions, paste, Gerbers and drills |
| make verify-exports | Check plot set, drill positions and paste references |
| make drawings | Regenerate the assembly comparison and fabrication drawing from the renders and drills |

The drawing target needs ReportLab. Install [requirements.txt](../scripts/requirements.txt) in a Python environment and set PYTHON to that interpreter. Run the checks with Python assertions enabled. The display fit checks and drawings use the dimensions of v0.1. Update those dimensions and the placement and pin tables when changing the design. [Copper.pdf](routing/Copper.pdf) is a review snapshot of the saved copper, viewed from the component side throughout.

## Design notes

The button row moved down 3.75 mm to clear both displays. The RF path, via positions and 90 × 68 mm outline are unchanged from the preceding layout. The [top drawing](../assembly/native/Top.pdf) compares the two module sizes. The [rear](renders/rear.png) carries the product name, revision and larger lion.

SW1 connects battery power to the enable input of the [TPS22918](https://www.ti.com/lit/ds/symlink/tps22918.pdf) in ON. Its second pole signals D2 from the XIAO 3.3 V rail. Both switch outputs go to ground in OFF. The [TPS61023](https://www.ti.com/lit/ds/symlink/tps61023.pdf) boost stage targets about 5.28 V. Separate [TPS7A20](https://www.ti.com/lit/ds/symlink/tps7a20.pdf) regulators supply the RF detector and OLED. Verify regulator headroom, effective capacitance, ripple and switching noise on the prototype.

## Credits

The [RESOAuth lion](../design/artwork/RESOAuth-White.svg) comes from [RESOWares Fulmar v0.1](https://github.com/RESOAuth/resowares-fulmar/blob/v0.1/design/artwork/RESOAuth-White.svg) by RESOAuth under [CC BY-SA 4.0](../LICENSE). Sturnus converts the paths to white silkscreen polygons at two sizes.

The [Open Source Hardware gear](https://oshwa.org/resources/open-source-hardware-logo/) was designed by Macklin Chaffee. Sturnus uses the monochrome KiCad OSHW-Symbol_6.7x6mm_SilkScreen geometry. This is the community gear. No OSHWA certification is claimed.

Standard footprints and referenced models remain subject to the [KiCad library licence](https://www.kicad.org/libraries/license/). The XIAO and OLED models illustrate nominal envelopes. U1 uses a similar 5 mm QFN render model. Use the actual PCB footprint with its 3.1 mm exposed pad for assembly review. Product names and marks belong to their respective owners.
