// bee-entrance — one model for the Bee/Bee1/Bee_Entrance design family.
// Units: millimeters. The trio shares one design (identical 2662-tri topology) with
// per-size feature tuning (59% vertex overlap), so each variant imports its OWN
// original for exact fidelity, grounded flat for support-free printing.
// source_variant: 0 = Bee1 180 x 76 x 52 (default), 1 = Bee 194.68 x 127.98 x 52,
//   2 = Bee_Entrance rotated flat 180 x 76 x 52.
// Other variants: openscad -D source_variant=N (see README).

source_variant = 0;

if (source_variant == 0) {
    // Bee1 spans X -93.12..86.95, Y -44.83..31.34; shift to positive octant.
    translate([93.13, 44.84, 0])
        import("reference/original-bee1.stl", convexity = 10);
} else if (source_variant == 1) {
    // Bee spans X -100.43..94.25, Y -70.73..57.25; shift to positive octant.
    translate([100.44, 70.74, 0])
        import("reference/original-bee.stl", convexity = 10);
} else {
    // Bee_Entrance spans X +/-90, Y -52..0, Z -38..38; rotate flat, ground.
    translate([90, 38, 0]) rotate([-90, 0, 0])
        import("reference/original-bee-entrance.stl", convexity = 10);
}
