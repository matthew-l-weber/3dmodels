# fasttrack-scissor-clipper-bar — Engineering Specifications

## Reference Inputs
- **Target System**: Rubbermaid FastTrack Slatwall Panel (3 in / 76.2 mm groove pitch).
- **Use Case**: 3-peg horizontal hook bar for hanging workshop scissors and string-loop clippers without tangling.
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle).
- **Material**: PETG recommended (or PLA for indoor use).

## Design Dimensions (mm)
| Feature | Dimension (mm) | Tolerance / Clearance (mm) | Notes |
| --- | --- | --- | --- |
| Bar width | 140.0 | +/- 0.3 | Holds 3 pegs spaced 45.0 mm apart |
| Bar height | 58.0 | +/- 0.2 | Houses vertical dovetail pockets + peg bases |
| Bar thickness | 10.0 | +/- 0.2 | Solid backplate with 4.3 mm deep dovetail pockets |
| Peg count & spacing | 3 pegs @ 45.0 mm | +/- 0.2 | Centers at X = 25, 70, 115 mm |
| Peg length (projection) | 28.0 | +/- 0.2 | 8.0 mm diameter shaft + 14.0 mm upturned tip @ 35 deg |
| FastTrack clips | 2x side-printed | +0.25 mm/side slip | Dovetail tenon (14->22 mm @ 45 deg, 4.0 mm deep) |

## Printability & Design Constraints
- **Print Orientation**: Multi-part plate at `Z = 0`:
  - Bar lies flat on its rear face (`Z = 0`), pegs pointing straight up (`+Z`) with `35°` upturned tips (`<= 45°` overhang, support-free).
  - 2x FastTrack dovetail clips lie flat on their sides (`Z = 0`) for continuous perimeter loops from hook tip to lower foot.
- **Minimum wall thickness**: >= 2.0 mm.
- **Maximum unsupported overhang**: <= 45 deg.

## Verification Checklist
- [ ] `stl_validate.py --allow-multi-part` passes (watertight, manifold, fits 220x220x200 mm usable Z, Z=0 grounded)
- [ ] Multi-angle render sheet inspected
