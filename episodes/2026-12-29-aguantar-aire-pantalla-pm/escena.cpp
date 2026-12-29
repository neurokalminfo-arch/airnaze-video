// Reel "¿Aguantas el aire?" · estilo ROSTRO DE LUZ · formato pasos
// Busto de un millón de puntos mirando el móvil: el aire se congela, respira cortito, hombros arriba;
// después los 3 pasos (soltar, bajar hombros, aire hasta la barriga) y vuelta al principio.
#include "core.hpp"
#include <omp.h>
Font blk(INTER("Black")),bold(INTER("Bold")),med(INTER("Medium"));
float el(V3 p,V3 c,V3 r){p=p-c;float k0=len({p.x/r.x,p.y/r.y,p.z/r.z}),k1=len({p.x/r.x/r.x,p.y/r.y/r.y,p.z/r.z/r.z});return k0*(k0-1)/(k1+1e-6f);}
float cap(V3 p,V3 a,V3 b,float r0,float r1){V3 d=b-a;float t=cl(dot(p-a,d)/dot(d,d));return len(p-a-d*t)-mix(r0,r1,t);}
float head(V3 p){p.x=fabsf(p.x);float d=el(p,{0,.36f,-.14f},{.76f,.90f,.93f});d=smin(d,el(p,{0,-.22f,.14f},{.57f,.80f,.68f}),.35f);d=smin(d,el(p,{0,-.84f,.52f},{.21f,.17f,.19f}),.28f);
 d=smin(d,cap(p,{0,-.80f,.45f},{.52f,-.45f,-.12f},.13f,.13f),.25f);d=smin(d,el(p,{.36f,-.14f,.52f},{.2f,.2f,.2f}),.25f);d=smin(d,cap(p,{0,.24f,.80f},{.36f,.27f,.66f},.055f,.06f),.18f);
 d=smax(d,-el(p,{.28f,.09f,.92f},{.17f,.10f,.17f}),.16f);d=smin(d,el(p,{.275f,.06f,.66f},{.165f,.125f,.135f}),.09f);
 d=smin(d,cap(p,{0,.20f,.80f},{0,-.18f,1.03f},.055f,.085f),.12f);d=smin(d,el(p,{0,-.21f,1.03f},{.115f,.10f,.115f}),.06f);d=smin(d,el(p,{.115f,-.25f,.91f},{.075f,.07f,.095f}),.05f);d=smax(d,-el(p,{.062f,-.335f,.955f},{.036f,.055f,.055f}),.02f);
 d=smin(d,el(p,{0,-.475f,.80f},{.205f,.042f,.085f}),.06f);d=smin(d,el(p,{0,-.57f,.79f},{.165f,.052f,.09f}),.06f);d=smax(d,-el(p,{0,-.518f,.90f},{.21f,.010f,.06f}),.03f);
 d=smin(d,el(p,{.775f,.0f,-.10f},{.055f,.19f,.12f}),.04f);
 d=smin(d,cap(p,{0,-.6f,-.18f},{0,-1.7f,-.30f},.42f,.44f),.18f);d=smin(d,cap(p,{0,-1.95f,-.34f},{1.12f,-2.12f,-.36f},.36f,.33f),.42f);d=smin(d,el(p,{.45f,-2.7f,-.18f},{.85f,.95f,.50f}),.35f);return d;}
V3 grad(V3 p){float e=.004f;return norm({head(p+V3(e,0,0))-head(p-V3(e,0,0)),head(p+V3(0,e,0))-head(p-V3(0,e,0)),head(p+V3(0,0,e))-head(p-V3(0,0,e))});}
struct Pt{V3 p,n;float r,ao;};std::vector<Pt>pts;struct Br{V3 p;float s,w;};std::vector<Br>tree;std::vector<V3>path;
std::mt19937 rg(5);float U(){return std::uniform_real_distribution<float>()(rg);}
void branch(V3 a,V3 dir,float L,float w,float s,int dep){V3 q=a,d=dir;int n=L*700*(.5f+w*8);float st=L/n;for(int i=0;i<n;i++){q+=d*st;V3 r=norm(V3(U()-.5f,U()-.5f,U()-.5f))*(w*(.8f+.2f*U()));tree.push_back({q+r,s+i*st,w});}
 if(dep==0)return;int k=dep>5?2:(U()<.35f?3:2);for(int i=0;i<k;i++){V3 rn=norm(V3(U()-.5f,(U()-.5f)*.8f,U()-.5f));V3 ctr(q.x>0?.50f:-.50f,-2.12f,-.12f);V3 e=q-ctr;float ou=len({e.x/.44f,e.y/.66f,e.z/.30f});V3 nd=norm(d+rn*.95f+V3(0,-.12f,0)-norm(e)*(ss(.80f,1.15f,ou)*1.3f));branch(q,nd,L*(.74f+.16f*U()),w*.72f,s+L,dep-1);}}
float SMAX=4.7f;
void nube(){const int N=1000000;std::vector<Pt>o(N);
 #pragma omp parallel
 {std::mt19937 g(29+
 #ifdef _OPENMP
 omp_get_thread_num()*7
 #else
 0
 #endif
 );std::uniform_real_distribution<float>u(0,1);
 #pragma omp for
 for(int i=0;i<N;i++){for(;;){V3 p((u(g)*2-1)*1.6f,-3.0f+4.35f*u(g),-1.2f+2.5f*u(g));V3 e=p-V3(0,-.12f,.95f);float wt=.16f+.84f*expf(-(e.x*e.x/.40f+e.y*e.y/.50f+e.z*e.z/.45f));if(u(g)>wt)continue;if(fabsf(head(p))>.11f)continue;for(int k=0;k<5;k++)p=p-grad(p)*head(p);if(fabsf(head(p))>.004f)continue;
  // láminas verticales esta vez (aspecto de escáner girado respecto a la muestra)
  float lx=.018f;float xq=roundf(p.x/lx)*lx;p.x=mix(p.x,xq,.80f);V3 n=grad(p);p=p-n*head(p);float ao=cl(head(p+n*.12f)/.12f);o[i]={p,n,u(g),ao*ao};break;}}}
 pts=o;for(int i=0;i<16000;i++){float k=U()*2-1;int sd=U()<.5f?-1:1;V3 p(sd*(.278f+.135f*k),.022f-.048f*(1-k*k)+(U()-.5f)*.010f,.86f-.05f*k*k);for(int j=0;j<6;j++)p=p-grad(p)*head(p);pts.push_back({p,grad(p),2.2f+U(),1});}
 path={{.062f,-.36f,.98f},{.062f,-.20f,.86f},{.045f,-.10f,.62f},{.02f,-.14f,.30f},{0,-.34f,.05f},{0,-.70f,-.05f},{0,-1.15f,-.18f},{0,-1.52f,-.20f}};
 float s=0;for(int m=0;m<2;m++){s=0;for(size_t i=0;i+1<path.size();i++){V3 a=path[std::max((int)i-1,0)],b=path[i],c=path[i+1],d=path[std::min(i+2,path.size()-1)];float L=len(c-b);int n=L*5200;for(int k=0;k<n;k++){float t=U();V3 q=(b*2+(c-a)*t+(a*2-b*5+c*4-d)*(t*t)+(b*3-a-c*3+d)*(t*t*t))*.5f;if(m&&q.y>-.6f)q.x=-q.x;float w=mix(.030f,.052f,cl(s/1.2f));V3 r=norm(V3(U()-.5f,U()-.5f,U()-.5f))*w;tree.push_back({q+r,s+L*t,w});}s+=L;}}
 rg.seed(12);for(int sd=-1;sd<=1;sd+=2)branch(path.back(),norm(V3(sd*.80f,-.75f,.05f)),.40f,.052f,s,8);
 float mx=0;for(auto&b:tree)mx=std::max(mx,b.s);SMAX=mx+.05f;}

// ---- tiempos anclados a la voz
float tFij,tDel,tPor1,tSin,tPorEso,tTres,tUno,tSuelta,tDos,tBaja,tTres2,tCoge,tBarriga,tPara,tSi,tAir,tPads,tArco,tGuarda,tY,FIN;
void tiempos(){tFij=A("fijate");tDel=A("delante");tPor1=A("por",tDel);tSin=A("sin",tDel);tPorEso=A("por",tSin+.5f);tTres=A("tres");tUno=A("uno");tSuelta=A("suelta");tDos=A("dos");tBaja=A("baja",tDos);
 tTres2=A("tres",tDos);tCoge=A("coge");tBarriga=A("barriga");tPara=A("para",tBarriga);tSi=A("si",tPara);tAir=A("airnaze");tPads=A("pads");tArco=A("arco");tGuarda=A("guardalo");tY=A("y",tGuarda+2.f);FIN=NF/30.f;}
// nivel de aire en el árbol (0 vacío, 1 hasta abajo)
const float HOLD=.24f;
float calmL(float t){return .62f+.38f*cosf(2*PI*(t-(tBarriga+.7f))/5.2f);}
float Lraw(float t){
 float L=HOLD;
 float sh=pulse(t,tDel+.05f,tSin+.05f,.25f,.2f);                                   // respiración cortita
 L+=sh*(-.10f+.12f*(.5f-.5f*cosf(2*PI*(t-tDel)/1.05f)));
 L=mix(L,0.f,ss(tSuelta-.05f,tDos-.25f,t));                                         // 1 · soltar todo
 L=mix(L,1.f,ss(tCoge-.1f,tBarriga+.5f,t));                                          // 3 · aire hasta abajo
 float c=ss(tBarriga+.5f,tBarriga+.9f,t);L=mix(L,calmL(t),c);                        // calma
 L=mix(L,HOLD,ss(tY-.1f,tY+.9f,t));                                                  // vuelta al principio
 return L;}
float tiltA(float t){return .40f*(1-ss(tTres+.2f,tUno+.6f,t))+.40f*ss(tY,tY+1.f,t);}  // cabeza hacia el móvil
float shoulder(float t){float s=.45f+.55f*ss(tPorEso+.3f,tPorEso+1.6f,t);s*=1-ss(tBaja-.1f,tBaja+.8f,t);return s+.6f*ss(tY,tY+1.f,t);}
float phoneV(float t){return tiltA(t)/.40f;}

struct Cam{float ang,S,top,xo;};
Cam camAt(float t){
 auto K=[&](float a,float b,Cam c0,Cam c1)->std::pair<bool,Cam>{if(t>=a&&t<b){float k=ss(0,1,(t-a)/(b-a));return{true,{mix(c0.ang,c1.ang,k),mix(c0.S,c1.S,k),mix(c0.top,c1.top,k),mix(c0.xo,c1.xo,k)}};}return{false,c0};};
 std::vector<std::tuple<float,float,Cam,Cam>>ks={
  {-1,tDel,{.62f,400,560,0},{.48f,440,560,0}},              // gancho: 3/4 mirando el móvil
  {tDel,tPor1,{.10f,300,560,0},{-.10f,315,560,0}},           // respira cortito: frontal
  {tPor1,tSin,{-.45f,340,470,0},{-.55f,360,440,0}},          // por arriba: 3/4 al otro lado, bajando
  {tSin,tPorEso,{1.15f,470,330,-30},{1.08f,500,300,-30}},  // sin respirar: perfil, primer plano de la nariz
  {tPorEso,tTres,{0,250,560,0},{0,240,600,0}},               // hombros en las orejas: plano entero
  {tTres,tUno,{.30f,300,560,0},{.22f,310,560,0}},            // 3 pasos
  {tUno,tDos,{1.38f,430,560,-60},{1.28f,450,560,-60}},       // 1 soltar: perfil, el aire sale
  {tDos,tTres2,{-.12f,250,600,0},{0,250,600,0}},             // 2 hombros abajo: plano entero
  {tTres2,tPara,{-.65f,300,560,0},{.20f,335,560,0}},         // 3 aire hasta la barriga: giro
  {tPara,tSi,{.35f,300,560,0},{.45f,300,560,0}},             // tarjeta
  {tSi,tAir-.05f,{-.20f,560,240,0},{-.10f,600,220,0}},       // nariz cerrada: cerca
  {tAir-.05f,tGuarda,{-.35f,330,560,0},{.25f,330,560,0}},    // AirNaze
  {tGuarda,tY,{.75f,330,600,0},{.62f,345,600,0}},            // guárdalo
  {tY,FIN+1,{.62f,400,560,0},{.55f,420,560,0}}};             // bucle
 for(auto&[a,b,c0,c1]:ks){auto r=K(a,b,c0,c1);if(r.first)return r.second;}return{.6f,400,560,0};}

V3 deform(V3 p,float tl,float sh,float br){
 // hombros arriba
 float ax=fabsf(p.x);float wsh=ss(.25f,.8f,ax)*ss(-1.35f,-1.85f,p.y);p.y+=sh*.40f*wsh;
 // pecho que se llena
 float c=cl((-1.3f-p.y)/1.2f);p.z+=br*.10f*c;p.x*=1+br*.05f*c;p.y+=br*.03f*c;
 // cabeza hacia abajo (mirar el móvil)
 float wn=ss(-1.05f,-.45f,p.y);if(wn>0){V3 q=p-V3(0,-.8f,-.1f);q=rotX(q,tl*wn);p=q+V3(0,-.8f,-.1f);}
 return p;}

// móvil: rectángulo de puntos delante del pecho, con la pantalla hacia la cara
std::vector<V3>phone;void mkPhone(){V3 C(0,-1.25f,1.25f),u(1,0,0),v=norm(V3(0,.5f,.87f));float w=.24f,h=.44f;
 for(int i=0;i<9000;i++){float k=U()*2*(w+h);V3 q;float r=.045f;if(k<2*w){float x=-w+k;q=C+u*x+v*(h*(U()<.5f?1:-1));}else{float y=-h+(k-2*w);q=C+v*y+u*(w*(U()<.5f?1:-1));}phone.push_back(q);}
 for(int i=0;i<6000;i++)phone.push_back(C+u*((U()*2-1)*(w-.02f))+v*((U()*2-1)*(h-.02f))+V3(0,0,-.001f));}

void card(Img&m,float a,V3 edge,V3 fill){for(int y=560;y<1190;y++)for(int x=110;x<970;x++){float qx=std::max(fabsf(x-540.f)-430+56,0.f),qy=std::max(fabsf(y-875.f)-315+56,0.f),e=sqrtf(qx*qx+qy*qy)-56;if(e<1)m.at(x,y)=mix(m.at(x,y),e>-4?edge:fill,cl(1-e)*a*.94f);}}
void marcador(Img&m,float x0,float y0,float s,V3 c,float a){for(int y=0;y<64*s;y++)for(int x=0;x<46*s;x++){float yy=y/s,xx=x/s;if(!(yy>40&&fabsf(xx-23.f)<(yy-40)*1.0f)){int X=x0+x,Y=y0+y;if(X>=0&&Y>=0&&X<W&&Y<H)m.at(X,Y)=mix(m.at(X,Y),c,a);}}}

void draw(int f,Img&m){if(pts.empty()){nube();mkPhone();}float t=f/30.f;
 float L=Lraw(t),dL=(Lraw(t+.05f)-Lraw(t-.05f))/.1f;float tl=tiltA(t),sh=shoulder(t),pv=phoneV(t);float br=L*.9f;
 Cam C=camAt(t);float ang=C.ang,S=C.S;
 auto cam=[&](V3 p){p=deform(p,tl,sh,br);p=rotY(p,ang);p=rotX(p,-.04f);float z=7.4f-p.z;float k=7.4f/z*S;return V3(540+C.xo+p.x*k,C.top+(1.26f-p.y)*k,z);};
 const int dq=6;std::vector<float>zb((W/dq+1)*(H/dq+1),1e9);std::vector<V3>q(pts.size());
 #pragma omp parallel for
 for(size_t i=0;i<pts.size();i++)q[i]=cam(pts[i].p);
 for(size_t i=0;i<pts.size();i++){int x=q[i].x/dq,y=q[i].y/dq;if(x>=0&&y>=0&&x<=W/dq&&y<=H/dq){float&z=zb[y*(W/dq+1)+x];z=std::min(z,q[i].z);}}
 bool held=t<tDel||(t>=tSin&&t<tTres)||t>=tY;
 V3 bg0=held?hex(0x2a1240):hex(0x0b2350);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float r=sqrtf(powf((x-540)/720.f,2)+powf((y-860)/820.f,2));m.at(x,y)=mix(mix(hex(0x0b2350),bg0,.55f),hex(0x02040d),cl(r))*.55f;}
 V3 cyan=hex(0x7fe9ff),blue=hex(0x2a5bff),gold=hex(0xffb35c),coral=hex(0xff7a6a),pwhite=hex(0xd8f6ff);V3 L1=norm(V3(-.5f,.45f,.75f));
 V3 phC=rotY(deform(V3(0,-1.25f,1.25f),0,0,0),ang);
 for(size_t i=0;i<pts.size();i++){auto&P=pts[i];V3 n0=P.n;float wn=ss(-1.05f,-.45f,P.p.y);if(wn>0)n0=rotX(n0,tl*wn);V3 n=rotY(n0,ang);float x=q[i].x,y=q[i].y;if(n.z<.02f)continue;int X=x/dq,Y=y/dq;if(X<0||Y<0||X>W/dq||Y>H/dq)continue;if(q[i].z>zb[Y*(W/dq+1)+X]+.10f)continue;
  float dif=cl(dot(n,L1)),rim=powf(1-cl(n.z),2.2f);float sc=.5f+.5f*sinf(P.p.x*9-t*2.0f);float chest=cl((-1.25f-P.p.y)/.7f);float a=(.05f+.62f*dif*dif+.75f*rim)*(.35f+.65f*P.ao)*(1-.62f*chest);bool lash=P.r>1.5f;if(lash)a=.9f;a*=lash?1:.65f+.7f*P.r;float tw=!lash&&P.r>.985f?3.f:1.f;
  float nz=expf(-powf(len(P.p-V3(0,-.24f,1.0f))/.30f,2))*cl(fabsf(dL)*1.5f);
  // luz del móvil en la cara
  float pl=0;if(pv>.01f&&P.p.y>-1.f&&P.p.z>.2f){V3 wp=rotY(deform(P.p,tl,sh,br),ang);V3 d=phC-wp;float dd=len(d);pl=pv*cl(dot(n,d/dd))*expf(-dd*1.4f)*1.6f;}
  V3 c=mix(blue,cyan,cl(dif*1.1f+rim*.5f+sc*.12f))*(a*.23f*tw)+gold*(nz*.16f)+pwhite*(pl*a*.22f);
  float en=cl(1-(t+.35f)/.9f);x+=en*60*(hsh(i,5,3)-.5f);y+=en*en*90*(hsh(i,2,3)-.5f);m.add(x,y,c);}
 // móvil
 if(pv>.01f)for(size_t i=0;i<phone.size();i++){V3 s=cam(phone[i]);bool edge=i<9000;m.add(s.x,s.y,pwhite*(pv*(edge?.55f:.09f)*(.8f+.4f*hsh(i,f,1))));}
 // árbol del aire
 float front=L*SMAX;bool exh=dL<-.05f;float moving=cl(fabsf(dL)*3.f);
 for(auto&b:tree){V3 s=cam(b.p);float lit=cl((front-b.s)*3.f);float hd=expf(-powf((front-b.s)/.22f,2))*moving;float fl=.75f+.35f*sinf(b.s*9-t*9*(exh?-1:1));
  V3 base=mix(cyan,gold,ss(.9f,2.4f,b.s));if(exh)base=mix(base,gold,.55f);if(held)base=mix(base,coral,.35f);
  V3 c=base*(lit*.26f*fl)+V3(1,.95f,.85f)*(hd*.55f)+blue*.012f;m.add(s.x,s.y,c);}
 // anillo de la barriga: se abre cuando el aire llega abajo
 {float ba=ss(.7f,1.f,L)*(t>tCoge&&t<tY?1.f:0.f);if(ba>0)for(int i=0;i<7000;i++){float an=hsh(i,9,2)*2*PI,j=hsh(i,8,2);float R=.95f+.25f*L;V3 p(cosf(an)*R*(1+.04f*j),-2.85f+.06f*(j-.5f),-.2f+sinf(an)*R*.55f);V3 s=cam(p);float fr=sinf(an)>0?1.f:.35f;m.add(s.x,s.y,gold*(ba*.22f*fr));}}
 // aire exterior: entra cuando inspiras, sale (dorado) cuando sueltas
 {float inA=cl(dL*2.2f),outA=cl(-dL*2.2f);if(inA+outA>.01f)for(int i=0;i<5200;i++){float h1=hsh(i,1,1),h2=hsh(i,2,1),h3=hsh(i,3,1),h4=hsh(i,4,1);int sd=h4<.5f?-1:1;bool out=outA>inA;float amp=out?outA:inA;float d=.9f+.5f*h1;float k=fmodf(t/d+h3,1.f);float a=h1*2*PI,R=(.25f+1.05f*sqrtf(h2));
  for(int j=0;j<9;j++){float kk=k-j*.009f;if(kk<0)break;float e=out?1-powf(1-kk,1.6f):powf(1-kk,1.55f);float tw=a+e*1.6f*sd;V3 p{sd*.062f+cosf(tw)*R*e*.62f,-.36f-(out?1.05f:.75f)*e+sinf(tw)*R*e*.42f,.98f+(out?.75f:1.15f)*e};
   // las corrientes siguen a la cabeza
   V3 s=cam(p);float al=sinf(PI*cl(kk))*(1-j/9.f)*amp;V3 c=(out?mix(gold,cyan,kk):cyan)*(al*1.5f);m.add(s.x,s.y,c);if(h2>.5f)m.add(s.x+1,s.y,c*.6f);}}}
 bool cardOn=t>tPara&&t<tSi;
 if(cardOn){float k=pulse(t,tPara,tSi,.3f,.25f);for(auto&c:m.p)c=c*(1-.70f*k);}
 bloom(m,1.0f,.05f);develop(m,1.25f,.35f,.02f,f);
 V3 w(1),cy=srgb(0x9deeff),co=srgb(0xff9d7e),oro=srgb(0xffcf96);float a;
 auto title2=[&](const char*l1,V3 c1,float s1,const char*l2,V3 c2,float s2,float a,float y=300){text(m,blk,l1,540,y,s1,c1,a,.5f,-2,.55f);text(m,blk,l2,540,y+s2*1.06f+8,s2,c2,a,.5f,-2,.55f);};
 auto reloj=[&](float x,float y,float sz,V3 c,float a){int sec=(int)t;char b[8];snprintf(b,8,"0:%02d",sec%60);float xx=x-textw(blk,"0:00",sz)/2;for(char*p=b;*p;p++){std::string g(1,*p);float cw=*p==':'?textw(blk,":",sz):textw(blk,"0",sz);text(m,blk,g,xx+cw/2,y,sz,c,a,.5f,0,.5f);xx+=cw;}};
 // gancho y bucle
 a=std::max(pulse(t,-1,tDel,.1f,.2f),pulse(t,tY+.05f,FIN+1,.25f));title2("¿Aguantas",w,118,"el aire?",cy,138,a);
 a=pulse(t,-1,tDel,.1f,.2f);if(a>0){float bl=.5f+.5f*sinf(t*2*PI*1.6f);for(int y=-16;y<=16;y++)for(int x=-16;x<=16;x++)if(x*x+y*y<=256)m.at(410+x,1488+y)=mix(m.at(410+x,1488+y),co,a*bl);reloj(560,1520,96,w,a);}
 // respira cortito / por arriba
 a=pulse(t,tDel+.05f,tPor1,.2f,.2f);title2("Respiras",w,108,"cortito",co,120,a);
 a=pulse(t,tPor1,tSin,.2f,.2f);title2("…y solo",w,108,"por arriba",co,120,a);
 // sin respirar + reloj grande
 a=pulse(t,tSin,tPorEso,.2f,.2f);if(a>0){text(m,blk,"Sin respirar",540,300,112,co,a,.5f,-2,.6f);reloj(540,500,170,w,a);}
 // hombros
 a=pulse(t,tPorEso,tTres,.2f,.2f);title2("Hombros en",w,104,"las orejas",co,116,a);
 if(a>0){for(int sd=-1;sd<=1;sd+=2){float bx=540+sd*270,by=1180-28*sinf(t*6);for(int k=0;k<2;k++){float yy=by-k*46;for(int y=-22;y<=22;y++)for(int x=-36;x<=36;x++){float d=fabsf(-fabsf((float)x)*.62f+y);if(d<6){int X=bx+x,Y=yy+y;m.at(X,Y)=mix(m.at(X,Y),co,a*cl(6-d)*.9f);}}}}}
 // 3 pasos
 a=pulse(t,tTres,tUno,.15f,.15f);if(a>0){text(m,blk,"3",540,470,260,cy,a,.5f,0,.6f);text(m,blk,"pasos",540,580,110,w,a,.5f,-2,.6f);}
 auto paso=[&](const char*n,const char*l1,const char*l2,V3 c2,float a){text(m,bold,n,540,250,46,cy,a,.5f,8,.5f);text(m,blk,l1,540,350,98,w,a,.5f,-2,.55f);if(l2)text(m,blk,l2,540,460,98,c2,a,.5f,-2,.55f);};
 a=pulse(t,tUno,tDos,.2f,.2f);paso("PASO 1","Suelta el aire","largo y lento",oro,a);
 a=pulse(t,tDos,tTres2,.2f,.2f);paso("PASO 2","Baja los",  "hombros",cy,a);
 a=pulse(t,tTres2,tPara,.2f,.2f);paso("PASO 3","Aire por la nariz","hasta la barriga",oro,a);
 // tarjeta para hoy
 a=pulse(t,tPara+.05f,tSi,.3f,.25f);if(a>0){float s0=(1-a)*60;card(m,a,cy,srgb(0x0d1a4a));
  text(m,bold,"PARA HOY",540,680+s0,44,cy,a,.5f,6);text(m,blk,"Cada vez que",540,800+s0,70,w,a,.5f,-1);text(m,blk,"bloquees el móvil:",540,890+s0,70,w,a,.5f,-1);text(m,blk,"1 respiración así",540,1000+s0,70,oro,a,.5f,-1);
  marcador(m,370,1076+s0,1,oro,a);text(m,bold,"Guárdalo",442,1126+s0,52,oro,a,0);}
 // AirNaze (una sola vez, sin dibujar el producto)
 a=pulse(t,tSi+.05f,tAir-.05f,.2f,.2f);title2("¿Nariz",w,112,"cerrada?",cy,124,a);
 a=pulse(t,tAir-.05f,tGuarda,.25f,.25f);text(m,blk,"AirNaze",540,380,170,w,a,.5f,-4,.6f);
 a=pulse(t,tPads-.1f,tGuarda,.25f,.25f);text(m,bold,"Pads que se pegan por fuera",540,1230,52,w,a,.5f,0,.6f);
 a=pulse(t,tArco-.15f,tGuarda,.25f,.25f);text(m,bold,"+ un arco que se conecta",540,1305,52,cy,a,.5f,0,.6f);
 // guárdalo
 a=pulse(t,tGuarda,tY,.2f,.2f);if(a>0){marcador(m,540-46*1.6f/2,170,1.6f,oro,a);text(m,blk,"Guárdalo",540,390,130,oro,a,.5f,-2,.6f);text(m,blk,"y mañana, pruébalo",540,490,68,w,a,.5f,-1,.6f);text(m,blk,"con el primer correo",540,570,68,cy,a,.5f,-1,.6f);}
 static SubStyle Sb{&blk,1440,72,V3(1),srgb(0x9deeff),.7f};if(t<tY)subs(m,t,Sb,-1,tDel-.05f);}

int main(int c,char**v){init(c,v);tiempos();
 if(c==2){std::vector<Breath>b;
  // respiración cortita: inspiraciones rápidas
  for(float s=tDel;s<tSin-.3f;s+=1.05f){b.push_back({s+.05f,.45f,2200,1600,.25f});b.push_back({s+.55f,.4f,900,600,.18f});}
  b.push_back({tSuelta,tDos-tSuelta-.2f,1000,380,.7f});                 // soltar largo
  b.push_back({tCoge-.05f,tBarriga+.5f-tCoge,2400,1300,.55f});          // inspirar hasta abajo
  for(float s=tBarriga+.7f;s<tY-1;s+=5.2f){b.push_back({s+.2f,2.4f,1000,420,.35f});b.push_back({s+2.7f,2.3f,2300,1500,.3f});}
  std::vector<Ping>p={{.02f,1174.7f,.08f,.8f},{tDel,659.3f,.10f,.5f},{tSin,220,.16f,.9f},{tPorEso,196,.14f,.7f},{tTres,784,.14f,.9f},{tUno,880,.12f,1.2f},{tDos,987.8f,.12f,1.f},{tTres2,1046.5f,.12f,1.2f},{tPara,784,.16f,1.f},{tAir,1174.7f,.14f,1.4f},{tGuarda,880,.14f,1.f},{tY,1174.7f,.08f,.8f}};
  float d0=tDel,s0=tSin,s1=tTres,y0=tY;
  audio(b,{87.3f,130.8f,174.6f,220},.40f,p,[=](float t){bool on=t<d0||(t>=s0&&t<s1)||t>=y0;if(!on)return 0.f;float fr=t-floorf(t);if(fr>.03f)return 0.f;return .22f*sinf(2*PI*2600*fr)*expf(-fr*180);});}
 return run(c,v,nullptr,draw);}
