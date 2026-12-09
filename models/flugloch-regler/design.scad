// flugloch-regler-links — import wrap of Flugloch_Regler_Links.stl (entrance slider shim).
// Units: millimeters. The original .scad stub imports an absolute host path that no
// longer resolves; this wrap imports the STL by relative path instead. Geometry kept
// byte-identical (thin 2-piece shim set, already grounded).

import("reference/original-flugloch-regler-links.stl", convexity = 10);
