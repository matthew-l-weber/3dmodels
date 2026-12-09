# vent

> Faithful migration of the loose `vent.scad` (180 mm) and `vent_small.scad` (130 mm): a 2 mm vent plate with staggered d4 holes, mount holes, and a ribbed back. One parametric file covers both sizes; reoriented flat so holes print vertically with no supports. Status: **ready to print** — both sizes validated watertight/manifold and visually verified against the original.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source, flat-printing (`vent_length`, `vent_mount_d`)
- [reference/](./reference/) — untouched originals: both `.scad` files and both `.stl` files
- [photos/](./photos/) — render of the original 180 mm STL used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Small Variant (130 mm)
Same gates, CLI override (no `-D` support in `make scad`, so run directly):
`openscad --export-format binstl -o build/design_small.stl -D vent_length=130 -D vent_mount_d=2.2 design.scad`, then `stl_validate.py` and `render_views.py` on the output.

## Verified Results
- Standard: 180.0 x 30.0 x 16.559 flat, `printable: true`, watertight, 1 component, 0.0% overhang (14.08 vs 14.28 cm^3 original)
- Small: 130.0 x 30.0 x 16.559 flat, `printable: true`, watertight, 1 component, 0.0% overhang (10.06 vs 10.21 cm^3 original)
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf), [build/design_small.stl](./build/design_small.stl)
- Sheet: [renders/design_sheet.png](./renders/design_sheet.png), [renders/design_compare.png](./renders/design_compare.png), [renders/small/design_small_sheet.png](./renders/small/design_small_sheet.png)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Originals at repo root: `vent.scad`, `vent_small.scad` (differ only in `length` 180/130 and mount `d` 2.0/2.2), `vent.stl`, `vent_small.stl`, plus sliced `CE3_vent.gcode` (print proven at some point)
- Geometry preserved exactly (hole layout, feet, 5-degree spine twist) except flat reorientation; open questions in `specs.md` owner flags
