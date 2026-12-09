// queen-cell-cage — import wrap of queencellcage_v3.stl (Printables download).
// Units: millimeters. Original floats 1.27 mm above Z=0; this grounds it.
// No geometry changes; push-in spiked cell cage printed as-is.

ground_drop = 1.27;

translate([0, 0, -ground_drop])
    import("reference/original-queencellcage-v3.stl", convexity = 10);
