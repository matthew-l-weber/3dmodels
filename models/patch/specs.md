# patch — Engineering Specifications

## Reference Inputs
- **Originals**: `patch.scad` + `patch.stl` at repo root (1.0 x 40.0 x 100.0 mm, watertight); see `reference/`
- **Photos**: `photos/reference_original.png` (render of the original STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG; PLA acceptable
- **Design**: Faithful migration — 1 mm perforated plate, 9 staggered rows of d5 holes. Reoriented flat; geometry otherwise unchanged.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Plate (flat X x Y x Z) | 100 x 40 x 1 | +/- 0.2 | Original `length/height/width` |
| Holes | d 5.0, 10 pitch, staggered | +/- 0.15 | 9 rows; edge rows form notches (preserved) |
| Flat footprint | 100 x 40 x 1 | — | Fits bed |

## Owner Flags (confirm — carried over unverified from originals)
- 1.0 mm plate is below the 1.2 mm minimum-wall rule — fragile; confirm intended (patch/mesh use?) or thicken to 1.2+.

## Printability & Design Constraints
- Orientation: flat on the 100 x 40 face (largest flat face at Z = 0.0 mm) — holes print vertically, no supports
- Slicer starting point: 0.2 mm layers, 2-3 walls, 100% infill (thin plate), brim, no supports

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet + compare against original render inspected
