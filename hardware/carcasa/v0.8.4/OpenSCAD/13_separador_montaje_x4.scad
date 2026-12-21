// RCS v0.8.4 · Separador temporal: imprimir 4 copias de este STL.
// Sustituye la altura del futuro zócalo 03, no su función de carcasa.
include <carcasa_RC2_congelada.scad>
pieza = "solo_separador";
separador_d = 10.8;  // diámetro de los apoyos del zócalo y difusor
paso_m3_d = 3.65;    // paso libre para el tornillo, no roscar
difference() {
    cylinder(d=separador_d,h=zocalo_h);
    translate([0,0,-eps]) cylinder(d=paso_m3_d,h=zocalo_h+2*eps);
}
