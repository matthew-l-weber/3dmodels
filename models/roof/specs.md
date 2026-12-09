# roof — Engineering Specifications

## Reference Inputs
- **Originals**: `roof.scad` + `roof.stl` at repo root (26.0 x 20.0 x 100.0 mm, watertight); see `reference/`
- **Photos**: `photos/reference_original.png` (render of the original STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (outdoor apiary use); PLA acceptable
- **Design**: Faithful migration — 2 mm mounting plate with 2 holes plus a pitched awning prism. Reoriented flat for support-free printing; geometry otherwise unchanged.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Plate (flat X x Y x Z) | 100 x 20 x 2 | +/- 0.2 | Original `length/height/width` |
| Mount holes (x2) | d 4.0 | +/- 0.15 | Near plate ends |
| Awning panels | 25 x 2 x 40/41, 5 deg pitch | +/- 0.3 | Asymmetric pair + 25 x 3 x 3 bar |
| Flat footprint | 100 x 20 x ~26 | — | Fits bed |

## Printability & Design Constraints
- Orientation: flat on the 100 x 20 face (largest flat face at Z = 0.0 mm) — holes print vertically, no supports
- Minimum wall: 2.0 mm plate/panels (>= 1.2)
- Slicer starting point: 0.2 mm layers, 3 walls, 20% infill, brim, no supports

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet + compare against original render inspected
