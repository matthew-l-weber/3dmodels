

// bee escape by Vinnie

diam = 92;
$fn = 120;
arms = 6;
heit = 7;

module top()
{
    difference()
    {
        cylinder(r=diam/2+5,h=.6);
        cylinder(r=18,h=.6);
    }
    difference()
    {
        intersection()
        {
            for(i=[0:arms])
            {
                translate([cos(i*360/arms)*diam/16,sin(i*360/arms)*diam/16,0])
                    rotate(i*360/arms,[0,0,1])
                        cutout();
            }
            cylinder(r=diam/2,h=heit);
        }
        #holes(false);
    }
    difference()
    {
        cylinder(r=diam/2,h=heit);
        cylinder(r2=diam/2-.8,r1=diam/2-6,h=heit);
    }
}

module cutout()
{
    hull()
    {
        translate([20,0,0])
            cylinder(r=8,h=heit);
        translate([diam-8,0,0])
            cylinder(r=(PI*diam-(arms*4))/arms,h=heit);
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
    $fn = 10;
    for(j=[0:3])
    {
        dam = j*4;
        offset = j*30;
        numholes = round(2*dam*PI/6);
        for(i=[0:numholes])
            translate([cos(i*360/numholes+offset)*dam,sin(i*360/numholes+offset)*dam,1])
                cylinder(r=1,h=20);
    }
    cylinder(r=1,h=20);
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

//%cube([6,100,10],center=true);
//top();
bottom();
