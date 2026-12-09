# example-bracket

> Test-fixture L-bracket (60 x 25 x 20 mm) used by the workflow round-trip tests. Prints flat on its largest face with no supports.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [design.py](./design.py) — parametric Build123d source (all dimensions in mm)
- [photos/](./photos/) — reference pictures
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 60.0 x 25.0 x 20.0
- Validation: `printable: true`, watertight, Z=0 grounded (checked by `test_openscad_full_round_trip`)

## AI Provenance
- Designed with: workflow test fixture (hand-authored, no AI generation)
- Date: 2026-12-06

## References
- Fixture-local only: [photos/reference_bracket.png](./photos/reference_bracket.png)
