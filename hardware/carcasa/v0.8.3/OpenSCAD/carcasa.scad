// Game Modules / Retro Cartridge System · carcasa exterior v0.8.3 RC2
// mm. X+ es derecha mirando desde el frente; Y+ hacia atrás; Z+ arriba.
// El frontal RC2 es una referencia de montaje: NO se modifica ni se reimprime.
pieza="superior"; // [superior,inferior,zocalo,difusor,guia,hub,retenedor,probeta,probeta_trasera,conjunto]
$fn=40;
eps=.025;
ancho=180; profundidad=126; alto=76;
frente=-profundidad/2; fondo=profundidad/2;
banda_z=5; banda_h=2; zocalo_h=11;
union_z=banda_z+banda_h+zocalo_h;   // plano zócalo-carcasas
pared=2.8; radio_corte=8;
frontal_z=13; frontal_y=frente+1.25; frontal_t=2;
frontal_holg=.40; solape_labio=1.05;
chasis_z=7; fij_x=84; fij_y=38; // M3 carcasa. Chasis: X ±52, Y ±38.
ranura_y=12; ranura_w=105.6; ranura_d=17.4;
guia_w=121; guia_d=29; guia_h=4;
guia_z=alto-pared-guia_h-.05;
clip_x=82.55; clip_filas=[31,52]; clip_cara=frente+7.40;
salida_x=52; salida_w=19; salida_h=11.4;
hub_l=131; hub_d=36; hub_g=11; // luz interior exacta de la probeta: 137x42 menos 2x3
hub_y=40; hub_suelo=4.6; hub_luz_g=11.8;

assert(ancho>=176 && profundidad>=123 && alto>=75,"El frontal, hub y puente existentes limitan el volumen minimo");
assert(frontal_holg>=.2 && solape_labio>=.7,"La pestaña necesita espesor y la ranura tolerancia");

module caja(x,y,z,dx,dy,dz) { translate([x,y,z]) cube([dx,dy,dz]); }
module cyl(x,y,z,d,h,n=$fn) { translate([x,y,z]) cylinder(d=d,h=h,$fn=n); }
module tear(d,l){ hull(){cylinder(d=d,h=l);translate([0,d*.66,0])cylinder(d=.22,h=l);} }
module oct(w,f,b,c) { polygon([[-w/2+c,f],[w/2-c,f],[w/2,f+c],[w/2,b-c],[w/2-c,b],[-w/2+c,b],[-w/2,b-c],[-w/2,f+c]]); }
module perfil(w,f,b,c,z) { translate([0,0,z])linear_extrude(eps)oct(w,f,b,c); }
module tramo(a,b) { hull(){ perfil(a[0],a[1],a[2],a[3],a[4]); perfil(b[0],b[1],b[2],b[3],b[4]); } }
module contorno_base_2d(delta=0){ offset(delta=delta) oct(ancho,frente,fondo,radio_corte); }
module anillo(delta_ext=0,delta_int=-2.8,h=1,z=0){ translate([0,0,z])linear_extrude(h)difference(){contorno_base_2d(delta_ext);contorno_base_2d(delta_int);} }
module chasis_puntos(){for(x=[-52,52],y=[-38,38])translate([x,y,0])children();}
module caja_puntos(){for(x=[-fij_x,fij_x], y=[-fij_y,fij_y])translate([x,y,0])children();}
module guia_puntos(){for(x=[-56.5,56.5],y=[ranura_y-10,ranura_y+10])translate([x,y,0])children();}
// Volumen exterior: laterales inclinados, hombro alto y chaflanes del concepto.
// El plano frontal se mantiene hasta la coronación del panel RC2.
module volumen(){
 a=[ancho,frente,fondo,8,union_z];
 b=[ancho,frente,fondo,7.5,42];
 c=[ancho-13,frente,fondo-7,4.2,69];
 d=[ancho-28,frente+14,fondo-14,6,alto-eps];
 tramo(a,b);tramo(b,c);tramo(c,d);
}
module hueco(){
 a=[ancho-2*pared,frente+pared,fondo-pared,7,union_z-.18];
 b=[ancho-2*pared,frente+pared,fondo-pared,7,42];
 c=[ancho-13-2*pared,frente+pared,fondo-7-pared,6,69];
 d=[ancho-28-2*pared,frente+14+pared,fondo-14-pared,5,alto-pared-eps];
 tramo(a,b);tramo(b,c);tramo(c,d);
}
// Contorno exacto de la envolvente RC2 ensamblada. Bolsa posterior holgada,
// borde frontal reducido: el panel entra DESDE DENTRO, no desde el frente.
module contorno_rc2(){ polygon([[-80,0],[-80,49],[-73,56],[73,56],[80,49],[80,0],[70,-3],[-70,-3]]); }
module corte_frontal(delta,y0,y1){
 translate([0,y0,frontal_z])rotate([90,0,180])linear_extrude(y1-y0)offset(delta=delta)contorno_rc2();
}
module huecos_frontal(){
 corte_frontal(-solape_labio,frente-1,frontal_y+.10);
 corte_frontal(frontal_holg,frontal_y,fondo-105); // acaba en Y=-42 para liberar herrajes
}
module ranura(){
 translate([0,ranura_y,alto-4.1])linear_extrude(3.1)square([ranura_w,ranura_d],center=true);
 hull(){translate([0,ranura_y,alto-1.10])linear_extrude(eps)square([ranura_w,ranura_d],center=true);
 translate([0,ranura_y,alto+.20])linear_extrude(eps)square([ranura_w+2.6,ranura_d+2.6],center=true);}
}
module pilot_clip(x,z) {
 translate([x,clip_cara+.18,z])rotate([90,0,0]) tear(2.15,3.54);
}
module superior(){
 difference(){
  union(){
   difference(){volumen();hueco();}
   intersection(){volumen(); caja_puntos()cyl(0,0,union_z-.01,10.8,13);}
   guia_puntos()cyl(0,0,guia_z+guia_h,6.6,2.755);
   intersection(){volumen();
    for(s=[-1,1],z=clip_filas)
    // Se une al bisel, pero la cavidad respeta la cara trasera del panel.
    mirror([s<0?1:0,0,0])caja(80.55,frente+.65,z-3.6,9,6.79,7.2);
   }
  }
  huecos_frontal();
  caja_puntos()cyl(0,0,union_z-.18,2.65,10.75);
  guia_puntos()cyl(0,0,guia_z+guia_h-.1,2.12,2.55);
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
module inferior(){
 difference(){
  union(){
   tramo([ancho-5,frente+2.5,fondo-2.5,8,0],[ancho,frente,fondo,8,3.8]);
   tramo([ancho,frente,fondo,8,3.78],[ancho,frente,fondo,8,banda_z-eps]);
   chasis_puntos()cyl(0,0,banda_z-.03,9.5,chasis_z-banda_z+.03);
  }
  chasis_puntos(){cyl(0,0,-1,3.4,chasis_z+2);cyl(0,0,-.01,6.7,2.25);}
  caja_puntos(){cyl(0,0,-1,3.4,8);cyl(0,0,-.01,7,2.3);}
  // Entradas de aire fuera de la planta del chasis; éste queda 2 mm elevado.
  for(x=[-39:7.8:39],y=[-52,52])hull(){cyl(x-1.45,y,-1,2.8,7);cyl(x+1.45,y,-1,2.8,7);}
  // Relieve para cabezas M3 bajas del soporte UGREEN y para una brida del cordón.
  for(x=[-30,30])cyl(x,32,3.9,8,2);
  for(x=[salida_x-4,salida_x+4])caja(x-1.3,55,-1,2.6,4.5,7);
 }
}
module zocalo(){
 z=banda_z+banda_h;
 union(){
 difference(){
  union(){
   anillo(0,-2.8,zocalo_h,z);
   // Cuatro casquillos negros prolongan la unión estructural por encima del anillo óptico.
   caja_puntos()cyl(0,0,z,10.8,zocalo_h);
   // Aletas interiores con cara para fijar tramos de tira de hasta 9 mm.
   // Dejan pasar cables por las esquinas y NO forman un laberinto cerrado.
   for(s=[-1,1]){
    caja(s<0?-83.5:81.7,-47,z+1,1.8,94,8.5);
    for(y=[-41,34])caja(s<0?-87.5:83,y,z+.03,4.5,8,9.5);
   }
   for(x=[-68,1]){caja(x,frente+7.5,z,43,1.65,9.2);caja(x+18,frente+.9,z,6,7.6,9.4);}
  }
  huecos_frontal();
  caja_puntos()cyl(0,0,z-.2,3.6,zocalo_h+.4);
  // Hueco pasante abierto arriba: el cable cautivo sale sin pasar el conector.
  caja(salida_x-salida_w/2,fondo-5,z+.8,salida_w,7,salida_h);
 }
 // Dos apoyos por detrás del borde negro inferior. Entran con la mitad
 // inferior del conjunto y evitan girar la pieza negra independiente.
 for(x=[-48,48]){
  caja(x-3.1,frente+1.5,z,6.2,5.25,2.50);
  caja(x-3.1,frontal_y+frontal_t+.20,z+2.45,6.2,3.3,4.0);
 }
 }
}
module difusor(){
 difference(){
  union(){
   anillo(0,-5.5,banda_h,banda_z);
   caja_puntos()cyl(0,0,banda_z,10.8,banda_h);
  }
  caja_puntos()cyl(0,0,banda_z-.1,3.65,banda_h+.2);
 }
}
module guia(){
 difference(){
  caja(-guia_w/2,ranura_y-guia_d/2,guia_z,guia_w,guia_d,guia_h);
  caja(-ranura_w/2,ranura_y-ranura_d/2,guia_z-1,ranura_w,ranura_d,guia_h+2);
  hull(){
   translate([0,ranura_y,guia_z+guia_h-.85])linear_extrude(eps)square([ranura_w,ranura_d],center=true);
   translate([0,ranura_y,guia_z+guia_h+.1])linear_extrude(eps)square([ranura_w+1.6,ranura_d+1.6],center=true);
  }
  guia_puntos()hull(){cyl(0,-.6,guia_z-1,2.9,guia_h+2);cyl(0,.6,guia_z-1,2.9,guia_h+2);}
 }
}
// Cuna de canto: no invade la huella de las torres del puente.
// X ±30 / Y=32 ya existen en el chasis. Puertos hacia arriba, lados abiertos.
module hub(){
 difference(){
  union(){
   // Nervio que une toda la huella y dos apoyos bajos sobre el chasis.
   caja(-hub_l/2-2,-3.3,0,hub_l+4,6.6,hub_suelo);
   for(s=[-1,1]){
    caja(s<0?-hub_l/2-2:hub_l/2-14,-9,0,16,19,hub_suelo);
    // Tope bifurcado: paso central libre para el cable cautivo en cualquier extremo.
    for(y=[-8,hub_luz_g/2])caja(s<0?-hub_l/2-2:hub_l/2,y,hub_suelo-.08,2,2.1,4.0);
    for(y=[-hub_luz_g/2-1.6,hub_luz_g/2])
     caja(s<0?-hub_l/2+1:hub_l/2-13,y,hub_suelo-.085,12,1.6,4.15);
    for(y=[-9,6.3]) caja(s<0?-64:54,y,0,10,3.8,hub_suelo);
   }
   for(x=[-30,30]) hull(){cyl(x,-8,0,6.6,hub_suelo);cyl(x,0,0,6.6,hub_suelo);}
  }
  for(x=[-30,30]){
   cyl(x,32-hub_y,-1,3.4,hub_suelo+2);
   translate([x,32-hub_y,2.12])rotate([0,0,30])cylinder(d=6.75,h=hub_suelo,$fn=6);
  }
  // Botas del chasis ±52 / Y=38: se conserva su tornillo y espacio de apriete.
  for(x=[-52,52])cyl(x,38-hub_y,-.1,11,4.45);
  for(x=[-59,59],y=[-7.5,8.35])caja(x-2.95,y-1.0,-.1,5.9,2,hub_suelo+.25);
 }
}
// Dos retenedores idénticos por lado; invierte el STL en el laminador
// para el lado opuesto (o usa los dos espejos suministrados).
module retenedor_ens(xside=1,z=31){
 if(xside==-1)mirror([1,0,0])retenedor_ens(1,z);
 else difference(){
  union(){
   caja(76.5,clip_cara,z-3.4,8.5,3.0,6.8);
   caja(76.5,frontal_y+frontal_t+.10,z-3.4,3.3,clip_cara-(frontal_y+frontal_t+.10)+.15,6.8);
  }
  translate([clip_x,clip_cara+3.1,z])rotate([90,0,0])cylinder(d=2.85,h=3.3);
 }
}
module retenedor(s=1){translate([-s*81,0,0])rotate([-90,0,0])translate([0,-clip_cara-3,-31])retenedor_ens(s,31);}
// Secciones reales del marco: misma pestaña, bolsa y piloto que la carcasa.
module probeta_ens(s=1){
 intersection(){superior();
   caja(s<0?-90.1:73.3,frente-.1,24,s<0?16.8:16.8,14.4,15.2);
 }
}
module probeta(s=1){translate([-85*s,60.0,39.2])rotate([180,0,0])probeta_ens(s);}
module probeta_trasera(){
 z=banda_z+banda_h;
 translate([-salida_x,-(fondo-9),-z])
 intersection(){zocalo();caja(salida_x-13,fondo-9,z-.03,26,10,zocalo_h+.2);}
}
module conjunto(){
 color("#90939b")superior();
 color("#222631")inferior();
 color("#1b2028")zocalo();
 color("#39aaff",.74)difusor();
 color("#222631")guia();
 color("#30405c") translate([0,hub_y,chasis_z+3])hub();
 for(s=[-1,1],z=clip_filas)color("#272d37")retenedor_ens(s,z);
}
if(pieza=="superior")translate([0,0,alto])rotate([180,0,0])superior();
else if(pieza=="inferior")inferior();
else if(pieza=="zocalo")translate([0,0,-banda_z-banda_h])zocalo();
else if(pieza=="difusor")translate([0,0,-banda_z])difusor();
else if(pieza=="guia")translate([0,-ranura_y,-guia_z])guia();
else if(pieza=="hub")hub();
else if(pieza=="retenedor")retenedor();
else if(pieza=="retenedor_izq")retenedor(-1);
else if(pieza=="probeta")probeta();
else if(pieza=="probeta_izq")probeta(-1);
else if(pieza=="probeta_trasera")probeta_trasera();
else if(pieza=="conjunto")conjunto();
