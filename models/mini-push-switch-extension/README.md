# mini-push-switch-extension

> Parametric rebuild of the loose `Mini_Push_Switch_Extension_6.stl`: a 6 x 6 x 9 mm plunger extender — 4 mm square shaft on a round d6 flange with a button socket underneath. Status: **ready to print** — validated watertight/manifold and visually verified against the original.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [reference/original-mini-push-switch-extension.stl](./reference/original-mini-push-switch-extension.stl) — untouched original STL this rebuild is measured from
- [photos/](./photos/) — render of the original STL used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 6.0 x 6.0 x 9.0 centered (original identical dims, offset at x 24..30)
- Validation: `printable: true`, watertight, manifold (manifold3d NoError), Z=0 grounded, 1 component, 4.3% overhang (socket ceiling micro-bridge), 0.152 vs 0.157 cm^3 original
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf)
- Sheet: [renders/design_sheet.png](./renders/design_sheet.png), [renders/design_compare.png](./renders/design_compare.png)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Original at repo root: `Mini_Push_Switch_Extension_6.stl` (6.0 x 6.0 x 9.0 mm, watertight, 116 tris, grounded) — `_6` = 6 mm shaft extension
- Method: trimesh vertex-bounds analysis in devcontainer (flange d6 x 3, shaft 4 x 4 x 6, socket TBD)
