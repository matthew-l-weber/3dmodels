# queen-cage-spike — Engineering Specifications

## Reference Inputs
- **Original**: `queen cage 1.0 female text spike.STL` at repo root (25.4 x 12.7 x 65.8 mm, watertight, Tinkercad-style; see `reference/`)
- **Photos**: `photos/reference_original.png` (render of the original STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (outdoor/apiary use); PLA acceptable
- **Design**: Parametric rebuild — barred transport cage (floor at z=14) with embossed vertical "Bee Rescue" text, side door, top vent, and flat triangular ground spike below. Prints standing as modeled.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Overall | 25.4 x 13.45 x 65.8 | +/- 0.2 | 0.75 over orig depth incl. 0.8 text emboss |
| Cage / floor / top | z 14..65.8, floor 4, top ~5 | +/- 0.5 | Vertex-band analysis |
| Face slots (2/row) | 7.0 wide | +/- 0.3 | Do NOT confine workers (flag) |
| Text bar / text | 4.0 bar, size 4.0, 0.8 emboss | +/- 0.5 approx | "Bee Rescue" bottom-up, Liberation Sans Bold; glyphs flush with bar |
| Side door (-X) | 8.0 x 8.0 | +/- 1.0 approx | Position/size from render |
| Top vent (x1) | 8.0 x 3.0 | +/- 0.5 approx | Centered |
| Spike blade | 12.7 wide x 2.6 thick x 15 tall | +/- 0.5 | Triangle at front, embedded in floor |

## Owner Flags (confirm — interpreted from mesh + renders)
- 7 mm face slots pass workers — transport-with-bees use needs closures; confirm intent.
- Back middle bar assumed solid (hidden in reference); side door single-sided approx; font is OpenSCAD default (close to Arial).
- No prongs on this variant (unlike queen-cage-1-0).

## Printability & Design Constraints
- Orientation: standing as modeled (spike tip down at Z = 0.0 mm) — tip is a point bed contact; use a brim/raft
- Spike prints as a thin vertical blade (2.6 mm); text emboss needs no supports (backs the bar)
- Slicer starting point: 0.2 mm layers, 3 walls, 15% infill, brim/raft, no supports
- Label note: 0.8 mm embossed text verifies by placement extents + isolation render, but fine relief renders softly on the bar — prints legibly on 0.4 mm nozzle

## Verification Checklist
- [ ] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [ ] Multi-angle render sheet + compare against original render inspected (text legibility!)
