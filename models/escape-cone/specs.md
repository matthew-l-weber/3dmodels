# escape-cone — Engineering Specifications

## Reference Inputs
- **Original STL**: [reference/original-escape-cone.stl](./reference/original-escape-cone.stl) (`35.0 x 35.0 x 33.0 mm`)
- **Photos**: [photos/EscapeCone.png](./photos/EscapeCone.png)
- **Target Printer**: Creality Ender 3 v2 (`220 x 220 x 200 mm` usable Z, `0.4 mm` nozzle).
- **Material**: PETG or PLA.

## Verification Checklist
- [x] Original STL copied to `reference/` and validated (`watertight=True`, `manifold=True`, `0.0%` overhangs > 45°)
- [ ] Centered `design.scad` built, validated, and visually inspected
- [ ] Legacy `EscapeCone.stl` / `.png` retired from `eval/`
