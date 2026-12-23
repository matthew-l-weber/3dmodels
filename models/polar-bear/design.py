"""Parametric organic 3D model for polar-bear using smooth SDF primitives.

Original, copyright-safe standing polar bear figurine inspired by an original
concept turnaround (photos/concept-turnaround.jpg). Zero branding, logos, or
third-party mascot shapes.

Pipeline:
  1. Evaluate exact-ish parametric Signed Distance Field (SDF) on a 3D grid.
     Coordinate convention (mm):
       - X: front-to-back (nose points toward -X, tail toward +X)
       - Y: left-to-right (bilaterally symmetric across Y = 0)
       - Z: vertical (flat paw soles at Z = 0, ear tops scaled to TARGET_HEIGHT_MM)
  2. Extract guaranteed-watertight, consistently-oriented surface using
     vectorized 6-tetrahedra (Kuhn) Marching Tetrahedra (zero lookup ambiguity,
     no external skimage dependency).
  3. Apply shrinkage-free Taubin smoothing to remove grid faceting while
     preserving sculpted features (ears, snout, eyes, smile, toes).
  4. Flat-cut paw soles cleanly at Z = 0.0 using manifold3d (fallback: trimesh
     plane slice + cap) and normalize final height to TARGET_HEIGHT_MM.
  5. Export models/polar-bear/build/polar-bear.stl (watertight manifold mesh).
"""

from __future__ import annotations

from pathlib import Path
import time

import numpy as np
import trimesh

# ---------------------------------------------------------------------------
# Top-level parametric dimensions (mm)
# ---------------------------------------------------------------------------
TARGET_HEIGHT_MM = 100.0        # Ground (Z=0) to top of ears
VOXEL_SIZE_MM = 1.0             # SDF sampling resolution (lower = finer detail, slower)
TAUBIN_ITERS = 10               # Shrinkage-free smoothing iterations
TAUBIN_LAMBDA = 0.45
TAUBIN_MU = -0.47
GROUND_CUT_Z_MM = 0.0           # Exact flat bed plane before final Z-shift

# Bilaterally symmetric grid padding around nominal model extents (mm)
GRID_BOUNDS_MIN = np.array([-92.0, -44.0, -8.0], dtype=np.float32)
GRID_BOUNDS_MAX = np.array([86.0, 44.0, 109.0], dtype=np.float32)

# Torso proportions (x, z, rx, ry, rz)
CHEST_POS = (-18.0, 53.5)
CHEST_RAD = (26.0, 24.5, 27.5)

SHOULDER_POS = (-15.0, 68.0)
SHOULDER_RAD = (21.5, 22.0, 20.0)

MID_TORSO_A = (-4.0, 56.5)
MID_TORSO_B = (28.0, 58.0)
MID_TORSO_RAD_A = 28.5
MID_TORSO_RAD_B = 30.0
TORSO_WIDTH_SCALE = 1.02        # Slightly wider hips/ribs relative to height

RUMP_POS = (38.0, 58.5)
RUMP_RAD = (28.5, 29.5, 31.5)

# Neck bridge
NECK_A = (-21.0, 62.0)
NECK_B = (-45.0, 74.0)
NECK_RAD_A = 22.0
NECK_RAD_B = 16.0

# Throat fullness
THROAT_A = (-23.0, 47.0)
THROAT_B = (-46.0, 61.5)
THROAT_RAD_A = 16.5
THROAT_RAD_B = 12.2

# Head & face
HEAD_POS = (-47.0, 80.0)
HEAD_RAD = (17.5, 16.8, 15.8)

BROW_POS = (-55.0, 83.0)
BROW_RAD = (11.5, 13.0, 10.2)

CHEEK_POS = (-54.5, 70.5)       # y mirrored
CHEEK_Y = 10.5
CHEEK_RAD = (10.5, 8.8, 8.8)

MUZZLE_A = (-55.0, 74.5)
MUZZLE_B = (-73.5, 71.5)
MUZZLE_RAD_A = 11.8
MUZZLE_RAD_B = 8.0

JAW_A = (-52.0, 65.5)
JAW_B = (-69.5, 64.8)
JAW_RAD_A = 10.0
JAW_RAD_B = 6.0

NOSE_POS = (-79.0, 73.2)
NOSE_RAD = (4.2, 4.8, 3.4)

# Ears (mirrored across Y)
EAR_POS = (-41.0, 93.8)
EAR_Y = 14.0
EAR_RAD = (4.4, 5.6, 6.2)

# Eyes (mirrored across Y)
EYE_POS = (-60.2, 81.2)
EYE_Y = 9.8
EYE_SOCKET_RAD = 3.8
EYE_BALL_RAD = 2.65

# Tail
TAIL_A = (61.5, 66.5)
TAIL_B = (68.0, 57.5)
TAIL_RAD_A = 6.0
TAIL_RAD_B = 4.8

# Front legs (mirrored across Y)
F_SHOULDER = (-20.5, 16.8, 52.0)
F_ELBOW = (-23.0, 18.6, 33.0)
F_WRIST = (-23.2, 19.2, 15.0)
F_ANKLE = (-24.0, 19.4, 5.5)
F_PAW_BACK = (-23.5, 19.4, 3.6)
F_PAW_FRONT = (-34.5, 19.6, 3.4)

# Rear legs (mirrored across Y) — classic gentle bear S-curve
R_HIP = (36.5, 19.8, 53.0)
R_KNEE = (29.5, 20.6, 34.5)
R_HOCK = (44.0, 20.8, 19.5)
R_ANKLE = (41.5, 20.8, 6.0)
R_PAW_BACK = (42.5, 20.8, 3.6)
R_PAW_FRONT = (30.5, 20.8, 3.4)

# Paw sole flattening parameter (slice cleanly at Z=0 after lowering slightly)
TOE_OFFSETS_Y = (-6.0, -2.0, 2.0, 6.0)


# ---------------------------------------------------------------------------
# Smooth SDF primitives (vectorized over float32 arrays)
# ---------------------------------------------------------------------------
def smin(a: np.ndarray, b: np.ndarray, k: float) -> np.ndarray:
    """Polynomial smooth minimum (union) with blend radius k (mm)."""
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0.0, 1.0)
    return b * (1.0 - h) + a * h - k * h * (1.0 - h)


def smax(a: np.ndarray, b: np.ndarray, k: float) -> np.ndarray:
    """Polynomial smooth maximum (intersection / subtract with -b)."""
    return -smin(-a, -b, k)


def sd_sphere(p: np.ndarray, c: tuple[float, float, float], r: float) -> np.ndarray:
    dx = p[..., 0] - c[0]
    dy = p[..., 1] - c[1]
    dz = p[..., 2] - c[2]
    return np.sqrt(dx * dx + dy * dy + dz * dz) - r


def sd_ellipsoid(
    p: np.ndarray,
    c: tuple[float, float, float],
    r: tuple[float, float, float],
) -> np.ndarray:
    """Approximate Euclidean SDF for an axis-aligned ellipsoid (well-behaved gradient)."""
    qx = (p[..., 0] - c[0]) / r[0]
    qy = (p[..., 1] - c[1]) / r[1]
    qz = (p[..., 2] - c[2]) / r[2]
    k0 = np.sqrt(qx * qx + qy * qy + qz * qz)
    gx = qx / r[0]
    gy = qy / r[1]
    gz = qz / r[2]
    k1 = np.sqrt(gx * gx + gy * gy + gz * gz)
    return np.where(k1 > 1e-8, k0 * (k0 - 1.0) / k1, -min(r))


def sd_round_cone(
    p: np.ndarray,
    a: tuple[float, float, float],
    b: tuple[float, float, float],
    r1: float,
    r2: float,
) -> np.ndarray:
    """Exact SDF for a tapered capsule (rounded cone) connecting a (r1) to b (r2)."""
    ba = np.array([b[0] - a[0], b[1] - a[1], b[2] - a[2]], dtype=np.float32)
    l2 = float(np.dot(ba, ba))
    rr = r1 - r2
    a2 = l2 - rr * rr
    il2 = 1.0 / l2

    px = p[..., 0] - a[0]
    py = p[..., 1] - a[1]
    pz = p[..., 2] - a[2]

    y = px * ba[0] + py * ba[1] + pz * ba[2]
    z = y - l2

    xx = px * l2 - ba[0] * y
    xy = py * l2 - ba[1] * y
    xz = pz * l2 - ba[2] * y
    x2 = xx * xx + xy * xy + xz * xz

    y2 = y * y * l2
    z2 = z * z * l2

    k = np.sign(rr) * rr * rr * x2
    c1 = np.sign(z) * a2 * z2 > k
    c2 = np.sign(y) * a2 * y2 < k

    d_c1 = np.sqrt(x2 + z2) * il2 - r2
    d_c2 = np.sqrt(x2 + y2) * il2 - r1
    d_mid = (np.sqrt(np.maximum(x2 * a2 * il2, 0.0)) + y * rr) * il2 - r1
    return np.where(c1, d_c1, np.where(c2, d_c2, d_mid))


def sd_capsule(
    p: np.ndarray,
    a: tuple[float, float, float],
    b: tuple[float, float, float],
    r: float,
) -> np.ndarray:
    """Exact SDF for a uniform-radius capsule."""
    ba = np.array([b[0] - a[0], b[1] - a[1], b[2] - a[2]], dtype=np.float32)
    inv_l2 = 1.0 / float(np.dot(ba, ba))
    px = p[..., 0] - a[0]
    py = p[..., 1] - a[1]
    pz = p[..., 2] - a[2]
    t = np.clip((px * ba[0] + py * ba[1] + pz * ba[2]) * inv_l2, 0.0, 1.0)
    dx = px - ba[0] * t
    dy = py - ba[1] * t
    dz = pz - ba[2] * t
    return np.sqrt(dx * dx + dy * dy + dz * dz) - r


def eval_bear_sdf(p: np.ndarray) -> np.ndarray:
    """Evaluate bilaterally symmetric polar bear SDF over point cloud array (..., 3)."""
    # Mirror Y so paired anatomy is evaluated cleanly once
    pm = np.empty_like(p)
    pm[..., 0] = p[..., 0]
    pm[..., 1] = np.abs(p[..., 1])
    pm[..., 2] = p[..., 2]

    # --- Torso ---
    # Use slight lateral scaling for natural barrel ribs / broad hips
    p_torso = pm.copy()
    p_torso[..., 1] /= TORSO_WIDTH_SCALE

    d_chest = sd_ellipsoid(pm, (CHEST_POS[0], 0.0, CHEST_POS[1]), CHEST_RAD)
    d_shoulder = sd_ellipsoid(pm, (SHOULDER_POS[0], 0.0, SHOULDER_POS[1]), SHOULDER_RAD)
    d_mid = sd_round_cone(
        p_torso,
        (MID_TORSO_A[0], 0.0, MID_TORSO_A[1]),
        (MID_TORSO_B[0], 0.0, MID_TORSO_B[1]),
        MID_TORSO_RAD_A,
        MID_TORSO_RAD_B,
    )
    d_rump = sd_ellipsoid(pm, (RUMP_POS[0], 0.0, RUMP_POS[1]), RUMP_RAD)

    d = smin(d_chest, d_mid, 10.0)
    d = smin(d, d_shoulder, 9.0)
    d = smin(d, d_rump, 10.0)

    # Gentle belly arch trim so the underside looks sleek and athletic like a polar bear
    belly_arch = sd_ellipsoid(pm, (8.0, 0.0, 6.0), (24.0, 32.0, 21.0))
    d = smax(d, -belly_arch, 8.0)

    # --- Neck & Throat ---
    d_neck = sd_round_cone(
        pm,
        (NECK_A[0], 0.0, NECK_A[1]),
        (NECK_B[0], 0.0, NECK_B[1]),
        NECK_RAD_A,
        NECK_RAD_B,
    )
    d_throat = sd_round_cone(
        pm,
        (THROAT_A[0], 0.0, THROAT_A[1]),
        (THROAT_B[0], 0.0, THROAT_B[1]),
        THROAT_RAD_A,
        THROAT_RAD_B,
    )
    d = smin(d, d_neck, 10.0)
    d = smin(d, d_throat, 8.5)

    # --- Head, Brow, Cheeks, Muzzle, Lower Jaw ---
    d_head = sd_ellipsoid(pm, (HEAD_POS[0], 0.0, HEAD_POS[1]), HEAD_RAD)
    d_brow = sd_ellipsoid(pm, (BROW_POS[0], 0.0, BROW_POS[1]), BROW_RAD)
    d_cheek = sd_ellipsoid(pm, (CHEEK_POS[0], CHEEK_Y, CHEEK_POS[1]), CHEEK_RAD)
    d_muzzle = sd_round_cone(
        pm,
        (MUZZLE_A[0], 0.0, MUZZLE_A[1]),
        (MUZZLE_B[0], 0.0, MUZZLE_B[1]),
        MUZZLE_RAD_A,
        MUZZLE_RAD_B,
    )
    d_jaw = sd_round_cone(
        pm,
        (JAW_A[0], 0.0, JAW_A[1]),
        (JAW_B[0], 0.0, JAW_B[1]),
        JAW_RAD_A,
        JAW_RAD_B,
    )
    d_head_full = smin(d_head, d_brow, 5.5)
    d_head_full = smin(d_head_full, d_cheek, 5.0)
    d_head_full = smin(d_head_full, d_muzzle, 5.2)
    d_head_full = smin(d_head_full, d_jaw, 4.2)

    # Slight soft nose button on snout tip
    d_nose = sd_ellipsoid(pm, (NOSE_POS[0], 0.0, NOSE_POS[1]), NOSE_RAD)
    d_head_full = smin(d_head_full, d_nose, 2.0)

    # Shallow nostril dimples
    d_nostril = sd_ellipsoid(pm, (-82.6, 2.2, 72.5), (1.4, 1.0, 1.15))
    d_head_full = smax(d_head_full, -d_nostril, 0.8)

    # Friendly subtle smile groove wrapping around sides of snout
    d_smile_1 = sd_capsule(pm, (-74.8, 0.2, 66.8), (-68.8, 5.6, 66.2), 1.15)
    d_smile_2 = sd_capsule(pm, (-68.8, 5.6, 66.2), (-61.2, 8.9, 67.6), 1.05)
    d_smile = np.minimum(d_smile_1, d_smile_2)
    d_head_full = smax(d_head_full, -d_smile, 1.1)

    # Eye sockets + gentle smooth raised beads
    d_socket = sd_ellipsoid(pm, (-60.8, EYE_Y, EYE_POS[1]), (2.4, 3.1, 3.2))
    d_head_full = smax(d_head_full, -d_socket, 1.3)
    d_eye = sd_sphere(pm, (EYE_POS[0], EYE_Y - 0.15, EYE_POS[1]), EYE_BALL_RAD)
    d_head_full = smin(d_head_full, d_eye, 0.75)

    # Rounded ears with shallow forward-facing inner bowl
    d_ear = sd_ellipsoid(pm, (EAR_POS[0], EAR_Y, EAR_POS[1]), EAR_RAD)
    d_ear_cup = sd_ellipsoid(pm, (EAR_POS[0] - 2.6, EAR_Y + 0.5, EAR_POS[1] - 0.4), (2.7, 3.2, 3.4))
    d_ear = smax(d_ear, -d_ear_cup, 1.0)
    d_head_full = smin(d_head_full, d_ear, 2.2)

    d = smin(d, d_head_full, 6.5)

    # --- Short stubby rounded tail ---
    d_tail = sd_round_cone(
        pm,
        (TAIL_A[0], 0.0, TAIL_A[1]),
        (TAIL_B[0], 0.0, TAIL_B[1]),
        TAIL_RAD_A,
        TAIL_RAD_B,
    )
    d = smin(d, d_tail, 3.6)

    # --- Front Leg (mirrored) ---
    d_fl1 = sd_round_cone(pm, F_SHOULDER, F_ELBOW, 15.2, 11.4)
    d_fl2 = sd_round_cone(pm, F_ELBOW, F_WRIST, 11.4, 9.7)
    d_fl3 = sd_round_cone(pm, F_WRIST, F_ANKLE, 9.7, 9.4)
    d_fl_paw = sd_ellipsoid(pm, (-29.8, 19.6, 3.2), (10.8, 10.6, 6.4))

    d_front_leg = smin(d_fl1, d_fl2, 4.2)
    d_front_leg = smin(d_front_leg, d_fl3, 3.8)
    d_front_leg = smin(d_front_leg, d_fl_paw, 3.5)

    # Sculpted rounded front toes + subtle toe crease dividers
    for ty in TOE_OFFSETS_Y:
        outer_pull = 0.0 if abs(ty) < 3.0 else 1.4
        d_toe = sd_ellipsoid(pm, (-39.2 + outer_pull, 19.6 + ty, 2.8), (3.4, 2.35, 3.3))
        d_front_leg = smin(d_front_leg, d_toe, 1.3)
    for cy in (-4.0, 0.0, 4.0):
        d_crease = sd_capsule(pm, (-42.2, 19.6 + cy, 0.2), (-38.0, 19.6 + cy, 5.2), 0.72)
        d_front_leg = smax(d_front_leg, -d_crease, 0.65)

    d = smin(d, d_front_leg, 6.0)

    # --- Rear Leg (mirrored) ---
    d_rl1 = sd_round_cone(pm, R_HIP, R_KNEE, 18.8, 13.0)
    d_rl2 = sd_round_cone(pm, R_KNEE, R_HOCK, 13.0, 10.4)
    d_rl3 = sd_round_cone(pm, R_HOCK, R_ANKLE, 10.4, 9.6)
    d_rl_paw = sd_ellipsoid(pm, (36.2, 20.8, 3.2), (11.2, 10.8, 6.4))

    d_rear_leg = smin(d_rl1, d_rl2, 4.8)
    d_rear_leg = smin(d_rear_leg, d_rl3, 4.0)
    d_rear_leg = smin(d_rear_leg, d_rl_paw, 3.6)

    # Sculpted rounded rear toes + subtle toe crease dividers
    for ty in TOE_OFFSETS_Y:
        outer_pull = 0.0 if abs(ty) < 3.0 else 1.4
        d_toe = sd_ellipsoid(pm, (26.2 + outer_pull, 20.8 + ty, 2.8), (3.4, 2.35, 3.3))
        d_rear_leg = smin(d_rear_leg, d_toe, 1.3)
    for cy in (-4.0, 0.0, 4.0):
        d_crease = sd_capsule(pm, (23.2, 20.8 + cy, 0.2), (27.4, 20.8 + cy, 5.2), 0.72)
        d_rear_leg = smax(d_rear_leg, -d_crease, 0.65)

    d = smin(d, d_rear_leg, 7.0)

    return d


# ---------------------------------------------------------------------------
# Guaranteed-watertight vectorized Kuhn 6-tetrahedra Marching Tetrahedra
# ---------------------------------------------------------------------------
# 8 cube corners (dx, dy, dz) indexed 0..7
_CUBE_OFFSETS = np.array(
    [
        [0, 0, 0],  # 0
        [1, 0, 0],  # 1
        [0, 1, 0],  # 2
        [1, 1, 0],  # 3
        [0, 0, 1],  # 4
        [1, 0, 1],  # 5
        [0, 1, 1],  # 6
        [1, 1, 1],  # 7
    ],
    dtype=np.int32,
)

# 6 consistent tetrahedra sharing main diagonal 0 -> 7 (positive volume orientation)
_TETS = np.array(
    [
        [0, 5, 1, 7],
        [0, 1, 3, 7],
        [0, 3, 2, 7],
        [0, 2, 6, 7],
        [0, 6, 4, 7],
        [0, 4, 5, 7],
    ],
    dtype=np.int32,
)


def marching_tetrahedra(
    field: np.ndarray,
    xs: np.ndarray,
    ys: np.ndarray,
    zs: np.ndarray,
    level: float = 0.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Extract a watertight, outward-oriented triangle mesh from scalar field."""
    nx, ny, nz = field.shape
    vals = field - level

    # Identify active cubes where corner signs differ
    c0 = vals[:-1, :-1, :-1]
    c1 = vals[1:, :-1, :-1]
    c2 = vals[:-1, 1:, :-1]
    c3 = vals[1:, 1:, :-1]
    c4 = vals[:-1, :-1, 1:]
    c5 = vals[1:, :-1, 1:]
    c6 = vals[:-1, 1:, 1:]
    c7 = vals[1:, 1:, 1:]

    cube_min = np.minimum.reduce([c0, c1, c2, c3, c4, c5, c6, c7])
    cube_max = np.maximum.reduce([c0, c1, c2, c3, c4, c5, c6, c7])
    active_i, active_j, active_k = np.nonzero((cube_min <= 0.0) & (cube_max > 0.0))

    if active_i.size == 0:
        raise RuntimeError("SDF iso-surface is empty — check bounds and parameters.")

    # Compute corner grid indices (N_active, 8) and scalar values
    ci = active_i[:, None] + _CUBE_OFFSETS[None, :, 0]
    cj = active_j[:, None] + _CUBE_OFFSETS[None, :, 1]
    ck = active_k[:, None] + _CUBE_OFFSETS[None, :, 2]

    # Encode each grid vertex index uniquely for exact edge deduplication
    stride_y = nz
    stride_x = ny * nz
    corner_vid = (ci * stride_x + cj * stride_y + ck).astype(np.int64)
    corner_val = vals[ci, cj, ck].astype(np.float64)

    # Collect all triangle vertex pairs (edge = (vid_lo, vid_hi))
    tri_edges_list: list[np.ndarray] = []

    def _emit_tri(v0, v1, v2, p0_idx, p1_idx, p2_idx):
        pass

    # Process each of the 6 tetrahedra
    for tet in _TETS:
        tv = corner_val[:, tet]          # (M, 4)
        tid = corner_vid[:, tet]         # (M, 4)
        inside = tv <= 0.0
        count = np.sum(inside, axis=1)

        # Case 1 inside, 3 outside -> 1 triangle
        m1 = count == 1
        if np.any(m1):
            sub_in = inside[m1]
            sub_id = tid[m1]
            # Order vertices so chosen inside vertex is first, preserving tet orientation
            # Tet positive-orientation cyclic perms for vertex 0..3 as apex:
            for a, b, c, d in ((0, 1, 2, 3), (1, 0, 3, 2), (2, 0, 1, 3), (3, 0, 2, 1)):
                sel = sub_in[:, a]
                if np.any(sel):
                    va, vb, vc, vd = sub_id[sel, a], sub_id[sel, b], sub_id[sel, c], sub_id[sel, d]
                    tri_edges_list.append(
                        np.stack([
                            np.stack([va, vb], axis=1),
                            np.stack([va, vc], axis=1),
                            np.stack([va, vd], axis=1),
                        ], axis=1)
                    )

        # Case 3 inside, 1 outside -> 1 triangle (reversed winding)
        m3 = count == 3
        if np.any(m3):
            sub_out = ~inside[m3]
            sub_id = tid[m3]
            for a, b, c, d in ((0, 1, 3, 2), (1, 0, 2, 3), (2, 0, 3, 1), (3, 0, 1, 2)):
                sel = sub_out[:, a]
                if np.any(sel):
                    va, vb, vc, vd = sub_id[sel, a], sub_id[sel, b], sub_id[sel, c], sub_id[sel, d]
                    tri_edges_list.append(
                        np.stack([
                            np.stack([va, vb], axis=1),
                            np.stack([va, vc], axis=1),
                            np.stack([va, vd], axis=1),
                        ], axis=1)
                    )

        # Case 2 inside, 2 outside -> 2 triangles (quad)
        m2 = count == 2
        if np.any(m2):
            sub_in = inside[m2]
            sub_id = tid[m2]
            # 6 possible pairs of inside vertices, oriented consistently
            pairs = (
                ((0, 1), (2, 3)),  # (i0, i1), (o0, o1)
                ((0, 2), (3, 1)),
                ((0, 3), (1, 2)),
                ((1, 2), (0, 3)),
                ((1, 3), (2, 0)),
                ((2, 3), (0, 1)),
            )
            for (i0, i1), (o0, o1) in pairs:
                sel = sub_in[:, i0] & sub_in[:, i1]
                if np.any(sel):
                    a, b = sub_id[sel, i0], sub_id[sel, i1]
                    c, d = sub_id[sel, o0], sub_id[sel, o1]
                    # Quad (a-c, a-d, b-d, b-c) split into 2 tris
                    tri_edges_list.append(
                        np.stack([
                            np.stack([a, c], axis=1),
                            np.stack([a, d], axis=1),
                            np.stack([b, d], axis=1),
                        ], axis=1)
                    )
                    tri_edges_list.append(
                        np.stack([
                            np.stack([a, c], axis=1),
                            np.stack([b, d], axis=1),
                            np.stack([b, c], axis=1),
                        ], axis=1)
                    )

    tri_edges = np.concatenate(tri_edges_list, axis=0)  # (F, 3, 2)
    # Canonicalize edge endpoint order (lo, hi) for exact sharing across tets
    lo = np.minimum(tri_edges[..., 0], tri_edges[..., 1])
    hi = np.maximum(tri_edges[..., 0], tri_edges[..., 1])
    max_vid = np.int64(nx * ny * nz)
    edge_keys = lo * max_vid + hi

    flat_keys = edge_keys.reshape(-1)
    unique_keys, inv = np.unique(flat_keys, return_inverse=True)
    faces = inv.reshape(-1, 3).astype(np.int64)

    # Decode unique edges back to 3D grid coordinates and linearly interpolate zero crossing
    u_lo = unique_keys // max_vid
    u_hi = unique_keys % max_vid

    def _decode(vid: np.ndarray):
        i = vid // stride_x
        rem = vid % stride_x
        j = rem // stride_y
        k = rem % stride_y
        return i, j, k

    i0, j0, k0 = _decode(u_lo)
    i1, j1, k1 = _decode(u_hi)
    v0 = vals[i0, j0, k0].astype(np.float64)
    v1 = vals[i1, j1, k1].astype(np.float64)
    denom = v1 - v0
    t = np.where(np.abs(denom) > 1e-12, -v0 / denom, 0.5)
    t = np.clip(t, 0.0, 1.0)

    verts = np.empty((unique_keys.size, 3), dtype=np.float64)
    verts[:, 0] = xs[i0] + t * (xs[i1] - xs[i0])
    verts[:, 1] = ys[j0] + t * (ys[j1] - ys[j0])
    verts[:, 2] = zs[k0] + t * (zs[k1] - zs[k0])

    return verts, faces


def taubin_smooth(
    verts: np.ndarray,
    faces: np.ndarray,
    iterations: int = TAUBIN_ITERS,
    lam: float = TAUBIN_LAMBDA,
    mu: float = TAUBIN_MU,
) -> np.ndarray:
    """Volume-preserving Taubin smoothing using sparse Laplacian matrix."""
    from scipy import sparse

    n = verts.shape[0]
    e0 = faces[:, [0, 1]]
    e1 = faces[:, [1, 2]]
    e2 = faces[:, [2, 0]]
    edges = np.vstack([e0, e1, e2])
    rows = np.concatenate([edges[:, 0], edges[:, 1]])
    cols = np.concatenate([edges[:, 1], edges[:, 0]])
    data = np.ones(rows.shape[0], dtype=np.float64)
    adj = sparse.coo_matrix((data, (rows, cols)), shape=(n, n)).tocsr()
    adj.data[:] = 1.0  # unweighted adjacency
    deg = np.asarray(adj.sum(axis=1)).ravel()
    inv_deg = np.where(deg > 0, 1.0 / deg, 0.0)
    lap = sparse.diags(inv_deg) @ adj

    v = verts.astype(np.float64, copy=True)
    for _ in range(iterations):
        v = v + lam * (lap @ v - v)
        v = v + mu * (lap @ v - v)
    return v


def trim_flat_bottom(mesh: trimesh.Trimesh, cut_z: float) -> trimesh.Trimesh:
    """Cleanly slice off everything below cut_z with a solid manifold cap."""
    import manifold3d

    verts_f64 = np.ascontiguousarray(mesh.vertices, dtype=np.float64)
    faces_u32 = np.ascontiguousarray(mesh.faces, dtype=np.uint32)
    try:
        m_mesh = manifold3d.Mesh(vert_properties=verts_f64, tri_verts=faces_u32)
    except TypeError:
        m_mesh = manifold3d.Mesh(vert_pos=verts_f64, tri_verts=faces_u32)

    body = manifold3d.Manifold(m_mesh)
    bmin, bmax = mesh.bounds
    pad = 20.0
    cutter = manifold3d.Manifold.cube(
        [
            float(bmax[0] - bmin[0] + 2 * pad),
            float(bmax[1] - bmin[1] + 2 * pad),
            float(bmax[2] - cut_z + pad),
        ]
    ).translate([float(bmin[0] - pad), float(bmin[1] - pad), float(cut_z)])

    trimmed = body ^ cutter
    out_m = trimmed.to_mesh()
    out_verts = np.asarray(out_m.vert_properties)[:, :3]
    out_faces = np.asarray(out_m.tri_verts)
    result = trimesh.Trimesh(vertices=out_verts, faces=out_faces, process=True)
    result.fix_normals()
    return result


def build_polar_bear(voxel_size: float = VOXEL_SIZE_MM) -> trimesh.Trimesh:
    t0 = time.perf_counter()
    xs = np.arange(GRID_BOUNDS_MIN[0], GRID_BOUNDS_MAX[0] + voxel_size, voxel_size, dtype=np.float32)
    ys = np.arange(GRID_BOUNDS_MIN[1], GRID_BOUNDS_MAX[1] + voxel_size, voxel_size, dtype=np.float32)
    zs = np.arange(GRID_BOUNDS_MIN[2], GRID_BOUNDS_MAX[2] + voxel_size, voxel_size, dtype=np.float32)
    print(f"Evaluating polar bear SDF on grid {xs.size} x {ys.size} x {zs.size} ({voxel_size:.2f} mm)...")

    field = np.empty((xs.size, ys.size, zs.size), dtype=np.float32)
    yy, zz = np.meshgrid(ys, zs, indexing="ij")
    pts = np.empty((ys.size, zs.size, 3), dtype=np.float32)
    pts[..., 1] = yy
    pts[..., 2] = zz
    for idx, x in enumerate(xs):
        pts[..., 0] = x
        field[idx] = eval_bear_sdf(pts)

    # Guarantee strictly positive boundary so iso-surface is closed
    field[0, :, :] = np.maximum(field[0, :, :], 1.0)
    field[-1, :, :] = np.maximum(field[-1, :, :], 1.0)
    field[:, 0, :] = np.maximum(field[:, 0, :], 1.0)
    field[:, -1, :] = np.maximum(field[:, -1, :], 1.0)
    field[:, :, 0] = np.maximum(field[:, :, 0], 1.0)
    field[:, :, -1] = np.maximum(field[:, :, -1], 1.0)

    print(f"  SDF evaluated in {time.perf_counter() - t0:.2f}s (min={field.min():.2f}, max={field.max():.2f})")

    t1 = time.perf_counter()
    verts, faces = marching_tetrahedra(field, xs, ys, zs, level=0.0)
    print(f"  Extracted {len(verts)} verts, {len(faces)} tris in {time.perf_counter() - t1:.2f}s")

    # Ensure outward winding (positive volume)
    raw = trimesh.Trimesh(vertices=verts, faces=faces, process=True)
    if raw.volume < 0:
        raw.invert()

    if TAUBIN_ITERS > 0:
        t2 = time.perf_counter()
        smoothed_verts = taubin_smooth(raw.vertices, raw.faces)
        raw = trimesh.Trimesh(vertices=smoothed_verts, faces=raw.faces, process=True)
        print(f"  Taubin smoothed ({TAUBIN_ITERS} iters) in {time.perf_counter() - t2:.2f}s")

    # Keep only the largest connected body if tiny floating specks appear
    parts = raw.split(only_watertight=False)
    if len(parts) > 1:
        parts.sort(key=lambda m: abs(m.volume) if m.is_watertight else len(m.faces), reverse=True)
        raw = parts[0]

    # Slice paw soles flat at Z = GROUND_CUT_Z_MM
    t3 = time.perf_counter()
    mesh = trim_flat_bottom(raw, GROUND_CUT_Z_MM)
    print(f"  Trimmed flat paw base at Z={GROUND_CUT_Z_MM:.1f} mm in {time.perf_counter() - t3:.2f}s")

    # Ground at Z = 0.0 and scale uniformly so height = TARGET_HEIGHT_MM
    mesh.apply_translation([0.0, 0.0, -float(mesh.bounds[0][2])])
    cur_h = float(mesh.extents[2])
    scale = TARGET_HEIGHT_MM / cur_h
    mesh.apply_scale(scale)

    # Center X and Y around origin while keeping Z min exactly 0.0
    cx = 0.5 * (float(mesh.bounds[0][0]) + float(mesh.bounds[1][0]))
    cy = 0.5 * (float(mesh.bounds[0][1]) + float(mesh.bounds[1][1]))
    mesh.apply_translation([-cx, -cy, -float(mesh.bounds[0][2])])

    # Report bed contact & stability
    on_bed = (mesh.triangles_center[:, 2] <= 0.05) & (mesh.face_normals[:, 2] < -0.9)
    bed_area = float(np.sum(mesh.area_faces[on_bed]))
    com = mesh.center_mass
    print(
        f"  Final extents (mm): {mesh.extents[0]:.2f} x {mesh.extents[1]:.2f} x {mesh.extents[2]:.2f} | "
        f"bed contact: {bed_area:.1f} mm^2 | COM: ({com[0]:.1f}, {com[1]:.1f}, {com[2]:.1f})"
    )
    print(f"  Watertight: {mesh.is_watertight}, Winding: {mesh.is_winding_consistent}, Tris: {len(mesh.faces)}")
    return mesh


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent / "build"
    out_dir.mkdir(parents=True, exist_ok=True)
    bear_mesh = build_polar_bear()
    stl_path = out_dir / "polar-bear.stl"
    bear_mesh.export(str(stl_path))
    print(f"Exported {stl_path}")
