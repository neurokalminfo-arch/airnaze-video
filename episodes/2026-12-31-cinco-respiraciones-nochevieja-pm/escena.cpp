// Reel "las cinco respiraciones" · estilo LA BURBUJA · experimento: Nochevieja, 5:00 en la cama y respirando a mil
// Cambios frente al 26-12: otro personaje (piel morena), gorro de fiesta en cono con rayas magenta/oro en vez de gorro de dormir,
// manta vino con confeti dorado, pared violeta con estrellas, confeti cayendo, y la acción: burbujas que se cuentan
// (ronda 1: muchas pequeñas por la boca que estallan rápido; ronda 2: pocas, grandes y lentas por la nariz).
#include "rm.hpp"
Font blk(INTER("Black")),bold(INTER("Bold"));
float T,Br,Mo,Rb,Eye,Smile,Sink;V3 Bc;
float tNormal,tHaz,tR1,tSeis,tOcho,tR2,tCoges,tSueltas,tTe,tDos,tSoltar,tGuarda,tY,tAir,tPads,tArco,tManda,tComparad,tA,FIN;
struct Ev{float s,d;int src;float r;bool pop;};std::vector<Ev>EV;
void tiempos(){tNormal=A("normal");tHaz=A("haz");tR1=A("ronda");tSeis=A("seis");tOcho=A("ocho");tR2=A("ronda",tOcho);tCoges=A("coges");tSueltas=A("sueltas");
 tTe=A("te",tSueltas);tDos=A("dos",tTe);tSoltar=A("soltar");tGuarda=A("guardalo");tY=A("y",tGuarda+1);tAir=A("airnaze");tPads=A("pads");tArco=A("arco");tManda=A("mandaselo");
 tComparad=A("comparad");tA=A("a",tComparad);FIN=NF/30.f;
 // ronda 1 (y gancho): respiración rápida por la boca; 8 estallidos exactos dentro de la ronda 1
 float P=(tR2-.35f-(tR1+.45f))/7.f;float s0=tR1+.45f-P*.62f;while(s0>-.3f)s0-=P;
 for(float s=s0;s<tR2-.5f;s+=P)EV.push_back({s,P*.62f,0,.27f+.10f*hsh(s*10,3,1),true});
 // ronda 2: lentas por la nariz
 EV.push_back({tR2+.25f,tCoges-.25f-(tR2+.25f),1,.72f,true});
 EV.push_back({tSueltas,tDos-tSueltas,1,.92f,true});
 EV.push_back({tSoltar-.15f,tGuarda-.1f-(tSoltar-.15f),1,1.0f,false});
 EV.push_back({tAir+.5f,tManda-.35f-(tAir+.5f),1,.80f,true});
 EV.push_back({tA+.2f,FIN-(tA+.2f)+.6f,1,.95f,false});}
const V3 M0(.17f,-.34f,1.24f),N0(.02f,-.08f,1.30f);
V3 dirOf(int s){return s?norm(V3(.60f,.18f,.78f)):norm(V3(.62f,-.42f,.60f));}
float growOf(const Ev&e,float t){float k=(t-e.s)/e.d;if(k<0||k>1)return -1;return e.src?ss(0,1,k)*(.85f+.15f*k):powf(k,.7f);}
int popsBetween(float a,float b){int n=0;for(auto&e:EV)if(e.pop&&e.s+e.d>=a&&e.s+e.d<b)n++;return n;}
enum{SKIN,NOSE,CAP,BAND,POM,PILL,BLAN,HEM,MOUTH,WALL,HAND};
struct Hit{float d;int m;};
V3 loc(V3 p){V3 q=rotZ(p,.07f+.012f*sinf(T*1.5f));q.y-=.03f*Br-Sink;return q;}
Hit map(V3 p){Hit h{1e9,WALL};auto U=[&](float d,int m){if(d<h.d)h={d,m};};
 V3 q=loc(p);
 float hd=el(q,{0,0,0},{1.16f,1.0f,.98f});hd=smin(hd,el(q,{0,-.30f,.10f},{1.20f,.74f,.95f}),.3f);
 hd=smin(hd,len({fabsf(q.x)-1.17f,q.y+.10f,q.z+.02f})-.20f,.06f);
 if(Mo>.01f){float mh=el(q,{0,-.60f,.98f},{.12f+.12f*Mo,.03f+.17f*Mo,.34f});U(smax(hd,-mh,.05f),mh<.012f?MOUTH:SKIN);}else U(hd,SKIN);
 U(el(q,{0,-.12f,1.06f},{.31f,.27f,.28f}),NOSE);
 // gorro de fiesta: cono recto inclinado a la derecha, con borla dorada en la punta y ribete
 {V3 b0(.18f,.78f,-.05f),b1(.80f,1.86f+.02f*sinf(T*2.1f),-.05f);U(cap(q,b0,b1,.56f,.035f),CAP);
  V3 ax=norm(b1-b0);V3 r=q-b0;float along=dot(r,ax);V3 rad=r-ax*along;float rr=len(rad)-.58f;U(sqrtf(rr*rr+along*along*9)-.07f,BAND);
  float pd=len(q-b1-ax*.10f);U(pd-.17f-.03f*noise(q*18),POM);}
 {V3 a=rotZ(p,-.05f);float w=.03f*sinf(a.x*3+1)*sinf(a.y*4);U(rbox(a,{0,.02f,-1.02f},{2.02f,1.22f,.52f},.42f)-w-.10f*cl(1-fabsf(a.x)/2),PILL);}
 float bz=.10f*Br;V3 bp=p;bp.y+=.05f*sinf(p.x*2.2f+.6f)+.03f*sinf(p.x*5.1f+p.z*2)+Sink*.5f;
 float bl=rbox(bp,{0,-3.05f,.35f},{3.6f,1.9f,1.25f},.55f);bl=smin(bl,el(bp,{0,-2.35f,1.05f},{1.45f,1.18f,.95f+bz}),.7f);U(bl*.85f,BLAN);
 {float zz=1.12f+.36f*expf(-p.x*p.x*.7f)+bz*.35f;float y=-1.18f-.05f*sinf(p.x*2.2f+.6f)+.02f*Br-Sink*.5f;float dy=(p.y-y)*.72f,dz=p.z-zz;U((sqrtf(dy*dy+dz*dz)-.215f-.012f*sinf(p.x*11))*.85f,HEM);}
 for(int s=-1;s<=1;s+=2)U(el(p,{s*.62f,-1.10f+.02f*Br-Sink*.5f,1.60f},{.23f,.20f,.19f}),HAND);
 U(p.z+2.0f,WALL);return h;}
V3 nrm(V3 p){float e=.0025f;return norm({map(p+V3(e,0,0)).d-map(p-V3(e,0,0)).d,map(p+V3(0,e,0)).d-map(p-V3(0,e,0)).d,map(p+V3(0,0,e)).d-map(p-V3(0,0,e)).d});}
float shad(V3 p,V3 l,float mx,float k){float r=1,t=.03f;for(int i=0;i<26&&t<mx;i++){float d=map(p+l*t).d;r=std::min(r,.5f+.5f*k*d/t);if(r<0)break;t+=cl(d,.03f,.35f);}r=cl(r);return r*r*(3-2*r);}
V3 ro,ww,uu,vv;const float FL=2.35f;
V3 scene(V3 o,V3 rd){float t=2.f;Hit h;bool ok=false;for(int i=0;i<110;i++){h=map(o+rd*t);if(h.d<.0008f*t){ok=true;break;}t+=h.d*.92f;if(t>16)break;}
 V3 p=o+rd*t;if(!ok&&t>16)return hex(0x1e1046)*.3f;V3 n=nrm(p);V3 q=loc(p);V3 al;float sss=0,gl=.15f,sh=24;
 switch(h.m){case SKIN:{al=hex(0x9a6444);float bx=fabsf(q.x)-.66f,by=q.y+.30f;al=mix(al,hex(0xd8605a),.50f*expf(-(bx*bx+by*by*1.6f)/.045f)*(q.z>0));sss=.5f;
   for(int s=-1;s<=1;s+=2){float ex=(q.x-s*.42f),ey=q.y-.12f;if(q.z>0){float op=Eye;if(op>.05f){float r=sqrtf(ex*ex+powf(ey/op,2));if(r<.135f){al=r<.075f?hex(0x141433):V3(.95f);sss=0;gl=.6f;float hx=ex+.03f,hy=ey-.035f;if(hx*hx+hy*hy<.0006f)al=V3(1.6f);}
       float lid=ey-.135f*op+.01f;if(op<.8f&&fabsf(ex)<.14f&&lid>-.012f&&lid<.014f&&r<.16f){al=hex(0x3a2030);sss=0;}}
     else{float yy=ey+.055f*(1-ex*ex/.026f);float w=.027f*(1-.5f*ex*ex/.026f);if(fabsf(ex)<.16f&&fabsf(yy)<w){al=hex(0x12081c);sss=0;gl=0;}}}}
   if(Smile>.01f&&q.z>0&&Mo<.05f){float ex=q.x,yy=q.y+.60f-.07f*Smile*(ex*ex/.04f);if(fabsf(ex)<.22f*Smile&&fabsf(yy)<.02f){al=hex(0x4a1630);sss=0;}}
   if(Smile<.01f&&Mo<.05f&&q.z>0){float ex=q.x,yy=q.y+.62f;if(fabsf(ex)<.10f&&fabsf(yy)<.016f){al=hex(0x4a1630);sss=0;}}}break;
  case NOSE:al=hex(0xb05a48);sss=.6f;gl=.5f;sh=40;break;
  case HAND:al=hex(0x9a6444);sss=.45f;break;
  case MOUTH:al=mix(hex(0x5e1030),hex(0xe8607a),ss(-.68f,-.80f,q.y)*.8f);gl=.4f;break;
  case CAP:{V3 b0(.18f,.78f,-.05f);float an=atan2f(q.z+.05f,q.x-.18f);float st=sinf(an*3+(q.y-b0.y)*9);al=mix(hex(0xd8287a),hex(0xffc23d),ss(-.15f,.15f,st));gl=.25f;sh=30;}break;
  case BAND:al=hex(0xfff2d0);gl=.3f;break;case POM:al=hex(0xffcf4a)*1.15f;gl=.9f;sh=60;break;
  case PILL:al=hex(0xf2e6ff);gl=.04f;break;
  case HEM:al=hex(0xf6e3c8);gl=.04f;break;
  case BLAN:{al=hex(0x6e1a3c);float a=p.x*3.4f,b=(p.y*1.0f-p.z*.8f)*3.4f;float cx=a-roundf(a),cy=b-roundf(b);float rr=hsh(roundf(a)+9,roundf(b)+9,4);float c2=cosf(rr*6.28f),s2=sinf(rr*6.28f);float u=cx*c2-cy*s2,v=cx*s2+cy*c2;
   if(rr>.35f&&fabsf(u)<.13f&&fabsf(v)<.05f)al=mix(hex(0xffc23d),hex(0xff7ab0),rr>.7f);gl=.06f;}break;
  default:{al=mix(hex(0x2a1660),hex(0x40258a),cl(p.y*.18f+.4f));float a=p.x*1.15f+.3f,b=p.y*1.15f;float cx=a-roundf(a),cy=b-roundf(b);float an=atan2f(cy,cx),r=sqrtf(cx*cx+cy*cy);
   if(hsh(roundf(a)+50,roundf(b)+50,7)>.5f){float R=.06f*(1+.55f*cosf(5*an+1.57f*3));al=mix(al,hex(0xc8963a),ss(R+.01f,R-.01f,r));}gl=0;}}
 V3 L1=norm(V3(-.62f,.62f,.72f)),L2=norm(V3(.9f,.35f,.25f));float s1=shad(p+n*.01f,L1,5,9);
 float ao=0;for(int i=1;i<=4;i++){float d=.07f*i*i*.5f;ao+=(d-map(p+n*d).d)/d*(.36f/i);}ao=cl(1-ao);
 float d1=dot(n,L1),w1=cl((d1+sss*.45f)/(1+sss*.45f));V3 key=hex(0xffd4a0)*3.0f,fil=hex(0xb47aff)*1.1f,am=hex(0x6a4cc0)*.6f;
 V3 c=al*(key*(w1*mix(s1,1,sss*.12f))+fil*cl(dot(n,L2)*.7f+.3f)*ao+am*(.55f+.45f*n.y)*ao+hex(0xff9a70)*(.16f*cl(-n.y*.5f+.5f)*ao));
 if(sss>0)c+=al*V3(1.f,.25f,.18f)*(sss*.55f*expf(-powf((d1-.02f)/.24f,2))*(.3f+.7f*s1));
 V3 hv=norm(L1-rd);c+=V3(1,.9f,.8f)*(gl*powf(cl(dot(n,hv)),sh)*s1*2.2f);float fr=powf(1-cl(-dot(n,rd)),3.5f);c+=hex(0xff9ad8)*(fr*.5f*ao*(h.m!=WALL));return c;}
V3 irid(float x){return V3(.5f+.5f*cosf(6.28f*(x)),.5f+.5f*cosf(6.28f*(x+.33f)),.5f+.5f*cosf(6.28f*(x+.67f)));}
V3 shade(float x,float y){V3 rd=norm(uu*x+vv*y+ww*FL);
 if(Rb>.01f){V3 o=ro-Bc;float b=dot(o,rd),c=dot(o,o)-Rb*Rb,D=b*b-c;if(D>0){float t=-b-sqrtf(D);V3 p=ro+rd*t,n=(p-Bc)/Rb;float nv=cl(-dot(n,rd));float fr=.04f+.96f*powf(1-nv,3.2f);
   V3 r2=norm(rd-n*(.055f*(1-nv)));V3 bg=scene(ro,r2);float th=nv*1.5f+.35f*fbm(n*2.2f+V3(0,T*.35f,0),3)+n.y*.35f+T*.05f;V3 ir=irid(th);
   V3 col=bg*(1-fr*.55f)+ir*(.10f+.62f*fr)+hex(0xffd8f0)*(fr*.40f);
   V3 r=rd-n*(2*dot(rd,n));auto win=[&](V3 d,V3 dir,float s,V3 cc){float k=dot(d,norm(dir));if(k>1-s)col+=cc*ss(1-s,1-s*.72f,k);};win(r,{-.62f,.72f,.60f},.035f,V3(2.6f,2.3f,1.9f));win(r,{-.45f,.60f,.75f},.004f,V3(2));
   V3 nb=(ro+rd*(-b+sqrtf(D))-Bc)/Rb;V3 rb=rd-nb*(2*dot(rd,nb));win(rb,{.5f,-.6f,.62f},.03f,V3(1.0f,.6f,.9f));return col;}}
 return scene(ro,rd);}
// ---- estado de la respiración en el instante t
void estado(float t){Rb=0;int cur=-1;for(int i=0;i<(int)EV.size();i++){float g=growOf(EV[i],t);if(g>=0){cur=i;Rb=.08f+(EV[i].r-.08f)*g;}}
 if(cur>=0){auto&e=EV[cur];V3 s=e.src?N0:M0;Bc=s+dirOf(e.src)*(Rb*.985f)+V3(.012f*sinf(t*5),.012f*cosf(t*6),0);}
 // pecho: baja al soltar (burbuja) y sube en los huecos
 Br=1;float pe=-9,ns=99;for(auto&e:EV){if(t>=e.s&&t<=e.s+e.d){Br=1-ss(0,1,(t-e.s)/e.d);return;}if(e.s+e.d<t)pe=std::max(pe,e.s+e.d);if(e.s>t)ns=std::min(ns,e.s);}
 if(pe>-9&&ns<99)Br=ss(pe,ns,t);}
V3 popAt(const Ev&e){return (e.src?N0:M0)+dirOf(e.src)*(e.r*.985f);}
// ---- confeti (2D, antes del revelado)
void confeti(Img&m,float t,float dens){if(dens<=.01f)return;int n=(int)(140*dens);V3 cols[4]={hex(0xffc23d)*1.3f,hex(0xff5aa8)*1.2f,hex(0x7fe0ff)*1.2f,V3(1.3f)};
 for(int i=0;i<n;i++){float sp=140+160*hsh(i,1,3);float x=hsh(i,2,3)*W+40*sinf(t*1.3f+i);float y=fmodf(hsh(i,3,3)*(H+200)+t*sp,H+200)-100;float a=t*(2+3*hsh(i,4,3))+i;float c=cosf(a),s=sinf(a);float sq=fabsf(cosf(t*(3+2*hsh(i,6,3))+i));float hw=13*(.4f+.6f*sq),hh=6;V3 cc=cols[i%4];
  for(int yy=(int)(y-16);yy<=y+16;yy++)for(int xx=(int)(x-16);xx<=x+16;xx++){if(xx<0||yy<0||xx>=W||yy>=H)continue;float dx=xx-x,dy=yy-y,u=dx*c+dy*s,v=-dx*s+dy*c;float e=std::min(hw-fabsf(u),hh-fabsf(v));if(e>-1)m.at(xx,yy)=mix(m.at(xx,yy),cc,cl(e+1)*.9f);}}}
void card(Img&m,float x0,float y0,float x1,float y1,float R,V3 edge,V3 fill,float a){float cx=(x0+x1)/2,cy=(y0+y1)/2,hx=(x1-x0)/2,hy=(y1-y0)/2;
 for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){float qx=std::max(fabsf(x-cx)-hx+R,0.f),qy=std::max(fabsf(y-cy)-hy+R,0.f),e=sqrtf(qx*qx+qy*qy)-R;if(e<1)m.at(x,y)=mix(m.at(x,y),e>-4?edge:fill,cl(1-e)*a*.95f);}}
void disc(Img&m,float X,float Y,float R,V3 c,float a,bool fill){for(int y=Y-R-3;y<=Y+R+3;y++)for(int x=X-R-3;x<=X+R+3;x++){float r=sqrtf((x-X)*(x-X)+(y-Y)*(y-Y));float e=fill?cl(R-r+.5f):cl(3.5f-fabsf(r-R+2));if(e>0)m.at(x,y)=mix(m.at(x,y),c,e*a);}}
void draw(int f,Img&m){float t=f/30.f;T=t;estado(t);
 Mo=t<tR2?.55f+.40f*(1-Br):std::max(0.f,.9f*(1-ss(tR2,tR2+.4f,t)));if(Mo<.02f)Mo=0;
 Eye=t<tTe?1.f:t<tGuarda?mix(1.f,.42f,ss(tTe,tTe+.8f,t)):0.f;
 if(t>tManda&&t<tA)Eye=pulse(t,tManda+.1f,tA-.1f,.15f,.2f)*.9f;
 Sink=.06f*ss(tTe,tSoltar+1,t)*(1-ss(tManda,tManda+.6f,t))+.06f*ss(tA,tA+1.5f,t);
 Smile=ss(tSoltar,tSoltar+.6f,t);
 // cámara por planos
 float D=8.6f,an=-.10f,hy=.75f;V3 ta(.05f,-.15f,0);
 auto P=[&](float a,float b,float D0,float D1,float a0,float a1,float h0,float h1,V3 t0,V3 t1){if(t>=a&&t<b){float k=ss(0,1,(t-a)/(b-a));D=mix(D0,D1,k);an=mix(a0,a1,k);hy=mix(h0,h1,k);ta=mix(t0,t1,k);}};
 V3 tc(.05f,.10f,0),tn(.15f,-.05f,1.0f),tm(.35f,-.45f,1.0f),tw(0,-.6f,0),tk(.05f,.42f,0);
 P(-1,tNormal,8.6f,7.6f,-.10f,-.06f,.75f,.75f,tk,tk);
 P(tNormal,tHaz,5.6f,5.2f,.22f,.26f,.85f,.85f,V3(.1f,0,.4f),V3(.1f,0,.4f));
 P(tHaz,tR1,10.6f,10.0f,0,0,2.4f,2.3f,tw,tw);
 P(tR1,tSeis,7.8f,7.3f,-.06f,-.02f,.75f,.75f,tk,tk);
 P(tSeis,tR2,5.0f,4.7f,-.24f,-.20f,.5f,.5f,tm,tm);
 P(tR2,tCoges,7.2f,6.8f,.18f,.14f,.8f,.8f,tk,tk);
 P(tCoges,tTe,5.0f,4.6f,.30f,.26f,.6f,.6f,tn,tn);
 P(tTe,tSoltar,9.8f,9.4f,0,0,1.6f,1.6f,tc,tc);
 P(tSoltar,tGuarda,6.4f,5.4f,.10f,.16f,.7f,.7f,V3(.25f,0,.6f),V3(.25f,0,.6f));
 P(tGuarda,tY,8.0f,8.0f,-.1f,-.1f,.75f,.75f,tc,tc);
 P(tY,tManda,6.6f,6.0f,-.20f,-.14f,.7f,.7f,V3(.15f,0,.4f),V3(.15f,0,.4f));
 P(tManda,tA,10.2f,9.6f,0,0,2.6f,2.6f,tw,tw);
 P(tA,FIN+1,7.8f,8.6f,-.06f,-.10f,.75f,.75f,tk,tk);
 ro=ta+V3(D*sinf(an),hy,D*cosf(an));ww=norm(ta-ro);uu=norm(cross(ww,V3(0,1,0)));vv=cross(uu,ww);
 trace(m,shade);
 auto pr=[&](V3 p){V3 q=p-ro;float z=dot(q,ww);return V3(W*.5f+dot(q,uu)/z*FL*H*.5f,H*.5f-dot(q,vv)/z*FL*H*.5f,H*.5f*FL/z);};
 // estallidos
 for(auto&e:EV){if(!e.pop)continue;float a=t-(e.s+e.d);float du=e.src?.8f:.45f;if(a<0||a>du)continue;V3 c=popAt(e);int np=e.src?80:34;
  for(int i=0;i<np;i++){float z=hsh(i,1,9)*2-1,ph=hsh(i,2,9)*6.283f,s=sqrtf(1-z*z);V3 d(s*cosf(ph),s*sinf(ph),z);float sp=.5f+1.1f*hsh(i,3,9);V3 p=c+d*(e.r+sp*(1-expf(-a*6))*e.r*.8f)+V3(0,-1.9f*a*a,0);V3 q=pr(p);if(q.z<=0)continue;float r=(.012f+.03f*hsh(i,4,9))*q.z*(1-a/du)*(e.src?1.f:.7f);V3 cc=irid(hsh(i,5,9))*.7f+V3(.6f);
   for(int y=q.y-r-1;y<=q.y+r+1;y++)for(int x=q.x-r-1;x<=q.x+r+1;x++)if(x>=0&&y>=0&&x<W&&y<H){float ee=sqrtf((x-q.x)*(x-q.x)+(y-q.y)*(y-q.y));m.at(x,y)=mix(m.at(x,y),cc*1.2f,cl(r+.5f-ee)*.85f);}}}
 float cd=t<tNormal?1.f:t<tHaz?1.f+.6f*pulse(t,tNormal,tHaz,.1f,.6f):t<tGuarda?.30f:t<tY?0.f:t<tA?.25f:.7f;confeti(m,t,cd);
 if(t>tGuarda&&t<tY){float k=pulse(t,tGuarda,tY,.3f,.25f);for(auto&c:m.p)c=c*(1-.7f*k);}
 bloom(m,.17f,.8f);develop(m,.88f,.38f,.014f,f);
 for(int y=0;y<680;y++){float k=1-.55f*(1-ss(360,680,y));for(int x=0;x<W;x++)m.at(x,y)=m.at(x,y)*k;}
 V3 w(1),oro=srgb(0xffd27a),co=srgb(0xff7a8a),cy=srgb(0x8fe9ff),mg=srgb(0xff7ac0);float a;
 // gancho (fotograma 0)
 a=pulse(t,-1,tNormal-.05f,.1f,.15f);text(m,blk,"5:00 en la cama",540,300,108,oro,a,.5f,-2,.45f);text(m,blk,"respirando a mil",540,420,104,w,a,.5f,-2,.45f);
 a=pulse(t,tNormal,tHaz-.05f,.12f,.15f);text(m,blk,"Tu cuerpo sigue",540,300,104,w,a,.5f,-2,.45f);text(m,blk,"de fiesta",540,420,118,mg,a,.5f,-2,.45f);
 a=pulse(t,tHaz,tR1-.05f,.12f,.15f);text(m,blk,"El experimento",540,320,108,oro,a,.5f,-2,.45f);text(m,bold,"2 rondas · 30 segundos · cuenta",540,420,48,w,a,.5f,0,.5f);
 // marcador de rondas
 auto marcador=[&](const char*ron,const char*sub,V3 col,int n,int tot,float al){if(al<=.01f)return;text(m,bold,ron,540,250,46,col,al,.5f,8,.5f);text(m,blk,std::to_string(n),540,440,190,w,al,.5f,-3,.5f);text(m,bold,sub,540,520,48,col,al,.5f,0,.5f);
  float sx=540-(tot-1)*36.f;for(int i=0;i<tot;i++)disc(m,sx+i*72,590,20,i<n?col:V3(1),al*(i<n?1.f:.35f),i<n);};
 a=pulse(t,tR1,tR2-.05f,.15f,.15f);marcador("RONDA 1","como te salga · boca",co,popsBetween(tR1,t),8,a);
 a=pulse(t,tSeis-.05f,tR2-.05f,.1f,.15f);if(a>0){text(m,blk,"¿6?",170,470,96,V3(.9f),a*(t<tOcho?1.f:.45f),.5f,-2,.4f);text(m,blk,"¿8?",910,470,96,co,a*ss(tOcho-.05f,tOcho+.1f,t),.5f,-2,.4f);}
 a=pulse(t,tR2,tTe-.05f,.15f,.15f);marcador("RONDA 2","solo por la nariz",cy,popsBetween(tR2,t),3,a);
 // guía coge 4 · suelta 8
 a=pulse(t,tCoges-.1f,tTe,.2f,.2f);if(a>0){bool sue=t>=tSueltas;float k=sue?cl((t-tSueltas)/(tDos-tSueltas)):cl((t-tCoges)/(tSueltas-tCoges));V3 cc=sue?oro:cy;
  text(m,blk,sue?"suelta en 8":"coge en 4",540,1270,76,cc,a,.5f,-1,.6f);int n=sue?8:4;float bw=560,bx=540-bw/2;for(int i=0;i<n;i++){float x0=bx+i*bw/n+5,x1=bx+(i+1)*bw/n-5;bool on=k*n>i;for(int y=1305;y<1325;y++)for(int x=x0;x<x1;x++)m.at(x,y)=mix(m.at(x,y),on?cc:V3(1),a*(on?1.f:.25f));}}
 // resultado
 a=pulse(t,tTe,tSoltar-.05f,.15f,.15f);if(a>0){float k=ss(tDos-.1f,tDos+.25f,t);text(m,blk,"8",290,450,210,co,a,.5f,-3,.5f);text(m,blk,"→",520,430,150,w,a*k,.5f,0,.5f);text(m,blk,"2–3",790,450,190,cy,a*k,.5f,-3,.5f);text(m,bold,"respiraciones en 30 segundos",540,560,48,w,a,.5f,0,.5f);}
 a=pulse(t,tSoltar,tGuarda-.05f,.15f,.15f);text(m,blk,"Soltar largo",540,300,110,w,a,.5f,-2,.45f);text(m,blk,"= pisar el freno",540,420,104,oro,a,.5f,-2,.45f);
 // tarjeta para guardar
 a=pulse(t,tGuarda+.05f,tY,.3f,.25f);if(a>0){float s0=(1-a)*60;card(m,110,600,970,1180,56,oro,srgb(0x2a1040),a);
  text(m,bold,"ESTA NOCHE, AL TUMBARTE",540,712+s0,42,oro,a,.5f,5);text(m,blk,"Ronda dos:",540,830+s0,92,w,a,.5f,-2);text(m,blk,"coge 4, suelta 8",540,935+s0,88,cy,a,.5f,-2);
  text(m,bold,"solo por la nariz · cuenta",540,1022+s0,44,V3(.85f),a,.5f,0);
  for(int y=0;y<58;y++)for(int x=0;x<42;x++)if(!(y>36&&fabsf(x-21.f)<(y-36)*1.0f))m.at(380+x,1078+y)=mix(m.at(380+x,1078+y),oro,a);text(m,bold,"Guárdalo",446,1126,50,oro,a,0);}
 a=pulse(t,tY,tAir-.05f,.15f,.15f);text(m,blk,"¿Nariz cerrada?",540,350,112,w,a,.5f,-2,.45f);
 a=pulse(t,tAir-.05f,tManda-.1f,.2f,.2f);text(m,blk,"AirNaze",540,330,130,w,a,.5f,-3,.45f);
 a=pulse(t,tPads-.1f,tManda-.1f,.25f,.2f);text(m,bold,"Pads que se pegan por fuera",540,430,52,w,a,.5f,0,.5f);
 a=pulse(t,tArco-.15f,tManda-.1f,.25f,.2f);text(m,bold,"+ un arco que se conecta",540,500,52,cy,a,.5f,0,.5f);
 a=pulse(t,tManda,tA-.05f,.2f,.15f);text(m,blk,"Mándaselo a quien",540,300,96,w,a,.5f,-2,.45f);text(m,blk,"vuelve contigo",540,412,110,mg,a,.5f,-2,.45f);
 a=pulse(t,tComparad-.1f,tA-.05f,.2f,.15f);text(m,bold,"y comparad: ¿8 o 3?",540,505,54,oro,a,.5f,0,.5f);
 a=pulse(t,tA,FIN+1,.2f);text(m,blk,"5:00 en la cama",540,300,108,oro,a,.5f,-2,.45f);text(m,blk,"¿cuántas te salen?",540,420,96,w,a,.5f,-2,.45f);
 static SubStyle S{&blk,1440,72,V3(1),srgb(0xffd27a),.65f};subs(m,t,S,-1,tNormal-.05f);}
int main(int c,char**v){init(c,v);tiempos();
 if(c==2){std::vector<Breath>b;std::vector<Ping>p;
  for(auto&e:EV){if(e.s+e.d<.1f)continue;float s=std::max(e.s,0.f);if(e.src==0)b.push_back({s,e.s+e.d-s,900,420,.55f});else b.push_back({s,e.d,2400,1500,.40f});
   if(e.pop&&e.s+e.d>.05f)p.push_back({e.s+e.d,e.src?1568.f:2093.f+200*hsh(e.s,1,2),e.src?.20f:.10f,e.src?.14f:.07f});}
  // inspiraciones por la nariz en la ronda 2
  b.push_back({tCoges,tSueltas-tCoges,2600,1700,.30f});
  for(float x:{tNormal,tHaz,tR1,tR2,tTe,tGuarda,tAir,tManda,tA})p.push_back({x,x==tGuarda?784.f:x==tAir?1174.7f:659.3f,.12f,.9f});
  audio(b,{116.5f,146.8f,174.6f,233.1f},.28f,p);}
 return run(c,v,nullptr,draw);}
