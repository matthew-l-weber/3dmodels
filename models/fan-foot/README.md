# fan-foot

Replacement foot for a box/floor fan, migrated from Thingiverse #68384 (*Fan Foot ($2200 machine makes feet for $10 fan)* by `spot1984`, CC-BY-SA) and centered at `(0, 0)` grounded on `Z = 0.0 mm`.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD wrapper importing the untouched reference STL
- [reference/original-fan-foot.stl](./reference/original-fan-foot.stl) — untouched original STL extracted from Thingiverse #68384
- [renders/design_sheet.png](./renders/design_sheet.png) — 4-angle orthographic + isometric contact sheet
- [build/design.stl](./build/design.stl) — centered/grounded STL (`.3mf` also in [build/design.3mf](./build/design.3mf))

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `15.82 x 96.75 x 20.00 mm`
- **Validation**: `printable: true`, `1` component, `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`1423.8 mm²` bed contact), `15.04%` overhangs > 45° (Z 3.8..17.0 mm)
- **Recommended Ender 3 v2 Slicer Settings**:
  - **Orientation**: As exported (`Z = 0.0` flat base on bed)
  - **Material**: PLA or PETG
  - **Layer height**: `0.20 mm`, `3–4` perimeters, `20%–30%` infill, touching-buildplate supports optional for the small upper clip contour

## AI Provenance
- Migrated & verified with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-25

## References
- Thingiverse #68384: https://www.thingiverse.com/thing:68384 (`spot1984`, CC-BY-SA)
- Local reference STL: [reference/original-fan-foot.stl](./reference/original-fan-foot.stl) (migrated from `eval/`)
