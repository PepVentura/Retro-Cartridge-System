#include <Arduino.h>
#include <U8g2lib.h>
#include <ArduinoJson.h>

// GPIO provisionales; comprobar placa y alimentación.
U8G2_SSD1305_128X32_NONAME_F_4W_SW_SPI oled(U8G2_R0,4,6,7,5,3);
constexpr int LED=0, EJECT=1;
String state="ABSENT", title="", line="";
bool overflow=false, simulation=true, lastButton=HIGH;
unsigned long lastRx=0, lastPress=0;
void draw(){
  oled.clearBuffer();
  oled.setFont(u8g2_font_5x7_tr);
  oled.drawStr(0,8,simulation?"RCS - SIMULACION":"GAME MODULES");
  oled.drawStr(0,18,state.c_str());
  // Primera iteración: ASCII y truncado; desplazamiento pendiente.
  oled.drawStr(0,30,title.substring(0,25).c_str());
  oled.sendBuffer();
}
void receive(){
  JsonDocument d;
  if(deserializeJson(d,line)) return;
  if(d["v"].as<int>()!=1 || d["type"]!="STATE") return;
  String s=d["state"] | "";
  if(s!="ABSENT" && s!="DETECTED" && s!="VALIDATING" && s!="READY" && s!="LOADING" && s!="RUNNING" && s!="EJECTING" && s!="ERROR" && s!="SAFE_TO_REMOVE") return;
  // Prototipo: nunca concede permiso de extracción real.
  if(s=="SAFE_TO_REMOVE") s="EJECTING";
  state=s; title=d["title"] | ""; simulation=true;
  lastRx=millis(); draw();
}
void setup(){
  pinMode(LED,OUTPUT); digitalWrite(LED,LOW);
  pinMode(EJECT,INPUT_PULLUP);
  Serial.begin(115200); oled.begin(); draw();
}
void loop(){
  while(Serial.available()){
    char c=Serial.read();
    if(c=='\n'){if(!overflow) receive(); line=""; overflow=false;}
    else if(c!='\r'){if(line.length()<2048 && !overflow) line+=c; else overflow=true;}
  }
  bool b=digitalRead(EJECT);
  if(lastButton && !b && millis()-lastPress>200){
    lastPress=millis();
    Serial.println("{\"v\":1,\"type\":\"EJECT_REQUEST\"}");
  }
  lastButton=b;
  if(lastRx && millis()-lastRx>15000 && state!="ERROR"){
    state="ERROR"; title="Sin comunicacion"; draw();
  }
  digitalWrite(LED,state=="ERROR"?LOW:HIGH);
}
