# vacuum-hose-adapter

Two vacuum hose adapter revisions (`20251130` long `73 mm` coupler and `20251201` compact `28 mm` coupler), migrated from `eval/` and grounded on `Z = 0.0 mm`.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — OpenSCAD wrapper (`variant = "all"`, `"20251130"`, `"20251201"`)
- [reference/](./reference/) — untouched original STLs (`original-hose-adapter-20251130.stl`, `original-hose-adapter-20251201.stl`)
- [photos/](./photos/) — reference renders
- [renders/design_compare.png](./renders/design_compare.png) — side-by-side comparison sheet
- [build/design.stl](./build/design.stl) — 2-piece plate (`.3mf` also in [build/design.3mf](./build/design.3mf))
- Individual STLs: [adapter_20251130.stl](./build/adapter_20251130.stl), [adapter_20251201.stl](./build/adapter_20251201.stl)

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `88.10 x 38.60 x 73.00 mm` (2-piece plate)
- **Validation**: `printable: true`, `2` components (`--allow-multi-part`), `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`315.16 mm²` bed contact), `2.21%` overhangs > 45°
- **Recommended Ender 3 v2 Slicer Settings**: `0.20 mm` layer height, `4` perimeters, `25%` infill, **no supports**, PETG or PLA.

## AI Provenance
- Migrated & verified with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-25

## References
- Migrated from `eval/vacuum_hose_adapter_r-2_20251130-55-1t79l9s.stl` and `eval/vacuum_hose_adapter_r-2_20251201-44-rofxpc.stl`.
- Provenance/license: loose datestamped STL exports as found in `eval/` (no bundle README/LICENSE); author and license unknown — treated as local reference, verify rights before redistributing.
