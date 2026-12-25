#!/usr/bin/env python3
"""Repair-wrap for Thingiverse #34688 (Pair of wall hooks by billmi).

Reads the untouched original STL from ``reference/`` and writes print-ready,
watertight, Z=0-grounded STL files into ``build/``:

  1. build/wall-hooks.stl        - Repaired pair in as-authored layout, positive octant
  2. build/wall-hook-single.stl  - One repaired hook, for test prints

Repair: each hook's arm walls meet the base-top surround along a rectangular
rim (the arm footprint, ``12.7 x 16.669 mm`` at ``Z = 6.35 mm``), but the two
shells were exported unstitched with *different* rim subdivisions, so every
rim edge is single-use (open boundary). The script stitches the seam by
splitting rim triangles at the shared T-junction vertices. Splits are
coplanar with their parent triangles, so the exterior surface is unchanged:
no faces added or removed geometrically, only subdivided. Each hook is
asserted watertight, winding-consistent, and manifold3d-clean after stitching.
"""

from __future__ import annotations

from pathlib import Path

import manifold3d
import numpy as np
import trimesh

MODEL_DIR = Path(__file__).resolve().parent
REF_DIR = MODEL_DIR / "reference"
BUILD_DIR = MODEL_DIR / "build"

ORIG_STL = REF_DIR / "original-wall-hook.stl"

# The pair STL holds exactly two hook components.
EXPECTED_PARTS = 2
# Rim vertices must be coplanar this tight to qualify as a planar seam.
SEAM_PLANE_TOL = 1e-6
# Rim vertices must sit on the seam bounding-rect perimeter this tight.
RIM_PERIMETER_TOL = 1e-4
# Stitching must preserve surface area and volume this tight (relative).
GEOMETRY_REL_TOL = 1e-6


def load_trimesh(path: Path) -> trimesh.Trimesh:
    loaded = trimesh.load(str(path), force="mesh")
    if isinstance(loaded, trimesh.Scene):
        loaded = trimesh.util.concatenate(list(loaded.geometry.values()))
    if not isinstance(loaded, trimesh.Trimesh):
        raise ValueError(f"Expected Trimesh from {path}")
    return loaded


def trimesh_to_manifold(mesh: trimesh.Trimesh) -> manifold3d.Manifold:
    verts = np.ascontiguousarray(mesh.vertices, dtype=np.float32)
    faces = np.ascontiguousarray(mesh.faces, dtype=np.uint32)
    try:
        m_mesh = manifold3d.Mesh(vert_properties=verts, tri_verts=faces)
    except TypeError:
        m_mesh = manifold3d.Mesh(vert_pos=verts, tri_verts=faces)
    obj = manifold3d.Manifold(m_mesh)
    if obj.status() != manifold3d.Error.NoError:
        raise RuntimeError(f"manifold3d conversion failed: {obj.status()}")
    return obj


def seam_rim_sides(mesh: trimesh.Trimesh) -> tuple[list[np.ndarray], float]:
    """Group open-seam rim vertices by rect side; return (side_point_lists, z_seam).

    Each side list holds vertex indices sorted along the side, corners included.
    """
    groups = trimesh.grouping.group_rows(mesh.edges_sorted, require_count=1)
    bnd = mesh.edges_sorted[groups]
    if len(bnd) == 0:
        raise ValueError("Mesh has no open seam to stitch")
    rim_idx = np.unique(bnd.ravel())
    rim_pts = mesh.vertices[rim_idx]
    if float(np.ptp(rim_pts[:, 2])) > SEAM_PLANE_TOL:
        raise ValueError("Seam rim not planar")
    z_seam = float(rim_pts[:, 2].mean())

    xy = rim_pts[:, :2]
    x0, y0 = xy.min(axis=0)
    x1, y1 = xy.max(axis=0)
    tol = RIM_PERIMETER_TOL
    # (axis, fixed_value, side_name); axis 0 = x varies along side.
    sides = [(0, y0, "bottom"), (0, y1, "top"), (1, x0, "left"), (1, x1, "right")]
    side_points: list[np.ndarray] = []
    for axis, fixed, _name in sides:
        on_side = np.isclose(xy[:, 1 - axis], fixed, atol=tol)
        pts = rim_idx[on_side]
        pts = pts[np.argsort(mesh.vertices[pts][:, axis], kind="stable")]
        side_points.append(pts)
    covered = np.unique(np.concatenate(side_points))
    if len(covered) != len(rim_idx):
        raise ValueError("Rim vertices do not form a clean rectangle")
    return side_points, z_seam


def stitch_seam(mesh: trimesh.Trimesh) -> tuple[trimesh.Trimesh, dict]:
    """Split rim triangles at shared T-junction vertices so both shells share edges."""
    side_points, z_seam = seam_rim_sides(mesh)
    verts = np.asarray(mesh.vertices)

    def side_lookup(axis: int, ordered: np.ndarray) -> dict[int, float]:
        return {int(v): float(verts[v][axis]) for v in ordered}

    lookups = [side_lookup(0, side_points[0]), side_lookup(0, side_points[1]),
               side_lookup(1, side_points[2]), side_lookup(1, side_points[3])]

    def split_edge_at(a: int, b: int) -> list[int] | None:
        """Intermediate rim vertices strictly between a and b along one side."""
        for lookup in lookups:
            if a in lookup and b in lookup:
                lo, hi = sorted((lookup[a], lookup[b]))
                mids = [v for v, t in lookup.items() if lo + 1e-9 < t < hi - 1e-9]
                mids.sort(key=lambda v: lookup[v], reverse=lookup[a] > lookup[b])
                return mids
        return None

    faces = np.asarray(mesh.faces)
    new_faces: list[list[int]] = []
    splits = 0
    for tri in faces:
        a, b, c = (int(tri[0]), int(tri[1]), int(tri[2]))
        done = False
        for u, v, w in ((a, b, c), (b, c, a), (c, a, b)):
            mids = split_edge_at(u, v)
            if mids:
                chain = [u, *mids, v]
                for p, q in zip(chain[:-1], chain[1:]):
                    new_faces.append([p, q, w])
                splits += 1
                done = True
                break
        if not done:
            new_faces.append([a, b, c])

    stitched = trimesh.Trimesh(vertices=verts, faces=np.array(new_faces), process=False)
    info = {"z_seam": round(z_seam, 4), "splits": splits,
            "tris": f"{len(faces)}->{len(new_faces)}"}
    return stitched, info


def repair_hook(hook: trimesh.Trimesh, label: str) -> tuple[trimesh.Trimesh, dict]:
    if hook.is_watertight:
        raise ValueError(f"{label}: expected the known open seam, mesh is already closed")
    area_before = float(hook.area)
    vol_before = float(hook.volume)
    stitched, info = stitch_seam(hook)
    if not stitched.is_watertight:
        raise RuntimeError(f"{label}: still not watertight after stitching")
    if not stitched.is_winding_consistent:
        raise RuntimeError(f"{label}: inconsistent winding after stitching")
    # Fidelity: same vertices, splits conserve area and volume.
    if not np.array_equal(np.asarray(stitched.vertices), np.asarray(hook.vertices)):
        raise RuntimeError(f"{label}: vertices changed during stitching")
    if abs(float(stitched.area) - area_before) / area_before > GEOMETRY_REL_TOL:
        raise RuntimeError(f"{label}: surface area changed during stitching")
    if abs(float(stitched.volume) - vol_before) / abs(vol_before) > GEOMETRY_REL_TOL:
        raise RuntimeError(f"{label}: volume changed during stitching")
    trimesh_to_manifold(stitched)  # raises unless manifold3d-clean
    info["volume_mm3"] = round(float(stitched.volume), 1)
    print(f"  {label}: stitched seam at z={info['z_seam']} "
          f"({info['splits']} rim splits, {info['tris']} tris, {info['volume_mm3']} mm^3)")
    return stitched, info


def ground_to_origin(mesh: trimesh.Trimesh) -> trimesh.Trimesh:
    out = mesh.copy()
    out.apply_translation(-out.bounds[0])
    return out


def main() -> None:
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Loading {ORIG_STL} ...")
    raw = load_trimesh(ORIG_STL)
    parts = raw.split(only_watertight=False)
    if len(parts) != EXPECTED_PARTS:
        raise ValueError(f"Expected {EXPECTED_PARTS} hooks, got {len(parts)}")
    parts = sorted(parts, key=lambda p: (p.bounds[0][0], p.bounds[0][1]))

    repaired = [repair_hook(p, f"hook{i}") for i, p in enumerate(parts)]

    pair = ground_to_origin(trimesh.util.concatenate([r for r, _ in repaired]))
    single = ground_to_origin(repaired[0][0])

    for name, mesh in (("wall-hooks.stl", pair), ("wall-hook-single.stl", single)):
        out_path = BUILD_DIR / name
        mesh.export(str(out_path))
        print(f"Exported {out_path} "
              f"({mesh.extents[0]:.3f} x {mesh.extents[1]:.3f} x {mesh.extents[2]:.3f} mm, "
              f"{len(mesh.faces)} tris, watertight={mesh.is_watertight})")


if __name__ == "__main__":
    main()
