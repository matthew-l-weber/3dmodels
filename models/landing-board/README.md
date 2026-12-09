# landing-board

> Faithful migration of the loose landing board family: full assembly by default plus the noBottom variant via `-D board_variant=1` — 150 x 60 mm entrance plate with cutout, mount holes, pitched roof, and (full only) bottom board. Reoriented flat for support-free printing. Status: **ready to print** — both variants validated watertight/manifold and visually verified against the originals.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source, flat-printing (`board_variant`)
- [reference/](./reference/) — untouched originals: all three `.scad` files and both `.stl` files
- [photos/](./photos/) — renders of both original STLs used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## noBottom Variant
Same gates, CLI override: `openscad --export-format binstl -o build/design_nobottom.stl -D board_variant=1 design.scad`, then `stl_validate.py` and `render_views.py --compare photos/reference_original_nobottom.png` on the output.

## Verified Results
- Full: 150.0 x 61.045 x 30.982 flat, `printable: true`, watertight, 1 component, 0.0% overhang, 29.83 cm^3 (exact reorientation of the original)
- noBottom: 150.0 x 60.0 x 31.0 flat, `printable: true`, watertight, 1 component, 0.0% overhang, 22.02 cm^3 (follows SCAD, not the Y-50 STL)
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf), [build/design_nobottom.stl](./build/design_nobottom.stl)
- Sheet: [renders/design_sheet.png](./renders/design_sheet.png), [renders/design_compare.png](./renders/design_compare.png), [renders/nobottom/design_nobottom_sheet.png](./renders/nobottom/design_nobottom_sheet.png)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Originals at repo root: `landingboard.scad` + `.stl` (31.0 x 61.1 x 150, watertight), `landingboard_noBottom.scad` + `.stl` (Y mismatch: STL 50 vs SCAD 60 — rebuild follows SCAD), `landingboard_only.scad` (preserved unbuilt, no STL)
- Geometry preserved exactly (cutouts, twists, roof pair) except flat reorientation
