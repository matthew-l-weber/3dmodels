// Parametric OpenSCAD model — Swarm Reacher-style Bee Frame Holder (Back Body + ACME Socket)
// Part 1 of 2: back cheek, back floor ledge (comb-relief split), integrated 3/4"-5 ACME
// female pole socket, 45-deg support gussets, anti-rotation set-screw hole, QMP lure eyelet.
// Mates with design_front_jaw.scad via a 4 mm cross-pin above the frame bar.
//
// Print orientation: socket axis vertical (Z=0 = socket bottom rim on the build plate).
// Families of continuous XY perimeter loops wrap the U-arm cross-section; the single-start
// ACME helix prints upright and closes under a 45 deg conical roof. PETG/ASA recommended.
// Units: millimeters

include <saddle_params.scad>
include <acme_thread.scad>

// Roof height gives a <=45 deg self-supporting twist-cone ceiling above the thread.
roof_h = acme_r_max + 0.5;
assert(thread_h + roof_h <= socket_h - 0.2,
    str("socket_h too short for thread + roof: need >= ",
        thread_h + roof_h + 0.2, " mm, got ", socket_h));

// 45-deg triangular gusset supporting the +Y end of the back cheek
module gusset_plus_y() {
    p = [
        [gusset_x0, gusset_y0, gusset_z0],
        [gusset_x0, gusset_y0, socket_h + eps],
        [gusset_x0, y_half,    socket_h + eps],
        [gusset_x1, gusset_y0, gusset_z0],
        [gusset_x1, gusset_y0, socket_h + eps],
        [gusset_x1, y_half,    socket_h + eps]
    ];
    polyhedron(points = p, faces = [
        [0, 1, 2], [3, 5, 4],
        [0, 3, 4, 1], [1, 4, 5, 2], [0, 2, 5, 3]
    ]);
}

module back_body() {
    difference() {
    union() {
        // 1. Socket body: 1 mm 45 deg bottom outer chamfer + main collar cylinder
        difference() {
            union() {
                translate([socket_cx, 0, 0])
                    cylinder(h = 1.0 + eps, r1 = socket_r_out - 1.0, r2 = socket_r_out);
                translate([socket_cx, 0, 1.0 - eps])
                    cylinder(h = socket_h - 1.0 + eps, r = socket_r_out);
            }
            // Female 3/4"-5 ACME helical thread + 45 deg conical roof
            translate([socket_cx, 0, 0])
                acme_bore_cutter(thread_h, roof_h = roof_h);
            // Radial M4 anti-rotation set-screw hole through the +X collar wall
            translate([socket_cx + acme_major_d / 2 - 0.5, 0, lock_hole_z])
                rotate([0, 90, 0])
                    cylinder(h = socket_r_out - acme_major_d / 2 + 1.0 + 2 * eps,
                             r = lock_hole_d / 2);
        }

        // 2. 45-deg support gussets under the overhanging Y ends of the back cheek
        gusset_plus_y();
        mirror([0, 1, 0]) gusset_plus_y();

        // 3. Back cheek (horizontal plate resting on the socket top)
        translate([cheek_x0, -y_half, z_back_outer])
            cube([cheek_x1 - cheek_x0, saddle_len, cheek_t]);

        // 4. Back floor ledge (vertical plate under the bar; stops at the comb relief gap)
        // X = -floor_t .. 0, overlapping the back cheek by -cheek_x0 mm.
        translate([-floor_t, -y_half, z_back_outer])
            cube([floor_t, saddle_len, z_comb_lo - z_back_outer + eps]);

        // 5. QMP lure / zip-tie eyelet on the +Y cheek end
        if (lure_eyelet) {
            difference() {
                translate([2.0, y_half - eps, z_back_outer])
                    cube([14.0, 7.0, cheek_t]);
                translate([9.0, y_half + 3.5, z_back_outer - eps])
                    cylinder(h = cheek_t + 2 * eps, r = 2.5);
            }
        }

    } // end union

    // 6. Cross-pin hole through the back cheek (above the 19 mm frame bar).
    // Subtractive: the 4 mm pin must pass clean through to join both halves.
    // NOTE: the socket collar sits directly below (pin_x, 0), so the pin seats
    // flush at the back cheek face and inserts from the front only.
    translate([pin_x, 0, z_back_outer - eps])
        cylinder(h = cheek_t + 2 * eps, r = pin_d / 2);
    } // end difference
}

back_body();
