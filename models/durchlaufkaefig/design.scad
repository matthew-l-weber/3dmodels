// durchlaufkaefig — import wrap of DurchlaufKäfig-v2 transit cage + lid (Printables).
// Units: millimeters. Both parts float below Z=0 in the originals; this grounds them
// and lays cage + lid side by side for one print (mirrors the mailing-cage layout).

cage_lift = 57.356;   // measured: cage spans Z -57.356..0
lid_lift = 28.6;      // measured: lid spans Z -28.6..0
cage_w = 62.4;        // measured cage X extent
lid_dy = -3.8;        // centers 12.8-deep lid in 20.4-deep row (relative to outer shift)
gap = 6.0;

translate([1.2, 20.4, 0]) {
    translate([0, 0, cage_lift])
        import("reference/original-durchlaufkaefig-v2.stl", convexity = 10);
    translate([cage_w + gap, lid_dy, lid_lift])
        import("reference/original-durchlaufkaefig-v2-deckel.stl", convexity = 10);
}
