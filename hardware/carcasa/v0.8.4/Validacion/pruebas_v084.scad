include <../OpenSCAD/modelos_v084.scad>
use <Kingston_v1_RC2_ref.scad>
caso="techo"; cota=72;
module king(z0){translate([52,4,z0])rotate([90,0,180]){
 // rotación: X=52-x original, Y=4+z original, Z=cota+y original
 carcasa(); translate([0,0,14])tapa();
}}
module king_reves(z0){translate([0,2*ranura_y,0])rotate([0,0,180])king(z0);}
module reserva_USB(){
 // Conservador: soporte Z64 por abajo; 25 mm del cuerpo + 20 mm para curva.
 for(v=[[23,21,11],[-23,12,7]])translate([v[0]-v[1]/2,12-v[2]/2,19])cube([v[1],v[2],45]);
}
if(caso=="techo")intersection(){guia_asimetrica();superior();}
if(caso=="correcta")intersection(){king(cota);guia_asimetrica();}
if(caso=="invertida")intersection(){king_reves(cota);guia_asimetrica();}
if(caso=="cables_nominales")intersection(){
 reserva_USB();union(){guia_asimetrica();superior();translate([0,hub_y,chasis_z+3])hub();
 translate([-65,hub_y-5.5,chasis_z+3+hub_suelo+.015])cube([130,11,35]);}
}
