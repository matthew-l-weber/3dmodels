# wire-shelf-hook — Engineering Specifications

## Reference Inputs
- **Original**: `Wire_Shelf_Hook.stl` at repo root (35.0 x 10.0 x 54.0 mm, watertight, 1 component, NOT Z-grounded: Z min -13.0, 9.7% overhang standing)
- **Photos**: `photos/reference_original.png` (render of the original STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (hook strength + creep resistance); PLA acceptable for light loads
- **Design**: Parametric rebuild of a double-catch wire-shelf hook: top wire clip + mid lug + big J-hook, uniform 3 mm strap extruded 10 mm. Reoriented FLAT (35 x 54 x 10) so it prints support-free; original stood upright.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Strap thickness | 3.0 | +/- 0.15 | Ray-measured uniform (spine, arms) |
| Strap depth (print Z) | 10.0 | +/- 0.2 | Ray-measured y -5..5 |
| Big hook outer / inner R | 13.0 / 10.0 | +/- 0.5 | Outer bottom z -13; reinforced bend ~5 at base |
| Left arm | x -13..-10, top z 16.5 | +/- 1.0 | Round cap r 1.5 |
| Spine | x 10..13, z 0..38.5 | +/- 0.5 | Full-height bar |
| Top clip mouth | 4.5 wide x 10 deep | +/- 0.5 | Opens downward; snug wire clip + lead-in |
| Top bar / lip | z 38.5..41 / x 17.5..20.5 | +/- 0.5 | Lip tip rounded r 1.5 |
| Mid lug | x 12..21, z 16..21.5 | +/- 1.0 | Rounded r 1.5; second wire catch |
| Flat footprint | 35 x 54 x 10 | — | Fits bed; no supports |

## Approximations (deviations from original possible)
- Bend interior radius (inner circle center/offset estimated from 0.5 mm bitmap); lug exact outline; lip/arm tip rounds; outer extent 21 vs 22 (edge voxels); sharp extrude edges (original slightly rounded).

## Printability & Design Constraints
- Orientation: flat on the 35 x 54 face (largest flat face at Z = 0.0 mm) — no supports, no bridges
- Minimum wall: 3.0 mm strap throughout (>= 1.2)
- Load note: hooks carry shear along layers when flat — PETG + 4+ walls recommended for heavy items
- Slicer starting point: 0.2 mm layers, 4 walls, 30%+ infill, no supports, no brim needed

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet + compare against original render inspected
- [ ] Clip mouth test-fits target shelf wire (print first, check 4.5 mm mouth)
