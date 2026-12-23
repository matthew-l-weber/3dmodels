#!/usr/bin/env python3
"""Validate STL meshes for watertightness, manifoldness, and Ender 3 v2 printability."""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path
from typing import Any


def load_printer_profile(profile_path: str | None) -> dict[str, float]:
    """Load printer limits from an env file or return Ender 3 v2 defaults."""
    defaults = {
        "max_x": 220.0,
        "max_y": 220.0,
        "max_z": 250.0,
        "z_safety_margin_mm": 50.0,
        "nozzle_mm": 0.4,
        "min_wall_mm": 1.2,
        "max_overhang_deg": 45.0,
    }
    if not profile_path or not Path(profile_path).is_file():
        return defaults

    mapping = {
        "BUILD_VOLUME_X": "max_x",
        "BUILD_VOLUME_Y": "max_y",
        "BUILD_VOLUME_Z": "max_z",
        "Z_SAFETY_MARGIN_MM": "z_safety_margin_mm",
        "NOZZLE_DIAMETER": "nozzle_mm",
        "MIN_WALL_MM": "min_wall_mm",
        "MAX_OVERHANG_DEG": "max_overhang_deg",
    }
    for raw_line in Path(profile_path).read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key in mapping:
            try:
                defaults[mapping[key]] = float(val)
            except ValueError:
                pass
    return defaults


def check_manifold3d(vertices: Any, faces: Any) -> tuple[bool | None, str]:
    """Check strict manifoldness via manifold3d if available."""
    try:
        import manifold3d
        import numpy as np
    except ImportError:
        return None, "manifold3d not installed"

    try:
        verts_f32 = np.ascontiguousarray(vertices, dtype=np.float32)
        faces_u32 = np.ascontiguousarray(faces, dtype=np.uint32)
        try:
            m_mesh = manifold3d.Mesh(vert_properties=verts_f32, tri_verts=faces_u32)
        except TypeError:
            m_mesh = manifold3d.Mesh(vert_pos=verts_f32, tri_verts=faces_u32)
        # manifold3d raises or exposes status depending on version; build Manifold to verify
        if hasattr(m_mesh, "status"):
            status = m_mesh.status()
            if status != manifold3d.Error.NoError:
                return False, f"manifold3d status: {status}"
        manifold_obj = manifold3d.Manifold(m_mesh)
        if hasattr(manifold_obj, "status"):
            status = manifold_obj.status()
            ok = status == manifold3d.Error.NoError
            return ok, f"manifold3d status: {status}"
        return True, "NoError"
    except Exception as exc:
        return False, f"manifold3d error: {exc}"


def _convex_hull_2d(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Compute 2D convex hull (CCW) via Andrew's monotone chain (no scipy needed)."""
    pts = sorted(set((round(x, 4), round(y, 4)) for x, y in points))
    if len(pts) <= 2:
        return pts

    def cross(o: tuple[float, float], a: tuple[float, float], b: tuple[float, float]) -> float:
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower: list[tuple[float, float]] = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0.0:
            lower.pop()
        lower.append(p)
    upper: list[tuple[float, float]] = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0.0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def _point_in_convex_poly_2d(
    px: float,
    py: float,
    hull: list[tuple[float, float]],
    tol: float = 1e-6,
) -> bool:
    """Return True if (px, py) lies inside or on the CCW convex polygon hull."""
    if len(hull) < 3:
        return False
    n = len(hull)
    for i in range(n):
        ax, ay = hull[i]
        bx, by = hull[(i + 1) % n]
        if (bx - ax) * (py - ay) - (by - ay) * (px - ax) < -tol:
            return False
    return True


def compute_bed_stability(mesh: Any) -> dict[str, Any]:
    """Compute Z-min contact area and whether XY center of mass sits over the footprint."""
    import numpy as np

    min_z = float(mesh.bounds[0][2])
    normals = mesh.face_normals
    areas = mesh.area_faces
    centers = mesh.triangles_center

    on_bed = (centers[:, 2] <= min_z + 0.05) & (normals[:, 2] < -0.9)
    bed_area = float(np.sum(areas[on_bed]))
    com = mesh.center_mass if mesh.is_watertight else mesh.centroid
    com_xy = (float(com[0]), float(com[1]))

    bed_verts_idx = np.unique(mesh.faces[on_bed].ravel()) if np.any(on_bed) else np.array([], dtype=int)
    com_inside = False
    if bed_verts_idx.size >= 3:
        bed_pts = [(float(mesh.vertices[i, 0]), float(mesh.vertices[i, 1])) for i in bed_verts_idx]
        hull = _convex_hull_2d(bed_pts)
        com_inside = _point_in_convex_poly_2d(com_xy[0], com_xy[1], hull)

    return {
        "bed_contact_area_mm2": round(bed_area, 2),
        "center_of_mass_mm": [round(float(com[0]), 2), round(float(com[1]), 2), round(float(com[2]), 2)],
        "com_over_bed_footprint": bool(com_inside),
    }


def compute_overhang_stats(mesh: Any, max_overhang_deg: float) -> tuple[float, list[float] | None]:
    """Return (overhang_area_fraction, [min_z, max_z] of steep overhang faces or None)."""
    import numpy as np

    min_z = float(mesh.bounds[0][2])
    normals = mesh.face_normals
    areas = mesh.area_faces
    centers = mesh.triangles_center

    # Exclude faces resting on the build plate (within 0.05 mm of min_z and pointing down)
    on_bed = (centers[:, 2] <= min_z + 0.05) & (normals[:, 2] < -0.9)
    non_bed_area = float(np.sum(areas[~on_bed]))
    if non_bed_area <= 1e-9:
        return 0.0, None

    nz = normals[:, 2]
    threshold_nz = -math.cos(math.radians(90.0 - max_overhang_deg))
    steep_overhang = (~on_bed) & (nz < threshold_nz)
    ratio = float(np.sum(areas[steep_overhang]) / non_bed_area)
    if np.any(steep_overhang):
        oz = centers[steep_overhang, 2]
        z_range = [round(float(oz.min()), 2), round(float(oz.max()), 2)]
    else:
        z_range = None
    return ratio, z_range


def validate_stl(
    stl_path: Path,
    profile: dict[str, float],
    allow_multi_part: bool = False,
    supports_expected: bool = False,
) -> dict[str, Any]:
    """Run geometry, manifold, and printability checks on an STL file."""
    import trimesh

    loaded = trimesh.load(str(stl_path), force="mesh")
    if isinstance(loaded, trimesh.Scene):
        meshes = [g for g in loaded.geometry.values() if isinstance(g, trimesh.Trimesh)]
        if not meshes:
            raise ValueError("STL scene contains no triangle meshes")
        mesh = trimesh.util.concatenate(meshes)
    else:
        mesh = loaded

    if not isinstance(mesh, trimesh.Trimesh) or len(mesh.faces) == 0:
        raise ValueError("STL contains no faces")

    bounds_min = [round(float(x), 3) for x in mesh.bounds[0]]
    bounds_max = [round(float(x), 3) for x in mesh.bounds[1]]
    extents = [round(float(x), 3) for x in mesh.extents]

    components = mesh.split(only_watertight=False)
    manifold_ok, manifold_msg = check_manifold3d(mesh.vertices, mesh.faces)
    overhang_ratio, overhang_z_range = compute_overhang_stats(mesh, profile["max_overhang_deg"])
    stability = compute_bed_stability(mesh)

    volume_mm3 = float(mesh.volume) if mesh.is_watertight else 0.0
    volume_cm3 = volume_mm3 / 1000.0
    est_pla_grams = volume_cm3 * 1.24

    effective_max_z = profile["max_z"] - profile["z_safety_margin_mm"]
    fits_volume = (
        extents[0] <= profile["max_x"]
        and extents[1] <= profile["max_y"]
        and extents[2] <= effective_max_z
    )
    min_z = bounds_min[2]
    grounded = abs(min_z) <= 0.05

    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    if not mesh.is_watertight:
        errors.append("Mesh is NOT watertight (open boundary edges or holes).")
    if not mesh.is_winding_consistent:
        errors.append("Mesh has inconsistent face winding / normals.")
    if mesh.is_watertight and volume_mm3 <= 0.0:
        errors.append(f"Mesh volume is non-positive ({volume_mm3:.3f} mm^3); normals may be inverted.")
    if manifold_ok is False:
        errors.append(f"Manifold check failed: {manifold_msg}")
    if not fits_volume:
        margin_note = (
            f" (Z max {profile['max_z']} - {profile['z_safety_margin_mm']} mm safety margin)"
            if profile["z_safety_margin_mm"] > 0
            else ""
        )
        errors.append(
            f"Extents {extents} mm exceed usable build volume "
            f"[{profile['max_x']}, {profile['max_y']}, {effective_max_z}] mm{margin_note}."
        )
    if len(components) > 1 and not allow_multi_part:
        warnings.append(
            f"Mesh has {len(components)} disconnected components; verify no floating geometry."
        )
    if not grounded:
        warnings.append(
            f"Lowest Z is {min_z:.3f} mm (expected ~0.0 mm on build plate; slicer may drop/clip)."
        )
    if min(extents) < profile["min_wall_mm"]:
        warnings.append(
            f"Smallest bounding extent ({min(extents):.3f} mm) is below recommended "
            f"min wall ({profile['min_wall_mm']:.2f} mm)."
        )
    if overhang_ratio > 0.05:
        z_note = (
            f" (Z {overhang_z_range[0]:.1f}..{overhang_z_range[1]:.1f} mm)"
            if overhang_z_range is not None
            else ""
        )
        if supports_expected:
            info.append(
                f"{overhang_ratio * 100:.1f}% of non-bed surface exceeds "
                f"{profile['max_overhang_deg']:.0f} deg overhang{z_note}; supports expected."
            )
        else:
            warnings.append(
                f"{overhang_ratio * 100:.1f}% of non-bed surface exceeds "
                f"{profile['max_overhang_deg']:.0f} deg overhang{z_note}; supports or reorientation may be needed."
            )
    if grounded and stability["bed_contact_area_mm2"] < 25.0:
        warnings.append(
            f"Small bed contact area ({stability['bed_contact_area_mm2']:.1f} mm^2); "
            "consider a slicer brim or built-in mouse ears for adhesion."
        )
    if grounded and stability["bed_contact_area_mm2"] > 0.0 and not stability["com_over_bed_footprint"]:
        warnings.append(
            "XY center of mass falls outside the bed-contact footprint; "
            "part may tip over during printing or standing display."
        )

    return {
        "file": str(stl_path),
        "printable": len(errors) == 0,
        "triangles": int(len(mesh.faces)),
        "vertices": int(len(mesh.vertices)),
        "components": int(len(components)),
        "is_watertight": bool(mesh.is_watertight),
        "is_winding_consistent": bool(mesh.is_winding_consistent),
        "is_volume": bool(mesh.is_volume),
        "euler_number": int(mesh.euler_number),
        "manifold_ok": manifold_ok,
        "manifold_detail": manifold_msg,
        "bounds_min_mm": bounds_min,
        "bounds_max_mm": bounds_max,
        "extents_mm": extents,
        "effective_max_z_mm": effective_max_z,
        "fits_build_volume": fits_volume,
        "grounded_z0": grounded,
        "volume_cm3": round(volume_cm3, 3),
        "est_solid_pla_g": round(est_pla_grams, 2),
        "overhang_area_pct": round(overhang_ratio * 100.0, 2),
        "overhang_z_range_mm": overhang_z_range,
        "bed_contact_area_mm2": stability["bed_contact_area_mm2"],
        "center_of_mass_mm": stability["center_of_mass_mm"],
        "com_over_bed_footprint": stability["com_over_bed_footprint"],
        "supports_expected": bool(supports_expected),
        "errors": errors,
        "warnings": warnings,
        "info": info,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an STL file for 3D printing.")
    parser.add_argument("stl", type=Path, help="Path to STL file")
    parser.add_argument(
        "--profile",
        default=os.environ.get("PRINTER_PROFILE"),
        help="Path to printer profile .env file",
    )
    parser.add_argument(
        "--allow-multi-part",
        action="store_true",
        help="Suppress warning for multiple disconnected components",
    )
    parser.add_argument(
        "--supports-expected",
        action="store_true",
        help="Report >45 deg overhangs as informational (for organic figurines / supported prints)",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    args = parser.parse_args()

    if not args.stl.is_file():
        print(f"ERROR: STL file not found: {args.stl}", file=sys.stderr)
        return 2

    profile = load_printer_profile(args.profile)
    try:
        report = validate_stl(
            args.stl,
            profile,
            allow_multi_part=args.allow_multi_part,
            supports_expected=args.supports_expected,
        )
    except Exception as exc:
        print(f"ERROR: Failed to validate {args.stl}: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        status = "PASS" if report["printable"] else "FAIL"
        print(f"[{status}] {report['file']}")
        print(
            f"  Extents (mm): {report['extents_mm'][0]} x {report['extents_mm'][1]} x {report['extents_mm'][2]} "
            f"(Z min={report['bounds_min_mm'][2]} max={report['bounds_max_mm'][2]})"
        )
        print(
            f"  Mesh: {report['triangles']} tris, {report['components']} component(s), "
            f"watertight={report['is_watertight']}, winding={report['is_winding_consistent']}, "
            f"manifold={report['manifold_ok']} ({report['manifold_detail']})"
        )
        print(
            f"  Volume: {report['volume_cm3']} cm^3 (~{report['est_solid_pla_g']} g solid PLA), "
            f"Overhangs>{profile['max_overhang_deg']:.0f}deg: {report['overhang_area_pct']}%"
        )
        print(
            f"  Bed contact: {report['bed_contact_area_mm2']} mm^2, "
            f"COM over footprint: {report['com_over_bed_footprint']} "
            f"(COM={report['center_of_mass_mm']} mm)"
        )
        for err in report["errors"]:
            print(f"  ERROR: {err}")
        for warn in report["warnings"]:
            print(f"  WARN:  {warn}")
        for msg in report["info"]:
            print(f"  INFO:  {msg}")

    return 0 if report["printable"] else 1


if __name__ == "__main__":
    sys.exit(main())
