// RCS v1.0 RC2 — Kingston USB-A. mm; X desde izquierda vista trasera.
// Conserva geometría v0.5 validada; collar inferior integrado.
pieza="carcasa"; $fn=32;
W=104; H=85; T=16; xa=29; xc=75; hol=.3; paso_usb_w=14; paso_usb_h=6; eje_usb_z=8; chaflan=.5; ajuste_axial=.8;
module silueta(){polygon([[2,0],[102,0],[104,2],[104,82],[101,85],[3,85],[0,82],[0,2]]);}
module exterior(h){linear_extrude(h)silueta();}
module tornillos(){for(x=[6,98],y=[8,77])translate([x,y,0])children();}
module ranuras(){for(y=[7,65])for(x=[12:4:92]) if(x<xa-15 || x>xa+15) translate([x,y,-1]) hull(){cylinder(d=2,h=4);translate([0,0+13,0])cylinder(d=2,h=4);}}
module cuna(){difference(){translate([xa-14.3,2,1.9])cube([28.6,54.6,3.3]);translate([xa,2.3,1.8])rotate([0,0,90])linear_extrude(4)union(){translate([-.3,-10.8])square([36.6,21.6]);translate([35.7,-12.3])square([16.6-ajuste_axial,24.6]);translate([-3.3,-7])square([4,14]);}}}
module carcasa(){difference(){union(){difference(){exterior(14);translate([2,2,2])cube([100,81,13]);}tornillos()translate([0,0,1.9])cylinder(d=7,h=12.1);cuna();}translate([xa-paso_usb_w/2,-1,eje_usb_z-paso_usb_h/2])cube([paso_usb_w,3.01,paso_usb_h]);tornillos()translate([0,0,5])cylinder(d=2.5,h=10);translate([-1,12,5])cube([3.5,8,5]);
// Alivio exterior del rebaje, sin modificar fondo ni caras de retención internas.
hull(){translate([-.1,12-chaflan,5-chaflan])cube([.1,8+2*chaflan,5+2*chaflan]);translate([chaflan,12,5])cube([.01,8,5]);}ranuras(); // canales rebajados, dentro de envolvente; quedan 1 mm de pared lateral
translate([-.1,0,2])cube([1.1,29,3]);translate([103,0,2])cube([1.1,29,5]);}}
module tapa(){difference(){exterior(2); // panel central para etiqueta adhesiva, relieve lateral inspirado en concepto
translate([16,12,1.4])cube([72,67,1]);for(x=[4,94])for(y=[23,27,31,35,39])translate([x,y,1.4])cube([6,1,1]);for(x=[5,95])translate([x,48,1.4])cube([4,22,1]);tornillos()translate([0,0,-1])cylinder(d=3.3,h=4);}}

module retenedor(){cube([24,8,.8]);}
if(pieza=="carcasa")carcasa();else if(pieza=="tapa")tapa();else if(pieza=="retenedor")retenedor();else if(pieza=="conjunto"){carcasa();translate([0,0,14])tapa();}

