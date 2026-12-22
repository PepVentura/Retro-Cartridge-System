// RCS v0.8.5 · Probeta, no carcasa liberada. Mm, exterior sobre la cama.
// Fuente de cotas: perfil_kingston_original() de modelos_v084.scad.
include <../../v0.8.4/OpenSCAD/carcasa_RC2_congelada.scad>
pieza="solo_probeta_guia_integrada";

w_cart=104; t_cart=16; hol_perfil_05=.35;
luz_x=w_cart+2*hol_perfil_05;
luz_y=t_cart+2*hol_perfil_05;
profundidad_inicio_llaves=4.85;  // bajo el techo exterior; antes casi a ras
altura_rampa_llaves=1.05;       // reducción gradual del paso en el sentido de impresión
z_llave_superior=alto-profundidad_inicio_llaves;
z_fondo=guia_z;                 // misma cara interior que la guía atornillada 05
z_fusion=alto-pared+.12;        // solape controlado de 0,12 mm con el techo
z_inicio_embudo=z_fusion-.50;

assert(z_llave_superior-altura_rampa_llaves>z_fondo+.70,
       "La llave necesita un tramo de perfil completo");
assert(z_llave_superior<z_inicio_embudo,
       "La llave debe quedar por debajo de la boca exterior");
assert(luz_x<=ranura_w && luz_y<=ranura_d);
module seccion_paso(w,d,z){
 translate([0,ranura_y,z]) linear_extrude(eps) square([w,d],center=true);
}
module paso_refuerzo(){
 translate([0,ranura_y,z_fondo-.12])
  linear_extrude(z_inicio_embudo-z_fondo+.14) square([luz_x,luz_y],center=true);
 hull(){
  seccion_paso(luz_x,luz_y,z_inicio_embudo);
  seccion_paso(ranura_w,ranura_d,z_fusion-.055);
 }
 seccion_paso(ranura_w,ranura_d,z_fusion-.035);
 seccion_paso(ranura_w,ranura_d,z_fusion-.015);
}
module llave_izquierda(largo_y){
 // Se conserva el perfil de las dos llaves de la guía 05: a izquierda 4,3,
 // a derecha 2,3 mm en Y; la punta X original queda en 51,30 mm del centro.
 g0=ranura_y-t_cart/2+2.35;
 x_anclaje=-luz_x/2-.15;
 x_punta=-w_cart/2+.70;
 x_entrada=-luz_x/2+.015;
 z_fin_rampa=z_llave_superior-altura_rampa_llaves;
 caja(x_anclaje,g0,z_fondo,x_punta-x_anclaje,largo_y,z_fin_rampa-z_fondo+.012);
 hull(){
  caja(x_anclaje,g0,z_fin_rampa,x_punta-x_anclaje,largo_y,.025);
  caja(x_anclaje,g0,z_llave_superior-.025,x_entrada-x_anclaje,largo_y,.025);
 }
}
module refuerzo_integrado(){
 difference(){
  caja(-guia_w/2,ranura_y-guia_d/2,z_fondo,guia_w,guia_d,z_fusion-z_fondo);
  paso_refuerzo();
 }
 llave_izquierda(4.3);
 mirror([1,0,0]) llave_izquierda(2.3);
}
module zona_techo(){
 // Techo del RC2 congelado: misma boca, chaflán, espesor y posición.
 // Excluye a propósito los cuatro postes y pilotos de la guía desmontable.
 difference(){
  volumen();
  hueco();
  ranura();
 }
}
module probeta_guia_integrada(){
 union(){
  intersection(){
   zona_techo();
   caja(-guia_w/2,ranura_y-guia_d/2,z_fondo,guia_w,guia_d,alto-z_fondo+eps);
  }
  refuerzo_integrado();
 }
}
translate([0,ranura_y,alto]) rotate([180,0,0]) probeta_guia_integrada();
