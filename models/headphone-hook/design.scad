// headphone-hook — import wrap of headphone_hook2.1.stl (Thingiverse 5224165 by Zarnor).
// Units: millimeters. Original is grounded at Z=0 but sits in negative X/Y octant;
// this wrap only translates it to the positive octant. No geometry changes.

$fn = 64;
eps = 0.05;

/* [Wrap] */
// Measured original bounds: X -17..53.09, Y -67.173..-23.143, Z 0..30
x_shift = 17.0;
y_shift = 67.173;

module headphone_hook() {
    translate([x_shift, y_shift, 0])
        import("reference/original-headphone-hook.stl", convexity = 10);
}

headphone_hook();
