// Reel "boca seca" · estilo HUMO REAL · ejemplo completo con voz, subtítulos, marca y CTA
#include "estilos/humo.hpp"
Font blk(INTER("Black")),bold(INTER("Bold")),med(INTER("Medium"));
float tSeca,tNariz,tCual,tLabios,tDiez,tComodo,tAbre,tGuarda,tMarca,tAir,tPads,tArco,tManda,FIN;
struct R{float t,d,g;};std::vector<R>B,N; // respiraciones por boca / nariz
std::vector<float>marca; // máscara del nombre hecho de humo
void tiempos(){tSeca=A("por");tNariz=A("ahora");tCual=A("tu",tNariz);tLabios=A("labios");tDiez=A("diez");tComodo=A("vas");tAbre=A("se",tComodo);tGuarda=A("guardalo");tMarca=A("y",tGuarda+1.5f);tAir=A("airnaze");tPads=A("pads");tArco=A("arco");tManda=A("mandaselo");FIN=NF/30.f;
 B={{-1.2f,2.6f,1},{1.9f,1.9f,1},{4.3f,2.0f,1},{tCual+.1f,1.1f,.8f},{tAbre+.25f,2.4f,1},{tManda-.1f,FIN-tManda+.6f,1}};
 N={{tNariz+.35f,4.2f,1},{tCual+1.3f,1.2f,1},{tLabios+.1f,1.0f,.9f},{tComodo,1.7f,1}};
 for(int i=0;i<10;i++)N.push_back({tDiez+i*(tComodo-tDiez-.1f)/10,.17f,1});
 Img k;text(k,blk,"AirNaze",540,900,214,V3(1),1,.5f,-4);marca.resize(W*H);for(int i=0;i<W*H;i++)marca[i]=k.p[i].x;}
float env(std::vector<R>&v,float t){float g=0;for(auto&r:v)if(t>r.t&&t<r.t+r.d){float k=(t-r.t)/r.d;g=std::max(g,r.g*ss(0,.12f,k)*(1-ss(.62f,1,k)));}return g;}
float boca_(float t){float o=1-ss(tNariz-.25f,tNariz+.25f,t);o=std::max(o,.75f*pulse(t,tCual-.1f,tCual+1.4f,.25f,.3f));o=std::max(o,pulse(t,tAbre+.05f,tGuarda+.3f,.35f,.4f));return std::max(o,ss(tManda-1.f,tManda-.2f,t));}
float cortes[8];
void step(int f){float t=f/30.f;static float ult=-1;auto paso=[&](float tt,int ff){float o=boca_(tt);if(fabsf(o-ult)>.004f){humoShape(o);ult=o;}
  bool mk=tt>tMarca&&tt<tManda-.15f;solido=!mk;
  humoStep(ff,[&](int s){boca(env(B,tt),tt,s,ff);nariz(env(N,tt),tt,s,ff);
   if(mk){float a=ss(tAir-.35f,tAir+.35f,tt)*(1-ss(tManda-.75f,tManda-.45f,tt));if(a>.01f){
     #pragma omp parallel for
     for(int i=0;i<W*H;i++)if(marca[i]>.05f)d[1][i]=std::max(d[1][i],marca[i]*a*1.15f);
     for(int y=300;y<560;y++)for(int x=0;x<GW;x++){int i=y*GW+x;float q=fbm({x*.02f,y*.02f,tt*.35f},2),r=fbm({x*.02f+9,y*.02f,tt*.35f},2);u[i]=mix(u[i],(q-.375f)*2.2f,.12f);v[i]=mix(v[i],(r-.42f)*2.6f,.12f);}}
     else if(tt>tManda-.75f)for(int y=300;y<560;y++)for(int x=0;x<GW;x++)u[y*GW+x]-=.35f;}},
   tt>tNariz-.4f&&tt<tCual?.95f:tt>tLabios-.35f&&tt<tAbre?.945f:tt>tGuarda&&tt<tMarca?.96f:.9960f, mk?.965f:tt>tGuarda&&tt<tMarca?.975f:.9885f, mk?.12f:.3f);};
 if(f==0)for(int i=34;i>0;i--)paso(-i/30.f,-i);
 for(float c:{tNariz,tMarca,tManda-.12f})if(t>=c&&t<c+1/30.f)humoLimpia(.0f);
 paso(t,f);}
void draw(int f,Img&m){float t=f/30.f;bool mk=t>=tMarca&&t<tManda-.12f;perfil(m,!mk);
 // cámara por planos
 float cx=560,cy=1080,z=1.12f;auto P=[&](float a,float b,float x0,float y0,float z0,float x1,float y1,float z1){if(t>=a&&t<b){float k=ss(0,1,(t-a)/(b-a));cx=mix(x0,x1,k);cy=mix(y0,y1,k);z=mix(z0,z1,k);}};
 P(0,A("una",3),520,1080,1.02f,470,1120,1.20f);P(A("una",3),tSeca,400,1000,1.0f,430,1010,1.05f);P(tSeca,tNariz,560,1150,1.75f,575,1150,1.95f);P(tNariz,tCual,480,1060,1.62f,450,1090,1.35f);P(tCual,tLabios,520,1020,1.0f,520,1040,1.08f);P(tLabios,tAbre,480,1090,1.42f,480,1090,1.5f);P(tAbre,tGuarda,460,1120,1.25f,430,1130,1.12f);P(tGuarda,tMarca,540,960,1.0f,540,960,1.04f);if(mk){cx=540;cy=960;z=1+.02f*(t-tMarca)/5;}P(tManda-.12f,FIN+1,560,1080,1.12f,520,1080,1.02f);
 camara(m,cx,cy,z);
 if(t>tGuarda&&t<tMarca){float k=pulse(t,tGuarda,tMarca,.3f,.25f);for(auto&c:m.p)c=c*(1-.72f*k);}
 bloom(m,mk?.32f:.5f,.25f);develop(m,1.12f,.3f,.018f,f);
 V3 w(1),co=srgb(0xff9d7e),cy_=srgb(0x8fe9ff),oro=srgb(0xffd98a);float a;
 a=pulse(t,-1,2.62f,.1f,.25f);text(m,blk,"Así respiras",540,300,116,w,a,.5f,-2,.5f);text(m,blk,"con la boca abierta",540,415,98,co,a,.5f,-2,.5f);
 {float t0=A("una",3),t1=tSeca;a=pulse(t,t0,t1+.1f,.25f,.2f);if(a>0){float k=ss(0,1,(t-t0)/(t1-t0));int mn=23*60+40+(int)(k*(7*60+20));char b[8];snprintf(b,8,"%02d:%02d",(mn/60)%24,mn%60);float x=540-textw(blk,"00:00",190)/2;for(char*q=b;*q;q++){std::string g(1,*q);float cw=*q==':'?textw(blk,":",190):textw(blk,"0",190);text(m,blk,g,x+cw/2,380,190,w,a,.5f,0,.5f);x+=cw;}}}
 a=pulse(t,tSeca+.1f,tNariz,.25f,.2f);text(m,blk,"Boca seca",540,340,130,co,a,.5f,-2,.5f);
 a=pulse(t,tNariz+.1f,tCual,.3f,.25f);text(m,blk,"Por la nariz:",540,300,104,w,a,.5f,-2,.5f);text(m,blk,"un hilo",540,415,116,cy_,a,.5f,-2,.5f);
 a=pulse(t,tCual,tLabios-.1f,.25f,.2f);{float x=540-(textw(blk,"¿Boca o nariz?",118,-2))/2;text(m,blk,"¿Boca",x,350,118,co,a,0,-2,.4f);x+=textw(blk,"¿Boca ",118,-2);text(m,blk,"o",x,350,118,w,a,0,-2,.4f);x+=textw(blk,"o ",118,-2);text(m,blk,"nariz?",x,350,118,cy_,a,0,-2,.4f);}
 // contador 1–10 con aro
 a=pulse(t,tLabios+.1f,tAbre-.05f,.25f,.2f);if(a>0){float k=cl((t-tDiez)/(tComodo-tDiez-.1f));int n=t<tDiez?0:std::min(10,1+(int)(k*10));float R=150,X=540,Y=360;V3 cc=n==10?srgb(0x7df0b4):cy_;
  for(int y=Y-R-14;y<=Y+R+14;y++)for(int x=X-R-14;x<=X+R+14;x++){float dx=x-X,dy=y-Y,r=sqrtf(dx*dx+dy*dy),e=cl(8.5f-fabsf(r-R));if(e<=0)continue;float an=atan2f(dx,-dy);if(an<0)an+=2*PI;m.at(x,y)=mix(m.at(x,y),an<k*2*PI?cc:V3(1),e*a*(an<k*2*PI?1.f:.18f));}
  text(m,blk,n?std::to_string(n):"10",X,Y+52,150,n?w:V3(.8f),a,.5f,-3);text(m,bold,"solo por la nariz",540,590,50,cy_,a,.5f,0,.4f);}
 a=pulse(t,tAbre+.15f,tGuarda,.25f,.2f);text(m,blk,"¿Se te abre?",540,350,122,co,a,.5f,-2,.5f);
 // tarjeta para guardar
 a=pulse(t,tGuarda+.05f,tMarca,.3f,.25f);if(a>0){float s0=(1-a)*60;for(int y=560;y<1190;y++)for(int x=110;x<970;x++){float qx=std::max(fabsf(x-540.f)-430+56,0.f),qy=std::max(fabsf(y-875.f)-315+56,0.f),e=sqrtf(qx*qx+qy*qy)-56;if(e<1)m.at(x,y)=mix(m.at(x,y),e>-4?cy_:srgb(0x0d1a4a),cl(1-e)*a*.94f);}
  text(m,bold,"ESTA NOCHE",540,680+s0,44,cy_,a,.5f,6);text(m,blk,"1. Luz apagada",190,800+s0,66,w,a,0,-1);text(m,blk,"2. Labios cerrados",190,910+s0,66,w,a,0,-1);text(m,blk,"3. Diez por la nariz",190,1020+s0,66,w,a,0,-1);
  for(int y=0;y<64;y++)for(int x=0;x<46;x++)if(!(y>40&&fabsf(x-23.f)<(y-40)*1.0f))m.at(340+x,1086+y-10)=mix(m.at(340+x,1086+y-10),oro,a);text(m,bold,"Guárdalo",412,1126,52,oro,a,0);}
 a=pulse(t,tPads-.1f,tManda-.2f,.25f,.25f);text(m,bold,"Pads que se pegan por fuera",540,1060,52,w,a,.5f,0,.3f);a=pulse(t,tArco-.15f,tManda-.2f,.25f,.25f);text(m,bold,"+ un arco que se conecta",540,1136,52,cy_,a,.5f,0,.3f);
 a=pulse(t,tMarca+.1f,tAir-.1f,.25f,.2f);text(m,blk,"¿Nariz cerrada?",540,900,112,w,a,.5f,-2);
 a=pulse(t,tManda,FIN+1,.25f);text(m,blk,"Mándaselo a quien",540,300,96,w,a,.5f,-2,.5f);text(m,blk,"amanece así",540,412,112,co,a,.5f,-2,.5f);
 static SubStyle S{&blk,1440,72,V3(1),srgb(0x8fe9ff),.65f};subs(m,t,S,-1,2.62f);}
int main(int c,char**v){init(c,v);tiempos();if(c==2){std::vector<Breath>b;for(auto&r:B)if(r.t+r.d>0){float s=std::max(r.t,0.f);b.push_back({s,r.t+r.d-s,900,420,.9f});}for(auto&r:N)b.push_back({r.t,std::max(r.d,.22f),2400,1500,r.d<.3f?.5f:.4f});std::vector<Ping>p={{tSeca,220,.18f,.7f},{tNariz,880,.14f,.8f},{tCual,659.3f,.12f,.6f},{tComodo,1046.5f,.16f,.9f},{tAbre+.2f,196,.2f,.6f},{tGuarda,784,.16f,1.f},{tAir,1174.7f,.14f,1.4f},{tManda,659.3f,.14f,1.f}};for(int i=0;i<10;i++)p.push_back({tDiez+i*(tComodo-tDiez-.1f)/10,523.3f*powf(1.0595f,i),.10f,.12f});
  audio(b,{110,164.8f,220,277.2f},.34f,p);}return run(c,v,step,draw);}
