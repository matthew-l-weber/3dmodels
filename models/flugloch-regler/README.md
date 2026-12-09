# flugloch-regler

> Import wrap of the loose `Flugloch_Regler_Links.stl`: a thin left-hand hive-entrance slider shim pair (19.75 x 5 x 0.85 mm). Byte-identical geometry; the wrap repairs the original stub's dead absolute-path import with a relative one. Status: **ready** — built, validated, and visually verified.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — OpenSCAD `import()` wrap by relative path
- [reference/](./reference/) — untouched originals: STL + broken `.scad` stub
- [photos/](./photos/) — render of the original STL used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 19.75 x 5.0 x 0.85
- Validation: PASS (`printable: true`, watertight, manifold, Z=0 grounded, 2 components as modeled, 4,118 tris)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Originals at repo root: `Flugloch_Regler_Links.stl` (watertight, 4,118 tris, 2 components) + `Flugloch_Regler_Links.scad` (one-line stub: `import("/home/mlweber/Flugloch_Regler_Links.stl")`, unresolvable)
