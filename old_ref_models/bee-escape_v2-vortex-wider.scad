

// bee escape by Vinnie

diam = 91;
$fn = 120;
arms = 6;
heit = 7;

module top()
{
    difference()
    {
        cylinder(r=diam/2+5,h=.6);
        cylinder(r=9,h=.6);
    }
    difference()
    {
        cylinder(r=diam/2,h=heit);
        cylinder(r=diam/2-.8,h=heit);
    }
    difference()
    {
        cylinder(r=diam/2,h=heit-.1);
        for(i=[0:2])
            hull()
            {
                translate([cos(i*120)*diam/2,sin(i*120)*diam/2,0])
                        cylinder(r=4,h=heit);
                translate([cos(i*120+120)*diam/2,sin(i*120+120)*diam/2,0])
                        cylinder(r=4,h=heit);
            }
        rotate(48,[0,0,1])    
        difference()
        {
            cylinder(r=diam/2.6,h=heit);
            for(i=[0:3])
            {
                translate([cos(i*360/3)*diam/16,sin(i*360/3)*diam/16,0])
                    rotate(i*360/3,[0,0,1])
                        cutout();
            }
        }
            
            
        holes(false);
        cylinder(r=9.2,h=heit);
    }
}

module cutout()
{
    hull()
    {
        translate([6,0,0])
            cylinder(r=4,h=heit);
        translate([diam,0,0])
            cylinder(r=83,h=heit);
    }
}

module holes(bottom = true)
{
    $fn = 20;
    for(i=[0:arms])
    {
        if(bottom)
            translate([cos(i*360/arms)*diam/3,sin(i*360/arms)*diam/3,heit-3])
                cylinder(r1=1.3,r2=1.6,h=3);
        else
            translate([cos(i*360/arms)*diam/3,sin(i*360/arms)*diam/3,heit-4])
                cylinder(r=1.8,h=4);
    }
    
}

module airholes(dam)
{
    size = 1.4;
    for(j=[0:2])
    {
        dam = j*4.5;
        offset = j*30;
        numholes = round(2*dam*PI/6);
        for(i=[0:numholes])
            translate([cos(i*360/numholes+offset)*dam,sin(i*360/numholes+offset)*dam,1])
                cylinder(r=size,h=20,$fn=10);
    }
    cylinder(r=size,h=20);
}

module bottom()
{
    difference()
    {
        translate([0,0,heit])
            cylinder(r=diam/2-7,h=.6);
        airholes(10);
    }
    holes(true);
}

*#rotate(46,[0,0,1])
    cube([100,6,12],center=true);
//top();
bottom();
