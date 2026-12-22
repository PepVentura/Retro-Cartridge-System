// RCS v0.8.5. Imprimir cuatro unidades; no modificar el puente existente.
// El taladro reproduce su paso M3 nominal Ø3.4, no un alojamiento de inserto.
altura_pilar=44;
diametro_apoyo=16;  // ancho de la plataforma de la torre de referencia v0.7.2
paso_tornillo=3.4;
chaflan_primera_capa=.4;
$fn=64;
module pilar(){
 assert(altura_pilar>2 && diametro_apoyo>=paso_tornillo+6);
 difference(){
  union(){
   cylinder(d1=diametro_apoyo-2*chaflan_primera_capa,d2=diametro_apoyo,h=chaflan_primera_capa+.001);
   translate([0,0,chaflan_primera_capa]) cylinder(d=diametro_apoyo,h=altura_pilar-chaflan_primera_capa);
  }
  translate([0,0,-.02]) cylinder(d=paso_tornillo,h=altura_pilar+.04);
 }
}
pilar();
