# wall-hooks — Engineering Specifications

## Reference Inputs
- **Source**: Thingiverse 34688 "Pair of wall hooks" by `billmi` (`https://www.thingiverse.com/thing:34688`); author blurb: "hooks, for hanging stuff on the wall. i printed them to get the clutter of my headphones and headset/mic off my desk."
- **License**: CC-BY-NC-SA (bundle `LICENSE.txt`: "created by Thingiverse user billmi, and is licensed under Creative Commons - Attribution - Non-Commercial - Share Alike") — see [reference/LICENSE.txt](./reference/LICENSE.txt)
- **Original**: [reference/original-wall-hook.stl](./reference/original-wall-hook.stl) (`files/WallHook.stl` from `eval/Pair of wall hooks - 34688.zip`, copied byte-identical) + bundle `README.txt` in [reference/](./reference/)
- **Original mesh condition** (measured with trimesh/manifold3d): 1790 tris, 2 components (the pair — two *identical*, non-mirrored hooks), NOT watertight, NOT manifold. Each hook has exactly one defect: an unstitched seam along the rectangular arm footprint (`12.700 x 16.669 mm` rim in the plane `Z = 6.35 mm`) — arm walls and base-top surround share rim vertices but were exported with different rim subdivisions, leaving all 47 rim edges single-use. Inch-native part: single hook `1" x 2" x 1-13/16"`, plate `1/4"` thick, arm footprint `1/2" x 21/32"`.
- **Photos**: none — the Thingiverse page is Cloudflare-bot-blocked (no downloadable author images; bundle `images/` dir is empty). Renders are verified against the STL geometry directly.
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle)
- **Material**: PETG recommended (wall hooks carry shear loads; PLA acceptable for light loads)
- **Design**: `trimesh` + `manifold3d` mesh wrap in [design.py](./design.py) (OpenSCAD `import()` cannot stitch the open seam, and CGAL booleans on non-manifold input are unreliable). The script loads the untouched original, splits the pair, stitches each rim seam by splitting rim triangles at the shared T-junction vertices (coplanar splits — same vertices, exterior surface unchanged, area/volume conserved to 1e-6), asserts watertight + consistent winding + `manifold3d` NoError per hook, then grounds the outputs at `Z = 0` in the positive octant. Exports: `build/wall-hooks.stl` (repaired pair, as-authored layout) + `build/wall-hook-single.stl` (one hook, for test prints). Rebuilds are byte-deterministic.

## Measured Dimensions (mm)
| Feature | Measured (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Pair overall (X x Y x Z) | 62.586 x 50.800 x 46.038 | +/- 0.2 | As-authored layout, 11.786 gap between hooks |
| Single hook (X x Y x Z) | 25.400 x 50.800 x 46.038 | +/- 0.2 | 1" x 2" x 1-13/16" |
| Base plate | 25.4 x 50.8 x 6.35 | +/- 0.2 | 1/4" plate, ~1.15 top-edge chamfer |
| Screw hole | shank Ø 3.556 / counterbore Ø 6.604 from top | +/- 0.15 | Stepped (non-conical) bore; suits #6 flat-head screw; centered in X, 10.06 from front edge |
| Repaired seam (per hook) | 12.700 x 16.669 rim at Z = 6.35, 15 coplanar splits (895 -> 912 tris) | exact (rim-derived) | Stitch only; vertices/surface/volume unchanged |
| Arm | rises 39.7 above plate from back-half footprint (Y -20.85..-4.18) | +/- 0.5 | As imported; J opening faces the screw-hole end |

## Printability & Design Constraints
- Orientation: flat base at `Z = 0.0 mm` (as modeled) — original reports 0.0% overhang > 45°, prints support-free
- Minimum wall: plate 6.35 mm, arm ~12 mm wide (>> 1.2 mm rule)
- Screw holes print as vertical bores (no teardrop needed); drill/ream to fit if needed
- Load note: layer lines run horizontal across the hook arm — PETG + 4+ walls recommended for heavy items

## Verification Checklist
- [x] Original STL extracted byte-identical to `reference/` and diagnosed (2 identical components, 1 planar hole each)
- [x] `design.py` repair built, validated (watertight, manifold, Z=0 grounded, 0.0% overhang), and visually inspected
- [ ] Tolerance test coupon printed (single hook first, then the pair)
