# shower-cubicle-hook — Engineering Specifications

## Reference Inputs
- **Original STLs** (Thingiverse #4868025, `kimmy_p`):
  - `Glass_shower_cubicle_two-sided_hook_{6,8,10,12,14,16}mm.stl`
- **Photos**: [photos/](./photos/) (`IMG_1607_LR.jpg` and per-size renders)
- **Target Printer**: Creality Ender 3 v2 (`220 x 220 x 200 mm` usable Z, `0.4 mm` nozzle).
- **Material**: PETG recommended (bathroom humidity & clip flex).

## Design & Orientation
- Original STLs had `Z_min = -56.0 mm` and `7.6%` > 45° overhangs.
- `design.scad` rotates each hook `90°` onto its `20.0 mm` flat side at `Z = 0.0 mm` for `0.0%` overhangs and maximum layer-line strength.
- Supports `variant = "all"` (all 6 sizes arranged in a 3x2 grid) or individual `"6mm"`, `"8mm"`, `"10mm"`, `"12mm"`, `"14mm"`, `"16mm"`.

## Verification Checklist
- [x] All 6 original STLs validated (`watertight=True`, `manifold=True`)
- [ ] Side-oriented `design.scad` built, validated, and visually inspected
- [ ] Legacy zip retired from `eval/`
