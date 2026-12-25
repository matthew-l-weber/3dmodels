# weber-contact-spray — Engineering Specifications

## Reference Inputs
- **Original**: `output.stl` (242.118 x 77.553 x 5.0 mm, 9602 tris, 12 components = main plate + 5 watertight letter-counter islands + 6 degenerate 1-tri slivers; NOT watertight, manifold3d: Not manifold; see `reference/`)
- **Photos**: `photos/output.png` (render of the original stencil plate with cut-out Weber contact lettering)
- **Target Printer**: Creality Ender 3 v2 (220 x 220 x 250 mm; 200 mm usable max Z, 0.4 mm nozzle)
- **Material**: PETG or PLA (rigid spray stencil / contact plate)
- **Design**: Faithful import wrap at `print_scale=1`. A CGAL boolean reconstruction was tested and refuses the non-closed original (`The given mesh is not closed`), and trimesh hole-filling does not repair the main plate component — so the wrap passes the authored tessellation through unchanged. Clean parametric rebuild (plate + `text()`) remains future work if wanted.

## Measured / Adopted Dimensions (mm)
| Feature | Adopted (mm) | Tolerance / Clearance (mm) | Notes / Source |
| --- | --- | --- | --- |
| Overall (X x Y x Z) | 242.118 x 77.553 x 5.0 | +/- 0.3 | Trimesh bounds of original; grounded at Z=0, positive octant |
| Lettering | cut-out Weber contact text | as authored | Two-line stencil lettering (name + phone-style line); see `photos/output.png` |
| Letter-counter islands | 5 watertight solids | as authored | Disconnected solids inside glyph counters (see Owner Flags) |

## Owner Flags (confirm — carried over unverified from original)
- **242.118 mm wide exceeds the 220 mm bed at scale 1.** Use `-D print_scale=0.9` (217.9 x 69.8 x 4.5 mm) to fit the Ender 3 v2; size error in validation is expected at scale 1.
- **Original mesh is non-manifold / not watertight** (validator FAIL is inherited from the source STL, not introduced by the wrap). Test-slice in the slicer before printing.
- **Letter-counter islands are disconnected** inside the glyph counters (no stencil bridges in the authored mesh) — as a spray stencil they would be loose pieces unless bridged. Parametric rebuild with bridges is a deliberate future change, not done here.

## Printability & Design Constraints
- Orientation: flat, plate down at Z = 0.0 mm — no supports
- Minimum wall: 5.0 mm plate at scale 1 (scales with `print_scale`)

## Verification Checklist
- [ ] `stl_validate.py` passes — **expected FAIL at scale 1** (inherited non-manifold mesh + >220 mm width; see Owner Flags)
- [x] Multi-angle render sheet inspected against original render (`photos/output.png`)
- [ ] Slicer test-slice + island/bridge decision before production print
