# gator-track-hooks

Set of 3 Rubbermaid Gator / FastTrack rail hooks (`GT_Single_Hook_Flat`, `GT_Single_Hook_Thick`, `GT_Single_Hook_Flat_Half`), migrated from `eval/` and re-oriented flat onto their `18.0 mm` side at `Z = 0.0 mm` for `0.0%` overhangs and maximum layer-line strength along the hook profile.

## Files
- [specs.md](./specs.md) — measured dimensions, orientation, material
- [design.scad](./design.scad) — parametric OpenSCAD wrapper (`variant = "all"`, `"flat"`, `"flat_half"`, `"thick"`)
- [reference/](./reference/) — untouched original STLs (`original-gt-single-hook-flat.stl`, `original-gt-single-hook-flat-half.stl`, `original-gt-single-hook-thick.stl`)
- [renders/design_sheet.png](./renders/design_sheet.png) — 4-angle contact sheet of the full 3-hook set
- [build/design.stl](./build/design.stl) — full 3-hook print plate (`.3mf` also in [build/design.3mf](./build/design.3mf))
- Individual STLs: [gt_single_hook_flat.stl](./build/gt_single_hook_flat.stl), [gt_single_hook_flat_half.stl](./build/gt_single_hook_flat_half.stl), [gt_single_hook_thick.stl](./build/gt_single_hook_thick.stl)

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `175.22 x 88.84 x 18.00 mm` (full 3-hook plate)
- **Validation**: `printable: true`, `3` components (`--allow-multi-part`), `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`2738.68 mm²` bed contact), **`0.0%` overhangs > 45°**
- **Recommended Ender 3 v2 Slicer Settings**:
  - **Orientation**: As exported (flat on `18.0 mm` side at `Z = 0.0`)
  - **Material**: **PETG** (recommended for rail clip flex and garage heat)
  - **Layer height**: `0.20 mm`, `4` perimeters (`1.6 mm`), `25%–30%` infill, **no supports**

## AI Provenance
- Migrated & verified with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-25

## References
- Migrated from `eval/GT_Single_Hook_Flat.stl`, `eval/GT_Single_Hook_Flat_Half.stl`, and `eval/GT_Single_Hook_Thick.stl`.
- Provenance/license: loose STL exports as found in `eval/` (no bundle README/LICENSE); author and license unknown — treated as local reference, verify rights before redistributing.
