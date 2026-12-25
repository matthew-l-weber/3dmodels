# escape-cone

Bee escape cone (`35.0 x 35.0 x 33.0 mm`), migrated from `eval/EscapeCone.stl` and centered at `(0, 0)` grounded on `Z = 0.0 mm`.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — OpenSCAD wrapper centering the untouched reference STL
- [reference/original-escape-cone.stl](./reference/original-escape-cone.stl) — untouched original STL
- [photos/EscapeCone.png](./photos/EscapeCone.png) — reference render
- [renders/design_compare.png](./renders/design_compare.png) — side-by-side comparison sheet
- [build/design.stl](./build/design.stl) — centered/grounded STL (`.3mf` also in [build/design.3mf](./build/design.3mf))

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `35.00 x 35.00 x 33.00 mm`
- **Validation**: `printable: true`, `1` component, `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`690.03 mm²` bed contact), **`0.0%` overhangs > 45°**
- **Recommended Ender 3 v2 Slicer Settings**: `0.20 mm` layer height, `3` perimeters, `20%` infill, **no supports**, PETG or PLA.

## AI Provenance
- Migrated & verified with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-25

## References
- Migrated from `eval/EscapeCone.stl`.
- Provenance/license: loose STL export as found in `eval/` (no bundle README/LICENSE); author and license unknown — treated as local reference, verify rights before redistributing.
