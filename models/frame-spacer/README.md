# frame-spacer

9-frame beehive frame spacer (Thingiverse #5329020 by `tmonnier`, CC-BY-NC), re-oriented flat onto its `10.0 mm` side at `Z = 0.0 mm`. Because `spacer_9_back.stl` in the original archive had corrupted `1e38` vertex coordinates, `design.scad` generates `spacer_9_back` as a clean `mirror([1, 0, 0])` of `spacer_9_front`.

## Files
- [specs.md](./specs.md) — dimensions, orientation, material, corruption note
- [design.scad](./design.scad) — OpenSCAD wrapper (`variant = "all"`, `"front"`, `"back"`)
- [reference/](./reference/) — untouched `spacer_9_front.stl` and archived `spacer_9_back.stl`
- [photos/](./photos/) — reference photos and renders
- [renders/design_compare.png](./renders/design_compare.png) — side-by-side comparison sheet
- [build/design.stl](./build/design.stl) — full 2-piece plate (`.3mf` also in [build/design.3mf](./build/design.3mf))
- Individual STLs: [spacer_9_front.stl](./build/spacer_9_front.stl), [spacer_9_back.stl](./build/spacer_9_back.stl)

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `207.52 x 204.92 x 10.00 mm` (2-piece plate)
- **Validation**: `printable: true`, `2` components (`--allow-multi-part`), `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded
- **Recommended Ender 3 v2 Slicer Settings**: `0.20 mm` layer height, `3–4` perimeters, `20%–30%` infill, PETG or PLA (note: rounded side bevels have ~15% > 45° overhang at the outer fillet edge; prints cleanly without supports or with minimal touching-buildplate support).

## AI Provenance
- Migrated & verified with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-25

## References
- Thingiverse #5329020 (`tmonnier`, CC-BY-NC): https://www.thingiverse.com/thing:5329020
