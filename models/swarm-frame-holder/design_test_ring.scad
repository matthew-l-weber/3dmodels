// 15 mm 3/4"-5 ACME female helical thread test ring for a painter's / broom pole.
// Through-bored with the exact same acme_clearance_d / helical bore as design.scad — print this first
// in your final filament (PETG/ASA), screw onto your pole by hand, and tune
// acme_clearance_d by +/- 0.10 mm until it turns smoothly without wobble.
// Units: millimeters

include <acme_thread.scad>

$fn = 96;
eps = 0.05;
test_ring_h      = 15.0;   // [10.0:1.0:25.0] ~3 engaged turns
test_ring_r_out  = 15.5;   // must match socket_r_out in saddle_params.scad (31 mm OD)

difference() {
    union() {
        // 1 mm 45 deg bottom outer chamfer + main ring
        translate([0, 0, 0])
            cylinder(h = 1.0 + eps, r1 = test_ring_r_out - 1.0, r2 = test_ring_r_out);
        translate([0, 0, 1.0 - eps])
            cylinder(h = test_ring_h - 1.0 + eps, r = test_ring_r_out);
    }
    // Two thumb-grip flats on opposite sides
    translate([-test_ring_r_out - eps, test_ring_r_out - 2.0, -eps])
        cube([2 * (test_ring_r_out + eps), 4.0 + eps, test_ring_h + 2 * eps]);
    translate([-test_ring_r_out - eps, -test_ring_r_out - 2.0 - eps, -eps])
        cube([2 * (test_ring_r_out + eps), 4.0 + eps, test_ring_h + 2 * eps]);

    // Female 3/4"-5 ACME helical thread (through bore, +eps overrun removes top skin)
    acme_bore_cutter(test_ring_h + eps);
}
