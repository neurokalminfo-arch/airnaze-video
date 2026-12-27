// Reel "flato al correr: ¿mito o verdad?" · estilo UNA LÍNEA (tinta sobre papel)
// Novedades respecto a la muestra: un corredor de tinta en vez de alguien dormido, sellos MITO/VERDAD
// con aro a mano, vaso que se llena, gráfica de ritmo, tarjeta "hoy" y frases a rotulador (Caveat).
#include "core.hpp"
Font serif(FT("DMSerifDisplay-Italic")),serifR(FT("DMSerifDisplay-Regular")),hand(FT("CaveatBrush-Regular")),med(INTER("Medium")),bold(INTER("Bold"));
float tMV,tC1,tM1,tTam,tC2,tV2,tSor,tC3,tTope,tV3,tHoy,tCinco,tObl,tGua,tC4,tM4,tBaja,tApr,tSuel,tLargo,tNar,tAir,tPads,tArco,tSudor,tPas,tEnero,tAntes,FIN;
void tiempos(){tMV=A("mito");tC1=A("solo");tM1=A("mito",tC1);tTam=A("tambien");tC2=A("beber");tV2=A("verdad",tC2);tSor=A("mejor");tC3=A("salir");tTope=A("tope");tV3=A("verdad",tC3);
 tHoy=A("asi");tCinco=A("cinco");tObl=A("obliga");tGua=A("guardalo");tC4=A("y",tGua+.5f);tM4=A("mito",tC4);tBaja=A("baja",tM4);tApr=A("aprieta");tSuel=A("suelta");tLargo=A("largo");
 tNar=A("y",tLargo+.3f);tAir=A("airnaze");tPads=A("pads");tArco=A("arco");tSudor=A("aguantan");tPas=A("pasaselo");tEnero=A("enero");tAntes=A("antes",tEnero);FIN=NF/30.f;}
using PL=std::vector<V3>;
void stroke(std::vector<float>&c,const PL&q,float w,int f,float upto=1,float taper=0){int n=q.size()*upto;for(int i=0;i+1<n;i++){V3 a=q[i],b=q[i+1];int k=std::max(1,(int)(len(b-a)/.8f));for(int s=0;s<k;s++){V3 p=mix(a,b,s/(float)k);float r=w*(.82f+.36f*noise({p.x*.013f,p.y*.02f,(float)(f/4)*.6f}));if(taper>0)r*=.25f+.75f*sinf(PI*cl((i+s/(float)k)/n));p.y+=1.2f*(noise({p.x*.02f,9,(float)(f/4)})-.5f);
  for(int y=p.y-r-2;y<=p.y+r+2;y++)for(int x=p.x-r-2;x<=p.x+r+2;x++){if(x<0||y<0||x>=W||y>=H)continue;float d=sqrtf((x-p.x)*(x-p.x)+(y-p.y)*(y-p.y));float v=cl(r+.6f-d);float&o=c[y*W+x];o=std::max(o,v);}}}}
PL seg(V3 a,V3 b,int n=12){PL o;for(int i=0;i<=n;i++)o.push_back(mix(a,b,i/(float)n));return o;}
PL ring(float cx,float cy,float rx,float ry,float a0=0,float turns=1,float wob=0,int seed=0){PL o;int n=90*turns;for(int i=0;i<=n;i++){float a=a0+2*PI*turns*i/n;float w=1+wob*(noise({i*.08f,(float)seed,3})-.5f);o.push_back({cx+cosf(a)*rx*w,cy+sinf(a)*ry*w,0});}return o;}
// suelo: sendero que se desplaza
const float GY=1235;float scroll=0,gait=0;
float ground(float x){return GY+14*sinf((x+scroll)*.0085f)+6*sinf((x+scroll)*.023f+1.3f);}
// corredor de tinta (mirando a la derecha). amp: zancada (1 correr, .45 andar). hand: mano al costado (flato)
struct Runner{float x,s,ph,amp,lean,hand;};
V3 hipOf(const Runner&r){return {r.x,ground(r.x)-150*r.s-7*r.s*fabsf(sinf(r.ph))*r.amp,0};}
void drawRunner(std::vector<float>&ink,const Runner&r,int f,float w=5.f){float s=r.s;V3 hip=hipOf(r);V3 neck=hip+V3(r.lean*48*s,-118*s,0);V3 head=neck+V3(r.lean*16*s+6*s,-40*s,0);
 stroke(ink,ring(head.x,head.y,27*s,29*s,0,1.02f,.08f,(int)r.x),w*s,f);stroke(ink,seg(hip,neck),w*s*1.1f,f);
 for(int i=0;i<2;i++){float p=r.ph+i*PI;float a=.62f*r.amp*sinf(p);V3 knee=hip+V3(sinf(a),cosf(a),0)*(74*s);float bend=.15f+r.amp*1.25f*std::max(0.f,sinf(p+1.1f));float b=a-bend;V3 foot=knee+V3(sinf(b),cosf(b),0)*(74*s);V3 toe=foot+V3(16*s,2*s,0);
  PL L=seg(hip,knee,10);PL q=seg(knee,foot,10);L.insert(L.end(),q.begin()+1,q.end());L.push_back(toe);stroke(ink,L,w*s,f);
  V3 sh=neck+V3(-4*s,14*s,0);PL arm;if(i==0&&r.hand>0){V3 el=sh+V3(-26*s,48*s,0),hd=mix(sh+V3(28*s,64*s,0),hip+V3(16*s,-30*s,0),r.hand);arm=seg(sh,el,8);PL q2=seg(el,hd,8);arm.insert(arm.end(),q2.begin()+1,q2.end());}
  else{float c=-.75f*r.amp*sinf(p)+.1f;V3 el=sh+V3(sinf(c),cosf(c),0)*(52*s);float d=c+1.55f;V3 hd=el+V3(sinf(d),cosf(d),0)*(46*s);arm=seg(sh,el,8);PL q2=seg(el,hd,8);arm.insert(arm.end(),q2.begin()+1,q2.end());}
  stroke(ink,arm,w*s*.95f,f);}}
// pinchazo: espiral coral en el costado
void pinch(std::vector<float>&red,const Runner&r,int f,float a,float t){if(a<.02f)return;V3 c=hipOf(r)+V3(r.lean*20*r.s+12*r.s,-48*r.s,0);PL o;float k=1+.12f*sinf(t*9);for(int i=0;i<=70;i++){float q=i/70.f;float an=q*4.2f*PI+t*3;float rr=(4+q*30)*r.s*k*a;o.push_back({c.x+cosf(an)*rr,c.y+sinf(an)*rr,0});}stroke(red,o,3.4f,f,1,1);
 for(int j=0;j<5;j++){float an=j*1.256f+.4f;float r0=40*r.s*k,r1=(58+8*sinf(t*7+j))*r.s*k;stroke(red,seg(c+V3(cosf(an),sinf(an),0)*r0,c+V3(cosf(an),sinf(an),0)*r1,4),3.f*a,f);}}
float cad(float t){ // zancadas por segundo según el plano
 if(t>=tC3&&t<tHoy)return 3.6f; if(t>=tC1&&t<tTam)return 1.9f; if(t>=tC4-.2f&&t<tNar)return 1.25f; return 2.8f;}
float spd(float t){if(t>=tC3&&t<tHoy)return 22;if(t>=tC4-.2f&&t<tNar)return 4;if(t>=tC1&&t<tTam)return 8;if(t>=tNar&&t<tPas)return 3;return 14;}
void step(int f){float t=f/30.f;gait+=2*PI*cad(t)/30.f/2;scroll+=spd(t);}
std::vector<float>paper;
void stamp(Img&m,std::vector<float>&lay,int f,float t,float t0,float t1,const char*w,V3 col,float y){float a=pulse(t,t0,t1,.08f,.3f);if(a<=0)return;float pop=1+.35f*(1-ss(t0,t0+.18f,t));(void)m;(void)col;(void)w;(void)y;
 float rx=strlen(w)>6?420:320;stroke(lay,ring(540,y-58,rx*pop,112*pop,-2.2f,1.08f,.10f,(int)(t0*10)),6.5f,f,ss(t0,t0+.45f,t));}
void stampText(Img&m,float t,float t0,float t1,const char*w,V3 col,float y){float a=pulse(t,t0,t1,.08f,.3f);if(a<=0)return;float pop=1+.35f*(1-ss(t0,t0+.18f,t));text(m,serifR,w,540,y,(strlen(w)>6?140:170)*pop,col,a,.5f,2);}
void draw(int f,Img&m){float t=f/30.f;if(paper.empty()){paper.resize(W*H);
  #pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++)paper[y*W+x]=(fbm({x*.35f,y*.35f,1},3)-.44f)*.10f+(fbm({x*.006f,y*.006f,4},3)-.44f)*.07f+(noise({x*.02f,y*.9f,7})-.5f)*.018f;}
 V3 P=srgb(0xf6efe0),INK=srgb(0x15204a),SKY=srgb(0xbfd0ee),CO=srgb(0xf0654a),DEEP=srgb(0x2b4fb8),MOST=srgb(0xe2a43a);
 std::vector<float>ink(W*H),red(W*H),blu(W*H);
 // ---- suelo (en el plano de la marca se vuelve una ola que respira)
 float wave=pulse(t,tNar+.2f,tPas+.1f,.9f,.6f);std::vector<float>gy(W);for(int x=0;x<W;x++){float g=ground(x);float wv=GY-30+40*sinf(x*.0075f-t*1.1f)+12*sinf(x*.019f+t*.7f);gy[x]=mix(g,wv,wave);}
 float gdraw=.25f+.75f*ss(-.5f,.7f,t);{PL L;for(int x=-20;x<=W+20;x+=6)L.push_back({(float)x,gy[std::clamp(x,0,W-1)],0});stroke(ink,L,5.2f,f,gdraw);}
 // ---- corredores
 bool solo=t<tTam||(t>=tC3&&t<tHoy)||(t>=tC4-.2f&&t<tNar)||t>=tPas-.05f;
 Runner R{540,1.35f,gait,1,.18f,0};
 if(t>=tC1&&t<tTam){R.amp=.8f;R.lean=.08f;}
 if(t>=tC3&&t<tHoy){R.amp=1.25f;R.lean=.42f;R.x=560;}
 if(t>=tC4-.2f&&t<tNar){R.amp=.42f;R.lean=.02f;R.hand=ss(tC4-.1f,tC4+.4f,t);R.x=520;}
 if(t>=tPas-.05f){R.x=540;}
 if(solo){drawRunner(ink,R,f);
  float pa=pulse(t,.2f,tMV,.2f,.2f)+pulse(t,tC1+.5f,tM1,.3f,.2f)+pulse(t,tC4-.1f,tBaja+.2f,.25f,.3f)*1.3f+ss(tAntes,tAntes+.4f,t)*.8f;pinch(red,R,f,std::min(pa,1.3f),t);
  if(t>=tC3&&t<tHoy)for(int j=0;j<6;j++){float y=hipOf(R).y-120+j*38,ph=fmodf(t*2.3f+j*.37f,1);float x0=R.x-110-ph*420;stroke(ink,seg({x0,y,0},{x0-60-30*(j%3),y,0},6),3.2f*sinf(PI*ph),f);}}
 // grupo de corredores veteranos
 if(t>=tTam&&t<tC2){float in=ss(tTam,tTam+.5f,t);for(int k=0;k<3;k++){Runner q{mix(1300.f,250.f+290*k,in)-60*(t-tTam),1.f,gait*1.05f+k*1.9f,1,.2f,0};drawRunner(ink,q,f,5.5f);pinch(red,q,f,.8f,t+k);}}
 // ---- vaso (beber mucho justo antes)
 float ga=pulse(t,tC2,tC3,.35f,.3f);float lv=GY-20;
 if(ga>0){float x0=395,x1=685,top=735,bot=GY-18;PL g={{x0,top,0},{x0+28,bot,0},{x1-28,bot,0},{x1,top,0}};PL gg;for(size_t i=0;i+1<g.size();i++){PL s=seg(g[i],g[i+1],20);gg.insert(gg.end(),s.begin(),s.end());}stroke(ink,gg,5.5f,f,ss(tC2,tC2+.45f,t));
  float fill=ss(tC2+.4f,tV2-.2f,t);float sip=ss(tSor,tSor+.6f,t);lv=mix(bot,top+40,fill);lv=mix(lv,bot-110,sip);}
 // ---- gráfica de ritmo (salir a tope)
 if(t>=tC3&&t<tHoy){PL q;for(int i=0;i<=80;i++){float u=i/80.f;float x=130+u*820;float y=mix(760.f,545.f,ss(.18f,.32f,u))+10*sinf(u*40+t*5)*ss(.3f,.4f,u);q.push_back({x,y,0});}stroke(red,q,5.f,f,ss(tC3+.1f,tTope+.6f,t));}
 // ---- tarjeta "hoy"
 float ca=pulse(t,tHoy+.05f,tC4-.15f,.3f,.25f);if(ca>0){PL b;float L0=110,R0=970,T0=560,B0=1150;auto cor=[&](V3 a,V3 c){PL s=seg(a,c,30);b.insert(b.end(),s.begin(),s.end());};cor({L0,T0,0},{R0,T0+6,0});cor({R0,T0+6,0},{R0-4,B0,0});cor({R0-4,B0,0},{L0+6,B0-4,0});cor({L0+6,B0-4,0},{L0,T0,0});stroke(ink,b,5.f,f,ss(tHoy,tHoy+.6f,t));
  if(t>tGua){float k=ss(tGua,tGua+.3f,t);PL bm={{770,B0-80,0},{770,B0+40*k,0},{810,B0+10*k,0},{850,B0+40*k,0},{850,B0-80,0}};stroke(red,bm,5.f,f,k);}}
 // ---- aire largo al soltar (consejo 3)
 if(t>=tSuel&&t<tNar){V3 mo=hipOf(R)+V3(R.lean*64+40,-160,0);PL q;for(int i=0;i<=60;i++){float u=i/60.f;q.push_back({mo.x+u*360,mo.y-u*20+14*sinf(u*12-t*4)*u,0});}stroke(blu,q,4.5f,f,ss(tSuel,tLargo+.4f,t),1);}
 // ---- sellos
 stamp(m,red,f,t,tM1,tC2-.05f,"¡MITO!",CO,360);stamp(m,blu,f,t,tV2,tSor+.1f,"¡VERDAD!",DEEP,360);stamp(m,blu,f,t,tV3,tHoy,"¡VERDAD!",DEEP,360);stamp(m,red,f,t,tM4,tBaja,"¡MITO!",CO,360);
 // ---- composición
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;float g=paper[i];V3 c=P;float edge=6*(noise({x*.03f,y*.03f,3})-.5f);
  float ty=gy[x];float k=ss(7,12,y-ty+edge);if(k>0){float deep=ss(0,900,y-ty)*.55f;float gr=.78f+.5f*(fbm({x*.008f,y*.014f,2},3)-.4f)+g*2.2f;V3 w=mix(SKY,DEEP,cl(deep));c=mix(c,c*mix(V3(1),w,cl(gr)),k*gdraw);}
  if(ga>0&&y>lv+8*sinf(x*.03f+t*5)*(1-ss(tV2,tV2+1,t))&&y<GY-22){float u=(y-735)/(GY-18-735);float xl=395+28*u+8,xr=685-28*u-8;if(x>xl+edge&&x<xr+edge){float gr=.8f+.6f*(fbm({x*.01f,y*.01f,5},3)-.4f);c=mix(c,c*mix(V3(1),mix(SKY,DEEP,.45f),gr),ga*.95f);}}
  if(ca>0&&x>116&&x<964&&y>566&&y<1144)c=mix(c,srgb(0xfbf7ee),ca*.85f);
  c=c*(1+g*1.1f);c=mix(c,INK,ink[i]*(.93f+g));c=mix(c,CO,red[i]*.95f);c=mix(c,DEEP,blu[i]*.95f);
  float u=(x-540)/540.f,v=(y-960)/960.f;c=c*(1-.07f*(u*u+v*v));float n=(hsh(x,y,f/4)-.5f)*.03f;m.at(x,y)=c+V3(n);}
 V3 I=INK;float a;
 // gancho
 a=pulse(t,-1,tMV,.1f,.2f);text(m,serif,"¿Flato",540,330,150,I,a);text(m,serif,"al correr?",540,480,150,CO,a);
 a=pulse(t,tMV,tC1+.05f,.15f,.2f);{float x=540-textw(serif,"¿Mito o verdad?",128)/2;text(m,serif,"¿Mito",x,400,128,CO,a,0);x+=textw(serif,"¿Mito ",128);text(m,serif,"o verdad?",x,400,128,DEEP,a,0);}
 // frases (a rotulador) y veredictos
 auto frase=[&](float t0,float t1,const char*l1,const char*l2){float q=pulse(t,t0,t1,.2f,.2f);text(m,hand,l1,540,320,92,I,q);text(m,hand,l2,540,420,92,I,q);};
 frase(tC1,tM1,"«Solo le da a quien","está en baja forma»");frase(tC2,tV2,"«Beber mucho justo","antes, más flato»");frase(tC3,tV3,"«Salir a tope","también lo trae»");frase(tC4-.1f,tM4,"«Si pincha, aguantas","y sigues igual»");
 stampText(m,t,tM1,tC2-.05f,"¡MITO!",CO,360);stampText(m,t,tV2,tSor+.1f,"¡VERDAD!",DEEP,360);stampText(m,t,tV3,tHoy,"¡VERDAD!",DEEP,360);stampText(m,t,tM4,tBaja,"¡MITO!",CO,360);
 a=pulse(t,tTam+.1f,tC2,.25f,.2f);text(m,med,"también a corredores de años",540,560,50,I,a);
 a=pulse(t,tSor,tC3,.25f,.25f);text(m,serif,"Mejor a sorbos",540,380,112,DEEP,a);a=pulse(t,A("rato")-.1f,tC3,.25f,.25f);text(m,med,"y un rato antes de salir",540,470,50,I,a);
 a=pulse(t,tC3+.4f,tHoy,.25f,.2f);text(m,bold,"RITMO",130,520,40,CO,a,0,4);
 // tarjeta
 if(ca>0){float s0=(1-ca)*40;text(m,bold,"HOY, AL SALIR",540,660+s0,44,CO,ca,.5f,6);text(m,serif,"Los primeros",540,780+s0,96,I,ca);
  float k5=pulse(t,tCinco-.1f,tC4,.2f,.2f);text(m,serif,"5 minutos,",540,905+s0,132,DEEP,std::max(k5,ca*.25f)*ca);
  float kn=ss(A("solo",tCinco)-.1f,A("solo",tCinco)+.2f,t);text(m,serif,"solo por la nariz",540,1015+s0,84,I,kn*ca);
  float ko=ss(tObl-.1f,tObl+.2f,t)*(1-ss(tGua-.2f,tGua,t));text(m,med,"te obliga a ir suave",540,1095+s0,46,I,ko*ca);
  float kg=ss(tGua-.05f,tGua+.25f,t);text(m,serif,"Guárdalo",745,1112,72,CO,kg*ca,1);}
 a=pulse(t,tHoy+.05f,tC4-.15f,.3f,.25f);if(a>0){int sec=std::max(0,300-(int)std::max(0.f,(t-tCinco)*1));char b[8];snprintf(b,8,"%d:%02d",sec/60,sec%60);text(m,serif,b,540,440,150,DEEP,a);}
 // consejos (sin números)
 auto tip=[&](float t0,const char*s,float y,V3 col){float q=pulse(t,t0-.1f,tNar,.2f,.25f);if(q<=0)return;float sx=(1-ss(t0-.1f,t0+.2f,t))*40;text(m,serif,s,540+sx,y,88,col,q);};
 tip(tBaja,"Baja el ritmo",340,I);tip(tApr,"aprieta suave",450,I);tip(tSuel,"y suelta largo",560,DEEP);
 // marca
 a=pulse(t,tNar+.05f,tAir,.2f,.2f);text(m,serif,"¿Nariz cerrada",540,380,112,I,a);text(m,serif,"al entrenar?",540,500,112,I,a);
 a=pulse(t,tAir-.05f,tPas,.25f,.25f);text(m,serifR,"AirNaze",540,560,170,DEEP,a,.5f,2);
 a=pulse(t,tPads-.1f,tPas,.25f,.25f);text(m,med,"pads que se pegan por fuera",540,690,54,I,a);
 a=pulse(t,tArco-.1f,tPas,.25f,.25f);text(m,med,"+ un arco que se conecta",540,770,54,I,a);
 a=pulse(t,tSudor-.1f,tPas,.25f,.25f);text(m,hand,"aguanta el sudor",540,880,84,CO,a);
 // cierre (enlaza con el gancho)
 a=pulse(t,tPas,FIN+1,.25f);text(m,serif,"Pásaselo a quien",540,330,112,I,a);text(m,serif,"empieza en enero",540,460,112,CO,a);
 a=pulse(t,tAntes-.1f,FIN+1,.25f);text(m,hand,"antes de su primer flato",540,580,80,I,a);
 static SubStyle S{&bold,1470,60,srgb(0x15204a),srgb(0xf0654a),0};subs(m,t,S,-1,tC1);}
int main(int c,char**v){init(c,v);tiempos();
 if(c==2){std::vector<Breath>b;for(float q=tC3+.2f;q<tV3;q+=.42f)b.push_back({q,.3f,1300,700,.28f});b.push_back({tSuel,1.6f,900,380,.5f});b.push_back({tNar+.3f,2.2f,700,1400,.35f});b.push_back({tNar+2.6f,2.6f,900,380,.35f});
  std::vector<Ping>p={{0.02f,659.3f,.12f,1.f},{tMV,783.99f,.1f,.8f},{tM1,196,.22f,.9f},{tM1+.05f,233.1f,.12f,.9f},{tV2,880,.2f,1.f},{tV2+.06f,1108.7f,.1f,1.f},{tV3,880,.2f,1.f},{tV3+.06f,1318.5f,.1f,1.f},{tHoy,587.3f,.12f,1.f},{tGua,784,.16f,1.2f},{tM4,196,.22f,.9f},{tM4+.05f,233.1f,.12f,.9f},{tAir,1174.7f,.12f,1.4f},{tPas,659.3f,.12f,1.2f}};
  audio(b,{146.8f,220,293.7f,370},.38f,p);}
 return run(c,v,step,draw);}
