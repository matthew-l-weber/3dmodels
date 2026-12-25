// Parametric OpenSCAD wrapper for Bee Escape Cone
// Centers reference/original-escape-cone.stl at XY = (0, 0) grounded on Z = 0.0 mm.
// Units: millimeters

$fn = 64;

// Bounds: [[-23.0, -3.0, 0.0], [12.0, 32.0, 32.998]]
module escape_cone() {
    translate([5.5, -14.5, 0.0])
        import("reference/original-escape-cone.stl", convexity = 10);
}

escape_cone();
