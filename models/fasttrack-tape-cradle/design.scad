// Parametric OpenSCAD model for Rubbermaid FastTrack Slatwall Drop-In Tape Cradle
// Designed to print flat on its side (XY plane = side profile, Z = cradle width)
// so continuous perimeter loops run from the slatwall hook through the cradle.
// Units: millimeters

$fn = 96;
eps = 0.05;

// --- Capacity & Variant Parameters ---
cradle_width      = 60.0;   // Total Z height / width (60 mm = 1x 2-in roll or 2x 1-in rolls; set 12.0 for test-fit slice)
include_base_cheek = true;  // Adds a flat side cheek at Z = 0 (resting on build plate, zero overhang)
base_cheek_t      = 2.4;    // Thickness of Z = 0 side cheek (>= 1.2 mm)
top_retainer_lip  = 2.0;    // 45-deg inward retention chamfer at Z = cradle_width (0 to disable)

// --- Rubbermaid FastTrack Slatwall Hook Parameters ---
hook_tongue_h     = 9.0;    // Vertical engagement lip behind upper slat
hook_tongue_t     = 4.0;    // Thickness of vertical hook tongue
hook_chamfer      = 1.5;    // 45-deg entry chamfer on top of tongue
slot_neck_gap     = 6.5;    // Horizontal gap between tongue inner face and backplate rear face
hook_neck_t       = 5.5;    // Vertical thickness of horizontal neck bridging into slot
backplate_t       = 5.0;    // Spine thickness
hook_neck_bottom_y = 95.0;  // Height of neck underside above cradle bottom (spans 76.2 mm FastTrack pitch)

// --- Lower Second-Notch Stabilizer Tab ---
include_lower_tab = true;   // Adds a non-latching square tab into the second notch below
slat_pitch_y      = 76.2;   // 3 in center-to-center FastTrack groove pitch
lower_tab_h       = 6.5;    // Vertical height of stabilizer tab (fits ~8-9 mm slot)
lower_tab_depth   = 8.0;    // Depth protruding into -X slot (no upward latch)
lower_tab_chamfer = 1.0;    // Entry chamfer on rear tip for easy insertion

// --- Drop-In Cradle Parameters ---
cradle_r_in       = 58.0;   // 116 mm inner diameter (fits up to ~115 mm OD 2-in duct/packing tape)
cradle_wall_t     = 4.5;    // Cradle wall thickness
front_lip_h       = 22.0;   // Height of front retaining lip above inner trough floor

// Derived geometry
cradle_r_out = cradle_r_in + cradle_wall_t;
cx = backplate_t + cradle_r_in;
cy = cradle_r_out;
lip_top_y = cradle_wall_t + front_lip_h;

// Angle on the front side of the cradle circle where the front lip terminates
// cy - lip_top_y = cradle_r_in * cos(theta) -> sin/cos in standard coords:
// Point on circle at angle alpha (from -90 deg bottom, going CCW toward 0 deg right):
// y = cy + R * sin(alpha), so sin(alpha) = (lip_top_y - cy) / cradle_r_in
lip_sin = (lip_top_y - cy) / cradle_r_in;
lip_alpha = asin(max(-0.99, min(0.99, lip_sin))); // negative angle in [-90, 0]

// 2D Side Profile of the Hook + Backplate + Cradle
module side_profile_2d() {
    union() {
        // 1. Backplate spine (from Y = 0 up to top of hook neck)
        // Extends slightly down to Y = 0 so the lower stabilizer foot sits flat against the wall
        spine_top_y = hook_neck_bottom_y + hook_neck_t;
        square([backplate_t, spine_top_y]);

        // 2. FastTrack Hook Neck & Tongue (extends to -X behind wall plane X=0)
        // Neck bridge
        translate([-(slot_neck_gap + hook_tongue_t), hook_neck_bottom_y])
            square([slot_neck_gap + hook_tongue_t + eps, hook_neck_t]);

        // Upward tongue with 45-deg entry chamfer at the top
        tongue_x = -(slot_neck_gap + hook_tongue_t);
        tongue_base_y = hook_neck_bottom_y + hook_neck_t - eps;
        tongue_top_y = hook_neck_bottom_y + hook_neck_t + hook_tongue_h;
        polygon(points = [
            [tongue_x, tongue_base_y],
            [tongue_x + hook_tongue_t, tongue_base_y],
            [tongue_x + hook_tongue_t, tongue_top_y - hook_chamfer],
            [tongue_x + hook_tongue_t - hook_chamfer, tongue_top_y],
            [tongue_x + hook_chamfer, tongue_top_y],
            [tongue_x, tongue_top_y - hook_chamfer]
        ]);

        // Inner fillet at hook neck-to-backplate corner for strength
        translate([0, hook_neck_bottom_y])
            difference() {
                translate([-2.5, -2.5])
                    square([2.5 + eps, 2.5 + eps]);
                translate([-2.5, -2.5])
                    circle(r = 2.5);
            }

        // 2b. Lower Second-Notch Stabilizer Tab (straight non-latching square into -X)
        if (include_lower_tab) {
            tab_cy = hook_neck_bottom_y + hook_neck_t / 2 - slat_pitch_y;
            tab_b  = tab_cy - lower_tab_h / 2;
            tab_t  = tab_cy + lower_tab_h / 2;
            polygon(points = [
                [eps, tab_b],
                [-lower_tab_depth + lower_tab_chamfer, tab_b],
                [-lower_tab_depth, tab_b + lower_tab_chamfer],
                [-lower_tab_depth, tab_t - lower_tab_chamfer],
                [-lower_tab_depth + lower_tab_chamfer, tab_t],
                [eps, tab_t]
            ]);
        }

        // 3. Cradle U-Trough (from backplate tangent at 180 deg, through -90 deg bottom, to lip_alpha)
        cradle_arc_2d(cradle_r_in, cradle_r_out, 180, 360 + lip_alpha);

        // Rounded cap on the front retaining lip
        lip_mid_r = (cradle_r_in + cradle_r_out) / 2;
        translate([cx + lip_mid_r * cos(lip_alpha), cy + lip_mid_r * sin(lip_alpha)])
            circle(r = cradle_wall_t / 2);

        // Solid gusset under the back-bottom curve of the cradle to meet the lower foot at (0, 0),
        // with a weight-saving truss cutout (leaving >= 5.0 mm walls)
        difference() {
            translate([backplate_t - eps, 0])
                square([cradle_r_in + eps, cy]);
            translate([cx, cy])
                circle(r = cradle_r_in + eps);
            // Keep only the back half (X <= cx) so we don't fill under the front curve
            translate([cx, -eps])
                square([cradle_r_out + 10, cy + 2 * eps]);
            // Weight-saving truss cutout inside the gusset (offset inward by 5.5 mm from all edges)
            offset(r = -5.5)
                difference() {
                    translate([backplate_t, 0])
                        square([cradle_r_in, cy]);
                    translate([cx, cy])
                        circle(r = cradle_r_out);
                    translate([cx, -eps])
                        square([cradle_r_out + 10, cy + 2 * eps]);
                }
        }
    }
}

// Helper: 2D thick circular arc from start_deg to end_deg (CCW)
module cradle_arc_2d(r_in, r_out, start_deg, end_deg, steps = 72) {
    outer_pts = [
        for (i = [0 : steps])
            let(a = start_deg + (end_deg - start_deg) * i / steps)
            [cx + r_out * cos(a), cy + r_out * sin(a)]
    ];
    inner_pts = [
        for (i = [steps : -1 : 0])
            let(a = start_deg + (end_deg - start_deg) * i / steps)
            [cx + r_in * cos(a), cy + r_in * sin(a)]
    ];
    polygon(points = concat(outer_pts, inner_pts));
}

// 2D filled cradle interior pocket (for Z = 0 base cheek)
module cradle_cheek_2d() {
    steps = 72;
    start_deg = 180;
    end_deg = 360 + lip_alpha;
    arc_pts = [
        for (i = [0 : steps])
            let(a = start_deg + (end_deg - start_deg) * i / steps)
            [cx + cradle_r_out * cos(a), cy + cradle_r_out * sin(a)]
    ];
    // Close straight across from front lip top to backplate at cy
    polygon(points = concat(
        [[backplate_t - eps, cy]],
        arc_pts
    ));
}

module fasttrack_tape_cradle() {
    union() {
        // Main extruded body
        linear_extrude(height = cradle_width, convexity = 10)
            side_profile_2d();

        // Optional flat side cheek at Z = 0 (zero overhang, prints directly on bed)
        if (include_base_cheek) {
            linear_extrude(height = base_cheek_t, convexity = 10)
                cradle_cheek_2d();
        }

        // Optional 45-deg inward retention lip at top edge (Z = cradle_width)
        // Uses hull/extrude taper so overhang is exactly 45 deg (support-free)
        if (top_retainer_lip > 0) {
            translate([0, 0, cradle_width - top_retainer_lip])
                difference() {
                    linear_extrude(height = top_retainer_lip, convexity = 10)
                        cradle_arc_2d(cradle_r_in - top_retainer_lip, cradle_r_in + 0.5, 180, 360 + lip_alpha);
                    // Carve 45-deg chamfer from bottom of lip (r_in) to top (r_in - top_retainer_lip)
                    // Wait: simpler with a conical/frustum-like cut or 2D-to-2D? Let's use a clean polyhedral/frustum cut:
                    // At z=0, inner radius is cradle_r_in; at z=top_retainer_lip, inner radius is cradle_r_in - top_retainer_lip.
                    translate([cx, cy, -eps])
                        cylinder(
                            h = top_retainer_lip + 2 * eps,
                            r1 = cradle_r_in + eps,
                            r2 = cradle_r_in - top_retainer_lip + eps
                        );
                }
        }
    }
}

fasttrack_tape_cradle();
