# mini-push-switch-extension — Engineering Specifications

## Reference Inputs
- **Original**: `Mini_Push_Switch_Extension_6.stl` at repo root (6.0 x 6.0 x 9.0 mm, watertight, grounded; see `reference/`)
- **Photos**: `photos/reference_original.png` (render of the original STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PLA or PETG (small rigid plunger; TPU too soft)
- **Design**: Parametric rebuild — 6 mm square shaft on a round d6 flange (the `_6` is the 6 mm extension), socket underneath to fit over the switch button. Already grounded; prints as modeled.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Overall | 6.0 x 6.0 x 9.0 | +/- 0.1 | Vertex-measured bounds |
| Flange | d 6.0 x 3.0 tall | +/- 0.1 | Round base |
| Shaft | 4.0 x 4.0 x 6.0 | +/- 0.1 | Square plunger, centered |
| Socket | d 3.5 x 3.0 deep | +0.0 / test-fit | Round cavity through flange; walls 1.25 (flag: thin) |

## Printability & Design Constraints
- Orientation: as modeled, flange down at Z = 0.0 mm — no supports, no overhangs of note
- Minimum wall: socket walls TBD (must stay >= 1.2 after socket cut)
- Slicer starting point: 0.12-0.2 mm layers, 3 walls, 100% infill (tiny part), brim, no supports

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet + compare against original render inspected
- [ ] Socket test-fits the target switch button
