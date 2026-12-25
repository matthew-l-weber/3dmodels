# vacuum-crevice-tip

Customizable vacuum crevice tip nozzle (`20251130` 250 mm revision and `20240316` 207 mm revision), migrated from `eval/` and split cleanly at `Z = 130.0 mm` so both halves fit comfortably within the Ender 3 v2 `200 mm` usable Z limit without supports.

## Files
- [specs.md](./specs.md) — dimensions, split height, material
- [design.scad](./design.scad) — OpenSCAD wrapper (`variant = "20251130_split"`, `"20240316_split"`)
- [reference/](./reference/) — untouched original STLs (`original-crevice-tip-20251130.stl`, `original-crevice-tip-20240316.stl`)
- [photos/](./photos/) — reference renders
- [renders/design_compare.png](./renders/design_compare.png) — side-by-side comparison sheet
- [build/design.stl](./build/design.stl) — 2-piece split plate for `20251130` (`.3mf` also in [build/design.3mf](./build/design.3mf))
- Alternate split: [crevice_tip_20240316_split.stl](./build/crevice_tip_20240316_split.stl)

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `80.70 x 37.39 x 130.00 mm` (`20251130` split plate)
- **Validation**: `printable: true`, `2` components (`--allow-multi-part`), `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`256.59 mm²` bed contact), **`0.01%` overhangs > 45°**
- **Recommended Ender 3 v2 Slicer Settings**: `0.20 mm` layer height, `4` perimeters, `25%` infill, **no supports**, PETG or PLA (join halves with tape/adhesive or wrap).

## AI Provenance
- Migrated & verified with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-25

## References
- Migrated from `eval/customizable_vacuum_crevice_tip2_20240316-37-8l9zrt.stl` and `eval/customizable_vacuum_crevice_tip2_20251130-55-18gocgm.stl`.
- Provenance/license: loose datestamped (Customizer-style) STL exports as found in `eval/` (no bundle README/LICENSE); author and license unknown — treated as local reference, verify rights before redistributing.
