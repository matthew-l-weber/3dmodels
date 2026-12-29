// Parametric OpenSCAD model — Swarm Reacher-style Bee Frame Holder (Front Jaw)
// Part 2 of 2: front cheek + front floor ledge (comb-relief split), captive M6 hex nut
// pocket for the clamping thumbscrew, and cross-pin hole above the frame bar.
// Mates with design.scad (back body + 3/4"-5 ACME socket) via a 4 mm dowel pin.
//
// Print orientation: flat on its outer cheek face (Z = 0), front ledge rising vertically.
// Zero unsupported overhangs, no supports required. PETG/ASA recommended.
// Units: millimeters

include <saddle_params.scad>

module hex_prism(af, h) {
    r = af / sqrt(3);  // circumradius from across-flats
    cylinder(h = h, r = r, $fn = 6);
}

module front_jaw() {
    difference() {
        union() {
            // 1. Cheek flat on the build plate (Z = 0 = outer face)
            translate([-floor_t, -y_half, 0])
                cube([cheek_x1 + floor_t, saddle_len, cheek_t]);

            // 2. Front floor ledge rising from the inner face to the comb relief gap
            // X = -floor_t .. 0; Z = cheek_t .. cheek_t + front_ledge_h
            translate([-floor_t, -y_half, cheek_t - eps])
                cube([floor_t, saddle_len, front_ledge_h + eps]);
        }

        // 3. Captive M6 hex nut pocket from the outer face (Z=0), leaving a >= 1.2 mm
        // shoulder at Z = nut_depth .. cheek_t so the nut cannot fall through.
        translate([screw_x, 0, -eps])
            hex_prism(nut_af, nut_depth + eps);

        // 4. M6 clearance hole through the remaining shoulder into the frame slot
        translate([screw_x, 0, -eps])
            cylinder(h = cheek_t + 2 * eps, r = screw_hole_d / 2);

        // 5. Cross-pin hole above the bar (aligns with the back cheek's pin hole)
        translate([pin_x, 0, -eps])
            cylinder(h = cheek_t + 2 * eps, r = pin_d / 2);
        // 0.8 mm 45 deg entry chamfer for the pin on the outer face
        translate([pin_x, 0, -eps])
            cylinder(h = 0.8 + eps, r1 = pin_d / 2 + 0.8, r2 = pin_d / 2);
    }
}

front_jaw();
