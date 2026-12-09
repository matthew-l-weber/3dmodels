# queen-cell-cage — Engineering Specifications

## Reference Inputs
- **Original**: `queencellcage_v3.stl` at repo root (Printables "Queen Cell Cage for Honey Bees - 4825072"; 56.39 x 36.19 x 24.13 mm, watertight, floats Z 1.27; see `reference/`)
- **Photos**: `photos/reference_original.png` (render of the original STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (apiary use); PLA acceptable
- **Design**: Import wrap — third-party download, kept byte-identical except Z grounding. Push-in spiked cell protector.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Overall | 56.39 x 36.19 x 24.13 | +/- 0.2 | Trimesh bounds of original |
| Ground lift | 1.27 | exact | Original Z min; wrap translates to Z=0 |

## Printability & Design Constraints
- Orientation: as modeled, grounded at Z = 0.0 mm (spikes up)
- Thin spikes: print slow with cooling; brim recommended
- Slicer starting point: 0.2 mm layers, 3 walls, 15% infill, brim, no supports

## Verification Checklist
- [ ] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [ ] Multi-angle render sheet + compare against original render inspected
