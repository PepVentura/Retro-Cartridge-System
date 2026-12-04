// RCS v0.1 — prototipo volumétrico, dimensiones en mm
// Referencia: github.com/PepVentura/Retro-Cartridge-System/assets/concept/rcs-concept-v0.1.jpg
// Seleccionar pieza: conjunto, superior, inferior, frontal, difusor, bandeja
pieza="conjunto";
W=160; D=110; H=55; pared=2.4;
cart_w=104; cart_d=18; holgura=0.6; slot_y=12;
$fn=48;
module perfil(w,d,c,z){translate([0,0,z]) linear_extrude(0.1) polygon([[-w/2+c,-d/2],[w/2-c,-d/2],[w/2,-d/2+c],[w/2,d/2-c],[w/2-c,d/2],[-w/2+c,d/2],[-w/2,d/2-c],[-w/2,-d/2+c]]);}
module tramo(w1,d1,c1,z1,w2,d2,c2,z2){hull(){perfil(w1,d1,c1,z1);perfil(w2,d2,c2,z2);}}
module inferior(){difference(){union(){tramo(W-6,D-6,10,0,W,D,10,5);tramo(W,D,10,5,W,D,10,23);}tramo(W-2*pared,D-2*pared,8,3,W-2*pared,D-2*pared,8,24);translate([-6,D/2-5,8])cube([12,10,8]);} }
module superior(){difference(){union(){tramo(W,D,10,23,W-2,D-2,10,35);tramo(W-2,D-2,10,35,W-22,D-22,8,H-4);tramo(W-22,D-22,8,H-4,W-28,D-28,7,H);}union(){tramo(W-2*pared,D-2*pared,8,22,W-2-2*pared,D-2-2*pared,8,34);tramo(W-2-2*pared,D-2-2*pared,8,34,W-28,D-28,7,H-3);}translate([0,slot_y,H-4])cube([cart_w+2*holgura+8,cart_d+2*holgura+8,12],center=true);translate([-30,-D/2+2,35])cube([60,20,13],center=true);}}
module bandeja(){translate([0,slot_y,H-2])difference(){cube([cart_w+2*holgura+10,cart_d+2*holgura+10,3],center=true);cube([cart_w+2*holgura,cart_d+2*holgura,8],center=true);}}
module difusor(){difference(){tramo(W-3,D-3,10,3,W-1,D-1,10,5);tramo(W-7,D-7,8,2,W-5,D-5,8,6);translate([-W/2-1,0,0])cube([W+2,D,10]);}}
module frontal(){// placa decorativa separada; pantalla y pulsador simulados
translate([0,-D/2-0.8,28]) rotate([90,0,0]) linear_extrude(2) difference(){polygon([[-65,-10],[-65,7],[-58,13],[58,13],[66,5],[66,-10],[35,-10],[27,-15],[-52,-15]]);translate([-12,2])square([54,10],center=true);translate([50,-5])square([17,7],center=true);translate([-49,-1])circle(r=10);}}
if(pieza=="conjunto"){color("#24262b")inferior();color("#a6a8ad")superior();color("#303238")bandeja();color("#565a60")frontal();color("#00aaff")difusor();color("#17191d")translate([-12,-D/2-0.5,30])cube([54,2,10],center=true);color("#202124")translate([50,-D/2-2,23])cube([16,4,6],center=true);color("#383b40")translate([-49,-D/2-1,27])rotate([90,0,0])cylinder(r=9.8,h=2);}
else if(pieza=="inferior")inferior();else if(pieza=="superior")translate([0,0,-23])superior();else if(pieza=="bandeja")translate([0,0,-H+3.5])bandeja();else if(pieza=="difusor")translate([0,0,-3])difusor();else if(pieza=="frontal")frontal();