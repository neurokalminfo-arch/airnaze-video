// Reel "¿te ahogas tras la serie? manos a las rodillas" · estilo UNA LÍNEA, versión TIZA
// Cambios respecto al último cpp-linea (flato, 27-12): pizarra azul noche en vez de papel crema (tiza blanca,
// menta y ámbar en vez de tinta, coral y cielo), una figura grande y quieta que jadea y se inclina en vez de
// un corredor pequeño en un sendero, primer plano del diafragma, electro del corazón, línea de meta,
// y tipografía de cartel de gimnasio (Anton + Permanent Marker) en vez de DM Serif + Caveat.
#include "core.hpp"
Font ant(FT("Anton-Regular")),mk(FT("PermanentMarker-Regular")),bold(INTER("Bold")),med(INTER("Medium")),blk(INTER("Black"));
using PL=std::vector<V3>;
float tSon,tUlt,tHaces,tMan1,tMir,tAire,tPrueba,tIncl,tMan2,tApo,tEntra,tPor,tHoy,tMan3,tGua,tTer,tSi,tAir,tPads,tArco,tSud,tQui,tPas,tProx,tCab,tRod,FIN;
void tiempos(){tSon=A("son");tUlt=A("ultima");tHaces=A("haces");tMan1=A("manos",tHaces);tMir=A("mirando");tAire=A("y",tMir+.2f);tPrueba=A("prueba");tIncl=A("inclinate");tMan2=A("manos",tIncl);
 tApo=A("apoyado");tEntra=A("entra");tPor=A("por",tEntra);tHoy=A("hoy");tMan3=A("manos",tHoy);tGua=A("guardalo");tTer=A("tercera");tSi=A("si",tTer);tAir=A("airnaze");tPads=A("pads");tArco=A("arco");tSud=A("aguantan");
 tQui=A("quien");tPas=A("pasaselo");tProx=A("proxima");tCab=A("cabeza",tProx);tRod=A("rodillas",tProx);FIN=NF/30.f;}
void stroke(std::vector<float>&c,const PL&q,float w,int f,float upto=1,float taper=0){int n=q.size()*upto;for(int i=0;i+1<n;i++){V3 a=q[i],b=q[i+1];int k=std::max(1,(int)(len(b-a)/.8f));for(int s=0;s<k;s++){V3 p=mix(a,b,s/(float)k);float r=w*(.80f+.40f*noise({p.x*.013f,p.y*.02f,(float)(f/4)*.6f}));if(taper>0)r*=.2f+.8f*sinf(PI*cl((i+s/(float)k)/n));p.y+=1.2f*(noise({p.x*.02f,9,(float)(f/4)})-.5f);
  for(int y=p.y-r-2;y<=p.y+r+2;y++)for(int x=p.x-r-2;x<=p.x+r+2;x++){if(x<0||y<0||x>=W||y>=H)continue;float d=sqrtf((x-p.x)*(x-p.x)+(y-p.y)*(y-p.y));float v=cl(r+.6f-d);float&o=c[y*W+x];o=std::max(o,v);}}}}
PL seg(V3 a,V3 b,int n=12){PL o;for(int i=0;i<=n;i++)o.push_back(mix(a,b,i/(float)n));return o;}
PL ring(float cx,float cy,float rx,float ry,float a0=0,float turns=1,float wob=0,int seed=0){PL o;int n=90*turns;for(int i=0;i<=n;i++){float a=a0+2*PI*turns*i/n;float w=1+wob*(noise({i*.08f,(float)seed,3})-.5f);o.push_back({cx+cosf(a)*rx*w,cy+sinf(a)*ry*w,0});}return o;}
// ---- figura de tiza, de perfil mirando a la derecha
struct Fig{float x,gy,s,b,q,hb,wHead,wKnee,wFront,heave;};
struct FO{V3 mouth,fd,u,hip,neck,hc;float r,U;};
FO fig(std::vector<float>&ink,const Fig&F,int f,float t,float w=5.5f){float U=170*F.s;
 float a1=.18f*F.b+1.1f*F.q,a2=-.05f*F.b-.62f*F.q;V3 ank={F.x,F.gy-6*F.s,0};V3 knee=ank-V3(sinf(a2),cosf(a2),0)*(.9f*U);V3 hip=knee-V3(sinf(a1),cosf(a1),0)*(.9f*U);
 float thA=1.12f*F.b+.5f*F.q;float hv=F.heave*(.5f+.5f*sinf(t*10.f));V3 neck=hip+V3(sinf(thA),-cosf(thA),0)*(1.18f*U)+V3(0,-hv*11*F.s,0);
 float phi=thA+F.hb;V3 u={sinf(phi),-cosf(phi),0},fd={cosf(phi),sinf(phi),0};float r=.27f*U;V3 hc=neck+u*(r*1.15f);
 for(int k=0;k<2;k++){V3 o=V3(k?-15*F.s:0,0,0);PL L=seg(hip+o,knee+o,10);PL q2=seg(knee+o,ank+o,10);L.insert(L.end(),q2.begin()+1,q2.end());L.push_back(ank+o+V3(36*F.s,0,0));stroke(ink,L,w*F.s,f);}
 stroke(ink,seg(hip,neck,16),w*F.s*1.1f,f);stroke(ink,ring(hc.x,hc.y,r,r*1.05f,0,1.03f,.07f,3),w*F.s,f);
 V3 nb=hc+fd*(r*.92f)+u*(r*.05f);stroke(ink,PL{nb,nb+fd*(r*.28f)-u*(r*.18f),nb+fd*(r*.02f)-u*(r*.32f)},w*F.s*.8f,f);
 V3 S=mix(hip,neck,.9f);V3 hang=S+V3(.12f*U,1.1f*U,0),head=hc+u*(r*1.0f)-fd*(r*.2f),kn=knee+V3(.14f*U,-.12f*U,0),fr=S+V3(1.1f*U,.05f*U,0);
 float wh=F.wHead,wk=F.wKnee,wf=F.wFront,wr=std::max(0.f,1-wh-wk-wf);V3 Hd=(hang*wr+head*wh+kn*wk+fr*wf)/(wr+wh+wk+wf+1e-6f);
 for(int k=0;k<2;k++){V3 o=V3(k?-12*F.s:0,k?4*F.s:0,0);V3 s0=S+o,h0=Hd+o;float l=.64f*U;V3 dv=h0-s0;float d=std::min(len(dv),2*l-2);V3 dn=norm(dv);float hh=sqrtf(std::max(l*l-d*d/4,0.f));V3 pp={-dn.y,dn.x,0};V3 m0=s0+dn*(d/2);V3 e1=m0+pp*hh,e2=m0-pp*hh;V3 el=(wh>.5f)?(e1.x>e2.x?e1:e2):(e1.x<e2.x?e1:e2);h0=s0+dn*d;PL A_=seg(s0,el,8);PL B=seg(el,h0,8);A_.insert(A_.end(),B.begin()+1,B.end());stroke(ink,A_,w*F.s*.92f,f);}
 FO o;o.mouth=hc+fd*(r*.95f)-u*(r*.38f);o.fd=fd;o.u=u;o.hip=hip;o.neck=neck;o.hc=hc;o.r=r;o.U=U;return o;}
// bocanada: trazo que sale de la boca (ph 0..1); in=true entra hacia la boca
void puff(std::vector<float>&L,V3 m,V3 dir,float ph,float size,int f,float w,bool in=false){if(ph<=0||ph>=1)return;float k=in?1-ph:ph;V3 pp={-dir.y,dir.x,0};PL c;for(int i=0;i<=36;i++){float q=k*1.45f-i/36.f*.5f;if(q<0||q>1)continue;c.push_back(m+dir*(18+q*size)+pp*(sinf(q*9+f*.05f)*14*q));}if(c.size()>2)stroke(L,c,w*sinf(PI*ph),f,1,1);}
std::vector<float>board,grain;
void draw(int f,Img&m){float t=f/30.f;if(board.empty()){board.resize(W*H);grain.resize(W*H);
  #pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){board[y*W+x]=(fbm({x*.004f,y*.004f,2},4)-.45f)*.35f+(fbm({x*.03f,y*.012f,5},3)-.45f)*.10f;grain[y*W+x]=.70f+.42f*hsh(x,y,7)*(.6f+.4f*noise({x*.2f,y*.2f,1}));}}
 V3 BG=srgb(0x15223d),CH=srgb(0xf1ede2),MI=srgb(0x7fe3c4),AM=srgb(0xffb84d);
 std::vector<float>ink(W*H),mint(W*H),amb(W*H);
 const float GY=1340;
 auto floor_=[&](float y,float a){if(a<=0)return;PL L;for(int x=60;x<=1020;x+=8)L.push_back({(float)x,y+3*sinf(x*.02f),0});stroke(ink,L,3.5f,f,a);};
 // ---------- planos
 if(t<tSon){ // gancho: de pie, manos en la cabeza, jadeando
  floor_(GY,1);FO o=fig(ink,{560,GY,1.02f,0,0,-.45f,1,0,0,1},f,t);for(int j=0;j<3;j++){float ph=fmodf(t*2.3f+j*.33f,1);puff(amb,o.mouth,norm(o.fd+V3(0,.35f,0)),ph,140,f,4.5f);}}
 else if(t<tUlt){ // reloj + sentadillas
  floor_(GY,1);float q=.5f-.5f*cosf(2*PI*(t-tSon)/1.25f);fig(ink,{520,GY,.86f,0,q*.9f,0,0,0,1,0},f,t);}
 else if(t<tHaces){ // el corazón a mil: electro en ámbar
  float dr=ss(tUlt,tUlt+.7f,t);PL L;for(int x=70;x<=1010;x+=3){float ph=fmodf(x*.0042f-(t-tUlt)*3.4f+10,1);float y=930;if(ph>.40f&&ph<.43f)y+=40*sinf((ph-.40f)/.03f*PI);else if(ph>.45f&&ph<.47f)y-=300*sinf((ph-.45f)/.02f*PI);else if(ph>.47f&&ph<.50f)y+=70*sinf((ph-.47f)/.03f*PI);else if(ph>.6f&&ph<.68f)y-=36*sinf((ph-.6f)/.08f*PI);L.push_back({(float)x,y,0});}stroke(amb,L,5.5f,f,dr);
  float bt=1+.18f*expf(-fmodf(t*2.9f,1)*6);PL hrt;for(int i=0;i<=120;i++){float a=2*PI*i/120;float hx=16*powf(sinf(a),3),hy=13*cosf(a)-5*cosf(2*a)-2*cosf(3*a)-cosf(4*a);hrt.push_back({540+hx*8.5f*bt,1250-hy*8.5f*bt,0});}stroke(ink,hrt,5.f,f,ss(tUlt+.2f,tUlt+.8f,t));}
 else if(t<tPrueba){ // lo de siempre: manos en la cabeza, mirando al techo
  floor_(GY,1);FO o=fig(ink,{580,GY,1.08f,0,0,-.55f,1,0,0,t<tAire?.8f:1.2f},f,t);
  float rate=t<tAire?1.8f:3.2f,sz=t<tAire?150:70;for(int j=0;j<3;j++){float ph=fmodf(t*rate+j*.33f,1);puff(amb,o.mouth,norm(o.fd+V3(0,.35f,0)),ph,sz,f,4.5f);}
  float la=pulse(t,tMan1,tAire,.25f,.2f);if(la>0){V3 h=o.hc+o.u*(o.r*1.2f);stroke(amb,seg({280,690,0},h-V3(40,0,0),10),4.f,f,ss(tMan1,tMan1+.4f,t));}
  float lb=pulse(t,tMir,tAire,.25f,.2f);if(lb>0){V3 e=o.hc+o.fd*(o.r*1.3f);PL c;for(int i=0;i<=20;i++){float k=i/20.f;c.push_back(mix(e,e+V3(170,-220,0),k)+V3(0,20*sinf(k*PI),0));}stroke(mint,c,4.f,f,ss(tMir,tMir+.4f,t));}
  if(t>=tAire){float k=ss(tAire+.2f,tAire+.6f,t);V3 c=mix(o.hip,o.neck,.55f)+V3(10,0,0);stroke(amb,seg(c+V3(-90,-90,0),c+V3(90,90,0),8),7.f,f,k);stroke(amb,seg(c+V3(90,-90,0),c+V3(-90,90,0),8),7.f,f,ss(tAire+.4f,tAire+.8f,t));}}
 else if(t<tApo){ // al revés: se inclina, manos a las rodillas, aire largo
  floor_(GY,1);float b=ss(tIncl-.35f,tIncl+.55f,t);FO o=fig(ink,{470,GY,1.08f,b,0,mix(-.55f,-.8f,b),1-b,b,0,1-b},f,t);
  if(b<.6f)for(int j=0;j<3;j++){float ph=fmodf(t*3.f+j*.33f,1);puff(amb,o.mouth,norm(o.fd+V3(0,.35f,0)),ph,70,f,4.5f*(1-b));}
  else{float p=(t-tIncl-.4f)/1.6f;for(int j=0;j<4;j++){puff(mint,o.mouth,norm(o.fd+V3(.2f,-.15f*j,0)),p-j*.12f,330,f,5.f,true);}}}
 else if(t<tPor){ // primer plano: el diafragma trabaja más cómodo
  floor_(1385,1);FO o=fig(ink,{300,1385,1.45f,1,0,-.8f,0,1,0,0},f,t,5.f);V3 O=mix(o.hip,o.neck,.52f),a=norm(o.neck-o.hip),c={a.y,-a.x,0};if(c.y<0)c=-c;
  float br=.5f+.5f*cosf((t-tApo)*2*PI/2.6f);
  PL rib;for(int i=0;i<=80;i++){float th=2*PI*i/80;rib.push_back(O+a*(cosf(th)*.42f*o.U)+c*(sinf(th)*.24f*o.U));}stroke(ink,rib,2.6f,f,ss(tApo,tApo+.6f,t));
  PL dome;for(int i=0;i<=40;i++){float k=-1+2*i/40.f;dome.push_back(O+a*(-.16f*o.U+(.10f+.16f*br)*(1-k*k)*o.U)+c*(k*.23f*o.U));}stroke(mint,dome,6.f,f,ss(tApo+.2f,tApo+.8f,t));
  for(int j=0;j<4;j++){float p=fmodf((t-tApo)/2.6f+j*.18f,1);puff(mint,o.mouth,norm(o.fd+V3(.1f,-.2f*j+.1f,0)),p,300,f,4.5f,true);}}
 else if(t<tHoy){ // así acaban los corredores: línea de meta
  floor_(GY,1);float k=ss(tPor,tPor+.5f,t);stroke(ink,seg({150,GY,0},{150,820,0}),5.f,f,k);stroke(ink,seg({930,GY,0},{930,820,0}),5.f,f,k);
  PL ta,tb;for(int i=0;i<=30;i++){float u=i/30.f;ta.push_back({150+u*330,850+u*u*260+10*sinf(u*12+t*3),0});tb.push_back({930-u*300,850+u*u*240+10*sinf(u*11+t*3.3f),0});}stroke(amb,ta,6.f,f,k);stroke(amb,tb,6.f,f,k);
  fig(ink,{470,GY,.72f,1,0,-.8f,0,1,0,0},f,t);fig(ink,{230,GY,.5f,1,0,-.8f,0,1,0,0},f,t,6);fig(ink,{760,GY,.56f,1,0,-.8f,0,1,0,0},f,t,6);}
 else if(t<tSi){ // tarjeta "hoy"
  float ca=ss(tHoy,tHoy+.6f,t);PL bx;auto cor=[&](V3 a,V3 c){PL s=seg(a,c,30);bx.insert(bx.end(),s.begin(),s.end());};cor({110,600,0},{972,606,0});cor({972,606,0},{966,1250,0});cor({966,1250,0},{116,1244,0});cor({116,1244,0},{110,600,0});stroke(ink,bx,5.f,f,ca);
  if(t>tMan3-.1f)fig(mint,{470,1215,.40f,1,0,-.8f,0,1,0,0},f,t,7);
  if(t>tGua){float k=ss(tGua,tGua+.3f,t);PL bm={{820,1130,0},{820,1240+40*k,0},{860,1210+40*k,0},{900,1240+40*k,0},{900,1130,0}};stroke(amb,bm,5.f,f,k);}
  if(t>tTer)stroke(amb,ring(748,440,70,70,-1.8f,1.08f,.1f,4),5.f,f,ss(tTer,tTer+.45f,t));}
 else if(t<tQui){ // marca: la línea vuelve a respirar
  PL L;for(int x=40;x<=1040;x+=6){float y=1200+38*sinf(x*.008f-t*1.1f)+12*sinf(x*.02f+t*.7f);L.push_back({(float)x,y,0});}stroke(mint,L,5.f,f,ss(tSi,tSi+.6f,t));}
 else if(t<tProx){ // ¿quién te ha dicho "este año sí"?
  float k=ss(tQui+.3f,tQui+.9f,t);PL bu=ring(540,540,470,165,2.05f,1,.05f,8);bu.push_back({330,690,0});bu.push_back({280,790,0});bu.push_back({420,680,0});stroke(ink,bu,5.f,f,k);
  if(t>tPas){float q=ss(tPas+.2f,tPas+.8f,t);PL ar;for(int i=0;i<=30;i++){float u=i/30.f;ar.push_back({300+u*520,1060-sinf(u*PI)*140,0});}stroke(amb,ar,6.f,f,q);if(q>.95f){stroke(amb,seg({820,1060,0},{770,1010,0},4),6.f,f);stroke(amb,seg({820,1060,0},{760,1075,0},4),6.f,f);}}}
 else{ // cierre: ¿cabeza o rodillas? (enlaza con el gancho)
  floor_(GY,1);FO a=fig(amb,{300,GY,.66f,0,0,-.45f,1,0,0,1},f,t,6.5f);for(int j=0;j<3;j++){float ph=fmodf(t*2.3f+j*.33f,1);puff(amb,a.mouth,norm(a.fd+V3(0,.35f,0)),ph,90,f,3.5f);}
  float kb=ss(tRod-.2f,tRod+.3f,t);fig(kb>0?mint:ink,{700,GY,.66f,1,0,-.8f,0,1,0,0},f,t,6.5f);stroke(ink,seg({540,900,0},{540,GY-20,0}),3.f,f,ss(tProx,tProx+.5f,t));}
 // ---------- composición: pizarra + tiza
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;float g=board[i];V3 c=BG*(1+g);float gr=grain[i];
  c=mix(c,CH,cl(ink[i]*gr));c=mix(c,MI,cl(mint[i]*gr));c=mix(c,AM,cl(amb[i]*gr));
  float u=(x-540)/540.f,v=(y-960)/960.f;c=c*(1-.18f*(u*u+v*v));float n=(hsh(x,y,f/3)-.5f)*.025f;m.at(x,y)=c+V3(n);}
 float a;
 // gancho
 a=pulse(t,-1,tSon,.1f,.2f);text(m,ant,"¿TE AHOGAS",540,360,150,CH,a);text(m,ant,"TRAS LA SERIE?",540,520,150,AM,a);
 // reloj
 a=pulse(t,tSon,tUlt,.15f,.2f);text(m,ant,"19:00",540,560,250,CH,a);text(m,bold,"PRIMER ENTRENO DEL AÑO",540,660,46,MI,a,.5f,4);
 // corazón
 a=pulse(t,tUlt,tHaces,.15f,.2f);text(m,ant,"EL CORAZÓN",540,380,140,CH,a);text(m,ant,"A MIL",540,540,160,AM,a);
 // lo de siempre
 a=pulse(t,tHaces,tMan1,.15f,.15f);text(m,ant,"LO DE SIEMPRE",540,420,130,CH,a);
 a=pulse(t,tMan1,tAire,.2f,.2f);text(m,mk,"manos a",250,600,62,AM,a);text(m,mk,"la cabeza",250,670,62,AM,a);
 a=pulse(t,tMir,tAire,.2f,.2f);text(m,mk,"mirando",850,430,62,MI,a);text(m,mk,"al techo",850,500,62,MI,a);
 a=pulse(t,tAire,tPrueba,.15f,.2f);text(m,ant,"EL AIRE",540,360,150,CH,a);text(m,ant,"NO LLEGA",540,520,150,AM,a);
 // al revés
 a=pulse(t,tPrueba,tApo,.15f,.2f);text(m,ant,"AL REVÉS:",540,360,150,CH,a);a=pulse(t,tMan2-.05f,tApo,.2f,.2f);text(m,ant,"MANOS A LAS RODILLAS",540,490,96,MI,a);
 // diafragma
 a=pulse(t,tApo,tPor,.15f,.2f);text(m,ant,"EL DIAFRAGMA",540,340,130,CH,a);text(m,ant,"TRABAJA MÁS CÓMODO",540,470,96,MI,a);
 a=pulse(t,tEntra-.1f,tPor,.2f,.2f);text(m,mk,"más aire, menos esfuerzo",540,580,58,CH,a);
 // meta
 a=pulse(t,tPor,tHoy,.15f,.2f);text(m,ant,"ASÍ ACABAN",540,380,140,CH,a);text(m,ant,"LOS CORREDORES",540,530,130,AM,a);
 // tarjeta
 float ca=pulse(t,tHoy+.05f,tSi,.3f,.2f);if(ca>0){float s0=(1-ss(tHoy,tHoy+.5f,t))*40;text(m,bold,"HOY, AL ACABAR CADA SERIE",540,690+s0,44,AM,ca,.5f,4);
  float km=ss(tMan3-.15f,tMan3+.2f,t);text(m,ant,"MANOS A",540,840+s0,130,CH,ca*std::max(km,.2f));text(m,ant,"LAS RODILLAS",540,975+s0,130,MI,ca*std::max(km,.2f));
  float kg=ss(tGua-.05f,tGua+.25f,t);text(m,mk,"Guárdalo",540,350,100,AM,ca*kg);
  float kt=ss(tTer-.15f,tTer+.15f,t);text(m,ant,"SERIE 1 · 2 · 3",540,470,80,CH,ca*kt);}
 // marca
 a=pulse(t,tSi,tAir,.15f,.2f);text(m,ant,"¿NARIZ CERRADA",540,400,124,CH,a);text(m,ant,"AL ENTRENAR?",540,540,124,MI,a);
 a=pulse(t,tAir-.05f,tQui,.2f,.2f);text(m,blk,"AirNaze",540,620,170,CH,a,.5f,-3);
 a=pulse(t,tPads-.1f,tQui,.2f,.2f);text(m,med,"pads que se pegan por fuera",540,750,52,CH,a);
 a=pulse(t,tArco-.1f,tQui,.2f,.2f);text(m,med,"+ un arco que se conecta",540,830,52,CH,a);
 a=pulse(t,tSud-.1f,tQui,.2f,.2f);text(m,mk,"aguanta el sudor",540,970,80,MI,a);
 // quién
 a=pulse(t,tQui,tProx,.15f,.2f);text(m,ant,"¿QUIÉN TE HA DICHO HOY",540,330,92,CH,a);text(m,ant,"«ESTE AÑO SÍ»?",540,585,118,MI,a);
 a=pulse(t,tPas-.05f,tProx,.2f,.2f);text(m,mk,"Pásaselo",540,930,130,AM,a);
 // cierre
 a=pulse(t,tProx,FIN+1,.2f);text(m,ant,"¿CABEZA",540,380,150,AM,a);a=pulse(t,tRod-.2f,FIN+1,.2f);text(m,ant,"O RODILLAS?",540,540,150,MI,a);
 static SubStyle S{&bold,1545,56,srgb(0xf1ede2),srgb(0x7fe3c4),0};subs(m,t,S,-1,tSon);}
int main(int c,char**v){init(c,v);tiempos();
 if(c==2){std::vector<Breath>b;for(float q=0;q<tSon;q+=.43f)b.push_back({q,.3f,1500,800,.26f});for(float q=tAire;q<tIncl;q+=.31f)b.push_back({q,.22f,1500,900,.24f});
  b.push_back({tIncl+.4f,1.6f,700,1400,.42f});b.push_back({tIncl+2.1f,2.f,900,400,.42f});b.push_back({tApo+.2f,1.3f,700,1400,.35f});b.push_back({tApo+1.6f,1.6f,900,400,.35f});b.push_back({tSi+.3f,2.f,700,1300,.3f});
  for(float q=tProx;q<tRod;q+=.43f)b.push_back({q,.3f,1500,800,.2f});
  std::vector<Ping>p={{0.02f,659.3f,.12f,1.f},{tSon,880,.12f,.8f},{tUlt,440,.14f,.6f},{tHaces,523.3f,.12f,.9f},{tAire,196,.22f,.9f},{tAire+.05f,233.1f,.12f,.9f},{tPrueba,783.99f,.16f,1.1f},{tApo,659.3f,.12f,1.2f},{tPor,987.8f,.12f,1.f},{tHoy,587.3f,.14f,1.1f},{tGua,784,.16f,1.2f},{tTer,1174.7f,.1f,1.f},{tAir,1174.7f,.12f,1.4f},{tQui,659.3f,.12f,1.f},{tPas,880,.14f,1.f},{tRod,1318.5f,.12f,1.6f}};
  std::vector<float>ecg;audio(b,{110,164.8f,220,277.2f},.38f,p,[&](float s){if(s<tUlt||s>tHaces)return 0.f;float ph=fmodf(s*2.9f,1);return .5f*expf(-ph*28)*sinf(2*PI*60*ph);});}
 return run(c,v,nullptr,draw);}
