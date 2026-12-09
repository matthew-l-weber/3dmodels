# queen-cage-spike

> Parametric rebuild of the loose `queen cage 1.0 female text spike.STL`: a "Bee Rescue" transport cage on a ground spike — barred faces with embossed vertical text, side door, top vent, triangular ground blade. Status: **ready** — built, validated, and visually verified.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [reference/original-queen-cage-spike.stl](./reference/original-queen-cage-spike.stl) — untouched original STL this rebuild is measured from
- [photos/](./photos/) — render of the original STL used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 25.4 x 13.45 x 65.8
- Validation: PASS (`printable: true`, watertight, manifold, Z=0 grounded, 1 component, 5.02 cm^3, 9,224 tris)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Original at repo root: `queen cage 1.0 female text spike.STL` (25.4 x 12.7 x 65.8 mm, watertight, 3,632 tris) — Tinkercad-style origin, author unknown
- Sibling: [queen-cage-1-0](../queen-cage-1-0/README.md) (same bar language, no text/spike)
- Method: trimesh vertex z-band analysis + reference renders in devcontainer
