---
name: cad-to-stl
description: >-
  End-to-end parametric CAD and 3D printing workflow for turning reference photos,
  measured dimensions, or existing STL files into validated, print-ready STL/3MF/STEP
  models using Build123d, OpenSCAD, trimesh/manifold3d, and multi-angle visual verification.
  Use this skill whenever the user asks to design a 3D part, convert photos and dimensions
  into an STL, modify an existing STL, prototype beekeeping/mechanical parts, or prepare
  models for 3D printing.
---

# Photo & Dimensions to Print-Ready STL Workflow

Turn reference photos, measurements, and functional requirements into watertight, manifold, visually verified `.stl` (and `.step` / `.3mf`) files ready for slicing (SimplyPrint / PrusaSlicer / Cura on Creality Ender 3 v2).

## Tool Selection Guide

| Task | Preferred Tool | Why |
| :--- | :--- | :--- |
| New mechanical / functional part | **OpenSCAD** (`design.scad`, default) | Matches the user's hands-on workflow and existing repo `.scad` library; fast parametric CSG -> `.stl` + `.3mf`. |
| Complex fillets / STEP interchange | **Build123d** (`design.py`) | Exact B-rep kernel (OCCT) when clean 3D fillets/chamfers or `.step` output are needed. |
| Organic / sculpted figurine | **Python SDF + Marching Tetrahedra** (`design.py`) | Smooth-union implicit primitives + Taubin smoothing give organic clay-like transitions; note mesh-based `design.py` exports `.stl` only (no `.step`). Pair with an original turnaround concept image in `photos/`. |
| Modify a Tinkercad or existing `.stl` | **OpenSCAD `import()`** (or `trimesh` + `manifold3d`) | Boolean-cut holes, add tabs/brackets, or resize features around a Tinkercad export without touching raw triangles. |
| Tight mating interface / snap-fit | **Parametric Tolerance Coupon** | Generate a small 10-minute test block varying clearances before printing the full part. |

---

## Step 1: Scaffold & Intake (Photos + Dimensions)

1. Create a clean workspace under `models/<part-name>/`:
   ```bash
   make new NAME=<part-name>                 # defaults to CAD=openscad (or pass CAD=build123d)
   ```
2. Place reference images in `models/<part-name>/photos/` and inspect them carefully:
   - Identify a **scale reference** in the photo (ruler, calipers, grid mat, coin, or known hardware such as M3/M4 screw or standard Langstroth/Apidea frame thickness).
   - Watch for **perspective foreshortening**: prefer orthogonal views (top-down, side-on) for estimating unmeasured ratios; always trust explicit caliper measurements over pixel ratios.
   - Ask concise clarifying questions if critical mating dimensions, wall thicknesses, or material (PLA vs. PETG vs. TPU) are missing.
3. Record all dimensions, clearances, and print constraints in `models/<part-name>/specs.md` before writing CAD code.
4. Start `models/<part-name>/README.md` (created by the scaffold): one-paragraph overview, markdown links to `specs.md`, the CAD source, `photos/`, and expected `build/` outputs, plus a **References** list of every product page, datasheet, and local STL/photo used for dimensions (each with author, source URL, and verbatim license).

For FDM clearances, wall rules, overhang tricks, and outdoor/beekeeping material tips, read [fdm-design-rules.md](./references/fdm-design-rules.md).

---

## Step 2: Author Parametric CAD Code

Keep all key dimensions as named top-level parameters in millimeters (`mm`):
- **Build123d (`design.py`)**:
  - Align the bottom face cleanly to `Z = 0` (`Align.MIN` on Z).
  - Export both `.stl` and `.step` into `models/<part-name>/build/`.
- **OpenSCAD (`design.scad`)**:
  - Use `$fn = 64;` (or `96` for precision curves) and an epsilon (`eps = 0.05;`) on every `difference()` cutout so faces never Z-fight.
  - Rest the printable base at `z = 0`.
- **Modifying Existing STLs**:
  - In OpenSCAD: `import("../../Existing.stl", convexity=10);` combined with `difference()` / `union()`.
  - First validate the input STL with `make verify STL=...` so non-manifold inputs are repaired before boolean operations.
  - Copy the untouched original to `models/<part-name>/reference/original-<part-name>.stl`, keep the bundle `README.txt`/`LICENSE.txt` in `reference/`, and cite author, source URL, and verbatim license in the model `README.md` (both full rebuilds and `import()` wraps).

---

## Step 3: Build, Validate & Render Loop

Run the integrated pipeline **inside the devcontainer** (directly if your shell is in the container, or via `devcontainer exec --workspace-folder . ...` when running from the host):
```bash
make cad FILE=models/<part-name>/design.py
# or
make scad FILE=models/<part-name>/design.scad
# from the host:
devcontainer exec --workspace-folder . make scad FILE=models/<part-name>/design.scad
```

Sandbox boot/log/whitelist (host, repo root): if the container isn't running,
`HOST_UID="$(id -u)" HOST_GID="$(id -g)" devcontainer up --workspace-folder .`
(first ever run: `bash .devcontainer/host-init.sh` first). If a step fails on
network access, find the block with
`grep '"decision":"DENY"' ~/agent-stack/logs/egress.jsonl | tail` (or
`tail -f` the same file to watch live) and allow the host via
`AGENT_ALLOW_HOSTS="...,new.host" devcontainer up ...` or the `ALLOW_HOSTS`
default in `.devcontainer/docker-compose.yml`. Full agent runbook:
`.devcontainer/README.md`.

This executes four gates automatically:
1. **Compile / Export** (`build/<part-name>.stl`, plus `.step` or `.3mf`).
2. **Geometric Validation** (`scripts/stl_validate.py`):
   - Confirms `is_watertight == True`, consistent normals, `manifold3d` `NoError`, positive volume.
   - Checks bounding box fits Ender 3 v2 (`220 x 220 x 200 mm` usable, i.e., `250 mm` hardware Z minus `50 mm` safety margin) and checks `Z = 0` grounding.
   - Reports disconnected component count (catches accidental floating parts), `%` overhang > 45 deg (with Z range), `Z = 0` bed contact area (`mm^2`), and whether XY center of mass sits inside the bed footprint.
   - For intentional organic/supported figurines, pass `--supports-expected` to report overhangs as `INFO` rather than warnings.
3. **Multi-Angle Render & Reference Comparison** (`scripts/render_views.py`):
   - Produces `renders/<part-name>_{isometric,top,front,right}.png`, a labeled 2x2 contact sheet `renders/<part-name>_sheet.png`, and—whenever `photos/` contains a reference image—a side-by-side `renders/<part-name>_compare.png` pairing the original photo with the rendered views (pass `--no-compare` to opt out).
   - For figurines or asymmetric parts, pass `--views 6` (adds `back` and `left` in a 3x2 sheet) and `--backend pyrender` for smooth studio-lit shading over organic contours.
4. **General-Dimensions Render** (`scripts/render_dimensions.py`, mandatory for every ready model; run automatically by `make cad` / `make scad`, or standalone via `make dimensions MODEL=models/<part-name>`):
   - Produces **`renders/dimensions.png`**: a single orthographic shaded sheet with overall dimensions in mm (and inches), not a full view gallery.
   - Default automatic mode reads `build/*.stl` and annotates X/Y/Z bounding extents plus a summary table. For multi-part assemblies, mating interfaces, or key feature callouts, add a curated `dimensions.json` in the model directory (see `models/dryer-lint-vacuum-attachment/dimensions.json`): define `panels` with `parts` (`file`, `translate`, `rotY`/`rotX`/`rotZ`), `section` (z-plane cross-section), `projection` (`XZ`/`YZ`/`XY`), `cell`/`grid`, `dimensions` (`linear`/`angle` with `p1`/`p2`/`offset`/`label`/`rotation`), `notes`, `xlim`/`ylim`, and an optional `table`.
   - All dimensions must be read from the exported STLs / `specs.md`; never hand-draw numbers.

---

## Step 4: Visual Self-Critique (Mandatory)

Use `read_file` to open `models/<part-name>/renders/<part-name>_compare.png` (or `_sheet.png` if `--no-compare` was used, plus individual view PNGs if fine detail needs checking) **and `renders/dimensions.png`**. Verify every item:
1. **No floating or detached geometry** (`components == 1` unless intentionally multi-part); in curated assembly panels, check that mating parts line up cleanly (bboxes are often centered on the whole part, so an off-center interface needs a `translate` in `dimensions.json`).
2. **Feature alignment**: screw holes, slots, grooves, and tabs align with `specs.md` and reference photos.
3. **Printability**: flat bed face on `Z = 0`, no thin walls `< 1.2 mm`, no unsupported steep overhangs or bridging traps.
4. **No boolean artifacts**: clean through-holes with zero thin skins / Z-fighting.
5. **Dimensions sheet**: overall sizes and feature callouts match `specs.md`; labels do not overlap geometry or clip at panel edges.

If anything looks wrong or ambiguous, edit the parametric script, re-run `make cad` / `make scad`, and visually re-inspect the new sheet until all checks pass.

---

## Step 5: Print Handoff

Once validation and visual review pass, summarize for the user:
- Exact output paths (`.stl` for SimplyPrint / Cura / PrusaSlicer, plus `.step`/`.3mf`).
- Verified bounding dimensions (`X x Y x Z mm`) and component/watertight status.
- Recommended Ender 3 v2 slicer settings (orientation, layer height, wall count, infill, supports yes/no, material).
- Whether a small tolerance test coupon should be printed first.
- Finalize `models/<part-name>/README.md`: verified bounding dimensions, a link/embed of `renders/dimensions.png`, output file links, recommended slicer settings, an **AI provenance** line (assistant/model identity + date), and the full **References** list. Never ship a model without a completed README or `renders/dimensions.png`.
