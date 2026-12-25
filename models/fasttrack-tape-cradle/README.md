# fasttrack-tape-cradle

A single-body, side-printed drop-in tape roll cradle designed for **Rubbermaid FastTrack slatwall panels** (3 in / 76.2 mm groove pitch). It holds 1x standard 2-inch tape roll (duct, packing, or painter's tape up to ~115 mm OD) or 2x 1-inch rolls side by side, with a `Z = 0` base side cheek, a `45°` support-free top retention lip, and a lower stabilizer foot that bridges onto the slat below for one-handed grab-and-go use.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [renders/design_sheet.png](./renders/design_sheet.png) — 4-angle orthographic + isometric contact sheet
- [build/design.stl](./build/design.stl) — full 60 mm single-roll cradle (`.3mf` also in [build/design.3mf](./build/design.3mf))
- [build/design_test_slice.stl](./build/design_test_slice.stl) — 12 mm hook-fit test slice (recommended first print to verify FastTrack groove clearance)

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `122.99 x 109.50 x 60.00 mm` (`design.stl`), `122.99 x 109.50 x 12.00 mm` (`design_test_slice.stl`)
- **Validation**: `printable: true`, `1` component, `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`4769.7 mm²` bed contact), `0.01%` overhang > 45°
- **Recommended Ender 3 v2 Slicer Settings**:
  - **Orientation**: As exported (lying flat on its side, `Z = 0` base cheek on the build plate)
  - **Material**: PETG (preferred for garage/shop heat and hook flex) or PLA
  - **Layer height**: `0.20 mm`
  - **Walls / Perimeters**: `4` perimeters (`1.6 mm`) for strong continuous hook-to-cradle loops
  - **Infill**: `25%–30%` Gyroid or Grid
  - **Supports**: None (`0` supports required)

## AI Provenance
- Designed with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-24

## References
- Rubbermaid FastTrack Slatwall Panel dimensions (~17.5–19 mm panel thickness, 76.2 mm / 3 in groove pitch, ~8–9 mm slot opening, ~10–12 mm internal channel depth) compiled from manufacturer/retailer specs and community 3D-print hook tolerances.
