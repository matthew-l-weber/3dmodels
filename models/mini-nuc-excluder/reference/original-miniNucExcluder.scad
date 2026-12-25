x=63;
y=21;
excluder_x=200;
excluder_y=200;
excluder_z=4;

union() {
    difference() {
        stlfile();
        translate([0,x,0]) cube([excluder_y,excluder_x-x,excluder_z]);
        translate([y,0,0]) cube([excluder_y-y,x,excluder_z]);
    }
}
module stlfile() {
import("/home/jaweber/Downloads/Bee_Queen_Excluder_20x20cm.stl");    
}
