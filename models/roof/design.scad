// roof — faithful migration of roof.scad (hive entrance awning).
// Units: millimeters. Original modeled upright (plate in Y-Z); reoriented FLAT
// (100 x 20 x ~26) so mount holes print vertically with no supports.

$fn = 64;
eps = 0.05;

roof_length = 100;
roof_width = 2;
roof_height = 20;
roof_hole_d = 4;

module roof_upright() {
    difference() {
        cube([roof_width, roof_height, roof_length], center = true);
        translate([0, -4, 45])
            rotate([0, 90, 0]) cylinder(d = roof_hole_d, h = 6, center = true);
        translate([0, -4, -45])
            rotate([0, 90, 0]) cylinder(d = roof_hole_d, h = 6, center = true);
    }

    translate([0, -3, 0]) rotate([-5, 0, 0]) cube([25, 2, 40]);
    translate([0, -1, 1]) rotate([-175, 0, 0]) cube([25, 2, 41]);
    translate([0, -1, -1.5]) cube([25, 3, 3]);
}

// Flat print orientation: plate face down, pitched roof up.
translate([roof_length / 2, roof_height / 2, roof_width / 2])
    rotate([0, -90, 0])
        roof_upright();
