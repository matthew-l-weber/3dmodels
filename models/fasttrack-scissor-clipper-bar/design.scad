// Parametric OpenSCAD model for Rubbermaid FastTrack Scissors & Clipper 3-Peg Hook Bar
// Print plate includes: 1x 3-peg horizontal bar (flat on back) + 2x side-printed FastTrack dovetail clips
// Units: millimeters

$fn = 64;
eps = 0.05;

// --- Bar Parameters ---
bar_width         = 140.0;
bar_height        = 58.0;
bar_t             = 10.0;   // Thickness of bar backplate
peg_count         = 3;
peg_spacing       = 45.0;   // Center-to-center spacing
peg_r             = 4.0;    // 8 mm diameter pegs
peg_proj          = 26.0;   // Horizontal projection from bar front
peg_tip_len       = 14.0;   // Upturned tip length
peg_tip_angle     = 35.0;   // Degrees upward (<= 45 deg overhang)
peg_y             = 24.0;   // Height of peg base on bar

// --- Shared FastTrack Dovetail Clip Parameters ---
clip_width        = 25.0;   // Z-height of side-printed clip
clip_spine_t      = 4.5;
clip_drop_y       = 95.0;   // Total spine height (bridges 76.2 mm pitch)
hook_tongue_h     = 9.0;
hook_tongue_t     = 4.0;
hook_chamfer      = 1.5;
slot_neck_gap     = 6.5;
hook_neck_t       = 5.5;
hook_neck_bottom_y = 89.5;  // Top of neck = 95.0

// Dovetail geometry (14 -> 22 mm @ 45 deg, 4.0 mm deep)
dt_neck_w         = 14.0;
dt_depth          = 4.0;
dt_len            = 50.0;   // Vertical length of dovetail
dt_y_start        = 20.0;   // Starts 20 mm from bottom of clip
dt_clearance      = 0.25;   // Slip-fit clearance per side

// Dovetail socket positions along bar X
clip_x_positions  = [22.0, bar_width - 22.0];

// 2D side-printed FastTrack clip profile (XY plane)
module fasttrack_clip_2d() {
    union() {
        // Spine
        square([clip_spine_t, hook_neck_bottom_y + hook_neck_t]);
        // Neck
        translate([-(slot_neck_gap + hook_tongue_t), hook_neck_bottom_y])
            square([slot_neck_gap + hook_tongue_t + eps, hook_neck_t]);
        // Tongue with 45-deg chamfer
        tx = -(slot_neck_gap + hook_tongue_t);
        tb = hook_neck_bottom_y + hook_neck_t - eps;
        tt = hook_neck_bottom_y + hook_neck_t + hook_tongue_h;
        polygon(points = [
            [tx, tb],
            [tx + hook_tongue_t, tb],
            [tx + hook_tongue_t, tt - hook_chamfer],
            [tx + hook_tongue_t - hook_chamfer, tt],
            [tx + hook_chamfer, tt],
            [tx, tt - hook_chamfer]
        ]);
        // Inner fillet
        translate([0, hook_neck_bottom_y])
            difference() {
                translate([-2.5, -2.5]) square([2.5 + eps, 2.5 + eps]);
                translate([-2.5, -2.5]) circle(r = 2.5);
            }
    }
}

// 3D side-printed FastTrack dovetail clip (Z = 0 .. clip_width)
module fasttrack_clip_3d() {
    union() {
        linear_extrude(height = clip_width, convexity = 10)
            fasttrack_clip_2d();

        // Dovetail tenon on +X face (X = clip_spine_t .. clip_spine_t + dt_depth)
        // Cross-section in XZ: neck dt_neck_w centered at Z = clip_width/2, flaring 45 deg outward
        zc = clip_width / 2;
        dt_outer_w = dt_neck_w + 2 * dt_depth;
        translate([0, dt_y_start + dt_len, 0])
            rotate([90, 0, 0])
                linear_extrude(height = dt_len, convexity = 10)
                    polygon(points = [
                        [clip_spine_t - eps, zc - dt_neck_w / 2],
                        [clip_spine_t + dt_depth, zc - dt_outer_w / 2],
                        [clip_spine_t + dt_depth, zc + dt_outer_w / 2],
                        [clip_spine_t - eps, zc + dt_neck_w / 2]
                    ]);
    }
}

// Dovetail socket cutout (for bar lying flat on rear face at Z = 0, slot opens at Z = 0)
module dovetail_socket_cutout(cx, y_max) {
    nw = dt_neck_w + 2 * dt_clearance;
    ow = nw + 2 * (dt_depth + 0.3);
    d  = dt_depth + 0.3;
    // Extrude along Y from -eps to y_max (closed stop at y_max)
    translate([cx, y_max, 0])
        rotate([90, 0, 0])
            linear_extrude(height = y_max + eps, convexity = 10)
                polygon(points = [
                    [-ow / 2, -eps],
                    [ ow / 2, -eps],
                    [ nw / 2, d],
                    [-nw / 2, d]
                ]);
}

// Single upturned peg (pointing +Z from bar front at Z = bar_t)
module hook_peg() {
    union() {
        // Base fillet collar
        cylinder(h = 4.0, r1 = peg_r + 2.5, r2 = peg_r);
        // Main shaft
        cylinder(h = peg_proj, r = peg_r);
        // Rounded elbow + upturned tip (angled +Y by peg_tip_angle)
        translate([0, 0, peg_proj]) {
            sphere(r = peg_r);
            rotate([-peg_tip_angle, 0, 0]) {
                cylinder(h = peg_tip_len, r = peg_r);
                translate([0, 0, peg_tip_len])
                    sphere(r = peg_r);
            }
        }
    }
}

// Complete 3-peg bar (flat on Z = 0)
module scissor_clipper_bar() {
    difference() {
        union() {
            // Chamfered/rounded bar body
            hull() {
                for (px = [4.0, bar_width - 4.0], py = [4.0, bar_height - 4.0]) {
                    translate([px, py, 0])
                        cylinder(h = bar_t, r = 4.0);
                }
            }
            // 3 pegs on +Z face
            start_x = (bar_width - (peg_count - 1) * peg_spacing) / 2;
            for (i = [0 : peg_count - 1]) {
                translate([start_x + i * peg_spacing, peg_y, bar_t - eps])
                    hook_peg();
            }
        }
        // Two vertical dovetail sockets on Z = 0 face (open at bottom Y = 0, closed stop at Y = bar_height - 6)
        for (cx = clip_x_positions) {
            dovetail_socket_cutout(cx, bar_height - 6.0);
        }
    }
}

// Full print plate: bar + 2x side-printed FastTrack clips
union() {
    scissor_clipper_bar();
    translate([16.0, bar_height + 16.0, 0])
        fasttrack_clip_3d();
    translate([16.0 + 35.0, bar_height + 16.0, 0])
        fasttrack_clip_3d();
}
