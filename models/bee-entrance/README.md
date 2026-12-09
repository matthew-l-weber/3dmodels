# bee-entrance

> One model unifying the loose `Bee.stl`, `Bee1.stl`, `Bee_Entrance.stl` trio: a hive-entrance reducer assembly (mounting plate + V tunnel + slot + holes). Mesh analysis shows one design with per-size tuning, so each size variant imports its own original — all grounded flat-printing. Status: **ready** — built, validated, and visually verified.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — `import()` wrap with per-variant imports + grounding (`source_variant` 0/1/2)
- [reference/](./reference/) — untouched originals: all three trio STLs
- [photos/](./photos/) — one reference render per variant (Bee1/Bee/Bee_Entrance)
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Other Size Variants
Same gates, CLI overrides: `-D source_variant=1` → `build/design_bee.stl` (194.68 x 127.98 x 52), `-D source_variant=2` → `build/design_beeentrance.stl` (180 x 76 x 52 flat), then `stl_validate.py` and `render_views.py --compare` against each variant's photo.

## Verified Results
- Bounding dimensions (X x Y x Z mm): 180.071 x 76.168 x 52 (Bee1 default); 194.684 x 127.98 x 52 (`-D source_variant=1`); 180 x 76 x 52 (`-D source_variant=2`)
- Validation: PASS all three (`printable: true`, watertight, manifold, Z=0 grounded, positive octant)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Originals at repo root: `Bee.stl`, `Bee1.stl`, `Bee_Entrance.stl` (all watertight, all 2662 tris / 1323 verts)
- Method: normalized-vertex-set comparison in devcontainer (unit-cube + axis reorder + sign alignment): 59% overlap → family with per-size tuning, so no scaled copies
