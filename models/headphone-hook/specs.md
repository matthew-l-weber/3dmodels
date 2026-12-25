# headphone-hook — Engineering Specifications

## Reference Inputs
- **Source**: Thingiverse 5224165 "Headphone hook for easy mounting" by Zarnor (`https://www.thingiverse.com/thing:5224165`); bundle zip kept in `reference/`
- **Originals**: `headphone_hook2.1.stl` (70.09 x 44.03 x 30.0 mm, 464 tris, NOT watertight + stray 2-tri degenerate component; see `reference/original-headphone-hook.stl`), `headphone_hook2.1.png` (author render, in `photos/`)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle)
- **Material**: PLA or PETG (rigid hook/bracket)
- **Design**: Import wrap — U-channel trough hook with as-modeled mounting holes. Original already grounded at Z=0 but sat in negative X/Y octant (X -17..53.09, Y -67.173..-23.143); wrap translates to positive octant only, geometry otherwise byte-identical tessellation (OpenSCAD import/export drops the stray degenerate component: 464 -> 460 tris, output watertight/manifold).

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Overall (X x Y x Z) | 70.09 x 44.03 x 30.0 | +/- 0.2 | Trimesh bounds of original |
| Trough/channel | as imported | — | U-profile open trough, see renders |
| Mounting holes | as imported | — | Count/positions/diameters preserved from original; see photo + isometric render |

## Printability & Design Constraints
- Orientation: as modeled (largest face down at Z = 0.0 mm) — no supports expected (0.69% of surface >45°)
- Minimum wall: as authored (>= 1.2 mm rule assumed from original; verify on photos)

## Verification Checklist
- [x] `stl_validate.py` passes on wrap output (watertight, manifold, fits 220x220x200 mm usable Z, Z=0 grounded, 1 component)
- [x] Multi-angle render sheet + compare against author photo inspected
- [ ] Hole positions test-fit against target mounting surface/headphones (owner use)
