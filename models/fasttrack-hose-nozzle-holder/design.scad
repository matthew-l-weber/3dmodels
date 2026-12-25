// Parametric OpenSCAD model for Rubbermaid FastTrack Watering Hose Nozzle Holder
// Print plate includes: 1x U-fork holder (upside-down, Z=0 = top of shelf) + 1x side-printed FastTrack clip
// Units: millimeters

$fn = 64;
eps = 0.05;

// --- Holder Parameters ---
holder_w          = 80.0;
holder_depth      = 70.0;
shelf_t           = 6.0;
back_t            = 10.0;
back_h            = 60.0;
slot_w            = 30.0;   // Fits ~26.5 mm 3/4" GHT collar / quick-connect
slot_depth        = 42.0;   // From front edge inward
gusset_t          = 6.0;
peg_r             = 3.0;    // 6 mm side peg for hose washers / adapter
peg_len           = 16.0;

// --- Shared FastTrack Dovetail Clip Parameters ---
clip_width        = 25.0;
clip_spine_t      = 4.5;
hook_tongue_h     = 9.0;
hook_tongue_t     = 4.0;
hook_chamfer      = 1.5;
slot_neck_gap     = 6.5;
hook_neck_t       = 5.5;
hook_neck_bottom_y = 89.5;

dt_neck_w         = 14.0;
dt_depth          = 4.0;
dt_len            = 50.0;
dt_y_start        = 20.0;
dt_clearance      = 0.25;

module fasttrack_clip_2d() {
    union() {
        square([clip_spine_t, hook_neck_bottom_y + hook_neck_t]);
        translate([-(slot_neck_gap + hook_tongue_t), hook_neck_bottom_y])
            square([slot_neck_gap + hook_tongue_t + eps, hook_neck_t]);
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
        translate([0, hook_neck_bottom_y])
            difference() {
                translate([-2.5, -2.5]) square([2.5 + eps, 2.5 + eps]);
                translate([-2.5, -2.5]) circle(r = 2.5);
            }
    }
}

module fasttrack_clip_3d() {
    union() {
        linear_extrude(height = clip_width, convexity = 10)
            fasttrack_clip_2d();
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

// Vertical dovetail socket on Y = 0 face, open at Z = back_h (bottom when mounted), closed stop at Z = 0..6
module vertical_dovetail_socket(cx, z_start, z_end) {
    nw = dt_neck_w + 2 * dt_clearance;
    ow = nw + 2 * (dt_depth + 0.3);
    d  = dt_depth + 0.3;
    translate([cx, 0, z_start])
        linear_extrude(height = z_end - z_start + eps, convexity = 10)
            polygon(points = [
                [-ow / 2, -eps],
                [ ow / 2, -eps],
                [ nw / 2, d],
                [-nw / 2, d]
            ]);
}

module hose_nozzle_holder() {
    difference() {
        union() {
            // Horizontal shelf with rounded front corners (at Z = 0 .. shelf_t)
            linear_extrude(height = shelf_t, convexity = 10)
                difference() {
                    hull() {
                        square([holder_w, 10.0]);
                        translate([6.0, holder_depth - 6.0]) circle(r = 6.0);
                        translate([holder_w - 6.0, holder_depth - 6.0]) circle(r = 6.0);
                    }
                    // U-slot cutout for hose nozzle neck
                    slot_r = slot_w / 2;
                    slot_back_y = holder_depth - slot_depth + slot_r;
                    translate([holder_w / 2, slot_back_y])
                        circle(r = slot_r);
                    translate([holder_w / 2 - slot_r, slot_back_y])
                        square([slot_w, slot_depth + eps]);
                }

            // Backplate rising in +Z
            cube([holder_w, back_t, back_h]);

            // Two 45-deg side gussets (Y = back_t .. back_t + 54, Z = shelf_t .. back_h)
            g_span = back_h - shelf_t;
            for (gx = [0, holder_w - gusset_t]) {
                translate([gx, back_t - eps, shelf_t - eps])
                    rotate([90, 0, 90])
                        linear_extrude(height = gusset_t, convexity = 10)
                            polygon(points = [
                                [0, 0],
                                [g_span, 0],
                                [0, g_span]
                            ]);
            }

            // Small side washer/adapter peg on right cheek (45 deg upward in +Z)
            translate([holder_w - eps, back_t + 14.0, 14.0])
                rotate([0, 45, 0]) {
                    cylinder(h = peg_len, r = peg_r);
                    translate([0, 0, peg_len])
                        sphere(r = peg_r);
                }
        }

        // Vertical dovetail socket on Y = 0 rear face (closed stop at Z = 0..6, open at Z = back_h)
        vertical_dovetail_socket(holder_w / 2, 6.0, back_h);
    }
}

// Print plate: holder + 1x side-printed FastTrack clip
union() {
    hose_nozzle_holder();
    translate([holder_w + 22.0, 0, 0])
        fasttrack_clip_3d();
}
