# cable-management-suite

Unified cable management suite migrated from `eval/`, combining under-desk cable/power-strip/switch holders, M3 cable tie holders, spinning cable clip, customizable cable clip SCAD, and big/small C-clips into a single Ender 3 v2 printable plate (plus individual `variant` exports).

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — unified OpenSCAD plate & `variant` dispatcher (`"all"`, `"under_desk_1"`, `"under_desk_2"`, `"under_desk_3"`, `"power_strip"`, `"switch_holder"`, `"tie_flathead"`, `"tie_roundhead"`, `"spinny"`, `"clip_big"`, `"clip_small"`)
- [reference/](./reference/) — untouched original STLs and parametric `.scad` sources:
  - [under-desk/](./reference/under-desk/) (`1_cable_holder_v5.stl`, `2_cable_holder_v5.stl`, `3_cable_holder_v5.stl`, `Power_strip_holder_v5.stl`, `Switch_Holder.stl`)
  - [cable-tie-holder/](./reference/cable-tie-holder/) (`cable_tie_holder_m3_3x2mm.scad`, `cable_tie_holder_m3_flathead_3x2mm.stl`, `cable_tie_holder_m3_roundhead_3x2mm.stl`)
  - [customizable-clip/customizable-cable-clip.scad](./reference/customizable-clip/customizable-cable-clip.scad)
  - [original-cable-clip-spinny.stl](./reference/original-cable-clip-spinny.stl), [original-clip-big.stl](./reference/original-clip-big.stl), [original-clip-small.stl](./reference/original-clip-small.stl)
- [photos/](./photos/) — reference photos and thumbnails from the original archives
- [renders/design_sheet.png](./renders/design_sheet.png) — 4-angle orthographic + isometric contact sheet of the 10-piece plate
- [build/design.stl](./build/design.stl) — full 10-piece print plate (`.3mf` also in [build/design.3mf](./build/design.3mf))

## Verified Results
- **Bounding dimensions (X x Y x Z mm)**: `161.56 x 156.00 x 47.50 mm` (full 10-piece plate)
- **Validation**: `printable: true`, `10` components (`--allow-multi-part`), `watertight: true`, `manifold: true` (`manifold3d`: No error), `Z = 0.0` grounded (`8445.64 mm²` bed contact), `4.31%` overhangs > 45°
- **Recommended Ender 3 v2 Slicer Settings**:
  - **Orientation**: As exported (`Z = 0.0`)
  - **Material**: PETG or PLA
  - **Layer height**: `0.20 mm`, `3–4` perimeters, `20%–30%` infill, **no supports** (optional touching-buildplate support only if `Switch_Holder` small lip bridges sag)

## AI Provenance
- Migrated & verified with: Antigravity (Gemini Hydrogen Medium)
- Date: 2026-12-25

## References
- Thingiverse #4869616 (*Cable Tie Holder* by `RoboticDreams`, CC BY-NC-SA 4.0 per thing-page metadata checked 2026-12-25): https://www.thingiverse.com/thing:4869616
- Thingiverse #6393037 (*Under Desk Cable Management* by `dsw73`, CC BY-SA 4.0 per thing-page metadata checked 2026-12-25): https://www.thingiverse.com/thing:6393037
- Thingiverse #6433628 (*Customizable cables/wires clip organizer holder* by `torwan`, CC BY-NC-SA 4.0 per thing-page metadata checked 2026-12-25): https://www.thingiverse.com/thing:6433628
- Local `eval/` STLs: `cable_clip_spinny.stl`, `Clip_big.stl`, `Clip_small.stl` — License: unknown (loose STL exports as found, no bundle README/LICENSE); verify rights before redistributing those pieces
