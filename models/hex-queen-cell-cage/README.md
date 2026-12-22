# hex-queen-cell-cage

> Experimental parametric interpretation of the ALTAY 4 x 2 x 2 in plastic hex queen-cell cage: a hexagonal cup with a slotted top plate, pointed perimeter teeth, and a removable slotted lid secured by a 2 mm stainless pin. Status: **geometry validated, dimensions approximate** — the product page only publishes the 4 x 2 x 2 in envelope, so verify the fit against a physical sample or your frames before relying on it.

## Files
- [specs.md](./specs.md) — product-derived dimensions, inferred features, tolerances, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [display.scad](./display.scad) — display-only assembled preview; not a printable export
- [photos/](./photos/) — downloaded product reference images
- [renders/](./renders/) — multi-angle previews, contact sheet, and product comparison
- [renders/assembled/](./renders/assembled/) — assembled body + lid comparison
- [build/](./build/) — exported `.stl` and `.3mf`

## Verified Results
- Combined print extents (X x Y x Z mm): 111.07 x 122.90 x 50.80 (body + lid laid side by side)
- Body extents: 111.07 x 53.40 x 50.80; lid: 110.60 x 50.80 x 2.00
- Validation: `printable: true`, watertight, winding consistent, manifold3d `NoError`, Z=0 grounded, 2 intentional components, 0.93% of non-bed surface over 45°
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf)
- Sheet: [renders/design_sheet.png](./renders/design_sheet.png), [renders/design_compare.png](./renders/design_compare.png)
- Assembled preview: [renders/assembled/display_compare.png](./renders/assembled/display_compare.png)

## Print & Assembly
- Print the body and lid flat on the bed in the exported orientation; the body teeth point up. No supports required.
- Flip the body after printing so the teeth point down over the cell, place the lid on the plate, and insert a 2 mm stainless pin/wire through the three aligned tab holes.
- Suggested starting point: 0.2 mm layers, 3 walls, 15-20% infill, PETG for hive use.
- The exported STL intentionally has two components. `stl_validate.py` reports a multi-component warning; that is expected.
- Exact slot count, tooth spacing, rim height, and pin diameter are inferred from product photos. Measure a physical cage before a production run.

## AI Provenance
- Designed with: DeepSeek V4.1 Flash Free (OpenCode)
- Date: 2026-12-10

## References
- Product page: https://altaycustomplastics.com/shop/p/queen-cell-cages-hex-3-pack — "Plastic Hex Queen Cell Cage (3-Pack)", approximate dimensions 4" x 2" x 2", plastic body with stainless closure pin
- Reference photos downloaded from the product page into `photos/` on 2026-12-10
- FDM rules: `.agents/skills/cad-to-stl/references/fdm-design-rules.md`
