/*
Open Mating Nuc, released to the Public Domain by Robert Niles
*/

$fn=100;

x=63;
y=21;
z=2;
   
difference() {
   // gate area
   color("green") {
       rotate([0,0,180]) cube([x,y,z]);
   }
    // queen excluder
    translate([-6,-12,-.5]) {
        rotate([2,0,220]) {
            color("red") {
                hull() {
                    cylinder(d=4.3,d=4.3,4);
                    translate([7,0,0]) {
                        cylinder(d=4.3,d=4.3,4);
                    }
                }
            }
        }
    }
    // queen excluder
    translate([-7,-5,-.5]) {
        rotate([2,0,220]) {
            color("red") {
                hull() {
                    cylinder(d=4.3,d=4.3,4);
                    translate([17,0,0]) {
                        cylinder(d=4.3,d=4.3,4);
                    }
                }
            }
        }
    }
    
    // queen excluder
    translate([-17,-5,-.5]) {
        rotate([2,0,220]) {
            color("red") {
                hull() {
                    cylinder(d=4.3,d=4.3,4);
                    translate([17,0,0]) {
                        cylinder(d=4.3,d=4.3,4);
                    }
                }
            }
        }
    }
    
    // queen excluder
    translate([-27,-5,-.5]) {
        rotate([2,0,220]) {
            color("red") {
                hull() {
                    cylinder(d=4.3,d=4.3,4);
                    translate([17,0,0]) {
                        cylinder(d=4.3,d=4.3,4);
                    }
                }
            }
        }
    }
    // queen excluder
    translate([-37,-5,-.5]) {
        rotate([2,0,220]) {
            color("red") {
                hull() {
                    cylinder(d=4.3,d=4.3,4);
                    translate([17,0,0]) {
                        cylinder(d=4.3,d=4.3,4);
                    }
                }
            }
        }
    }
    // queen excluder
    translate([-47,-5,-.5]) {
        rotate([2,0,220]) {
            color("red") {
                hull() {
                    cylinder(d=4.3,d=4.3,4);
                    translate([15,0,0]) {
                        cylinder(d=4.3,d=4.3,4);
                    }
                }
            }
        }
    }
    // queen excluder
    translate([-57,-5,-.5]) {
        rotate([2,0,220]) {
            color("red") {
                hull() {
                    cylinder(d=4.3,d=4.3,4);
                    translate([2,0,0]) {
                        cylinder(d=4.3,d=4.3,4);
                    }
                }
            }
        }
    }
}
