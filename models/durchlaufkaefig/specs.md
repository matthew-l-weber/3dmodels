# durchlaufkaefig — Engineering Specifications

## Reference Inputs
- **Originals**: `DurchlaufKäfig-v2.stl` (62.4 x 20.4 x 57.36) + `DurchlaufKäfig-V2-Deckel.stl` (65.6 x 12.8 x 28.6) at repo root (Printables "Bee queen cage - 3898490", German transit/passage cage with lid; both watertight, both float below Z=0; see `reference/`)
- **Photos**: `photos/reference_original.png` (cage) and `photos/reference_original_deckel.png` (lid)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (apiary use); PLA acceptable
- **Design**: Import wrap — third-party download, kept byte-identical except Z grounding; cage + lid laid side by side (2 intentional components).

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Cage | 62.4 x 20.4 x 57.36 | +/- 0.2 | Slotted grate transit cage |
| Lid | 65.6 x 12.8 x 28.6 | +/- 0.2 | Cover plate |
| Bed layout | ~134 x 20 x 57 | — | Side by side + 6 gap; fits bed |

## Printability & Design Constraints
- Orientation: as modeled, both parts grounded at Z = 0.0 mm
- Slotted grates print vertically; brim recommended on tall cage
- Slicer starting point: 0.2 mm layers, 3 walls, 15% infill, brim, no supports

## Verification Checklist
- [ ] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded, 2 intentional components)
- [ ] Multi-angle render sheet + compare against original render inspected
