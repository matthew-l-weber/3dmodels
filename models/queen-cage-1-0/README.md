# queen-cage-1-0

> Parametric rebuild of the loose `queen cage 1.0.STL`: a 1 x 0.5 x 2 in barred queen introduction cage with 4-slot barred faces, vented sides/top, a front access door, and twin front prongs. Status: **ready to print** — validated watertight/manifold and visually verified against the original.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [reference/original-queen-cage-1-0.stl](./reference/original-queen-cage-1-0.stl) — untouched original STL this rebuild is measured from
- [photos/](./photos/) — render of the original STL used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 25.4 x 17.7 x 50.8 (exact match incl. prongs)
- Validation: `printable: true`, watertight, manifold (manifold3d NoError), Z=0 grounded, 1 component, 6.0% overhang standing
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf)
- Sheet: [renders/design_sheet.png](./renders/design_sheet.png), [renders/design_compare.png](./renders/design_compare.png)
- Fidelity: +41% mass vs original (4.81 vs 3.40 cm^3 — uniform 2.0 walls); top vents confirmed through-cut by ray probe

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Original: `queen cage 1.0.STL` at repo root (25.4 x 17.7 x 50.8 mm incl. prongs, watertight, 782 tris, 3.40 cm^3) — Tinkercad-style origin, author unknown
- Sibling variant (not migrated): `queen cage 1.0 female text spike.STL` (25.4 x 12.7 x 65.8 mm)
- Method: trimesh ray-cast face maps + spot probes in devcontainer (wall 2.0, floor/top 2.0, bars 1.6, slots 3.4, door + prongs reproduced)
- Bar-gap rule: 3.4 mm confines workers (pass at ~4.2+)
