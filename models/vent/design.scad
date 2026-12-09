// vent — faithful migration of vent.scad (180 mm) / vent_small.scad (130 mm).
// Units: millimeters. Only length + mount-hole diameter differ between variants.
// Original modeled upright (plate in Y-Z); reoriented FLAT (180 x 30 x 16) so
// vent holes print vertically with no supports. Rib geometry kept exactly as drawn.
// Small variant: openscad -D vent_length=130 -D vent_mount_d=2.2 (see README).

$fn = 64;
eps = 0.05;

// --- Parameters (standard variant; see README for small) ---
vent_length = 180;
vent_mount_d = 2.0;
vent_width = 2;
vent_overhang = 15;
vent_height = 30;
vent_hole_d = 4;
vent_hole_pitch = 10;

module vent_upright() {
    difference() {
        cube([vent_width, vent_height, vent_length], center = true);
        translate([0, -vent_height / 2 + 4, vent_length / 2 - 5])
            rotate([0, 90, 0]) cylinder(d = vent_mount_d, h = 6, center = true);
        translate([0, -vent_height / 2 + 4, -vent_length / 2 + 5])
            rotate([0, 90, 0]) cylinder(d = vent_mount_d, h = 6, center = true);

        for (i = [0 : (vent_length / vent_hole_pitch)]) {
            translate([0, vent_height / 2, vent_length / 2 - i * vent_hole_pitch])
                rotate([0, 90, 0]) cylinder(d = vent_hole_d, h = 6, center = true);
            translate([0, vent_height / 2 - 10, vent_length / 2 - i * vent_hole_pitch])
                rotate([0, 90, 0]) cylinder(d = vent_hole_d, h = 6, center = true);
            translate([0, vent_height / 2 - 5, vent_length / 2 - 5 - i * vent_hole_pitch])
                rotate([0, 90, 0]) cylinder(d = vent_hole_d, h = 6, center = true);
            translate([0, vent_height / 2 - 15, vent_length / 2 - 5 - i * vent_hole_pitch])
                rotate([0, 90, 0]) cylinder(d = vent_hole_d, h = 6, center = true);
        }
    }

    translate([0, -8, vent_length / 4]) cube([vent_overhang, vent_width + 1, 4]);
    translate([0, -8, -vent_length / 4]) cube([vent_overhang, vent_width + 1, 4]);
    translate([8, -8, 0]) rotate([0, 0, 5])
        cube([vent_overhang, vent_width, vent_length - 20], center = true);
}

// Flat print orientation: plate face down, ribs up, holes vertical.
translate([vent_length / 2, vent_height / 2, vent_width / 2])
    rotate([0, -90, 0])
        vent_upright();
