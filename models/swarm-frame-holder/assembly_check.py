#!/usr/bin/env python3
"""Assembled interference check for the two-piece swarm frame holder.

Loads build/design.stl (back body + ACME socket) and
build/design_front_jaw.stl, places the jaw in its assembled position derived
from the base dimensions in saddle_params.scad, checks the helical bore/pitch
and conical roof closure, and reports pairwise boolean intersection volumes
(manifold engine) against a 27x19 mm wooden top bar, a 19 mm bottom bar, an
8 mm comb sheet in the 10 mm relief gap, and the 4 mm cross-pin seated flush at
the back cheek.

Exit 0 when every pair overlaps by < 1.0 mm^3 (touching faces / float
noise); exit 1 otherwise. The deep-pin probe is informational only: it
demonstrates that the socket collar blocks any pin protrusion past the
back cheek, so the pin must insert from the front.

Usage: /opt/cad-venv/bin/python models/swarm-frame-holder/assembly_check.py
"""
import math
import os
import re
import sys

import numpy as np
import trimesh
from trimesh.boolean import intersection

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "build")
TOL = 1.0  # mm^3

# Read the scalar Customizer defaults so socket_h/cheek edits stay in sync.
PARAMS = {}
with open(os.path.join(HERE, "saddle_params.scad"), encoding="utf-8") as fh:
    for line in fh:
        match = re.match(r"^\s*([A-Za-z_]\w*)\s*=\s*(-?\d+(?:\.\d+)?)\s*;", line)
        if match:
            PARAMS[match.group(1)] = float(match.group(2))

ACME = {}
with open(os.path.join(HERE, "acme_thread.scad"), encoding="utf-8") as fh:
    for line in fh:
        match = re.match(r"^\s*([A-Za-z_]\w*)\s*=\s*(-?\d+(?:\.\d+)?)\s*;", line)
        if match:
            ACME[match.group(1)] = float(match.group(2))

socket_h = PARAMS["socket_h"]
thread_h = PARAMS["thread_h"]
cheek_t = PARAMS["cheek_t"]
slot_w = PARAMS["slot_w"]
comb_gap = PARAMS["comb_gap"]
saddle_len = PARAMS["saddle_len"]
pin_x = PARAMS["pin_x"]
pin_d = PARAMS["pin_d"]
socket_cx = PARAMS["slot_depth"] - PARAMS["socket_r_out"]
acme_pitch = ACME["acme_pitch"]
acme_clearance_d = ACME["acme_clearance_d"]
acme_r_min = (13.97 + acme_clearance_d) / 2
acme_r_max = (19.56 + acme_clearance_d) / 2
roof_h = acme_r_max + 0.5

z_back_outer = socket_h
z_back_inner = z_back_outer + cheek_t
z_slot_mid = z_back_inner + slot_w / 2
z_comb_lo = z_slot_mid - comb_gap / 2
z_comb_hi = z_slot_mid + comb_gap / 2
z_front_inner = z_back_inner + slot_w
z_front_outer = z_front_inner + cheek_t

back = trimesh.load(f"{BASE}/design.stl", force="mesh")
jaw_print = trimesh.load(f"{BASE}/design_front_jaw.stl", force="mesh")

# Assembled jaw: flip about the X axis (part is Y-symmetric), outer face at
# z_front_outer and inner face at z_front_inner.
jaw = jaw_print.copy()
flip = np.eye(4)
flip[1, 1] = -1.0
flip[2, 2] = -1.0
jaw.apply_transform(flip)
jaw.apply_translation([0, 0, z_front_outer])
assert abs(jaw.bounds[0][2] - z_comb_hi) < 0.01, jaw.bounds
assert abs(jaw.bounds[1][2] - z_front_outer) < 0.01, jaw.bounds

failures = []


def check(name, a, b):
    vol = abs(intersection([a, b], engine="manifold").volume)
    ok = vol < TOL
    print(f"[{'OK ' if ok else 'FAIL'}] {name}: overlap = {vol:.2f} mm^3")
    if not ok:
        failures.append(name)


def box(x0, x1, y0, y1, z0, z1):
    m = trimesh.creation.box(extents=[x1 - x0, y1 - y0, z1 - z0])
    m.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    return m


def pin_at(z0):
    p = trimesh.creation.cylinder(radius=pin_d / 2, height=48.0)
    p.apply_transform(trimesh.transformations.translation_matrix([pin_x, 0, z0 + 24]))
    return p


back_pin_mid = z_back_outer + cheek_t / 2
front_pin_mid = z_front_inner + cheek_t / 2
print("pin channel open in back cheek:", not bool(back.contains([[pin_x, 0, back_pin_mid]])[0]))
print("pin channel open in front jaw:", not bool(jaw.contains([[pin_x, 0, front_pin_mid]])[0]))
if bool(back.contains([[pin_x, 0, back_pin_mid]])[0]):
    failures.append("pin channel blocked in back cheek")


def bore_radius(z, theta):
    rs = np.arange(0.0, acme_r_max + 1.0, 0.05) + 0.025
    pts = np.column_stack([
        socket_cx + rs * math.cos(theta),
        rs * math.sin(theta),
        np.full_like(rs, z),
    ])
    inside = back.contains(pts)
    return float(rs[np.argmax(inside)]) if inside.any() else None


# Helical thread regression checks: radius must vary with angle at fixed Z
# (annular rings would be constant) and repeat every acme_pitch.
z_probe = 3.037
theta_probe = math.radians(17.3)
radii = [bore_radius(z_probe, math.radians(deg)) for deg in range(0, 360, 45)]
helix_ok = (
    all(r is not None for r in radii)
    and min(radii) <= acme_r_min + 0.10
    and max(radii) >= acme_r_max - 0.10
)
print(f"[{'OK ' if helix_ok else 'FAIL'}] helical bore radius varies around Z: "
      f"{min(r for r in radii if r is not None):.2f}..{max(r for r in radii if r is not None):.2f} mm")
if not helix_ok:
    failures.append("ACME bore is not helical (radial variation check)")

r0 = bore_radius(z_probe, theta_probe)
r1 = bore_radius(z_probe + acme_pitch, theta_probe)
pitch_ok = r0 is not None and r1 is not None and abs(r0 - r1) <= 0.10
print(f"[{'OK ' if pitch_ok else 'FAIL'}] helix repeats at pitch {acme_pitch} mm: "
      f"r={r0:.2f} vs {r1:.2f} mm" if pitch_ok or (r0 is not None and r1 is not None)
      else f"[FAIL] helix pitch probe failed: r={r0} vs {r1}")
if not pitch_ok:
    failures.append("ACME bore helix pitch check")

roof_apex = thread_h + roof_h
roof_ok = (
    not bool(back.contains([[socket_cx, 0, roof_apex - 0.3]])[0])
    and bool(back.contains([[socket_cx, 0, roof_apex + 0.3]])[0])
)
print(f"[{'OK ' if roof_ok else 'FAIL'}] conical roof closes bore at Z={roof_apex:.2f} mm")
if not roof_ok:
    failures.append("ACME socket roof closure check")

y_half_frame = saddle_len / 2 * 6.5  # 482.6 mm Langstroth frame, extends past saddle
top_bar = box(0, 19, -y_half_frame, y_half_frame, z_back_inner, z_back_inner + 27)
bot_bar = box(0, 19, -y_half_frame, y_half_frame, z_back_inner, z_back_inner + 19)
comb = box(-60, 0, -100, 100, z_comb_lo + 1.0, z_comb_hi - 1.0)

check("back vs jaw", back, jaw)
check("back vs top_bar", back, top_bar)
check("jaw vs top_bar", jaw, top_bar)
check("back vs bot_bar", back, bot_bar)
check("jaw vs bot_bar", jaw, bot_bar)
check("back vs comb", back, comb)
check("jaw vs comb", jaw, comb)
check("pin (flush) vs back", pin_at(z_back_outer), back)
check("pin (flush) vs jaw", pin_at(z_back_outer), jaw)

deep = abs(intersection([pin_at(z_back_outer - 2.0), back], engine="manifold").volume)
print(f"[INFO] pin (deep) vs back: overlap = {deep:.2f} mm^3 "
      "(socket collar blocks back protrusion; insert pin from front)")

sys.exit(1 if failures else 0)
