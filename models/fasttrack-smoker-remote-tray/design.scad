// Parametric OpenSCAD model for Rubbermaid FastTrack Shallow Smoker Remote Tray
// Print plate includes: 1x shallow tilted tray (upright, Z=0 = flat bottom) + 1x side-printed FastTrack clip
// Units: millimeters

$fn = 64;
eps = 0.05;

// --- Tray Parameters ---
tray_w            = 100.0;  // Outer width (92 mm inner)
tray_depth        = 56.0;   // Outer depth (10 mm backplate + 42 mm pocket + 4 mm front wall)
back_t            = 10.0;
back_h            = 60.0;
wall_t            = 4.0;
front_lip_h       = 16.0;
floor_min_t       = 4.0;
tilt_deg          = 6.0;    // Gentle back tilt on inner floor
notch_w           = 12.0;   // Side cable/lanyard notch width
notch_z           = 8.0;    // Floor of side notch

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

// Vertical dovetail socket on Y = 0 face, open at Z = 0 (bottom), closed stop at Z = 54..60 (top)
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

module smoker_remote_tray() {
    pocket_d = tray_depth - back_t - wall_t;
    tilt_rise = pocket_d * tan(tilt_deg);

    difference() {
        union() {
            // Outer tray shell (flat bottom Z=0 .. front_lip_h)
            cube([tray_w, tray_depth, front_lip_h]);
            // Tall backplate (Z=0 .. back_h)
            cube([tray_w, back_t, back_h]);
        }

        // Hollow inner pocket with 6-deg back-tilted floor
        // At Y = back_t, floor Z = floor_min_t; at Y = tray_depth - wall_t, floor Z = floor_min_t + tilt_rise
        translate([wall_t, 0, 0])
            rotate([90, 0, 90])
                linear_extrude(height = tray_w - 2 * wall_t, convexity = 10)
                    polygon(points = [
                        [back_t, floor_min_t],
                        [tray_depth - wall_t, floor_min_t + tilt_rise],
                        [tray_depth - wall_t, front_lip_h + 10.0],
                        [back_t, front_lip_h + 10.0]
                    ]);

        // Two rear dust/drain relief slots through the bottom floor
        for (sx = [wall_t + 4.0, tray_w - wall_t - 4.0 - 16.0]) {
            translate([sx, back_t + 2.0, -eps])
                cube([16.0, 3.0, floor_min_t + tilt_rise + 2 * eps]);
        }

        // Right-side cable / lanyard notch
        translate([tray_w - wall_t - eps, back_t + (pocket_d - notch_w) / 2, notch_z])
            cube([wall_t + 2 * eps, notch_w, front_lip_h + 2.0]);

        // Vertical dovetail socket on Y = 0 rear face (open at Z = 0, closed stop at Z = back_h - 6)
        vertical_dovetail_socket(tray_w / 2, -eps, back_h - 6.0);
    }
}

// Print plate: tray + 1x side-printed FastTrack clip
union() {
    smoker_remote_tray();
    translate([tray_w + 22.0, 0, 0])
        fasttrack_clip_3d();
}
