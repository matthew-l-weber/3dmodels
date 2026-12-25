# mini-nuc-excluder

> Merged parametric rebuild of the two 63 x 21 x 2 mm mating-nuc queen excluder plates found loose in `eval/`: the mini pattern (5 diagonal slots cropped from a 200x200 excluder sheet — correct dimensions, default) and the legacy pattern (7 slots from the owner's `excluder.scad` recreation, whose middle slots came out 21.3 mm instead of 19.3 mm). One model, `pattern_variant` selects the pattern. Status: **ready** — both variants built, validated, and visually verified against the original renders.

## Files
- [specs.md](./specs.md) — measured comparison of both originals, merge rationale, dimensions, print constraints
- [design.scad](./design.scad) — parametric rebuild (`pattern_variant`, `slot_width`, `slot_angle` are OpenSCAD Customizer parameters)
- [reference/](./reference/) — untouched originals: both STLs and both source `.scad` files (mini crop script's dead absolute import path preserved as found)
- [photos/](./photos/) — renders of both original STLs used as references
- [renders/](./renders/) — multi-angle previews + compares for default (`renders/`) and legacy (`renders/legacy/`) variants
- [build/](./build/) — exported `.stl` / `.3mf` (default + `design_legacy` variant)

## Legacy Variant
`openscad --export-format binstl -o build/design_legacy.stl -D pattern_variant=1 design.scad`, then validate + render (already done; see `renders/legacy/`).

## Verified Results
- Bounding dimensions (X x Y x Z mm): 63.0 x 21.0 x 2.0 (both variants)
- Validation: PASS both — default: watertight/manifold, 1 component, 1992 tris, 1.839 cm³ (original mini 1.855 cm³); legacy: watertight/manifold, 1 component, 2784 tris, 1.630 cm³ (original excluder 1.651 cm³); 0.0% overhang, Z=0 grounded
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf), [build/design_legacy.stl](./build/design_legacy.stl)
- Sheets: [renders/design_compare.png](./renders/design_compare.png) (vs mini original), [renders/legacy/design_legacy_compare.png](./renders/legacy/design_legacy_compare.png) (vs legacy original)

## AI Provenance
- Designed with: Muse Ember 1.1 Free (OpenCode)
- Date: 2026-12-25

## References
- Mini original: `mini-nuc-excluder.stl` + `miniNucExcluder.scad` (crop of `Bee_Queen_Excluder_20x20cm.stl` via absolute path `/home/jaweber/Downloads/…` — source sheet not in repo, crop result is the preserved original) — License: unknown for the source sheet (author/license not in repo)
- Legacy original license: source header states "released to the Public Domain by Robert Niles" (see `reference/original-excluder.scad`)
- Legacy original: `excluder.stl` + `excluder.scad` ("Open Mating Nuc, released to the Public Domain by Robert Niles" per source header)
- Method: trimesh mid-Z section-loop measurement of every slot (length/width/angle/center), mtime timeline (mini crop 2025-04-14 -> parametric recreation 2025-04-21)
