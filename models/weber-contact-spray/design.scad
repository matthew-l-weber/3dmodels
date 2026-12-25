// weber-contact-spray — import wrap of output.stl (Weber contact/nameplate stencil plate).
// Units: millimeters. Original already rests at Z=0 in the positive octant; geometry
// unchanged at print_scale=1. The as-authored plate is 242.118 mm wide, which exceeds
// the 220 mm Ender 3 v2 bed — scale down with -D print_scale=0.9 (217.9 mm) to fit.

$fn = 64;
eps = 0.05;

/* [Plate] */
print_scale = 1.0; // [0.5:0.01:1] overall scale (also scales the 5 mm thickness)

module weber_contact_spray() {
    scale(print_scale)
        import("reference/original-weber-contact-spray.stl", convexity = 10);
}

weber_contact_spray();
