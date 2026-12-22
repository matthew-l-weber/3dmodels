# hex-queen-cell-cage — Engineering Specifications

## Reference Inputs
- **Product page**: https://altaycustomplastics.com/shop/p/queen-cell-cages-hex-3-pack
- **Photos**: `photos/00-reference-product.jpg` (closed cage), `product-open.jpg`, `product-side.jpg`, `product-lid.jpg`
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm, 0.4 mm nozzle)
- **Material**: PETG preferred for hive use; PLA acceptable for fit checks
- **Product description**: 4 x 2 x 2 in (approx.), hexagonal plastic cage for standard royal-jelly cell cups, slotted lid, pointed perimeter teeth, stainless needle-style closure pin

## Adopted Dimensions (mm)
All values are inferred from the product envelope and photos; none are caliper measurements of a physical sample.

| Feature | Adopted (mm) | Tolerance / Clearance | Notes / Source |
| --- | --- | --- | --- |
| Hex body envelope | 101.6 x 50.8 x 50.8 | +/- 1.0 | Product page: approx. 4 x 2 x 2 in; excludes tab/tooth protrusion |
| Hex long axis (X) | 101.6 | +/- 1.0 | 4 in |
| Across flats (Y) | 50.8 | +/- 1.0 | 2 in |
| Overall height (Z) | 50.8 | +/- 1.0 | 2 in |
| Pointed-end corner cut | 12.7 | +/- 0.5 | Photo proportion; 45 deg ends |
| Top plate / lid thickness | 2.0 | +0.2 / -0.0 | Printability choice, not measured |
| Solid side rim height | 16.0 | +/- 1.0 | Photo proportion; upper band of cage body |
| Slot count | 9 | +/- 1 | Photo count; may be 10-11 on production part |
| Slot width | 3.2 | +/- 0.3 | Photo proportion; scaled to 50.8 mm width |
| Slot pitch (width + gap) | 5.6 | +/- 0.3 | 3.2 slot + 2.4 bar |
| Slot length | 72.0 | +/- 1.0 | Stays inside the flat long sides |
| Tooth length | 32.8 | +/- 1.0 | Overall height minus plate and rim |
| Tooth base | 4.0 x 2.6 | +/- 0.3 | Photo proportion |
| Tooth tip scale | 0.22 | +/- 0.05 | Tapered blade, not a needle point |
| Teeth per long side | 11 | +/- 1 | Repeat spacing ~6.9 mm |
| Teeth per angled end | 4 | +/- 1 | Repeat spacing ~7.1 mm |
| Closure pin holes | 3 x 2.2 dia | 2.0 mm pin clearance | 3 holes at 5 mm pitch on end tab |
| End tab | 9 long x 16 wide | +/- 0.5 | Inferred hinge/closure feature |

## Approximations / Open Questions
- The page gives only an approximate 4 x 2 x 2 in envelope. Exact across-flats, height, slot count, tooth spacing, wall thickness, and pin diameter are unknown.
- The photos show a two-layer slotted top (body plate + removable/sliding lid) and a small end tab with a steel pin. The model reproduces this as a body and a separate lid with matching 3-hole tabs.
- The product's "hex shape clips between two frames" behavior depends on the tooth length and taper; verify against the actual frame spacing before relying on it.
- If a physical sample is measured later, update the top-level parameters in `design.scad`, not the generated mesh.

## Printability & Design Constraints
- Minimum wall: 2.0 mm plate; teeth taper from 4.0 x 2.6 mm to 0.22 scale (about 0.9 x 0.6 mm).
- Print the body and lid flat on the bed; the body's teeth point up in the exported orientation. No supports required.
- Flip the body after printing so the teeth point down over the cell; place the lid on the top plate and insert a 2 mm stainless pin or wire through the aligned tab holes.
- The build contains **two intentional components** (body + lid). The validator will warn about multiple components; do not use `--allow-multi-part` unless the warning is intentionally suppressed.
- Bed contact: body plate and lid plate are both at Z = 0.0 mm.
- Slicer starting point: 0.2 mm layers, 3 walls, 15-20% infill, no supports.

## Verification Checklist
- [x] `stl_validate.py` passes (watertight, manifold, fits 220x220x250 mm, Z=0 grounded)
- [x] Multi-angle render sheet + assembled preview inspected against product photos
- [ ] Tooth spacing and lid slots verified against a physical sample (current values are photo-derived)
- [ ] 2 mm pin fits the tab holes (test coupon or drill clean-out if needed)
