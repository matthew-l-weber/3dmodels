# fasttrack-hose-nozzle-holder

A slotted U-fork bracket for **Rubbermaid FastTrack slatwall panels** sized for standard 3/4" garden hose spray nozzles and quick-connect attachments (~26.5 mm collar), with open drip clearance below and a 45° side peg for spare washers or adapters. Printed upside-down with a side-printed FastTrack dovetail clip.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric CAD source (all dimensions in mm)
- [renders/design_sheet.png](./renders/design_sheet.png) — 4-angle orthographic + isometric contact sheet
- [build/design.stl](./build/design.stl) — full multi-part print plate (`.3mf` also in [build/design.3mf](./build/design.3mf))

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `110.5 x 104.0 x 60.0 mm`
- **Validation**: `printable: true`, `2` components (1 holder + 1 clip, `--allow-multi-part`), `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`4941.95 mm²` bed contact), `0.95%` overhangs > 45°
- **Recommended Ender 3 v2 Slicer Settings**:
  - **Orientation**: As exported (`Z = 0`)
  - **Material**: PETG (recommended for outdoor/garage moisture & heat)
  - **Layer height**: `0.20 mm`, `4` perimeters (`1.6 mm`), `25%–30%` infill, **no supports**

## AI Provenance
- Designed with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-24

## References
- Rubbermaid FastTrack Slatwall Panel dimensions (~17.5–19 mm panel thickness, 76.2 mm / 3 in groove pitch, ~8–9 mm slot opening, ~10–12 mm internal channel depth).
- Standard 3/4" GHT hose thread / quick-connect collar outer diameter (~26.5 mm).
