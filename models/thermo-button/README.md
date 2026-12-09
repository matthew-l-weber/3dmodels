# thermo-button

> Parametric rebuild of the loose `thermo-button.stl`: a 7.5 x 12.5 x 8 mm stepped thermostat button (base + paddle + raised pad). The original mesh is broken (open edges, 3 shells), so this is a clean-room interpretation from vertex-band analysis — test-fit required. Status: **ready** — built, validated, and visually verified.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [reference/original-thermo-button.stl](./reference/original-thermo-button.stl) — untouched (broken) original STL
- [reference/thermo-button-rev2.stl.gcode](./reference/thermo-button-rev2.stl.gcode) — surviving rev2 slice (STL gone)
- [photos/](./photos/) — render of the original STL used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 7.5 x 12.5 x 8.0
- Validation: PASS (`printable: true`, watertight, manifold, Z=0 grounded, 0.36 cm^3)

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Original at repo root: `thermo-button.stl` (FAILS validation: watertight=False, 3 components, 274 tris)
- `thermo-button-rev2.stl.gcode` (kept in `reference/`) proves a rev2 was sliced, but no rev2 STL survives
- Method: trimesh vertex z-band analysis in devcontainer (base/paddle/pad steps)
