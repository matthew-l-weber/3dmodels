# wire-shelf-hook

> Parametric rebuild of the loose `Wire_Shelf_Hook.stl`: a double-catch wire-shelf hook (top wire clip + mid lug + big J-hook) in uniform 3 mm strap. Rebuilt as a flat-printing 2D-profile extrusion — the original stood ungrounded with 9.7% overhang. Status: **ready to print** — validated watertight/manifold and visually verified against the original.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation
- [design.scad](./design.scad) — parametric OpenSCAD source (all dimensions in mm)
- [reference/original-wire-shelf-hook.stl](./reference/original-wire-shelf-hook.stl) — untouched original STL this rebuild is measured from
- [photos/](./photos/) — render of the original STL used as reference
- [renders/](./renders/) — multi-angle previews and contact sheet
- [build/](./build/) — exported `.stl` / `.step` / `.3mf`

## Verified Results
- Bounding dimensions (X x Y x Z mm): 34.0 x 54.0 x 10.0 flat (outer edge 21 vs 22 in original)
- Validation: `printable: true`, watertight, manifold (manifold3d NoError), Z=0 grounded, 1 component, 0.0% overhang
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf)
- Sheet: [renders/design_sheet.png](./renders/design_sheet.png), [renders/design_compare.png](./renders/design_compare.png)
- Fidelity: +24% mass vs original (4.61 vs 3.72 cm^3 — reinforced bend/top bar); flat orientation fixes original ungrounded Z + 9.7% overhang

## AI Provenance
- Designed with: Muse Code powered by Meta Muse Spark
- Date: 2026-12-09

## References
- Original: `Wire_Shelf_Hook.stl` at repo root (35.0 x 10.0 x 54.0 mm, watertight, 1000 tris, 3.72 cm^3, Z min -13.0) — author unknown
- Method: trimesh 0.5 mm X-Z occupancy bitmap + ray spot probes in devcontainer (strap 3.0, bend R13/r10, clip mouth 4.5 x 10, lug 8 x 5.5)
- Cleanup rationale: reorient flat for support-free printing; original orientation ungrounded with 9.7% overhang
