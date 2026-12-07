# Example L-Bracket — Engineering Specifications

## Reference Inputs
- **Photos**: `photos/reference_bracket.png` (top-angled benchtop photo with metric scale)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG / PLA

## Measured Dimensions (mm)
| Feature | Measured (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Overall X (length) | 60.0 | +/- 0.2 | |
| Overall Y (base width) | 25.0 | +/- 0.2 | |
| Overall Z (flange height) | 20.0 | +/- 0.2 | |
| Wall thickness | 3.0 | +/- 0.1 | >= 1.2 mm min wall |
| Base mounting holes (2x M4) | 4.5 | +0.5 clearance | Centers at X = +/- 18.0 mm, Y = 14.0 mm |
| Corner gusset ribs | 8.0 x 8.0 x 3.0 | +/- 0.2 | 45 deg stiffening ribs at ends |

## Printability & Design Constraints
- Print flat on base (`Z = 0.0 mm`) with vertical flange rising along `+Z`.
- All overhangs <= 45 deg (45 deg end gussets print cleanly with zero supports).
- No Z-fighting on hole cutouts (`eps = 0.05 mm`).
