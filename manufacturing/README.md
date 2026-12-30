# Fabrication review

[Mechanical drawing](native/Fabrication.pdf) · [Gerbers and drills](native/) · [Top paste](../assembly/native/RESOWares-Sturnus-F_Paste.gtp) · [Layer views](../docs/routing/Copper.pdf)

**Prototype only.** Confirm the stack-up, impedance, paste, via treatment and manufacturing clearances with the fabricator before placing an order. The outputs are for design review.

| Layer | Nominal copper | Function |
| --- | --- | --- |
| L1 | 35 µm | RF line, components and signals |
| L2 | 18 µm | Ground reference under RF |
| L3 | 18 µm | Local 5 V area, battery routing and keys |
| L4 | 35 µm | Signals, supplies and ground pour |

The 90 × 68 mm profile uses 4 mm corner radii. Use the centreline of Edge.Cuts. The 0.05 mm stroke adds 0.05 mm to the Gerber job bounding box. The proposed 1.6 mm stack has 0.18 mm prepreg on each side of a 1.114 mm core. The finish is ENIG with white silkscreen on both faces.

- Confirm 50 Ω including solder mask for the 0.33 mm RF traces. Check the Amphenol 132289 edge launches and their pad setback on the actual stack.
- Review the nine 0.20 mm holes in U1's exposed pad for filling, capping, solder wicking and stencil coverage. Inspect the fine strokes of the RESOAuth lion in the supplier's preview.
- Confirm 0201 assembly capability, DNP C28/C29, SMA placement and polarity. Check the [paste and placement comparison](../verification/exports.txt).
- The job contains nine Gerber plots. Include the separate plated and non-plated drill files. The paste layer is stored with the assembly exports.
