# vinyl-siding-hooks — Engineering Specifications

## Reference Inputs
- **Original STLs**:
  - [reference/original-siding-clip-v1.stl](./reference/original-siding-clip-v1.stl) (`11.78 x 28.0 x 15.0 mm`)
  - [reference/original-siding-clip-v2.stl](./reference/original-siding-clip-v2.stl) (`11.78 x 28.0 x 15.0 mm`)
  - [reference/original-vinyl-siding-hook-hanger.stl](./reference/original-vinyl-siding-hook-hanger.stl) (`24.0 x 14.0 x 8.0 mm`)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle).
- **Material**: PETG or ASA recommended (outdoor UV/heat resistance on exterior vinyl siding).

## Design & Orientation
- All 3 parts rest flat at `Z = 0.0 mm` with `0.0%–0.65%` overhangs > 45° (100% support-free).
- `variant = "all"` lays out the complete 3-piece set cleanly near the bed origin; `"clip_v1"`, `"clip_v2"`, and `"hook_hanger"` export individual pieces.

## Verification Checklist
- [x] Original STLs copied to `reference/` and validated (`watertight=True`, `manifold=True`)
- [ ] Wrapped `design.scad` set + individual variants built, validated, and visually inspected
- [ ] Legacy siding STLs retired from `eval/`
