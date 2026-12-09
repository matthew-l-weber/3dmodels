# all-in-one-frame

> Faithful migration of the loose `all_in_one_frame.scad`: a 105 x 105 parametric hive frame (Apidea-style, unconfirmed) with grooved top bar, tabbed ends, spacers, and braced grooved side bars. Zero geometry changes; weber test + foundation variants preserved untouched. Status: **ready to print** — validated watertight/manifold and visually verified. Owner dimension check still needed before printing.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source, standing orientation
- [reference/](./reference/) — untouched originals: all three `.scad` variants, weber `.stl`, `honeycomb.scad`
- [photos/](./photos/) — render of the weber STL used as family reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 117.0 x 34.0 x 105.0 standing
- Validation: `printable: true`, watertight, manifold (manifold3d NoError), Z=0 grounded, 1 component, 9.2% overhang (supports required)
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf)
- Sheet: [renders/design_sheet.png](./renders/design_sheet.png), [renders/design_compare.png](./renders/design_compare.png) (vs weber test variant)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Originals at repo root: `all_in_one_frame.scad` (canonical, migrated), `all_in_one_frame-weber.scad` + `.stl` (117 x 34 x 50 test variant, watertight, 19.5% overhang standing), `all_in_one_frame_foundation.scad` + `honeycomb.scad` (foundation variant, unbuilt — slow CGAL)
- Weber STL renders: family reference only (half height, simplified grooves); canonical 105 mm has no prior build
- Open dimension questions in `specs.md` owner flags — owner to check Apidea fit before printing
