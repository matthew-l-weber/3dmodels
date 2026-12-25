# weber-contact-spray

> Faithful import wrap of `output.stl`: a 242.118 x 77.553 x 5 mm contact/nameplate stencil with cut-out Weber lettering. Status: **experimental** — geometry preserved exactly, but the source mesh is non-manifold and the plate exceeds the 220 mm bed at scale 1 (use `-D print_scale=0.9`). See owner flags in specs before printing.

## Files
- [specs.md](./specs.md) — measured dimensions, tolerances, material, print orientation, owner flags
- [design.scad](./design.scad) — OpenSCAD `import()` wrap with `print_scale` parameter
- [reference/original-weber-contact-spray.stl](./reference/original-weber-contact-spray.stl) — untouched original (`output.stl` as found in `eval/`)
- [photos/output.png](./photos/output.png) — render of the original plate (moved in with the STL)
- [renders/](./renders/) — multi-angle previews, contact sheet, and comparison vs original render
- [build/](./build/) — exported `.stl` / `.3mf` (passthrough wrap; see Verified Results)

## Verified Results
- Bounding dimensions (X x Y x Z mm): 242.118 x 77.553 x 5.0 at `print_scale=1` (217.9 x 69.8 x 4.5 at 0.9)
- Validation: FAIL as inherited from the source mesh (NOT watertight, manifold3d: Not manifold, 242.118 mm > 220 mm bed at scale 1; Z=0 grounded). CGAL boolean rebuild and trimesh hole-filling were both tested in-container and cannot repair the authored mesh — a parametric rebuild would be needed for a clean PASS
- Outputs: [build/design.stl](./build/design.stl), [build/design.3mf](./build/design.3mf)
- Sheet: [renders/design_compare.png](./renders/design_compare.png) (vs original render)

## AI Provenance
- Designed with: Muse Ember 1.1 Free (OpenCode)
- Date: 2026-12-25

## References
- Original: `output.stl` as found loose in `eval/` (author/tool unknown; Tinkercad-style export, 9602 tris, two-line cut-out Weber contact lettering) — License: unknown (no bundle README/LICENSE as found); verify rights before redistributing
- Method: trimesh component analysis (main plate + 5 watertight counter islands + degenerate slivers); OpenSCAD CGAL import test (refuses non-closed mesh)
