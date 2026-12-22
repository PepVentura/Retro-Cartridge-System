// RCS v0.8.5 · Variante del zócalo RC2 sin modificar la carcasa de referencia.
// Ajustar altura_zocalo. El asiento superior del frontal sube con la cubeta.
include <../../v0.8.4/OpenSCAD/carcasa_RC2_congelada.scad>
pieza="solo_zocalo_085";
altura_zocalo=21;
delta085=altura_zocalo-zocalo_h;
z085=banda_z+banda_h;
module zocalo085(){
 assert(altura_zocalo>=zocalo_h);
 union(){
  difference(){
   union(){
    anillo(0,-2.8,altura_zocalo,z085);
    caja_puntos()cyl(0,0,z085,10.8,altura_zocalo);
    // Las aletas originales permanecen junto al difusor, que no se mueve.
    for(s=[-1,1]){
     caja(s<0?-83.5:81.7,-47,z085+1,1.8,94,8.5);
     for(y=[-41,34])caja(s<0?-87.5:83,y,z085+.03,4.5,8,9.5);
    }
    for(x=[-68,1]){caja(x,frente+7.5,z085,43,1.65,9.2);caja(x+18,frente+.9,z085,6,7.6,9.4);}
   }
   translate([0,0,delta085])huecos_frontal();
   caja_puntos()cyl(0,0,z085-.2,3.6,altura_zocalo+.4);
   // Mismo paso de cable en el borde superior; no fija ubicación del hub.
   caja(salida_x-salida_w/2,fondo-5,z085+.8+delta085,salida_w,7,salida_h);
  }
  // Apoyos del RC2: misma geometría y posición respecto a la cubierta.
  translate([0,0,delta085]) for(x=[-48,48]){
   caja(x-3.1,frente+1.5,z085,6.2,5.25,2.50);
   caja(x-3.1,frontal_y+frontal_t+.20,z085+2.45,6.2,3.3,4.0);
  }
 }
}
translate([0,0,-z085])zocalo085();
