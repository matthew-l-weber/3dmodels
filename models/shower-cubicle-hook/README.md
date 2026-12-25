# shower-cubicle-hook

Glass shower cubicle two-sided hook set in `6, 8, 10, 12, 14, 16 mm` glass thicknesses (Thingiverse #4868025 by `kimmy_p`), re-oriented flat onto the `20.0 mm` side at `Z = 0.0 mm` for support-free printing and maximum hook strength.

## Files
- [specs.md](./specs.md) — dimensions, orientation, material
- [design.scad](./design.scad) — OpenSCAD wrapper (`variant = "all"`, `"6mm"`, `"8mm"`, `"10mm"`, `"12mm"`, `"14mm"`, `"16mm"`)
- [reference/](./reference/) — untouched original STLs for all 6 sizes
- [photos/](./photos/) — reference photos and renders
- [renders/design_compare.png](./renders/design_compare.png) — side-by-side comparison sheet
- [build/design.stl](./build/design.stl) — full 6-size 3x2 grid plate (`.3mf` also in [build/design.3mf](./build/design.3mf))
- Individual STLs: `build/hook_{6,8,10,12,14,16}mm.stl`

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `200.00 x 122.00 x 20.00 mm` (full 6-size plate)
- **Validation**: `printable: true`, `6` components (`--allow-multi-part`), `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`5325.89 mm²` bed contact), `1.58%` overhangs > 45°
- **Recommended Ender 3 v2 Slicer Settings**: `0.20 mm` layer height, `4` perimeters, `25%–30%` infill, **no supports**, **PETG** recommended for bathroom humidity and clip flex.

## AI Provenance
- Migrated & verified with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-25

## References
- Thingiverse #4868025 (`kimmy_p`): https://www.thingiverse.com/thing:4868025 — License: not recorded in repo (source bundle dropped at migration; check the thing page for the license deed before redistributing)
