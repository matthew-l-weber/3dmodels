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

## 3. Material Guidance (Including Beekeeping / Outdoor Parts)
- **PLA**: Great for indoor jigs, test coupons, and quick fit checks; softens above ~55 C (avoid direct summer sun / dark hives).
- **PETG**: Preferred for outdoor & beehive hardware (UV/heat resistance up to ~75-80 C, food-safe options, slight flex for clips). Add `+0.05 mm` extra clearance vs. PLA.
- **TPU (95A)**: Ideal for compliant baffles, gaskets, or vibration-damping fins; keep bridges short, print slowly, and avoid thin cantilevered fingers `< 1.2 mm`.

## 4. OpenSCAD Boolean Hygiene
Always overshoot subtraction solids on both ends so coplanar faces never create non-manifold skins:
```openscad
eps = 0.05;
difference() {
    cube([20, 20, 5]);
    translate([10, 10, -eps])
        cylinder(d = 4.5, h = 5 + 2 * eps, $fn = 48);
}
```

## 5. Modifying Existing STLs Safely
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

## 6. Optional MCP Integration
If using an external MCP client (Claude Desktop, Cursor, or Antigravity `mcp_config.json`), you can pair this devcontainer with:
- `build123d-mcp` (`uv tool run --python 3.11 build123d-mcp`) for interactive B-rep sessions.
- `OpenSCAD-MCP-Server` (`openscad` + `xvfb` already installed in this container).
The `Makefile` + `scripts/` workflow works standalone without requiring any MCP server.
