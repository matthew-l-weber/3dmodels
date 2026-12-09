# thermo-button — Engineering Specifications

## Reference Inputs
- **Original**: `thermo-button.stl` at repo root (7.5 x 12.5 x 8.1 mm, NOT watertight: 3 components + open edges; see `reference/`)
- **Photos**: `photos/reference_original.png` (render of the original STL)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PLA or PETG (small rigid button)
- **Design**: Parametric rebuild — the broken mesh is unrepairable by przepis; clean stepped L-profile (base + paddle + raised pad) reverse-engineered from vertex-band analysis. Prints as modeled.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Overall | 7.5 x 12.5 x 8.0 | +/- 0.15 | Trimesh bounds of original |
| Base block | 7.5 x 7.5 x 5.0 | +/- 0.15 | Back section |
| Paddle arm | 5.0 x 6.5 x 2.0 | +/- 0.15 | Forward arm, z 5..7 |
| Raised pad | 5.0 x 1.5 x 1.0 | +/- 0.2 approx | Rear button pad, z 7..8 |

## Owner Flags (confirm — rebuilt from a broken mesh)
- Original STL fails validation (open edges, 3 shells) — rebuild is an interpretation, MUST test-fit the thermostat.
- `thermo-button-rev2.stl.gcode` (kept in `reference/`) proves a rev2 was sliced/printed but its STL is gone — rev2 geometry unrecoverable from gcode here.
- Mating thermostat model unknown; socket/clearances unverified.

## Printability & Design Constraints
- Orientation: as modeled, base down at Z = 0.0 mm — paddle cantilevers 5 mm (short, fine), no supports
- Slicer starting point: 0.12 mm layers, 3 walls, 100% infill (tiny part), brim, no supports
- Rebuild omits paddle side-rails (possible slide channel) and the curved back — verify against the real thermostat

## Verification Checklist
- [ ] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [ ] Multi-angle render sheet + compare against original render inspected
- [ ] Test-fit against the real thermostat (critical: rebuilt from broken mesh)
