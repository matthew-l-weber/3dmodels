// mini-push-switch-extension — parametric rebuild of Mini_Push_Switch_Extension_6.stl.
// Units: millimeters. 6 mm square shaft on a round d6 flange; d3.5 socket underneath
// fits over the switch button (test-fit; see specs). Rebuilt centered; original was
// offset at x 24..30, y -9..-3. Prints flange-down as modeled, no supports.

$fn = 64;
eps = 0.05;

flange_d = 6.0;
flange_h = 3.0;
shaft_w = 4.0;
shaft_h = 6.0;
socket_d = 3.5;
socket_h = 3.0;   // through the flange; test-fit against the real button

difference() {
    union() {
        cylinder(d = flange_d, h = flange_h);
        translate([-shaft_w / 2, -shaft_w / 2, flange_h - eps])
            cube([shaft_w, shaft_w, shaft_h + eps]);
    }
    translate([0, 0, -eps])
        cylinder(d = socket_d, h = socket_h + eps);
}
