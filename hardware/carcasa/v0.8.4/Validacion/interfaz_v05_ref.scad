// RCS v0.5 — interfaz común, mm. X desde izquierda vista trasera.
pieza="carcasa"; $fn=32;
W=104; H=85; T=16; xa=29; xc=75; hol=.3;
module silueta(){polygon([[2,0],[102,0],[104,2],[104,82],[101,85],[3,85],[0,82],[0,2]]);}
module exterior(h){linear_extrude(h)silueta();}
module tornillos(){for(x=[6,98],y=[8,77])translate([x,y,0])children();}
module ranuras(){for(y=[7,65])for(x=[12:4:92]) if(x<xa-15 || x>xa+15) translate([x,y,-1]) hull(){cylinder(d=2,h=4);translate([0,0+13,0])cylinder(d=2,h=4);}}
module cuna(){difference(){translate([xa-14.3,2,1.9])cube([28.6,54.6,3.3]);translate([xa,2.3,1.8])rotate([0,0,90])linear_extrude(4)union(){translate([-.3,-10.8])square([36.6,21.6]);translate([35.7,-12.3])square([16.6,24.6]);translate([-3.3,-7])square([4,14]);}}}
module carcasa(){difference(){union(){difference(){exterior(14);translate([2,2,2])cube([100,81,13]);}tornillos()translate([0,0,1.9])cylinder(d=7,h=12.1);cuna();}translate([xa-8,-1,1.99])cube([16,4,12.1]);tornillos()translate([0,0,5])cylinder(d=2.5,h=10);translate([-1,12,5])cube([3.5,8,5]);ranuras(); // canales rebajados, dentro de envolvente; quedan 1 mm de pared lateral
translate([-.1,0,2])cube([1.1,29,3]);translate([103,0,2])cube([1.1,29,5]);}}
// Galga de ranura: X cartucho, Y grosor, Z profundidad de inserción.
module perfil(){difference(){translate([-.35,-.35])square([104.7,16.7]);translate([-.36,2.35])square([1.06,2.3]);translate([103.3,2.35])square([1.06,4.3]);}}
module guia(){difference(){translate([-4,-4,0])cube([112,24,18]);translate([0,0,-1])linear_extrude(20)perfil();}}
// Placa horizontal de soporte, cara hembra hacia arriba; paso para cuerpo y M2.
module placa(a,b,d,e){difference(){translate([-a/2-3,-e/2-4,0])cube([a+6,e+8,3]);translate([-d/2-.3,-e/2-.3,-1])cube([d+.6,e+.6,5]);for(x=[-b/2,b/2])translate([x,0,-1])cylinder(d=2.6,h=5);}}
module posicionador(){difference(){translate([-4,-9,0])cube([112,34,3]);for(p=[[xa,29,21,11],[xc,17,12,7]]){translate([p[0]-p[2]/2-.3,8-p[3]/2-.3,-1])cube([p[2]+.6,p[3]+.6,5]);for(s=[-1,1])translate([p[0]+s*p[1]/2,8,-1])cylinder(d=2.6,h=5);}}}
if(pieza=="carcasa")carcasa();else if(pieza=="guia")guia();else if(pieza=="usb_a")placa(36,29,21,11);else if(pieza=="usb_c")placa(24,17,12,7);else if(pieza=="posicionador")posicionador();
