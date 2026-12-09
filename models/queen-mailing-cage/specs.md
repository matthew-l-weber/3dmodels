# queen-mailing-cage — Engineering Specifications

## Reference Inputs
- **Product**: Dadant M00656 Queen Mailing Cages — wood block, screen, corks, no candy (vendor page bot-blocked; dims from corroborating refs)
- **Photos**: `photos/` (empty — vendor images unavailable; drop Dadant photos here for re-verification)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG (recommended: heat + outdoor resistance for apiary use); PLA acceptable
- **Design**: Printable interpretation of the 3-hole Benton cage — body + printed lattice lid (replaces wire cloth) + candy-port plug (replaces cork). 3 parts, intentionally multi-component.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Body L x W x H | 89.0 x 25.0 x 20.0 | +/- 0.2 | Smithsonian 88.9 x 25.4 x 19.1; Beeline 3x1x1 in; Cushman 75x25x16 |
| Well diameter (x3) | 18.0 | +/- 0.2 | Leaves 3.5 side walls; queen + attendants fit |
| Well depth / floor | 16.0 / 4.0 | +/- 0.2 | Floor 4 mm for bed adhesion and strength |
| Well pitch | 26.0 | +/- 0.2 | 9.5 end walls hold candy-port bore |
| Inter-chamber passage | 6 wide, teardrop | +0.3 | Support-free 45-degree apex slot |
| Candy port diameter | 14.0 | +0.3 | Teardrop bore from end face; takes cork or printed plug |
| Lid pocket | 86.0 x 22.0 x 1.5 deep | +0.3 slip/side | 1.5 mm rim (>= 1.2 min wall) |
| Lid lattice | 1.5 bars / 2.5 gaps | +/- 0.15 | 2.5 mm gaps confine workers (pass at ~4.2+) |
| Plug shaft / flange | 13.7 dia x 10 / 18 dia x 2 | +0.15 press/side | Light sanding may be needed |
| Full bed layout X | 204.4 | — | Fits 220 mm bed with margin |

## Printability & Design Constraints
- Minimum wall thickness: >= 1.2 mm (3 perimeters at 0.4 mm nozzle)
- Maximum unsupported overhang: <= 45 deg (teardrop apexes on all horizontal bores; lattice prints in-plane)
- Bed contact: All 3 parts rest flat on Z = 0.0 mm; no supports required
- Fastener / mating clearances: +0.3 mm slip fit (lid), +0.15 mm press fit (plug)
- Slicer starting point: 0.2 mm layers, 3 walls, 20% infill, brim on lid (thin flat part)

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet inspected (no vendor photo available; verified against specs + Benton refs)
- [ ] Lid slip-fit and plug press-fit checked on a real print (print tolerance coupon if tight)
