# landing-board — Engineering Specifications

## Reference Inputs
- **Originals**: `landingboard.scad` + `.stl` (full, 31.0 x 61.1 x 150), `landingboard_noBottom.scad` + `.stl`, `landingboard_only.scad` (no STL, preserved unbuilt); see `reference/`
- **Photos**: `photos/reference_original.png` (full) and `photos/reference_original_nobottom.png`
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (outdoor apiary use); PLA acceptable
- **Design**: Faithful migration — one parametric file with `board_variant` (0 = full, 1 = noBottom); reoriented flat. `_only` minimal board preserved unbuilt.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Plate (flat X x Y x Z) | 150 x 60 x 2 | +/- 0.2 | Original `length/height/width` |
| Entrance cutout | 18 x 80 (full) / 21 x 80 (noB) | +/- 0.2 | noBottom cutout breaks the plate edge 0.5 (preserved) |
| Mount holes (x4) | d 4.0 | +/- 0.15 | Plate corners |
| Pitched roof pair | 25 (full) / 30 (noB) wide | +/- 0.3 | 5 deg pitch, asymmetric 60/61 |
| Bottom board (full) | 30 x 3 x 100, 2 deg twist | +/- 0.3 | Omitted in noBottom |
| Flat footprint | 150 x ~61 x ~31 | — | Fits bed |

## Owner Flags (confirm — carried over unverified from originals)
- noBottom STL measures Y 50 but its `.scad` says 60 — STL does not match source; rebuild follows the `.scad`.
- Bottom-board 2-degree twist + noBottom edge-breaking cutout preserved as drawn.
- `landingboard_only` (100 mm minimal board, no STL) not migrated — say if wanted.

## Printability & Design Constraints
- Orientation: flat on the 150 x 60 face (largest flat face at Z = 0.0 mm) — holes print vertically, no supports
- Minimum wall: 2.0 mm plate (>= 1.2)
- Slicer starting point: 0.2 mm layers, 3 walls, 20% infill, brim, no supports
- noBottom variant: `openscad --export-format binstl -o build/design_nobottom.stl -D board_variant=1 design.scad`, then validate + render with `--compare photos/reference_original_nobottom.png`

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet + compare against original render inspected
- [x] noBottom variant built with `-D` flag and validated
