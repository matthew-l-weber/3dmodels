# fasttrack-tape-cradle

A single-body, side-printed drop-in tape roll cradle designed for **Rubbermaid FastTrack slatwall panels** (3 in / 76.2 mm groove pitch). Each 120 mm half holds 2x standard 2-inch tape rolls (duct, packing, or painter's tape up to ~115 mm OD) or 4x 1-inch rolls side by side, with a `Z = 0` base side cheek, a `45°` support-free top retention ring, and segmented ~1 in FastTrack hooks (upper hook + lower stabilizer tab, one at each Z end) that save ~12 g of filament per half. A mirrored second half (`design_mirrored.stl`) pushes open-face to open-face against the standard half, forming a 240 mm wide two-part cradle with both outer ends enclosed and one continuous 235.2 mm bore (pair capacity 4x 2-inch or 8x 1-inch rolls); the 4 mm rib ring where the open faces meet retains full-size seated rolls.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [renders/design_sheet.png](./renders/design_sheet.png) — 4-angle orthographic + isometric contact sheet
- [build/design.stl](./build/design.stl) — full 120 mm double-roll cradle (`.3mf` also in [build/design.3mf](./build/design.3mf))
- [build/design_mirrored.stl](./build/design_mirrored.stl) — mirrored 120 mm second half (`.3mf` in [build/design_mirrored.3mf](./build/design_mirrored.3mf)); print one of each for the push-together pair
- [build/design_test_slice.stl](./build/design_test_slice.stl) — 12 mm hook-fit test slice (recommended first print to verify FastTrack groove clearance; hook fit is identical on both halves). Built with `openscad -D cradle_width=12 -D top_retainer_lip=0 -D include_base_cheek=false` (lipless, cheekless hook-profile coupon)
- [renders/design_mirrored_sheet.png](./renders/design_mirrored_sheet.png) — 4-angle sheet for the mirrored half
- [dimensions.json](./dimensions.json) + [renders/dimensions.png](./renders/dimensions.png) — curated dimension sheet with the assembled 240 mm pair

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `122.99 x 109.50 x 120.00 mm` (`design.stl` and `design_mirrored.stl`), `122.99 x 109.50 x 12.00 mm` (`design_test_slice.stl`), `122.99 x 109.50 x 240.00 mm` (pair pushed together)
- **Validation**: `printable: true`, `1` component, `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`4820.7 mm²` bed contact), `0.07%` overhang > 45° of total area (`stl_validate.py` prints `0.08%` — it excludes bed faces): 46.9 mm² of tongue/fillet caps at Z = 94.6 (hidden inside the wall slot) + 1.9 mm² of 45°-boundary lip facets — identical for both halves
- **Pair joint**: open faces meet flush at `Z = 120`. The bore is continuous across the joint (235.2 mm total), so rolls can move between halves; the 4 mm rib ring where the two 2 mm retention rims meet retains full-size (Ø112 mm+) seated rolls against axial sliding
- **Known mesh artifacts**: a handful of sub-micron (<4e-7 mm²) sliver triangles where the lip cone exits the wall (pre-existing, manifold-clean, invisible to slicers)
- **Recommended Ender 3 v2 Slicer Settings**:
  - **Orientation**: As exported (lying flat on its side, `Z = 0` base cheek on the build plate)
  - **Material**: PETG (preferred for garage/shop heat and hook flex) or PLA
  - **Layer height**: `0.20 mm`
  - **Walls / Perimeters**: `4` perimeters (`1.6 mm`) for strong continuous hook-to-cradle loops
  - **Infill**: `25%–30%` Gyroid or Grid
  - **Supports**: None (`0` supports required)
- **Pair assembly**: print one `design.stl` + one `design_mirrored.stl`, both cheek-down as exported. Flip the mirrored half end-over-end (180° about the file's Y axis) so its open face points down and both hooks point the same way — a flat spin about vertical is wrong (its cheek would stay down) — then stack it open-face to open-face onto the standard half

## AI Provenance
- Designed with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-24
- Mirrored pair half, doubled width, segmented hook added with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-30

## References
- Rubbermaid FastTrack Slatwall Panel dimensions (~17.5–19 mm panel thickness, 76.2 mm / 3 in groove pitch, ~8–9 mm slot opening, ~10–12 mm internal channel depth) compiled from manufacturer/retailer specs and community 3D-print hook tolerances.
