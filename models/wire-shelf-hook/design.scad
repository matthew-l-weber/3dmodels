// wire-shelf-hook — parametric rebuild of Wire_Shelf_Hook.stl (double-catch hook)
// Units: millimeters. 2D profile (X = width, Y = height) extruded flat: 35 x 54 x 10.

$fn = 64;
eps = 0.05;

// --- Strap ---
strap_t = 3.0;
depth = 10.0;          // print Z height

// --- Big J-hook (outer circle + offset inner cutout = reinforced bend) ---
bend_out_r = 13.0;
bend_in_r = 10.0;
bend_in_dy = 2.0;      // inner center lifted -> thicker base
arm_l_x0 = -13.0;
arm_l_x1 = -10.0;
arm_top_z = 16.5;
spine_x0 = 10.0;
spine_x1 = 13.0;
spine_top_z = 38.5;

// --- Top wire clip (mouth opens downward) ---
clip_top_z0 = 38.5;
clip_top_z1 = 41.0;
clip_x1 = 21.0;
mouth_x0 = 13.0;
mouth_x1 = 17.5;
lip_z0 = 28.5;

// --- Mid lug (second wire catch, rounded) ---
lug_x0 = 12.0;         // embedded 1 mm into spine
lug_x1 = 21.0;
lug_z0 = 16.0;
lug_z1 = 21.5;
lug_r = 1.5;

module hook_profile() {
    difference() {
        union() {
            // Bend outer + arms + spine.
            circle(r = bend_out_r);
            translate([arm_l_x0, 0]) square([strap_t, arm_top_z]);
            translate([spine_x0, 0]) square([strap_t, spine_top_z]);
            // Left arm round cap.
            translate([(arm_l_x0 + arm_l_x1) / 2, arm_top_z]) circle(r = strap_t / 2);
            // Top bar + clip lip with round tip.
            translate([spine_x0, clip_top_z0]) square([clip_x1 - spine_x0, clip_top_z1 - clip_top_z0]);
            translate([mouth_x1, lip_z0]) square([clip_x1 - mouth_x1, clip_top_z0 - lip_z0 + eps]);
            translate([(mouth_x1 + clip_x1) / 2, lip_z0]) circle(r = (clip_x1 - mouth_x1) / 2);
            // Mid lug (rounded rect via minkowski).
            minkowski() {
                translate([lug_x0 + lug_r, lug_z0 + lug_r])
                    square([lug_x1 - lug_x0 - 2 * lug_r, lug_z1 - lug_z0 - 2 * lug_r]);
                circle(r = lug_r);
            }
        }
        // Bend inner cutout (offset upward -> 5 mm base, 3 mm sides).
        translate([0, bend_in_dy]) circle(r = bend_in_r);
    }
}

translate([13.0, 13.0, 0])   // ground: shape (x -13.., z -13..) -> footprint 35 x 54
    linear_extrude(height = depth)
        hook_profile();
