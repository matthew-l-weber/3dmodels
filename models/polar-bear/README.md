# polar-bear

> Original, copyright-safe stylized polar bear figurine standing on all fours — no logos, brands, or third-party mascot shapes. Parametric SDF sculpture (smooth-union torso, head, legs, paws, ears, snout, tail) meshed via marching tetrahedra, Taubin-smoothed, flat-cut on all four paw soles at Z = 0, printed upright with tree supports under belly/chin/tail. Status: **ready** — built, validated, and visually verified.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.py](./design.py) — parametric SDF source (numpy + trimesh, mm); exports `build/polar-bear.stl`
- [photos/](./photos/) — `concept-turnaround.jpg`, original AI concept turnaround (side profile + front three-quarter)
- [renders/](./renders/) — multi-angle previews, contact sheet, and concept comparison
- [build/](./build/) — exported `.stl`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 155.87 x 77.16 x 100.00 (nose tip to tail tip; bilaterally symmetric about Y = 0)
- Validation: PASS (`printable: true`, 329214 tris, 1 component, watertight, winding-consistent, manifold3d NoError, Z = 0 grounded, fits 220 x 220 x 200 mm)
- Stability: bed contact 1455.7 mm² across 4 paws, COM (10.9, 0.0, 52.7) over footprint
- Overhangs: 9.9% of non-bed surface exceeds 45° (belly, chin, tail underside) — tree/organic supports touching buildplate recommended
- Renders inspected: `renders/polar-bear_compare.png` and `renders/polar-bear_sheet.png` match `photos/concept-turnaround.jpg` and `specs.md`

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-23

## References
- Concept: `photos/concept-turnaround.jpg` (original AI-generated turnaround; proportions derived from it, no third-party IP)
- Printer profile: `.devcontainer/config/printer-ender3v2.env` (Creality Ender 3 v2, 220 x 220 x 250 mm, 0.4 mm nozzle)
- Suggested material: white/matte cream PLA (PETG for outdoor/durable display)
