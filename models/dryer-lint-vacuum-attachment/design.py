#!/usr/bin/env python3
"""Parametric remix of Printables #1576585 (Dryer Lint Vacuum Attachment).

Reads untouched original STLs from ``reference/`` and outputs print-ready,
watertight, Z=0-grounded STL files into ``build/``:

  1. build/elbow.stl            - Original curved elbow oriented flat at Z=0
  2. build/wand_split_base.stl  - Socket/lower half of extended straight wand
  3. build/wand_split_tip.stl   - Tip/upper half with flush male slip-fit spigot
  4. build/wand_45deg_base.stl  - Socket/lower half of 45 deg wand (male spigot on top)
  5. build/wand_45deg_tip.stl   - Upper half curving 45 deg toward +Y (~2 in from tip)

All parts stay under the 200 mm usable Z limit (250 mm hardware - 50 mm margin).
"""

from __future__ import annotations

import math
from pathlib import Path

import manifold3d
import numpy as np
import trimesh

# ---------------------------------------------------------------------------
# Parametric Dimensions (mm)
# ---------------------------------------------------------------------------
MODEL_DIR = Path(__file__).resolve().parent
REF_DIR = MODEL_DIR / "reference"
BUILD_DIR = MODEL_DIR / "build"

ORIG_WAND_STL = REF_DIR / "original-wand.stl"
ORIG_ELBOW_STL = REF_DIR / "original-elbow.stl"

# Original wand length = 266.70 mm (10.50 in), raw Z = [-133.35, +133.35]
# Raw z=+133.35 is the round vacuum-hose socket end (3 friction ribs inside).
# Raw z=-133.35 is the flat chamfered nozzle tip.
ORIG_Z_HALF = 133.35
SPLIT_Z_RAW = 0.0  # Midpoint in raw coords (straight flat wand section)

# Extended split wand: +3.00 in (76.20 mm) -> 13.50 in (342.90 mm) assembled
EXTENSION_TOTAL_MM = 76.20
EXT_BASE_MM = EXTENSION_TOTAL_MM / 2.0  # 38.10 mm added to base half
EXT_TIP_MM = EXTENSION_TOTAL_MM / 2.0   # 38.10 mm added to tip half

# Flush-exterior slip-fit joint (male spigot on top of wand_split_tip)
SPIGOT_LEN_MM = 25.0
SPIGOT_CLEARANCE_PER_SIDE_MM = 0.15  # 0.30 mm diametral slip fit
SPIGOT_WALL_MM = 1.40                # >= 1.20 mm min wall (3.5 perimeters @ 0.4 mm)
SPIGOT_CHAMFER_MM = 0.60             # outer lead-in chamfer on spigot nose
SOCKET_LEADIN_MM = 0.50              # subtle inner lead-in chamfer on base mouth
OVERLAP_MM = 0.50                    # solid boolean overlap to prevent coplanar faces

# Trim bottom of nozzle tip on wand_split_tip so first layer prints on a flat rim
# (original tip has a 1.35 mm rounded chamfer; 0.0 keeps original rim)
TIP_BED_TRIM_MM = 0.50

# 45-degree angled wand (split at midpoint, curves toward wide +Y side)
# Restores full original 266.70 mm (10.50 in) centerline length!
BEND_ANGLE_DEG = 45.0
BEND_DIST_FROM_TIP_MM = 50.80        # 2.00 in from virtual bend corner to tip
BEND_CENTER_RADIUS_MM = 30.0         # smooth curve (R_in ~22.4 mm, R_out ~37.6 mm)
BEND_ARC_STEPS = 40
ANGLED_TIP_CHAMFER_MM = 0.80
ANGLED_TOTAL_CENTERLINE_MM = 2.0 * ORIG_Z_HALF  # 266.70 mm (10.50 in)
ANGLED_ARC_LEN_MM = BEND_CENTER_RADIUS_MM * math.radians(BEND_ANGLE_DEG)
ANGLED_TANGENT_OFF_MM = BEND_CENTER_RADIUS_MM * math.tan(math.radians(BEND_ANGLE_DEG) / 2.0)
ANGLED_STRAIGHT_TIP_MM = BEND_DIST_FROM_TIP_MM - ANGLED_TANGENT_OFF_MM
ANGLED_BEND_Z_START_PRINT_MM = ANGLED_TOTAL_CENTERLINE_MM - ANGLED_ARC_LEN_MM - ANGLED_STRAIGHT_TIP_MM

# Original 3MF build transform rotation matrix (row-vector convention) for elbow
ELBOW_3MF_ROT = np.array(
    [
        [-0.707106662, 3.48455448e-07, -0.7071069],
        [3.48455448e-07, 1.0, 1.44335007e-07],
        [0.7071069, -1.44335007e-07, -0.707106662],
    ],
    dtype=np.float64,
)

# ---------------------------------------------------------------------------
# Mesh / Manifold Helpers
# ---------------------------------------------------------------------------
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


def manifold_to_trimesh(obj: manifold3d.Manifold) -> trimesh.Trimesh:
    m_mesh = obj.to_mesh()
    verts = np.asarray(m_mesh.vert_properties[:, :3], dtype=np.float64)
    faces = np.asarray(m_mesh.tri_verts, dtype=np.int64)
    tm = trimesh.Trimesh(vertices=verts, faces=faces, process=True)
    trimesh.repair.fix_normals(tm)
    return tm


def center_xy_ground_z(tm: trimesh.Trimesh) -> trimesh.Trimesh:
    bounds = tm.bounds
    cx = 0.5 * (bounds[0][0] + bounds[1][0])
    cy = 0.5 * (bounds[0][1] + bounds[1][1])
    cz = bounds[0][2]
    out = tm.copy()
    out.apply_translation([-cx, -cy, -cz])
    return out


def make_box(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> manifold3d.Manifold:
    cube = manifold3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0], center=False)
    return cube.translate([x0, y0, z0])


def clip_half_z(obj: manifold3d.Manifold, z_min: float, z_max: float) -> manifold3d.Manifold:
    return obj ^ make_box(-200.0, 200.0, -200.0, 200.0, z_min, z_max)


def signed_area_2d(pts: np.ndarray) -> float:
    x = pts[:, 0]
    y = pts[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def ensure_ccw(pts: np.ndarray) -> np.ndarray:
    pts = np.asarray(pts, dtype=np.float64)
    if len(pts) > 2 and np.linalg.norm(pts[0] - pts[-1]) < 1e-6:
        pts = pts[:-1]
    return pts if signed_area_2d(pts) > 0 else pts[::-1].copy()


def align_loop_start(pts: np.ndarray) -> np.ndarray:
    """Rotate vertex indices so vertex 0 is the point nearest angle 0 (+X axis)."""
    angles = np.abs(np.arctan2(pts[:, 1], pts[:, 0]))
    start = int(np.argmin(angles))
    return np.roll(pts, -start, axis=0)


def resample_closed_loop(pts: np.ndarray, n: int) -> np.ndarray:
    """Resample a closed 2D CCW loop to ``n`` arc-length-uniform vertices."""
    pts = align_loop_start(ensure_ccw(pts))
    closed = np.vstack([pts, pts[0]])
    segs = np.linalg.norm(np.diff(closed, axis=0), axis=1)
    cum = np.concatenate([[0.0], np.cumsum(segs)])
    total = cum[-1]
    targets = np.linspace(0.0, total, n, endpoint=False)
    out = np.empty((n, 2), dtype=np.float64)
    out[:, 0] = np.interp(targets, cum, closed[:, 0])
    out[:, 1] = np.interp(targets, cum, closed[:, 1])
    return align_loop_start(out)


def extract_hollow_section(mesh: trimesh.Trimesh, z_cut: float) -> tuple[np.ndarray, np.ndarray]:
    """Slice ``mesh`` at ``z_cut`` and return (outer_ccw, inner_ccw) 2D loops."""
    sec = mesh.section(plane_origin=[0.0, 0.0, z_cut], plane_normal=[0.0, 0.0, 1.0])
    if sec is None:
        raise ValueError(f"Empty cross-section at z={z_cut}")
    # sec.discrete returns merged closed 3D polylines in original XY coordinates
    loops = []
    for poly3 in sec.discrete:
        pts2 = ensure_ccw(np.asarray(poly3[:, :2], dtype=np.float64))
        if len(pts2) >= 4:
            loops.append((abs(signed_area_2d(pts2)), align_loop_start(pts2)))
    loops.sort(key=lambda t: t[0], reverse=True)
    if len(loops) < 2:
        raise ValueError(f"Expected outer + inner loops at z={z_cut}, got {len(loops)}")
    outer_ccw = loops[0][1]
    inner_ccw = loops[1][1]
    return outer_ccw, inner_ccw


def offset_ccw_loop(loop_ccw: np.ndarray, delta: float) -> np.ndarray:
    """Offset a single CCW polygon outward (+delta) or inward (-delta) via manifold3d."""
    cs = manifold3d.CrossSection([loop_ccw.tolist()])
    cs_off = cs.offset(delta, manifold3d.JoinType.Round, 2.0, 64)
    polys = cs_off.to_polygons()
    if not polys:
        raise ValueError(f"Offset by {delta} produced empty polygon")
    # Pick largest polygon by abs area
    best = max(polys, key=lambda p: abs(signed_area_2d(np.asarray(p))))
    return ensure_ccw(np.asarray(best, dtype=np.float64))


def cross_section_from_loops(outer_ccw: np.ndarray, inner_ccw: np.ndarray) -> manifold3d.CrossSection:
    # outer CCW, inner CW creates a single hollow region in CrossSection
    return manifold3d.CrossSection([outer_ccw.tolist(), inner_ccw[::-1].tolist()])


def loft_hollow_stations(
    outer_rings_3d: list[np.ndarray],
    inner_rings_3d: list[np.ndarray],
) -> manifold3d.Manifold:
    """Build a closed, watertight hollow tube from matching CCW 3D ring sequences.

    Each element of ``outer_rings_3d`` and ``inner_rings_3d`` must have shape ``(N, 3)``
    with consistent vertex correspondence and CCW ordering when viewed from the end cap
    (i.e. along ``-T`` -> standard right-handed frame [X, N, T]).
    """
    n_s = len(outer_rings_3d)
    assert n_s == len(inner_rings_3d) and n_s >= 2
    n_p = outer_rings_3d[0].shape[0]
    assert inner_rings_3d[0].shape[0] == n_p

    verts = []
    # Index layout: outer[s, i] = s*n_p + i; inner[s, i] = n_s*n_p + s*n_p + i
    for r in outer_rings_3d:
        verts.append(r)
    for r in inner_rings_3d:
        verts.append(r)
    verts_arr = np.vstack(verts).astype(np.float64)

    def o_idx(s: int, i: int) -> int:
        return s * n_p + (i % n_p)

    def i_idx(s: int, i: int) -> int:
        return n_s * n_p + s * n_p + (i % n_p)

    faces = []
    # Side walls
    for s in range(n_s - 1):
        for i in range(n_p):
            j = (i + 1) % n_p
            # Outer wall (outward normal)
            faces.append([o_idx(s, i), o_idx(s, j), o_idx(s + 1, j)])
            faces.append([o_idx(s, i), o_idx(s + 1, j), o_idx(s + 1, i)])
            # Inner wall (inward normal toward bore center)
            faces.append([i_idx(s, i), i_idx(s + 1, j), i_idx(s, j)])
            faces.append([i_idx(s, i), i_idx(s + 1, i), i_idx(s + 1, j)])

    # Start cap (s = 0, normal points along -T)
    for i in range(n_p):
        j = (i + 1) % n_p
        faces.append([o_idx(0, i), i_idx(0, i), i_idx(0, j)])
        faces.append([o_idx(0, i), i_idx(0, j), o_idx(0, j)])

    # End cap (s = n_s - 1, normal points along +T)
    se = n_s - 1
    for i in range(n_p):
        j = (i + 1) % n_p
        faces.append([o_idx(se, i), o_idx(se, j), i_idx(se, j)])
        faces.append([o_idx(se, i), i_idx(se, j), i_idx(se, i)])

    tm = trimesh.Trimesh(vertices=verts_arr, faces=np.asarray(faces, dtype=np.int64), process=True)
    trimesh.repair.fix_normals(tm)
    return trimesh_to_manifold(tm)


def sweep_loop_to_3d(
    loop_2d: np.ndarray,
    origin: np.ndarray,
    theta_rad: float,
) -> np.ndarray:
    """Place a 2D (x, y) CCW loop into 3D bending toward +Y by ``theta_rad``."""
    c = math.cos(theta_rad)
    s = math.sin(theta_rad)
    x = loop_2d[:, 0]
    y = loop_2d[:, 1]
    out = np.empty((len(loop_2d), 3), dtype=np.float64)
    out[:, 0] = origin[0] + x
    out[:, 1] = origin[1] + y * c
    out[:, 2] = origin[2] - y * s
    return out


# ---------------------------------------------------------------------------
# Part Builders
# ---------------------------------------------------------------------------
def build_elbow() -> trimesh.Trimesh:
    raw = load_trimesh(ORIG_ELBOW_STL)
    # Apply 3MF row-vector rotation matrix: v' = v @ R
    raw.vertices = raw.vertices @ ELBOW_3MF_ROT
    # Check manifold round-trip and seat flat at Z=0
    m = trimesh_to_manifold(raw)
    return center_xy_ground_z(manifold_to_trimesh(m))


def make_leadin_chamfer_cutter(inner_loop: np.ndarray, z_mouth: float, direction: int = 1) -> manifold3d.Manifold:
    """Create a solid frustum to chamfer a bore mouth (+1 = top mouth, -1 = bottom mouth)."""
    inner_wide = offset_ccw_loop(inner_loop, SOCKET_LEADIN_MM)
    n_p = 180
    r_inner = resample_closed_loop(inner_loop, n_p)
    r_wide = resample_closed_loop(inner_wide, n_p)
    if direction >= 0:
        z0, z1 = z_mouth - SOCKET_LEADIN_MM, z_mouth + 0.05
        b_ring = sweep_loop_to_3d(r_inner, np.array([0.0, 0.0, z0]), 0.0)
        t_ring = sweep_loop_to_3d(r_wide, np.array([0.0, 0.0, z1]), 0.0)
    else:
        z0, z1 = z_mouth - 0.05, z_mouth + SOCKET_LEADIN_MM
        b_ring = sweep_loop_to_3d(r_wide, np.array([0.0, 0.0, z0]), 0.0)
        t_ring = sweep_loop_to_3d(r_inner, np.array([0.0, 0.0, z1]), 0.0)
    verts = np.vstack([b_ring, t_ring])
    faces = []
    for i in range(n_p):
        j = (i + 1) % n_p
        faces.append([i, j, n_p + j])
        faces.append([i, n_p + j, n_p + i])
    c_bot = len(verts)
    c_top = len(verts) + 1
    verts = np.vstack([verts, [0.0, 0.0, z0], [0.0, 0.0, z1]])
    for i in range(n_p):
        j = (i + 1) % n_p
        faces.append([c_bot, j, i])
        faces.append([c_top, n_p + i, n_p + j])
    return trimesh_to_manifold(trimesh.Trimesh(vertices=verts, faces=np.asarray(faces), process=True))


def add_male_spigot(
    body: manifold3d.Manifold,
    outer_loop: np.ndarray,
    inner_loop: np.ndarray,
    z_shoulder: float,
) -> manifold3d.Manifold:
    """Attach a flush-interior male slip-fit spigot + 45-deg internal ramp onto ``z_shoulder``."""
    z_spigot_top = z_shoulder + SPIGOT_LEN_MM
    spigot_outer = offset_ccw_loop(inner_loop, -SPIGOT_CLEARANCE_PER_SIDE_MM)
    spigot_inner = offset_ccw_loop(spigot_outer, -SPIGOT_WALL_MM)
    spigot_nose_outer = offset_ccw_loop(spigot_outer, -SPIGOT_CHAMFER_MM)
    ramp_h = SPIGOT_CLEARANCE_PER_SIDE_MM + SPIGOT_WALL_MM  # 1.55 mm exact 45-deg overhang

    n_p = 200
    o_spig_r = resample_closed_loop(spigot_outer, n_p)
    o_nose_r = resample_closed_loop(spigot_nose_outer, n_p)
    i_ext_r = resample_closed_loop(inner_loop, n_p)
    i_spig_r = resample_closed_loop(spigot_inner, n_p)

    # Inset slightly from outer wall so union never creates coplanar outer skins
    ramp_outer_inset = resample_closed_loop(offset_ccw_loop(outer_loop, -0.4), n_p)
    ramp_m = loft_hollow_stations(
        [
            sweep_loop_to_3d(ramp_outer_inset, np.array([0.0, 0.0, z_shoulder - ramp_h]), 0.0),
            sweep_loop_to_3d(ramp_outer_inset, np.array([0.0, 0.0, z_shoulder]), 0.0),
        ],
        [
            sweep_loop_to_3d(i_ext_r, np.array([0.0, 0.0, z_shoulder - ramp_h]), 0.0),
            sweep_loop_to_3d(i_spig_r, np.array([0.0, 0.0, z_shoulder]), 0.0),
        ],
    )
    spig_m = loft_hollow_stations(
        [
            sweep_loop_to_3d(o_spig_r, np.array([0.0, 0.0, z_shoulder - OVERLAP_MM]), 0.0),
            sweep_loop_to_3d(o_spig_r, np.array([0.0, 0.0, z_spigot_top - SPIGOT_CHAMFER_MM]), 0.0),
            sweep_loop_to_3d(o_nose_r, np.array([0.0, 0.0, z_spigot_top]), 0.0),
        ],
        [
            sweep_loop_to_3d(i_spig_r, np.array([0.0, 0.0, z_shoulder - OVERLAP_MM]), 0.0),
            sweep_loop_to_3d(i_spig_r, np.array([0.0, 0.0, z_spigot_top - SPIGOT_CHAMFER_MM]), 0.0),
            sweep_loop_to_3d(i_spig_r, np.array([0.0, 0.0, z_spigot_top]), 0.0),
        ],
    )
    return body + ramp_m + spig_m


def build_split_base(wand_print: manifold3d.Manifold, outer_mid: np.ndarray, inner_mid: np.ndarray) -> trimesh.Trimesh:
    z_split_print = ORIG_Z_HALF - SPLIT_Z_RAW  # 133.35 mm
    z_top = z_split_print + EXT_BASE_MM        # 171.45 mm

    base_orig = clip_half_z(wand_print, -1.0, z_split_print)
    tube_cs = cross_section_from_loops(outer_mid, inner_mid)
    ext = tube_cs.extrude(EXT_BASE_MM + OVERLAP_MM).translate([0.0, 0.0, z_split_print - OVERLAP_MM])
    part = base_orig + ext

    # Subtle internal lead-in chamfer at top bore mouth so spigot starts cleanly
    if SOCKET_LEADIN_MM > 0:
        part = part - make_leadin_chamfer_cutter(inner_mid, z_top, direction=1)

    return center_xy_ground_z(manifold_to_trimesh(part))


def build_split_tip(wand_raw: trimesh.Trimesh, outer_mid: np.ndarray, inner_mid: np.ndarray) -> trimesh.Trimesh:
    # Flip raw wand tip-down: z_tip = z_raw + 133.35 -> tip at 0, split plane at 133.35
    wand_tip_down = wand_raw.copy()
    wand_tip_down.apply_translation([0.0, 0.0, ORIG_Z_HALF])
    tip_m = trimesh_to_manifold(wand_tip_down)

    z_split_tip = ORIG_Z_HALF + SPLIT_Z_RAW  # 133.35 mm
    z_shoulder = z_split_tip + EXT_TIP_MM    # 171.45 mm

    # Optionally trim bottom rounded tip slightly for a wider, flatter bed ring
    tip_orig = clip_half_z(tip_m, TIP_BED_TRIM_MM, z_split_tip)

    # Straight flat extension matching z_raw = 0 exactly
    tube_cs = cross_section_from_loops(outer_mid, inner_mid)
    ext = tube_cs.extrude(EXT_TIP_MM + OVERLAP_MM).translate([0.0, 0.0, z_split_tip - OVERLAP_MM])
    part = add_male_spigot(tip_orig + ext, outer_mid, inner_mid, z_shoulder)
    return center_xy_ground_z(manifold_to_trimesh(part))


def build_wand_45deg_base(
    wand_print: manifold3d.Manifold,
    outer_split: np.ndarray,
    inner_split: np.ndarray,
) -> trimesh.Trimesh:
    z_split_print = ORIG_Z_HALF - SPLIT_Z_RAW  # 133.35 mm
    base_orig = clip_half_z(wand_print, -1.0, z_split_print)
    # Male spigot points UP so both 45-deg halves print upright support-free
    part = add_male_spigot(base_orig, outer_split, inner_split, z_split_print)
    return center_xy_ground_z(manifold_to_trimesh(part))


def build_wand_45deg_tip(
    wand_upright: trimesh.Trimesh,
    wand_print: manifold3d.Manifold,
    inner_split: np.ndarray,
) -> trimesh.Trimesh:
    z_split_print = ORIG_Z_HALF - SPLIT_Z_RAW  # 133.35 mm
    z_bend_start = ANGLED_BEND_Z_START_PRINT_MM

    # Extract exact original cross-section at the bend start plane
    outer_cut, inner_cut = extract_hollow_section(wand_upright, z_bend_start)

    # Keep exact original wand tapered straight section from split plane to bend start
    stem = clip_half_z(wand_print, z_split_print, z_bend_start)

    n_p = 200
    o_r = resample_closed_loop(outer_cut, n_p)
    i_r = resample_closed_loop(inner_cut, n_p)
    o_tip_chamfer_r = resample_closed_loop(offset_ccw_loop(outer_cut, -ANGLED_TIP_CHAMFER_MM), n_p)

    # Straight overlap inside stem so union has zero coplanar seam
    outer_rings = [sweep_loop_to_3d(o_r, np.array([0.0, 0.0, z_bend_start - OVERLAP_MM]), 0.0)]
    inner_rings = [sweep_loop_to_3d(i_r, np.array([0.0, 0.0, z_bend_start - OVERLAP_MM]), 0.0)]

    # Smooth circular arc curving 45 deg toward +Y (wide face)
    theta_max = math.radians(BEND_ANGLE_DEG)
    r_c = BEND_CENTER_RADIUS_MM
    for k in range(BEND_ARC_STEPS + 1):
        th = theta_max * (k / BEND_ARC_STEPS)
        origin = np.array([0.0, r_c * (1.0 - math.cos(th)), z_bend_start + r_c * math.sin(th)])
        outer_rings.append(sweep_loop_to_3d(o_r, origin, th))
        inner_rings.append(sweep_loop_to_3d(i_r, origin, th))

    # Straight angled nozzle segment so virtual bend-corner to tip == 2.00 in (50.8 mm)
    end_arc = np.array([0.0, r_c * (1.0 - math.cos(theta_max)), z_bend_start + r_c * math.sin(theta_max)])
    tangent = np.array([0.0, math.sin(theta_max), math.cos(theta_max)])

    tip_pre = end_arc + tangent * (ANGLED_STRAIGHT_TIP_MM - ANGLED_TIP_CHAMFER_MM)
    outer_rings.append(sweep_loop_to_3d(o_r, tip_pre, theta_max))
    inner_rings.append(sweep_loop_to_3d(i_r, tip_pre, theta_max))

    tip_end = end_arc + tangent * ANGLED_STRAIGHT_TIP_MM
    outer_rings.append(sweep_loop_to_3d(o_tip_chamfer_r, tip_end, theta_max))
    inner_rings.append(sweep_loop_to_3d(i_r, tip_end, theta_max))

    bent_m = loft_hollow_stations(outer_rings, inner_rings)
    part = stem + bent_m

    # Subtle internal lead-in chamfer at bottom mouth (z_split_print) for smooth spigot entry
    if SOCKET_LEADIN_MM > 0:
        part = part - make_leadin_chamfer_cutter(inner_split, z_split_print, direction=-1)

    return center_xy_ground_z(manifold_to_trimesh(part))


def main() -> None:
    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading original reference STLs...")
    wand_raw = load_trimesh(ORIG_WAND_STL)

    # Flip original wand upright: round hose socket rests at Z = 0.0 mm
    wand_upright = wand_raw.copy()
    wand_upright.apply_scale([1.0, -1.0, -1.0])
    wand_upright.apply_translation([0.0, 0.0, ORIG_Z_HALF])
    trimesh.repair.fix_normals(wand_upright)
    wand_print = trimesh_to_manifold(wand_upright)

    # Extract split cross-sections directly from each oriented half
    outer_base, inner_base = extract_hollow_section(wand_upright, ORIG_Z_HALF - SPLIT_Z_RAW)
    outer_tip, inner_tip = extract_hollow_section(wand_raw, SPLIT_Z_RAW)
    print(
        f"  Split cross-section (base z_print={ORIG_Z_HALF - SPLIT_Z_RAW:.2f}): "
        f"outer {np.ptp(outer_base[:, 0]):.2f} x {np.ptp(outer_base[:, 1]):.2f} mm, "
        f"inner {np.ptp(inner_base[:, 0]):.2f} x {np.ptp(inner_base[:, 1]):.2f} mm"
    )

    parts = {
        "elbow.stl": build_elbow(),
        "wand_split_base.stl": build_split_base(wand_print, outer_base, inner_base),
        "wand_split_tip.stl": build_split_tip(wand_raw, outer_tip, inner_tip),
        "wand_45deg_base.stl": build_wand_45deg_base(wand_print, outer_base, inner_base),
        "wand_45deg_tip.stl": build_wand_45deg_tip(wand_upright, wand_print, inner_base),
    }

    for name, tm in parts.items():
        out_path = BUILD_DIR / name
        tm.export(str(out_path))
        ext = tm.extents
        print(f"Wrote {out_path.name}: {ext[0]:.2f} x {ext[1]:.2f} x {ext[2]:.2f} mm, {len(tm.faces)} tris, watertight={tm.is_watertight}")


if __name__ == "__main__":
    main()
