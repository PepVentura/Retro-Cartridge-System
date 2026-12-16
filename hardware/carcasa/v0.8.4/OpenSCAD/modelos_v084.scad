// RCS v0.8.4 · lote de fabricación anticipada. Z=arriba; X+ derecha de frente.
// El frontal, la cubierta de referencia y el difusor conservan sus módulos RC2.
include <carcasa_RC2_congelada.scad>
pieza="difusor"; // [difusor,superior,guia_asimetrica,retenedor_der,retenedor_izq,probeta_der,probeta_izq,vista]
cart_w=104; cart_t=16; hol_perfil=.35;
fin_externo=52.55; fin_z=alto-.12;
module perfil_kingston_original(){
 difference(){
  translate([-hol_perfil,-hol_perfil])square([cart_w+2*hol_perfil,cart_t+2*hol_perfil]);
  translate([-.36,2.35])square([1.06,2.3]);
  translate([103.3,2.35])square([1.06,4.3]);
 }
}
// Las coordenadas históricas estaban dadas mirando desde atrás. El ancho se invierte
// y el espesor va hacia atrás; Kingston USB-A (x local 29) queda en X global +23.
module paso_kingston(){
 translate([cart_w/2,ranura_y-cart_t/2,guia_z-.5])
 mirror([1,0,0])linear_extrude(guia_h+1)perfil_kingston_original();
}
module fin_guia(s){
 n=(s<0?4.3:2.3)-.04; g0=ranura_y-8+2.35+.02;
 x0=s<0?-fin_externo:cart_w/2-.675;
 w=fin_externo-(cart_w/2-.675);
 // Puente de entrada de la guía hasta casi enrasar con la cubierta (Z76).
 // No se añade ni corta material en la cubierta, ni en la unión del frontal.
 caja(x0,g0,guia_z+guia_h-.45,w,n,fin_z-(guia_z+guia_h)+.45-.42);
 hull(){
  caja(x0,g0,fin_z-.435,w,n,.025);
  caja(x0+(s<0?0:.14),g0+.13,fin_z-.025,w-.14,n-.26,.025);
 }
}
module guia_asimetrica(){
 union(){
  difference(){
   caja(-guia_w/2,ranura_y-guia_d/2,guia_z,guia_w,guia_d,guia_h);
   paso_kingston();
   guia_puntos()hull(){cyl(0,-.6,guia_z-1,2.9,guia_h+2);cyl(0,.6,guia_z-1,2.9,guia_h+2);}
  }
  for(s=[-1,1])fin_guia(s);
 }
}
if(pieza=="guia_asimetrica")translate([0,-ranura_y,-guia_z])guia_asimetrica();
else if(pieza=="retenedor_der")retenedor();
else if(pieza=="retenedor_izq")retenedor(-1);
else if(pieza=="probeta_der")probeta();
else if(pieza=="probeta_izq")probeta(-1);
else if(pieza=="vista") {color("gray")superior();color("#171b20")guia_asimetrica();color("cyan")difusor();}
