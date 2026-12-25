// Parametric OpenSCAD wrapper for Fan Foot (Thingiverse #68384 by spot1984)
// Centers the untouched reference STL at XY = (0, 0) grounded on Z = 0.0 mm.
// Units: millimeters

$fn = 64;

// Reference STL bounding box: [101.7021, -6.75, 0.0] to [117.5221, 90.0000, 20.0]
ref_cx = (101.7020874 + 117.5221100) / 2;
ref_cy = (-6.75 + 90.0000153) / 2;
ref_z_min = 0.0;

module fan_foot() {
    translate([-ref_cx, -ref_cy, -ref_z_min])
        import("reference/original-fan-foot.stl", convexity = 10);
}

fan_foot();
