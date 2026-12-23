// Cubeta RC2 v0.8.5 · exterior congelado, guía integrada validada en probeta.
// Las cotas locales de RC2 se conservan; ensamblada en v0.8.5 sube +10 mm.
include <../../v0.8.4/OpenSCAD/carcasa_RC2_congelada.scad>
use <05_probeta_guia_integrada.scad>
pieza="solo_cubeta_guia_integrada";
ensayo="imprimir"; // [imprimir,local,fuera_zona,ambito,control]
//
// Misma construcción que superior() del RC2 congelado, retirando solo
// las dos operaciones guia_puntos(): cuatro realces y cuatro pilotos.
module superior_sin_fijaciones_guia(){
 difference(){
  union(){
   difference(){volumen();hueco();}
   intersection(){volumen(); caja_puntos()cyl(0,0,union_z-.01,10.8,13);}
   intersection(){volumen();
    for(s=[-1,1],z=clip_filas)
    // Se une al bisel, pero la cavidad respeta la cara trasera del panel.
    mirror([s<0?1:0,0,0])caja(80.55,frente+.65,z-3.6,9,6.79,7.2);
   }
  }
  huecos_frontal();
  caja_puntos()cyl(0,0,union_z-.18,2.65,10.75);
  for(s=[-1,1],z=clip_filas){
   pilot_clip(s*clip_x,z);
   // Asiento posterior y acceso recto de destornillador sin atravesar el bisel exterior.
   mirror([s<0?1:0,0,0])caja(76.24,clip_cara-.016,z-3.68,9.01,12.0,7.36);
  }
  ranura();
  // Respiraderos oblongos altos, escalonados con el trapecio posterior.
  for(x=[-43:8.6:43])translate([x,fondo-15,44])rotate([-90,0,0])
    hull(){cylinder(d=3.2,h=17);translate([0,7,0])cylinder(d=3.2,h=17);}
 }
}
module cubeta_integrada(){
 union(){
  superior_sin_fijaciones_guia();
  refuerzo_integrado();
 }
}
module huella_probeta(){
 caja(-guia_w/2,ranura_y-guia_d/2,guia_z-eps,guia_w,guia_d,alto-guia_z+2*eps);
}
module zona_cambios(){
 // Huella de la probeta más el contorno nominal de las cuatro fijaciones antiguas.
 huella_probeta();
 guia_puntos() cyl(0,0,guia_z,6.6+2*eps,alto-guia_z+eps);
}
module diferencias(){
 difference(){union(){children(0);children(1);} intersection(){children(0);children(1);}}
}
if(ensayo=="local") diferencias(){
 intersection(){huella_probeta();cubeta_integrada();}
 probeta_guia_integrada();
}
else if(ensayo=="fuera_zona") difference(){
 diferencias(){superior();cubeta_integrada();}
 zona_cambios();
}
else if(ensayo=="ambito") difference(){
 diferencias(){superior();cubeta_integrada();}
 // Conserva las capas exteriores del techo por encima de los pilotos ciegos (Z75,6).
 caja(-ancho/2,frente,union_z-eps,ancho,profundidad,alto-.35-union_z+eps);
}
else if(ensayo=="control") diferencias(){superior();cubeta_integrada();}
else translate([0,0,alto]) rotate([180,0,0]) cubeta_integrada();
