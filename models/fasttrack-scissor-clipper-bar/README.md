# fasttrack-scissor-clipper-bar

A 3-peg horizontal hook bar for **Rubbermaid FastTrack slatwall panels** designed to hold workshop scissors and string-loop clippers without tangling. The print plate pairs the 140 mm bar (printed flat on its back with 35° upturned pegs) with two side-printed FastTrack dovetail clips for maximum hook strength.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric CAD source (all dimensions in mm)
- [renders/design_sheet.png](./renders/design_sheet.png) — 4-angle orthographic + isometric contact sheet
- [build/design.stl](./build/design.stl) — full multi-part print plate (`.3mf` also in [build/design.3mf](./build/design.3mf))

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `140.0 x 178.0 x 51.42 mm`
- **Validation**: `printable: true`, `3` components (1 bar + 2 clips, `--allow-multi-part`), `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`6754.76 mm²` bed contact)
- **Recommended Ender 3 v2 Slicer Settings**:
  - **Orientation**: As exported (`Z = 0`)
  - **Material**: PETG (preferred) or PLA
  - **Layer height**: `0.20 mm`, `4` perimeters (`1.6 mm`), `25%–30%` infill, **no supports**

## AI Provenance
- Designed with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-24

## References
- Rubbermaid FastTrack Slatwall Panel dimensions (~17.5–19 mm panel thickness, 76.2 mm / 3 in groove pitch, ~8–9 mm slot opening, ~10–12 mm internal channel depth).
