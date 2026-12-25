# fan-foot — Engineering Specifications

## Reference Inputs
- **Original STL**: [reference/original-fan-foot.stl](./reference/original-fan-foot.stl) (from Thingiverse Thing #68384, *Fan Foot ($2200 machine makes feet for $10 fan)* by `spot1984`, CC-BY-SA).
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle).
- **Material**: PLA or PETG.

## Measured Dimensions (mm)
| Feature | Measured (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Overall X (width) | 15.82 | +/- 0.2 | Centered at X = 0 |
| Overall Y (length) | 96.75 | +/- 0.2 | Centered at Y = 0 |
| Overall Z (height) | 20.00 | +/- 0.2 | Flat base grounded at Z = 0.0 mm |

## Printability & Design Constraints
- **Print Orientation**: Flat base on `Z = 0.0 mm` (as oriented in `design.scad`).
- **Overhangs**: `15.04%` of non-bed surface > 45° (small upper clip/slot contour); tree/touching-buildplate supports optional if bridging sags.

## Verification Checklist
- [x] Original STL extracted to `reference/original-fan-foot.stl` and validated (`watertight=True`, `manifold=True`)
- [ ] Wrapped `design.scad` built, validated, and visually inspected
- [ ] Legacy zip retired from `eval/`
