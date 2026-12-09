# roof

> Faithful migration of the loose `roof.scad`: a 100 x 20 mm hive-entrance awning — 2 mm mounting plate with 2 holes plus a pitched prism. Reoriented flat so holes print vertically with no supports. Status: **ready to print** — validated watertight/manifold and visually verified against the original.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source, flat-printing
- [reference/](./reference/) — untouched originals: `roof.scad` + `roof.stl`
- [photos/](./photos/) — render of the original STL used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 100.0 x 20.0 x 26.0 flat (exact reorientation of the original)
- Validation: `printable: true`, watertight, manifold (manifold3d NoError), Z=0 grounded, 1 component, 0.0% overhang, 8.00 cm^3
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf)
- Sheet: [renders/design_sheet.png](./renders/design_sheet.png), [renders/design_compare.png](./renders/design_compare.png)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Originals at repo root: `roof.scad`, `roof.stl` (26.0 x 20.0 x 100.0 mm, watertight, ungrounded)
- Geometry preserved exactly except flat reorientation
