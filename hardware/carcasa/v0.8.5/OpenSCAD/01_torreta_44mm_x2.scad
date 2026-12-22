// RCS v0.8.5 · torreta derivada de torre_montada() de mecánica v0.7.2.
// Dos unidades del mismo STL: gira una 180° en planta durante el montaje.
// Las dos plataformas originales se mantienen, sobre el mismo patrón del puente.
altura_total=44;
paso_nominal=3.4;  // paso Ø del modelo original, no es alojamiento para inserto
lado=16;
espesor_plataforma=4;
pared_lateral=4;
pared_extremo=4;
fondo=44;
y_inicio=-15;
centros_tornillo_y=[-8,22];
$fn=32;

module torreta_montada(){
 assert(altura_total>2*espesor_plataforma+1 && paso_nominal>=3);
 difference(){
  union(){
   translate([-lado/2,y_inicio,0]) cube([lado,fondo,espesor_plataforma]);
   translate([-lado/2,y_inicio,altura_total-espesor_plataforma])
      cube([lado,fondo,espesor_plataforma]);
   translate([-lado/2,y_inicio,espesor_plataforma-1])
      cube([pared_lateral,fondo,altura_total-2*(espesor_plataforma-1)]);
   for(y=[y_inicio,y_inicio+fondo-pared_extremo])
    translate([-lado/2,y,espesor_plataforma-1])
      cube([lado,pared_extremo,altura_total-2*(espesor_plataforma-1)]);
  }
  // Cara inferior plana y dos pasos verticales sobre el futuro par de insertos de la base.
  // El acceso al tornillo inferior se hace con el puente quitado.
  for(y=centros_tornillo_y)
   translate([0,y,-1]) cylinder(d=paso_nominal,h=altura_total+2);
 }
}
// Orientación original de impresión: pared lateral contra la cama.
translate([0,0,lado/2]) rotate([0,-90,0]) torreta_montada();
