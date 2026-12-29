// Shared 3/4"-5 ACME female pole-thread bore generator (axis = Z, Z=0 at socket mouth)
// Units: millimeters. Included by design.scad and design_test_ring.scad.
//
// Painter's / broom poles use 3/4 in x 5 TPI ACME (NOT the ASME standard 3/4-6 ACME):
//   basic major 19.05 mm, basic minor 13.97 mm, pitch 5.08 mm, 29 deg included angle.
// Class 2G nut limits: major 19.56-20.07 mm, minor 13.97-14.22 mm (Dependable Acme).
// We start at the 2G nut minimums and add diametral print clearance (0.60 mm default =
// 0.30 mm radial play, matching the Loftsmith printed-pole-socket default).
//
// The bore is a true single-start helical thread (right-hand): the radius profile is
// swept around Z with one full turn per acme_pitch. The previous axisymmetric
// rotate_extrude version produced annular rings, which block a helical pole thread.

/* [3/4"-5 ACME Thread Fit] */
acme_clearance_d = 0.60;   // [0.20:0.10:1.20] diametral clearance; dial in with the 15 mm test ring
acme_pitch       = 5.08;   // 5 TPI
acme_major_d     = 19.56 + acme_clearance_d;  // 2G nut major min + clearance (~20.16 mm)
acme_minor_d     = 13.97 + acme_clearance_d;  // 2G nut minor min + clearance (~14.57 mm)
acme_half_angle  = 14.5;   // 29 deg included ACME angle / 2

acme_r_min       = acme_minor_d / 2;
acme_r_max       = acme_major_d / 2;
acme_flank_axial = (acme_r_max - acme_r_min) * tan(acme_half_angle);
acme_crest_w     = 0.30 * acme_pitch;
acme_root_w      = acme_pitch - acme_crest_w - 2 * acme_flank_axial;

function acme_phase(u) =
    let (p = u - floor(u / acme_pitch) * acme_pitch)
    p < 0 ? p + acme_pitch : p;

// Female-thread bore radius at axial phase u (period = acme_pitch).
function acme_bore_radius(u) =
    let (p = acme_phase(u))
    p < acme_crest_w ? acme_r_min :
    p < acme_crest_w + acme_flank_axial ?
        acme_r_min + (acme_r_max - acme_r_min) * (p - acme_crest_w) / acme_flank_axial :
    p < acme_crest_w + acme_flank_axial + acme_root_w ?
        acme_r_max :
        acme_r_min + (acme_r_max - acme_r_min) * (acme_pitch - p) / acme_flank_axial;

// Solid cutter for the internal ACME bore.
//   thread_h          threaded depth from the mouth (Z=0)
//   roof_h            >0 adds a twisted-cone roof from the thread end up to an apex
//                     at thread_h + roof_h (use >= acme_r_max for <=45 deg overhang)
//   lead_in_h         45 deg counterbore/lead-in at Z=0
//   n_ang             angular samples per turn
//   layers_per_pitch  axial slices per thread pitch (helix smoothness)
module acme_bore_cutter(
    thread_h,
    z_eps = 0.05,
    roof_h = 0,
    lead_in_h = 1.0,
    n_ang = 96,
    layers_per_pitch = 32
) {
    n_layers = max(1, ceil(thread_h * layers_per_pitch / acme_pitch));

    // Cross-section at each height is the same radius profile rotated by the
    // right-hand helix twist (360 deg per acme_pitch). Points are ordered CCW.
    ring_verts = [
        for (j = [0 : n_layers])
            let(
                z = thread_h * j / n_layers,
                twist = 360 * z / acme_pitch
            )
            for (i = [0 : n_ang - 1])
                let(
                    u = acme_pitch * (n_ang - 1 - i) / n_ang,
                    r = acme_bore_radius(u),
                    a = -360 * u / acme_pitch + twist
                )
                [r * cos(a), r * sin(a), z]
    ];

    c_bot = len(ring_verts);
    c_top = c_bot + 1;
    top_pt = roof_h > 0 ? [0, 0, thread_h + roof_h] : [0, 0, thread_h];
    pts = concat(ring_verts, [[0, 0, 0], top_pt]);

    side_faces = [
        for (j = [0 : n_layers - 1])
            for (i = [0 : n_ang - 1])
                let(
                    i2 = (i + 1) % n_ang,
                    a = j * n_ang + i,
                    b = j * n_ang + i2,
                    c = (j + 1) * n_ang + i2,
                    d = (j + 1) * n_ang + i
                )
                [a, b, c, d]
    ];

    bottom_faces = [
        for (i = [0 : n_ang - 1])
            let(i2 = (i + 1) % n_ang)
            [c_bot, i2, i]
    ];

    top_faces = roof_h > 0
        ? [
            for (i = [0 : n_ang - 1])
                let(
                    i2 = (i + 1) % n_ang,
                    a = n_layers * n_ang + i,
                    b = n_layers * n_ang + i2
                )
                [a, b, c_top]
        ]
        : [
            for (i = [0 : n_ang - 1])
                let(
                    i2 = (i + 1) % n_ang,
                    a = n_layers * n_ang + i,
                    b = n_layers * n_ang + i2
                )
                [c_top, a, b]
        ];

    union() {
        polyhedron(
            points = pts,
            faces = concat(side_faces, bottom_faces, top_faces),
            convexity = 10
        );
        if (lead_in_h > 0)
            translate([0, 0, -z_eps])
                cylinder(
                    h = lead_in_h + z_eps,
                    r1 = acme_r_max + lead_in_h + z_eps,
                    r2 = acme_r_max,
                    $fn = n_ang
                );
    }
}
