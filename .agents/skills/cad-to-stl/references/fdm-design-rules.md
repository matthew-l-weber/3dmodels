# FDM Design & Tolerance Reference (Ender 3 v2)

## 1. Clearances & Fit Guidelines (`0.4 mm` Nozzle)
- **Loose / free-sliding fit**: `+0.40 mm` total clearance (`+0.20 mm` per side)
- **Slip / removable lid fit**: `+0.25 to +0.30 mm` clearance
- **Snug / press fit (PLA/PETG)**: `+0.10 to +0.15 mm` clearance
- **M3 clearance hole**: `3.4 mm` diameter (`3.2 mm` tight, `3.0 mm` self-tap into plastic)
- **M4 clearance hole**: `4.5 mm` diameter (`4.0 mm` self-tap)
- **M5 clearance hole**: `5.5 mm` diameter

## 2. Wall Thickness & Structural Rules
- **Minimum structural wall**: `>= 1.2 mm` (3 perimeters at `0.4 mm` line width) or `1.6 mm` (4 perimeters) for outdoor/load-bearing parts.
- **Minimum embossed/debossed detail**: `>= 0.8 mm` width, `>= 0.6 mm` depth/height.
- **Horizontal holes**: Avoid sagging tops on holes `> 6 mm` by using a **teardrop profile** (45 deg apex) or flat-topped bridge slot.
- **Elephant-foot compensation**: Add a `0.4 mm x 45 deg` bottom chamfer on mating bases so first-layer squish does not bind tight fits.

## 3. Brim / Mouse Ears & Breakaway Scaffolds (Slicer vs. Built-In CAD)
- **Prefer the slicer first** for standard parts:
  - **Brim**: Cura / PrusaSlicer / SimplyPrint generate a clean single-layer brim tuned to your exact bed/nozzle and peel-off gap (`0.10–0.20 mm`).
  - **Supports / scaffolds**: Organic/tree supports touching the build plate leave cleaner undersides than hand-modeled blocks because the slicer calibrates the Z-top air gap (`0.15–0.25 mm`).
- **When to build them into parametric CAD instead**:
  - Add **built-in mouse ears / peel-away brim** when corners lift repeatedly, bed contact is small (`< 25 mm^2`), or you want the STL to print reliably without remembering slicer toggles:
    - Disc height: `0.20–0.40 mm` (1–2 layers at `0.2 mm` layer height), radius `6–10 mm` at sharp corners or narrow feet.
    - Connect with a thin `0.8–1.2 mm` wide tab OR keep a `0.15 mm` tear notch so it snaps off cleanly with flush cutters.
  - Add **built-in breakaway scaffolds** when a delicate overhang/tab needs identical repeatable support across batches, or the slicer misses a small spot:
    - Support fin width: `0.8–1.2 mm` (2–3 perimeters), spaced every `4–8 mm` along a bridge.
    - **Vertical breakaway gap**: leave `0.20 mm` (1 layer) between the top of the scaffold and the underside of the part (`0.25 mm` for PETG, which bonds more aggressively).
    - Optional: expose `include_brim = false;` / `include_supports = false;` as top-level parameters so the clean geometry remains separate from sacrificial print aids.

## 4. Material Guidance (Including Beekeeping / Outdoor Parts)
- **PLA**: Great for indoor jigs, test coupons, and quick fit checks; softens above ~55 C (avoid direct summer sun / dark hives).
- **PETG**: Preferred for outdoor & beehive hardware (UV/heat resistance up to ~75-80 C, food-safe options, slight flex for clips). Add `+0.05 mm` extra clearance vs. PLA.
- **TPU (95A)**: Ideal for compliant baffles, gaskets, or vibration-damping fins; keep bridges short, print slowly, and avoid thin cantilevered fingers `< 1.2 mm`.

## 5. OpenSCAD Boolean Hygiene
Always overshoot subtraction solids on both ends so coplanar faces never create non-manifold skins:
```openscad
eps = 0.05;
difference() {
    cube([20, 20, 5]);
    translate([10, 10, -eps])
        cylinder(d = 4.5, h = 5 + 2 * eps, $fn = 48);
}
```

## 6. Modifying Existing STLs Safely
1. Validate first: `make verify STL=existing.stl`
2. If non-manifold, clean/repair in Python before boolean ops:
   ```python
   import trimesh
   mesh = trimesh.load("existing.stl", force="mesh")
   trimesh.repair.fill_holes(mesh)
   trimesh.repair.fix_normals(mesh)
   mesh.export("existing_clean.stl")
   ```
3. Perform boolean additions/cuts in `OpenSCAD` (`import("existing_clean.stl", convexity=10);`) or `manifold3d`, then re-run `make verify` and `make render`.

## 7. Optional MCP Integration
If using an external MCP client (Claude Desktop, Cursor, or Antigravity `mcp_config.json`), you can pair this devcontainer with:
- `build123d-mcp` (`uv tool run --python 3.11 build123d-mcp`) for interactive B-rep sessions.
- `OpenSCAD-MCP-Server` (`openscad` + `xvfb` already installed in this container).
The `Makefile` + `scripts/` workflow works standalone without requiring any MCP server.
