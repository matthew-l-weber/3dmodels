// Shared parameters for the two-piece Swarm Frame Holder saddle.
// Included by design.scad (back body + socket) and design_front_jaw.scad (front jaw).
// Units: millimeters

$fn = 96;
eps = 0.05;

/* [3/4"-5 ACME Pole Socket] */
socket_h      = 36.0;   // [30.0:1.0:44.0] socket body height (clears 45-deg thread roof)
thread_h      = 25.0;   // [15.0:1.0:30.0] female ACME thread depth (~4.9 turns)
socket_r_out  = 15.5;   // [14.0:0.5:18.0] outer radius (~5.5 mm reinforcement collar)
lock_hole_z   = 9.0;    // [6.0:1.0:16.0] height of radial M4 anti-rotation set-screw hole
lock_hole_d   = 3.4;    // [2.5:0.2:4.5] clearance for M4 set screw / tie wire

/* [Frame Saddle] */
saddle_len    = 74.0;   // [60.0:2.0:90.0] length along the Langstroth frame top bar
slot_w        = 28.8;   // [28.0:0.2:30.0] inner slot: 27 mm wooden top bar + 1.8 mm play
slot_depth    = 28.0;   // [25.0:1.0:40.0] U-channel depth (clears 19 mm bar + pin above)
floor_t       = 6.0;    // [4.0:0.5:9.0] floor ledge thickness under the bar
cheek_t       = 8.0;    // [7.5:0.5:10.0] cheek thickness (captive M6 nut pocket in front jaw)
comb_gap      = 10.0;   // [6.0:0.5:14.0] central comb relief slot between the two floor ledges
pin_d         = 4.2;    // [3.5:0.1:5.0] cross-pin diameter (4 mm dowel + slip clearance)
pin_x         = 24.0;   // [20.0:1.0:27.0] pin axis above the bar top (bar occupies X=0..19)
screw_x       = 9.5;    // [6.0:1.0:14.0] M6 clamp screw axis at mid-height of the frame bar
screw_hole_d  = 6.5;    // [6.1:0.1:7.0] M6 clearance through front cheek
nut_af        = 10.4;   // [9.8:0.2:11.0] M6 hex nut pocket across flats
nut_depth     = 5.5;    // [4.5:0.2:6.0] M6 nut pocket depth (leaves >= 1.5 mm shoulder)
lure_eyelet   = true;   // QMP lure / zip-tie eyelet on the +Y cheek end

/* [Derived Geometry — do not edit] */
z_back_outer  = socket_h;
z_back_inner  = z_back_outer + cheek_t;
z_slot_mid    = z_back_inner + slot_w / 2;
z_comb_lo     = z_slot_mid - comb_gap / 2;
z_comb_hi     = z_slot_mid + comb_gap / 2;
z_front_inner = z_back_inner + slot_w;
z_front_outer = z_front_inner + cheek_t;
y_half        = saddle_len / 2;
cheek_x1      = slot_depth;
cheek_x0      = cheek_x1 - 2 * socket_r_out;  // socket tangent at both X ends
socket_cx     = (cheek_x0 + cheek_x1) / 2;
gusset_y0     = 12.0;
gusset_z0     = socket_h - (y_half - gusset_y0);  // 45 deg underside slope
gusset_x0     = 6.0;
gusset_x1     = 19.0;  // 13 mm wide, centered on the socket
front_ledge_h = z_front_inner - z_comb_hi;  // front jaw ledge height above cheek inner face

// Coupled-parameter guards so Customizer edits cannot silently break walls/holes.
assert(cheek_t - nut_depth >= 1.2,
    str("M6 nut pocket leaves <1.2 mm shoulder: cheek_t - nut_depth = ",
        cheek_t - nut_depth, " mm"));
assert(pin_x + pin_d / 2 + 0.8 <= cheek_x1,
    str("cross-pin hole breaks through cheek front edge: pin_x + chamfer = ",
        pin_x + pin_d / 2 + 0.8, " mm > slot_depth ", cheek_x1, " mm"));
