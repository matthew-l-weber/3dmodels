# vinyl-siding-hooks

Set of 3 vinyl siding clips and hangers (`siding_clip_v1`, `siding_clip_v2`, `vinyl_siding_hook_hanger`), migrated from `eval/` and arranged cleanly on `Z = 0.0 mm` as a single printable plate or individual variants.

## Files
- [specs.md](./specs.md) — measured dimensions, orientation, material
- [design.scad](./design.scad) — parametric OpenSCAD wrapper (`variant = "all"`, `"clip_v1"`, `"clip_v2"`, `"hook_hanger"`)
- [reference/](./reference/) — untouched original STLs (`original-siding-clip-v1.stl`, `original-siding-clip-v2.stl`, `original-vinyl-siding-hook-hanger.stl`)
- [renders/design_sheet.png](./renders/design_sheet.png) — 4-angle contact sheet of the full 3-piece set
- [renders/dimensions.png](./renders/dimensions.png) — **general dimensions sheet** (3-piece plate X–Y and X–Z views, part extents)
- [dimensions.json](./dimensions.json) — curated panel/callout spec for `scripts/render_dimensions.py`
- [build/design.stl](./build/design.stl) — full 3-piece print plate (`.3mf` also in [build/design.3mf](./build/design.3mf))
- Individual STLs: [siding_clip_v1.stl](./build/siding_clip_v1.stl), [siding_clip_v2.stl](./build/siding_clip_v2.stl), [vinyl_siding_hook_hanger.stl](./build/vinyl_siding_hook_hanger.stl)

## General Dimensions
![Vinyl Siding Hooks general dimensions](./renders/dimensions.png)

Full 3-piece plate `67.56 × 28.00 × 15.00 mm` (`2.66 × 1.10 × 0.59 in`); each clip `11.78 × 28.00 × 15.00 mm` with `10.00 mm` spacing; hook hanger `24.00 × 14.00 × 8.00 mm` (`0.31 in` tall). Regenerate with `make dimensions MODEL=models/vinyl-siding-hooks`.

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `67.56 x 28.00 x 15.00 mm` (full 3-piece plate)
- **Validation**: `printable: true`, `3` components (`--allow-multi-part`), `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`313.51 mm²` bed contact), `0.5%` overhangs > 45°
- **Recommended Ender 3 v2 Slicer Settings**:
  - **Orientation**: As exported (`Z = 0.0`)
  - **Material**: **PETG or ASA** (outdoor UV and heat resistance)
  - **Layer height**: `0.20 mm`, `3–4` perimeters, `25%–30%` infill, **no supports**

## AI Provenance
- Migrated & verified with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-25

## References
- Migrated from `eval/siding_clip_v1.stl`, `eval/siding_clip_v2.stl`, and `eval/vinyl_siding_hook_hanger.stl`.
- Provenance/license: loose STL exports as found in `eval/` (no bundle README/LICENSE); author and license unknown — treated as local reference, verify rights before redistributing.
