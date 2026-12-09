# flugloch-regler — Engineering Specifications

## Reference Inputs
- **Originals**: `Flugloch_Regler_Links.stl` (19.75 x 5.0 x 0.85 mm, watertight, 2 components = shim pair) + broken one-line `.scad` stub importing an absolute path; see `reference/`
- **Photos**: `photos/reference_original.png` (render of the original STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (hive entrance use); PLA acceptable
- **Design**: Import wrap — repairs the unresolvable absolute import with a relative one. Thin left-hand entrance-slider shim pair, printed as-is.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Overall | 19.75 x 5.0 x 0.85 | +/- 0.1 | Trimesh bounds of original |
| Components | 2 (intentional) | — | Shim pair |
| Vent holes / notches | 63 holes (3 staggered rows of 21) + 13 edge notches | — | Counted from TOP render |

## Owner Flags (confirm — carried over unverified from originals)
- 0.85 mm thin shims below the 1.2 mm rule — confirm intended (foil-thin slider?) and matching right-hand part existence.
- Original stub pointed at `/home/mlweber/Flugloch_Regler_Links.stl` (gone); relative import replaces it.

## Printability & Design Constraints
- Orientation: as modeled, grounded at Z = 0.0 mm — no supports
- Slicer starting point: 0.12 mm layers, 2 walls, 100% infill, brim (tiny parts), no supports

## Verification Checklist
- [ ] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded, 2 intentional components)
- [ ] Multi-angle render sheet + compare against original render inspected
