// Dimensions in millimetres. USB end at positive X.
$fn = 50;
w = 119;
h = 74;
r = 5;
b = 5;
floor_z = 3;
z = 36.5;
strap = 14;
rail_x = [22.5, -22.5];
gap = 30.0;
opening = 59.5;
seat_length = 92.0;
x = 52.5;
mount_y = 22.5;
fastener_y = 33.25;
aux_y = [-30, -15, 0, 15, 30];
small_y = [-7.5, 7.5];
bolt = 30;
nut = 2.5;
hex_r = 3.462;
bore = 1.8;
head = 3;
layer = 0.3;

module blank(width, height, depth) {
    hull()
        for (i=[-1,1], j=[-1,1])
            translate([i*(width/2-r),j*(height/2-r),0]) cylinder(h=depth,r=r);
}

module bridge() {
    translate([-1.75,-3.25,0]) cube([3.5,6.5,layer]);
    translate([-1.75,-1.75,layer]) cube([3.5,3.5,layer]);
}

module base() {
    difference() {
        blank(w,h,b);
        translate([-seat_length/2,-opening/2,floor_z]) cube([seat_length,opening,b]);
        for (i=[-x,x]) {
            for (j=[-mount_y,mount_y]) translate([i,j,0]) {
                cylinder(h=b,r=2.125);
                translate([0,0,b-3]) cylinder(h=3,r1=2.125,r2=3.75);
            }
            for (j=small_y) translate([i,j,0]) cylinder(h=b,r=bore);
            for (j=aux_y) translate([i,j,0]) cylinder(h=b,r=3.25);
        }
        for (i=rail_x,j=[-fastener_y,fastener_y]) translate([i,j,0]) {
            cylinder(h=b,r=bore);
            cylinder(h=nut,r=hex_r,$fn=6);
            translate([0,0,nut]) bridge();
        }
    }
}

module rail() {
    difference() {
        translate([0,0,b]) blank(strap,h,z-b);
        translate([-strap,-opening/2,0]) cube([2*strap,opening,floor_z+gap]);
        for (j=[-fastener_y,fastener_y]) translate([0,j,0]) {
            cylinder(h=z,r=bore);
            translate([0,0,bolt]) cylinder(h=z-bolt,r=head);
            translate([0,0,bolt]) mirror([0,0,1]) bridge();
        }
    }
}

module print_rail() {
    translate([0,0,z]) rotate([180,0,0]) rail();
}
base();
translate([76.5,0,0]) print_rail();
translate([-76.5,0,0]) print_rail();
