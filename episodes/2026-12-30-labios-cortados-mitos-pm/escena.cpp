
// Reel "labios cortados · ¿mito o verdad?" · estilo HUMO REAL
// Cambios frente al humo del 25/12: perfil espejado (mira a la derecha) y despierto (ojo abierto), humo de boca VIOLETA,
// planos cerrados sobre los labios, nieve y calefacción, sellos MITO/VERDAD con golpe, títulos en Anton.
#include "estilos/humo.hpp"
inline float fract(float x){return x-floorf(x);}
Font ant(FT("Anton-Regular")),blk(INTER("Black")),bold(INTER("Bold")),med(INTER("Medium"));
float tTres,tMV,tLam,tV1,tSal,tFrio,tV2,tCal,tResp,tV3,tCada,tMiles,tGuarda,tHoy,tY,tAir,tPads,tArco,tAsi,FIN;
struct R{float t,d,g;};std::vector<R>B,N;
void tiempos(){tTres=A("tres");tMV=A("mito");tLam=A("lamerlos");tV1=A("mito",tLam);tSal=A("saliva");tFrio=A("es",tSal);tV2=A("mito",tFrio);tCal=A("calefaccion");
 tResp=A("respirar");tV3=A("verdad",tResp);tCada=A("cada");tMiles=A("miles");tGuarda=A("guardalo");tHoy=A("para",tGuarda);tY=A("y",A("nariz"));tAir=A("airnaze");tPads=A("pads");tArco=A("arco");tAsi=A("asi",tArco);FIN=NF/30.f;
 B={{-1.6f,2.3f,1},{.85f,1.9f,1},{2.95f,1.9f,.95f},{tLam-.1f,1.1f,.55f},{tResp+.1f,1.5f,1},{tV3+.2f,1.4f,1},{tCada+.6f,1.3f,1},{tMiles-1.f,.9f,1},{tMiles+.05f,.55f,1},{tMiles+.6f,.55f,1},{tMiles+1.15f,.6f,.85f},{tAsi+.05f,1.9f,1},{tAsi+2.1f,FIN-tAsi-1.5f,1}};
 N={{tFrio+.2f,1.7f,.8f},{tCal-.1f,1.8f,.8f}};for(float s=tHoy+.15f;s<tAsi-.6f;s+=2.25f)N.push_back({s,1.9f,1});}
float env(std::vector<R>&v,float t){float g=0;for(auto&r:v)if(t>r.t&&t<r.t+r.d){float k=(t-r.t)/r.d;g=std::max(g,r.g*ss(0,.12f,k)*(1-ss(.62f,1,k)));}return g;}
float boca_(float t){float o=1-ss(tFrio-.5f,tFrio-.1f,t)*(1-ss(tResp-.3f,tResp+.1f,t));o*=1-ss(tHoy-.2f,tHoy+.3f,t)*(1-ss(tAsi-.4f,tAsi,t));if(t>tLam&&t<tFrio)o=std::min(o,mix(1.f,.55f,pulse(t,tLam,tFrio,.3f,.3f)));return o;}
float evap(float t){return pulse(t,tSal-.3f,tFrio-.2f,.3f,.4f);}
void step(int f){float t=f/30.f;static float ult=-1;auto paso=[&](float tt,int ff){float o=boca_(tt);if(fabsf(o-ult)>.004f){humoShape(o);ult=o;}
  humoStep(ff,[&](int s){boca(env(B,tt),tt,s,ff);nariz(env(N,tt),tt,s,ff);
   float e=evap(tt);if(e>.01f){float w=.25f*sinf(tt*3+s);emit(650+14*sinf(tt*7),1172,sinf(w),-1,10,2.2f*e,.55f*e,0,ff);}},
   tt>tFrio-.4f&&tt<tResp?.955f:tt>tGuarda&&tt<tHoy?.965f:tt>tHoy&&tt<tAsi-.3f?.95f:.9962f, .9885f, .3f);};
 if(f==0)for(int i=34;i>0;i--)paso(-i/30.f,-i);
 paso(t,f);}
// perfil con paleta propia: boca violeta, nariz cian, fondo ciruela-noche
void perfil2(Img&m){Img s;
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;auto lit=[&](F&a){int l=std::max(x-3,0),r=std::min(x+3,W-1),T=std::max(y-3,0),b=std::min(y+3,H-1);float gx=a[y*W+r]-a[y*W+l],gy=a[b*W+x]-a[T*W+x];return cl(1+1.1f*(-gx*.5f-gy*.85f),.35f,2.1f);};
  float a=d[0][i],b=d[1][i];V3 c;if(a>.002f){float k=1-expf(-a*2.3f);c+=mix(hex(0x4a128a),hex(0xf1c6ff),k*k)*(k*lit(d[0])*1.05f);}if(b>.002f){float k=1-expf(-b*2.6f);c+=mix(hex(0x0b49c9),hex(0xbdf6ff),k*k)*(k*lit(d[1])*1.25f);}s.p[i]=c;}
 Img g=down(s,8);blurbox(g,16);Img g2=down(s,8);blurbox(g2,5);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float Y=y/(float)H;V3 bg=mix(hex(0x140c30),hex(0x05040f),Y);bg+=hex(0x3a3aa8)*(.20f*expf(-(powf((x-420)/520.f,2)+powf((y-900)/600.f,2))));
  float D=smp(sd,GW,GH,x/2.f-.25f,y/2.f-.25f);V3 L=g.bil(x/8.f-.4f,y/8.f-.4f),L2=g2.bil(x/8.f-.4f,y/8.f-.4f);float in=ss(1.2f,-1.2f,D);
  V3 face=hex(0x090a20);float Dn=std::min(D,0.f),r1=expf(Dn/7.f),r2=expf(Dn/60.f),n=.8f+.4f*noise({x*.03f,y*.03f,2});face+=hex(0x8fa6ff)*(r1*.55f+r2*.10f*n)*(1-ss(1250,1900,y)*.6f);face+=L*(r2*2.2f*n+.25f)+L2*(r1*2.6f);
  V3 out=bg+L*.35f+s.at(x,y);m.at(x,y)=mix(out,face+s.at(x,y)*.12f,in);
  // ojo ABIERTO (despierto, de día): almendra con iris
  {float ex=748,ey=836;float qx=(x-ex)/40.f;if(fabsf(qx)<1){float h=13*(1-qx*qx);float up=ey-h,dn=ey+h*.75f;float k=ss(2.5f,0,fabsf(y-up)-1.5f)*.9f+ss(2.f,0,fabsf(y-dn)-1.f)*.5f;
    float ix=x-(ex-14),iy=y-ey,ir=sqrtf(ix*ix+iy*iy);float iris=(y>up&&y<dn)?ss(10.f,8.f,ir):0;m.at(x,y)=mix(m.at(x,y),hex(0x9fbaff)*.7f+L*3,cl(k));m.at(x,y)=mix(m.at(x,y),hex(0xbfe8ff)*1.2f,iris*.85f);}}}
}
inline void camara2(Img&m,float cx,float cy,float z,float sx,float sy){Img o(W,H);cx=cl(cx,W/2/z,W-W/2/z);cy=cl(cy,H/2/z,H-H/2/z);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float X=W-1-x;o.at(x,y)=m.bil(cx+(X-W*.5f)/z+sx,cy+(y-H*.5f)/z+sy);}m=std::move(o);}
// sello MITO / VERDAD con golpe
void sello(Img&m,float t,float t0,float t1,bool verdad,float y){float a=pulse(t,t0,t1,.06f,.25f);if(a<=0)return;float k=ss(0,.18f,t-t0);float sz=mix(250.f,190.f,k);
 V3 c=verdad?srgb(0x7df0b4):srgb(0xff6b7a);std::string s=verdad?"¡VERDAD!":"¡MITO!";float w=textw(ant,s,sz,2)+70,h=sz*.95f;float rot=verdad?-.04f:.05f;
 for(int yy=y-h*.82f-30;yy<y+h*.25f+30;yy++)for(int xx=540-w/2-30;xx<540+w/2+30;xx++){if(xx<0||xx>=W||yy<0||yy>=H)continue;float px=xx-540,py=yy-(y-h*.3f);float rx=px*cosf(rot)+py*sinf(rot),ry=-px*sinf(rot)+py*cosf(rot);
  float qx=fabsf(rx)-w/2,qy=fabsf(ry)-h*.55f;float e=std::max(qx,qy);float b=cl(1-fabsf(e+6)/5.f);float in=cl(-e/2.f);m.at(xx,yy)=mix(m.at(xx,yy),m.at(xx,yy)*.35f,in*a*.8f);m.at(xx,yy)=mix(m.at(xx,yy),c,b*a);}
 text(m,ant,s,540,y,sz,c,a,.5f,2,.5f);}
void draw(int f,Img&m){float t=f/30.f;perfil2(m);
 float cx=600,cy=1150,z=1.75f;auto P=[&](float a,float b,float x0,float y0,float z0,float x1,float y1,float z1){if(t>=a&&t<b){float k=ss(0,1,(t-a)/(b-a));cx=mix(x0,x1,k);cy=mix(y0,y1,k);z=mix(z0,z1,k);}};
 P(-1,tTres,620,1060,1.70f,640,1065,1.85f);P(tTres,tLam,560,1060,1.25f,540,1000,1.0f);P(tLam,tSal,640,1150,1.38f,630,1160,1.52f);P(tSal,tFrio,650,1120,1.55f,660,1000,1.45f);
 P(tFrio,tCal,520,980,1.0f,540,1000,1.08f);P(tCal,tResp,560,1060,1.1f,580,1100,1.22f);P(tResp,tCada,620,1170,1.6f,630,1175,1.82f);P(tCada,tGuarda,560,1120,1.3f,520,1080,1.18f);
 P(tGuarda,tHoy,540,980,1.0f,540,980,1.03f);P(tHoy,tY,590,1060,1.55f,600,1070,1.7f);P(tY,tAsi,540,960,1.0f,540,960,1.04f);P(tAsi,FIN+1,600,1075,1.55f,620,1065,1.72f);
 float sh=0;for(float v:{tV1,tV2,tV3})sh+=expf(-(t-v)*14)*(t>=v);float sx=sh*14*sinf(t*90),sy=sh*10*cosf(t*77);
 camara2(m,cx,cy,z,sx,sy);
 // nieve (es solo cosa del frío)
 float an=pulse(t,tFrio,tCal+.3f,.3f,.4f);if(an>0)for(int i=0;i<160;i++){float h1=fract(sinf(i*12.9898f)*43758.5f),h2=fract(sinf(i*78.233f)*12345.6f),h3=fract(sinf(i*3.17f)*999.1f);float X=fract(h1+.03f*sinf(t*.7f+i))*W,Y=fract(h2+t*(.05f+.06f*h3))*H;float r=2+4*h3;
  for(int yy=Y-r-2;yy<=Y+r+2;yy++)for(int xx=X-r-2;xx<=X+r+2;xx++){if(xx<0||yy<0||xx>=W||yy>=H)continue;float dd=sqrtf((xx-X)*(xx-X)+(yy-Y)*(yy-Y));m.at(xx,yy)+=V3(.75f,.85f,1.f)*(cl(r+1-dd)*an*.9f);}}
 // calefacción: ondas de calor naranja que suben desde abajo
 float ac=pulse(t,tCal-.1f,tResp+.1f,.35f,.4f);if(ac>0){
  #pragma omp parallel for
  for(int y=900;y<H;y++)for(int x=0;x<W;x++){float k=ss(900,1920,y);float ph=sinf(x*.018f+y*.006f-t*5.5f+2*sinf(y*.004f+t));float l=powf(cl(1-fabsf(fmodf(x+40*sinf(y*.01f-t*3)+2000,120)-60)/5.f),2);m.at(x,y)+=hex(0xff7a2a)*(ac*k*(.18f*(ph*.5f+.5f)+.55f*l*k));}}
 if(t>tGuarda&&t<tHoy){float k=pulse(t,tGuarda,tHoy,.25f,.25f);for(auto&c:m.p)c=c*(1-.7f*k);}
 if(t>tY&&t<tAsi){float k=pulse(t,tY,tAsi,.3f,.3f);for(auto&c:m.p)c=c*(1-.55f*k);}
 bloom(m,.5f,.25f);develop(m,1.12f,.3f,.018f,f);
 // flash blanco en cada veredicto
 {float fl=0;for(float v:{tV1,tV2,tV3})fl=std::max(fl,(t>=v)*expf(-(t-v)*18));if(fl>.01f)for(auto&c:m.p)c=mix(c,V3(1),fl*.35f);}
 V3 w(1),vi=srgb(0xd9a8ff),cy_=srgb(0x8fe9ff),oro=srgb(0xffd98a),ro=srgb(0xff6b7a),ve=srgb(0x7df0b4);float a;
 // gancho
 a=pulse(t,-1,tTres-.05f,.1f,.2f);text(m,ant,"¿LABIOS CORTADOS?",540,330,114,w,a,.5f,1,.5f);text(m,ant,"Y NO PARAN DE PELARSE",540,450,82,vi,a,.5f,2,.5f);
 a=pulse(t,tTres,tLam,.2f,.2f);text(m,med,"3 frases",540,270,54,w,a,.5f,4,.4f);{float sz=150,x=540-textw(ant,"¿MITO O VERDAD?",sz,1)/2;text(m,ant,"¿MITO",x,430,sz,ro,a*ss(tMV-.15f,tMV+.05f,t),0,1,.5f);x+=textw(ant,"¿MITO ",sz,1);text(m,ant,"O",x,430,sz,w,a*ss(tMV+.1f,tMV+.3f,t),0,1,.5f);x+=textw(ant,"O ",sz,1);text(m,ant,"VERDAD?",x,430,sz,ve,a*ss(A("verdad",tMV)-.1f,A("verdad",tMV)+.1f,t),0,1,.5f);}
 // afirmaciones
 auto afirm=[&](float t0,float t1,int n,const char*l1,const char*l2){float a=pulse(t,t0-.05f,t1,.2f,.2f);if(a<=0)return;char b[8];snprintf(b,8,"%d/3",n);text(m,med,b,540,262,46,vi,a,.5f,6,.4f);text(m,ant,l1,540,380,112,w,a,.5f,1,.5f);text(m,ant,l2,540,490,112,w,a,.5f,1,.5f);};
 afirm(tLam,tFrio,1,"LAMERLOS","LOS HIDRATA");afirm(tFrio,tResp,2,"ES SOLO COSA","DEL FRÍO");afirm(tResp,tCada+.9f,3,"RESPIRAR POR LA","BOCA LOS SECA");
 sello(m,t,tV1,tFrio,false,700);sello(m,t,tV2,tResp,false,700);sello(m,t,tV3,tCada+.9f,true,700);
 a=pulse(t,tSal+.1f,tFrio-.05f,.25f,.2f);text(m,bold,"la saliva se evapora",540,880,54,w,a,.5f,0,.5f);text(m,bold,"y se lleva más agua",540,950,54,vi,a,.5f,0,.5f);
 a=pulse(t,tCal,tResp,.25f,.2f);text(m,ant,"CALEFACCIÓN",540,900,96,srgb(0xffa060),a,.5f,4,.5f);text(m,bold,"también reseca",540,975,52,w,a,.5f,0,.5f);
 a=pulse(t,tCada+.9f,tGuarda,.25f,.2f);text(m,ant,"EL AIRE LES PASA",540,340,104,w,a,.5f,1,.5f);text(m,ant,"POR ENCIMA",540,450,104,vi,a,.5f,1,.5f);
 a=pulse(t,tMiles-.05f,tGuarda,.15f,.2f);text(m,ant,"× MILES AL DÍA",540,620,96,oro,a,.5f,2,.5f);
 // guárdalo a mitad
 a=pulse(t,tGuarda,tHoy-.05f,.2f,.25f);if(a>0){float s0=(1-ss(tGuarda,tGuarda+.3f,t))*40;float X=540,Y=640+s0;for(int y=0;y<170;y++)for(int x=0;x<120;x++)if(!(y>110&&fabsf(x-60.f)<(y-110)*1.0f))m.at(X-60+x,Y+y)=mix(m.at(X-60+x,Y+y),oro,a);
  text(m,ant,"GUÁRDALO",540,980+s0,150,oro,a,.5f,2,.5f);text(m,bold,"que la 3 es la que nadie mira",540,1080+s0,50,w,a,.5f,0,.5f);}
 // tarjeta HOY
 a=pulse(t,tHoy-.05f,tY,.3f,.25f);if(a>0){float s0=(1-a)*60;for(int y=330;y<820;y++)for(int x=110;x<970;x++){float qx=std::max(fabsf(x-540.f)-430+40,0.f),qy=std::max(fabsf(y-575.f)-245+40,0.f),e=sqrtf(qx*qx+qy*qy)-40;if(e<1)m.at(x,y)=mix(m.at(x,y),e>-5?vi:srgb(0x1a1240),cl(1-e)*a*.94f);}
  text(m,bold,"HOY, EN CASA",540,430+s0,46,vi,a,.5f,8);text(m,ant,"LABIOS CERRADOS",540,560+s0,100,w,a,.5f,1);text(m,ant,"Y AIRE POR LA NARIZ",540,680+s0,86,cy_,a,.5f,1);
  text(m,bold,"Guárdalo",540,770+s0,46,oro,a,.5f,0);}
 a=pulse(t,tY,tAir-.05f,.2f,.2f);text(m,ant,"¿NARIZ CERRADA?",540,900,124,w,a,.5f,1);
 a=pulse(t,tAir-.05f,tAsi,.25f,.3f);text(m,ant,"AIRNAZE",540,860,190,w,a,.5f,6,.4f);text(m,med,"va por fuera",540,950,54,cy_,a,.5f,2,.3f);
 a=pulse(t,tPads-.1f,tAsi,.25f,.3f);text(m,bold,"Pads que se pegan por fuera",540,1080,52,w,a,.5f,0,.3f);a=pulse(t,tArco-.15f,tAsi,.25f,.3f);text(m,bold,"+ un arco que se conecta",540,1155,52,cy_,a,.5f,0,.3f);
 // cierre en bucle
 a=pulse(t,tAsi,FIN+1,.25f);text(m,ant,"¿LABIOS CORTADOS?",540,330,114,w,a,.5f,1,.5f);text(m,ant,"MIRA POR DÓNDE RESPIRAS",540,450,80,vi,a*ss(A("mira",tAsi)-.1f,A("mira",tAsi)+.15f,t),.5f,2,.5f);
 static SubStyle S{&bold,1450,68,V3(1),srgb(0xd9a8ff),.7f};subs(m,t,S,-1,tTres-.05f);}
int main(int c,char**v){init(c,v);tiempos();if(c==2){std::vector<Breath>b;for(auto&r:B)if(r.t+r.d>0){float s=std::max(r.t,0.f);b.push_back({s,r.t+r.d-s,850,400,.85f});}for(auto&r:N)b.push_back({r.t,r.d,2400,1500,.42f});
  std::vector<Ping>p={{tMV,659.3f,.12f,.6f},{tV1,196,.22f,.5f},{tV1,293.7f,.12f,.4f},{tV2,196,.22f,.5f},{tV2,293.7f,.12f,.4f},{tV3,392,.2f,.7f},{tV3,587.3f,.14f,.9f},{tGuarda,784,.16f,1.f},{tHoy,987.8f,.12f,.9f},{tAir,1174.7f,.14f,1.4f},{tAsi,659.3f,.12f,1.f}};
  audio(b,{98,146.8f,196,246.9f},.32f,p);}return run(c,v,step,draw);}
