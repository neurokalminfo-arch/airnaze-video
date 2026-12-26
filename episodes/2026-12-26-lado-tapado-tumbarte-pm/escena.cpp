// Reel "el lado de abajo" · estilo LA BURBUJA · historia: te tumbas de lado y se tapa el lado de abajo de la nariz
// Cambios frente a la muestra: cabeza que gira de un lado a otro, nariz con dos lados (coral = tapado),
// burbuja que sale por el lado abierto, gorro mostaza, manta verde azulado a rayas, planos cenitales y primer plano.
#include "rm.hpp"
Font blk(INTER("Black")),bold(INTER("Bold"));
float T,Br,Mo,Rb,Eye,Smile,Lean,Tl,Tr,Phi;V3 Bc; // estado del fotograma
float tTumbas,tTapa1,tGiras,tTapa2,tPersigue,tNo,tPostura,tDe,tAbajo,tArriba,tAsi,tTapado,tLabios,tMinutos,tGuarda,tSi,tAir,tPads,tArco,tManda,tVueltas,tManana,FIN;
void tiempos(){tTumbas=A("tumbas");tTapa1=A("tapa");tGiras=A("giras");tTapa2=A("tapa",tGiras);tPersigue=A("persigue");tNo=A("no");tPostura=A("postura");tDe=A("de",tPostura);
 tAbajo=A("abajo");tArriba=A("arriba");tAsi=A("asi");tTapado=A("tapado");tLabios=A("labios");tMinutos=A("minutos");tGuarda=A("guardalo");tSi=A("si",tGuarda);tAir=A("airnaze");tPads=A("pads");tArco=A("arco");
 tManda=A("mandaselo");tVueltas=A("vueltas");tManana=A("mañana");FIN=NF/30.f;}
enum{SKIN,NOSE,CAP,BAND,POM,PILL,BLAN,HEM,MOUTH,WALL,HAND};
struct Hit{float d;int m;};
const V3 PIV(0,-.40f,-.35f);
V3 loc(V3 p){V3 q=rotZ(p-PIV,-Phi)+PIV;q.y-=.03f*Br;return q;}
V3 wld(V3 l){l.y+=.03f*Br;return rotZ(l-PIV,Phi)+PIV;}
Hit map(V3 p){Hit h{1e9,WALL};auto U=[&](float d,int m){if(d<h.d)h={d,m};};
 V3 q=loc(p);
 float hd=el(q,{0,0,0},{1.16f,1.0f,.98f});hd=smin(hd,el(q,{0,-.30f,.10f},{1.20f,.74f,.95f}),.3f);
 hd=smin(hd,len({fabsf(q.x)-1.17f,q.y+.10f,q.z+.02f})-.20f,.06f);
 if(Mo>.01f){float mh=el(q,{0,-.62f,.98f},{.10f+.08f*Mo,.02f+.12f*Mo,.34f});U(smax(hd,-mh,.05f),mh<.012f?MOUTH:SKIN);}else U(hd,SKIN);
 U(el(q,{0,-.12f,1.06f},{.31f,.27f,.28f}),NOSE);
 // gorro: cono blando que cae hacia la izquierda de la pantalla
 {float c=smax(el(q,{0,.10f,-.06f},{1.22f,1.10f,1.06f}),.52f-q.y,.08f);c=smin(c,cap(q,{-.05f,1.05f,-.1f},{-.70f,1.48f,-.05f},.50f,.30f),.35f);c=smin(c,cap(q,{-.70f,1.48f,-.05f},{-1.30f,1.10f+.02f*sinf(T*1.3f),.18f},.27f,.14f),.22f);U(c,CAP);
  V3 b{q.x/1.16f,q.y-.52f,q.z/1.03f+.05f};float r=sqrtf(b.x*b.x+b.z*b.z)-.93f;U(sqrtf(r*r+b.y*b.y*.55f)-.135f,BAND);
  V3 pc{-1.40f,.95f+.03f*sinf(T*1.3f),.25f};float pd=len(q-pc);if(pd<.6f)U((pd-.23f-.035f*noise(q*16)),POM);else U(pd-.27f,POM);}
 {V3 a=rotZ(p,.04f);float w=.03f*sinf(a.x*3+1)*sinf(a.y*4);U(rbox(a,{0,.02f,-1.02f},{2.02f,1.22f,.52f},.42f)-w-.10f*cl(1-fabsf(a.x)/2),PILL);}
 V3 bp=p;bp.y+=.05f*sinf(p.x*2.2f+.6f)+.03f*sinf(p.x*5.1f+p.z*2);
 float bl=rbox(bp,{0,-3.05f,.35f},{3.6f,1.9f,1.25f},.55f);bl=smin(bl,el(bp,{0,-2.35f,1.05f},{1.45f,1.18f,.95f+.06f*Br}),.7f);U(bl*.85f,BLAN);
 {float zz=1.12f+.36f*expf(-p.x*p.x*.7f);float y=-1.18f-.05f*sinf(p.x*2.2f+.6f);float dy=(p.y-y)*.72f,dz=p.z-zz;U((sqrtf(dy*dy+dz*dz)-.215f-.012f*sinf(p.x*11))*.85f,HEM);}
 for(int s=-1;s<=1;s+=2)U(el(p,{s*.62f,-1.10f,1.60f},{.23f,.20f,.19f}),HAND);
 U(p.z+2.0f,WALL);return h;}
V3 nrm(V3 p){float e=.0025f;return norm({map(p+V3(e,0,0)).d-map(p-V3(e,0,0)).d,map(p+V3(0,e,0)).d-map(p-V3(0,e,0)).d,map(p+V3(0,0,e)).d-map(p-V3(0,0,e)).d});}
float shad(V3 p,V3 l,float mx,float k){float r=1,t=.03f;for(int i=0;i<26&&t<mx;i++){float d=map(p+l*t).d;r=std::min(r,.5f+.5f*k*d/t);if(r<0)break;t+=cl(d,.03f,.35f);}r=cl(r);return r*r*(3-2*r);}
V3 ro,ww,uu,vv;const float FL=2.35f;
V3 scene(V3 o,V3 rd){float t=2.f;Hit h;bool ok=false;for(int i=0;i<110;i++){h=map(o+rd*t);if(h.d<.0008f*t){ok=true;break;}t+=h.d*.92f;if(t>16)break;}
 V3 p=o+rd*t;if(!ok&&t>16)return hex(0x141a4a)*.3f;V3 n=nrm(p);V3 q=loc(p);V3 al;float sss=0,gl=.15f,sh=24;V3 em(0);
 switch(h.m){case SKIN:{al=hex(0xf2b597);float bx=fabsf(q.x)-.66f,by=q.y+.30f;al=mix(al,hex(0xf0655f),.55f*expf(-(bx*bx+by*by*1.6f)/.045f)*(q.z>0));sss=.55f;
   for(int s=-1;s<=1;s+=2){float ex=(q.x-s*.42f),ey=q.y-.12f;if(q.z>0){float op=Eye;if(op>.05f){float r=sqrtf(ex*ex+powf(ey/op,2));if(r<.135f){al=r<.075f?hex(0x141433):V3(.95f);sss=0;gl=.6f;float hx=ex+.03f,hy=ey-.035f;if(hx*hx+hy*hy<.0006f)al=V3(1.6f);}
       // ceja de fastidio mientras está despierto
       float by2=ey-.21f+.05f*s*ex*4*(1-Smile);if(fabsf(ex)<.13f&&fabsf(by2)<.018f*op){al=hex(0x3a2030);sss=0;}}
     else{float yy=ey+.055f*(1-ex*ex/.026f);float w=.027f*(1-.5f*ex*ex/.026f);if(fabsf(ex)<.16f&&fabsf(yy)<w){al=hex(0x12081c);sss=0;gl=0;}}}}
   if(Smile>.01f&&q.z>0&&Mo<.05f){float ex=q.x,yy=q.y+.60f-.07f*Smile*(ex*ex/.04f);if(fabsf(ex)<.22f*Smile&&fabsf(yy)<.02f){al=hex(0x5a1f3a);sss=0;}}
   if(Smile<.01f&&Mo<.05f&&q.z>0){float ex=q.x,yy=q.y+.62f;if(fabsf(ex)<.10f&&fabsf(yy)<.016f){al=hex(0x5a1f3a);sss=0;}}}break;
  case NOSE:{float tp=q.x<0?Tl:Tr;float side=ss(.0f,.06f,fabsf(q.x));tp*=side;al=mix(hex(0xf28a78),hex(0xff4a5a),.75f*tp);sss=.7f;gl=.5f;sh=40;em=hex(0xff2f4a)*(.55f*tp);}break;
  case HAND:al=hex(0xf2b597);sss=.5f;break;
  case MOUTH:al=hex(0x5e1030);gl=.3f;break;
  case CAP:{float st=sinf((q.x*1.4f-q.y*1.0f)*6.5f);al=mix(hex(0xd8901c),hex(0xf2bd3c),ss(-.2f,.2f,st));gl=.05f;}break;
  case BAND:case POM:al=hex(0xf6f0e6);gl=.02f;break;case PILL:al=hex(0xe6eefc);gl=.04f;break;
  case HEM:al=hex(0xf3ead6);gl=.04f;break;
  case BLAN:{al=hex(0x15707a);float st=sinf(p.x*3.2f+p.y*.9f);al=mix(al,hex(0xf3e7cf),ss(.55f,.62f,st));float st2=sinf(p.x*3.2f+p.y*.9f+.9f);al=mix(al,hex(0x0f5560),ss(.88f,.94f,st2)*.8f);gl=.04f;}break;
  default:{al=mix(hex(0x1c2a78),hex(0x2c3e9e),cl(p.y*.18f+.4f));float a=p.x*1.4f+.3f,b=p.y*1.4f;float cx=a-roundf(a),cy=b-roundf(b);float r=sqrtf(cx*cx+cy*cy);if(hsh(roundf(a)+50,roundf(b)+50,2)>.5f){al=mix(al,hex(0x3c8fb0),ss(.07f,.05f,r)*.8f);}gl=0;}}
 V3 L1=norm(V3(.62f,.62f,.72f)),L2=norm(V3(-.9f,.35f,.25f));float s1=shad(p+n*.01f,L1,5,9);
 float ao=0;for(int i=1;i<=4;i++){float d=.07f*i*i*.5f;ao+=(d-map(p+n*d).d)/d*(.36f/i);}ao=cl(1-ao);
 float d1=dot(n,L1),w1=cl((d1+sss*.45f)/(1+sss*.45f));V3 key=hex(0xffcf9c)*3.0f,fil=hex(0x55a8ff)*1.1f,am=hex(0x4f62c8)*.62f;
 V3 c=al*(key*(w1*mix(s1,1,sss*.12f))+fil*cl(dot(n,L2)*.7f+.3f)*ao+am*(.55f+.45f*n.y)*ao+hex(0xff9a70)*(.16f*cl(-n.y*.5f+.5f)*ao));
 if(sss>0)c+=al*V3(1.f,.25f,.18f)*(sss*.55f*expf(-powf((d1-.02f)/.24f,2))*(.3f+.7f*s1));
 V3 hv=norm(L1-rd);c+=V3(1,.9f,.8f)*(gl*powf(cl(dot(n,hv)),sh)*s1*2.2f);float fr=powf(1-cl(-dot(n,rd)),3.5f);c+=hex(0x7fd8ff)*(fr*.5f*ao*(h.m!=WALL));return c+em;}
V3 irid(float x){return V3(.5f+.5f*cosf(6.28f*(x)),.5f+.5f*cosf(6.28f*(x+.33f)),.5f+.5f*cosf(6.28f*(x+.67f)));}
V3 shade(float x,float y){V3 rd=norm(uu*x+vv*y+ww*FL);
 if(Rb>.01f){V3 o=ro-Bc;float b=dot(o,rd),c=dot(o,o)-Rb*Rb,D=b*b-c;if(D>0){float t=-b-sqrtf(D);V3 p=ro+rd*t,n=(p-Bc)/Rb;float nv=cl(-dot(n,rd));float fr=.04f+.96f*powf(1-nv,3.2f);
   V3 r2=norm(rd-n*(.055f*(1-nv)));V3 bg=scene(ro,r2);float th=nv*1.5f+.35f*fbm(n*2.2f+V3(0,T*.35f,0),3)+n.y*.35f+T*.05f;V3 ir=irid(th);
   V3 col=bg*(1-fr*.55f)+ir*(.10f+.62f*fr)+hex(0xbfe4ff)*(fr*.45f);
   V3 r=rd-n*(2*dot(rd,n));auto win=[&](V3 d,V3 dir,float s,V3 cc){float k=dot(d,norm(dir));if(k>1-s)col+=cc*ss(1-s,1-s*.72f,k);};win(r,{.62f,.72f,.60f},.035f,V3(2.6f,2.3f,1.9f));win(r,{.45f,.60f,.75f},.004f,V3(2));
   return col;}}
 return scene(ro,rd);}
// ---- estado que evoluciona fotograma a fotograma
float leanAt(float t){
 float l=mix(-.65f,-1.f,ss(tTumbas-.6f,tTumbas+.6f,t));
 l=mix(l,1.f,ss(tGiras,tGiras+.55f,t));
 if(t>tPersigue-.35f&&t<tNo+.2f){float k=(t-(tPersigue-.35f))/(tNo+.2f-(tPersigue-.35f));l=cosf(k*PI*2.f)*(1-.15f*k);}
 l=mix(l,0.f,ss(tNo+.1f,tNo+.7f,t));
 l=mix(l,-1.f,ss(tDe-.2f,tDe+.5f,t));
 l=mix(l,1.f,ss(tTapado-.6f,tTapado+.3f,t));
 l=mix(l,.75f,ss(tGuarda,tSi,t));
 if(t>tManda-.2f&&t<tManana+.2f){float k=t-(tManda-.2f);l=mix(.75f,sinf(k*PI/.75f+asinf(.75f)),ss(0,.4f,k)*(1-ss(tManana-.5f,tManana+.2f,t)));}
 l=mix(l,-.85f,ss(tManana-.2f,tManana+.6f,t));
 return l;}
float wave(float t){float k=fmodf(t+.35f,2.4f)/2.4f;return k<.45f?ss(0,.45f,k):1-ss(.45f,1,k);} // 1 = pulmones llenos
float RbS=0,popT=-9;int side=1,popS=1;V3 popC;
void step(int f){float t=f/30.f;T=t;Lean=leanAt(t);Phi=-.42f*Lean;Br=wave(t);
 float tl,tr; // objetivo de "tapado" por lado (tl = lado de la izquierda de pantalla, x<0)
 if(t<tTapa1-.2f){tl=0;tr=0;}
 else if(t<tAsi){tl=cl(-Lean);tr=cl(Lean);if(t>tNo+.4f&&t<tDe){tl=tr=.15f;}}
 else if(t<tLabios){tl=1;tr=.15f;}
 else if(t<tGuarda){tl=1-ss(tLabios+.3f,tGuarda-.2f,t);tr=.15f*(1-ss(tLabios,tGuarda,t));}
 else {tl=0;tr=0;}
 if(f==0){Tl=tl;Tr=tr;}Tl+=(tl-Tl)*.12f;Tr+=(tr-Tr)*.12f;
 int s=Lean>.15f?-1:Lean<-.15f?1:side; // la burbuja sale por el lado de arriba
 float tap=s<0?Tl:Tr;
 bool hide=(t>tGuarda-.1f&&t<tSi+.2f)||(t>tNo+.3f&&t<tDe-.1f);
 float tgt=hide?0:(.16f+.42f*(1-Br))*(1-.85f*tap);
 V3 nl(s*.13f,-.33f,1.20f),dl=norm(V3(s*.45f,-.62f,.64f));
 if(s!=side){if(RbS>.12f){popT=t;popS=side;popC=wld(V3(side*.13f,-.33f,1.20f)+norm(V3(side*.45f,-.62f,.64f))*RbS);}RbS=0;side=s;}
 if(hide&&RbS>.15f&&popT<t-1){popT=t;popS=side;popC=wld(nl+dl*RbS);}
 if(hide)RbS=0;
 RbS+=(tgt-RbS)*.10f;Rb=RbS;V3 dw=norm(wld(nl+dl)-wld(nl));Bc=wld(nl)+dw*(Rb*.97f)+V3(.01f*sinf(t*5),.01f*cosf(t*6),0);}
void draw(int f,Img&m){float t=f/30.f;
 Mo=pulse(t,tPersigue+.1f,tPostura,.15f,.2f)*.8f;
 Eye=std::max(pulse(t,tGiras+.45f,tLabios,.12f,.3f),pulse(t,tSi+.1f,tManda+.1f,.12f,.25f));
 Smile=std::max(ss(tMinutos-.4f,tMinutos+.2f,t)*(1-ss(tManana-.3f,tManana,t)),0.f);
 // cámara por planos: distancia, giro, altura, objetivo
 float D=8.6f,an=-.10f,hy=.75f;V3 ta(.05f,-.15f,0);
 auto P=[&](float a,float b,float D0,float D1,float a0,float a1,float h0,float h1,V3 t0,V3 t1){if(t>=a&&t<b){float k=ss(0,1,(t-a)/(b-a));D=mix(D0,D1,k);an=mix(a0,a1,k);hy=mix(h0,h1,k);ta=mix(t0,t1,k);}};
 V3 tc(.05f,-.15f,0),tn(0,-.30f,.9f),tw(0,-.6f,0);
 P(-1,tGiras,8.9f,7.6f,-.12f,-.06f,.75f,.75f,tc,tc);
 P(tGiras,tPersigue-.35f,6.4f,6.0f,.20f,.24f,.9f,.9f,V3(0,-.2f,.4f),V3(0,-.2f,.4f));
 P(tPersigue-.35f,tNo,7.4f,7.0f,-.05f,-.02f,.6f,.6f,tc,tc);
 P(tNo,tDe,10.4f,9.8f,0,0,2.3f,2.2f,tw,tw);
 P(tDe,tAsi,4.9f,4.5f,.06f,.02f,.4f,.4f,tn,tn);
 P(tAsi,tGuarda,7.0f,6.6f,-.22f,-.16f,.8f,.8f,V3(0,-.2f,.3f),V3(0,-.2f,.3f));
 P(tGuarda,tSi,8.0f,8.0f,-.1f,-.1f,.75f,.75f,tc,tc);
 P(tSi,tManda,6.2f,5.6f,.14f,.10f,.6f,.6f,V3(0,-.25f,.4f),V3(0,-.25f,.4f));
 P(tManda,tManana,10.0f,9.4f,0,0,2.6f,2.6f,tw,tw);
 P(tManana,FIN+1,8.4f,8.9f,-.08f,-.12f,.75f,.75f,tc,tc);
 ro=ta+V3(D*sinf(an),hy,D*cosf(an));ww=norm(ta-ro);uu=norm(cross(ww,V3(0,1,0)));vv=cross(uu,ww);
 trace(m,shade);
 auto pr=[&](V3 p){V3 q=p-ro;float z=dot(q,ww);return V3(W*.5f+dot(q,uu)/z*FL*H*.5f,H*.5f-dot(q,vv)/z*FL*H*.5f,H*.5f*FL/z);};
 if(t>=popT&&t<popT+.8f){float a=t-popT;for(int i=0;i<70;i++){float z=hsh(i,1,9)*2-1,ph=hsh(i,2,9)*6.283f,s=sqrtf(1-z*z);V3 d(s*cosf(ph),s*sinf(ph),z);float sp=.4f+.9f*hsh(i,3,9);V3 p=popC+d*(.35f+sp*(1-expf(-a*5))*.6f)+V3(0,-1.6f*a*a,0);V3 q=pr(p);float r=(.016f+.03f*hsh(i,4,9))*q.z*(1-a/.8f);V3 cc=irid(hsh(i,5,9))*.7f+V3(.6f);
   for(int y=q.y-r-1;y<=q.y+r+1;y++)for(int x=q.x-r-1;x<=q.x+r+1;x++)if(x>=0&&y>=0&&x<W&&y<H){float e=sqrtf((x-q.x)*(x-q.x)+(y-q.y)*(y-q.y));m.at(x,y)=mix(m.at(x,y),cc*1.2f,cl(r+.5f-e)*.85f);}}}
 if(t>tGuarda&&t<tSi){float k=pulse(t,tGuarda,tSi,.3f,.25f);for(auto&c:m.p)c=c*(1-.7f*k);}
 bloom(m,.18f,.8f);develop(m,.88f,.38f,.014f,f);
 for(int y=0;y<680;y++){float k=1-.58f*(1-ss(360,680,y));for(int x=0;x<W;x++)m.at(x,y)=m.at(x,y)*k;}
 V3 w(1),oro=srgb(0xffd27a),co=srgb(0xff7a7a),cy=srgb(0x8fe9ff);float a;
 // gancho: visible desde el fotograma 0
 a=pulse(t,-1,tGiras-.1f,.1f,.2f);text(m,blk,"00:15 en la cama",540,300,104,oro,a,.5f,-2,.45f);text(m,blk,"y un lado tapado",540,418,104,w,a,.5f,-2,.45f);
 // etiquetas junto a la nariz (proyectadas desde 3D)
 auto lab=[&](int s,const char*txt,V3 col,float al){if(al<=.01f)return;V3 n=pr(wld(V3(s*.30f,-.30f,1.15f)));float x=n.x+s*40;text(m,blk,txt,x,n.y+20,68,col,al,s<0?1.f:0.f,-1,.95f);};
 lab(-1,"tapado",co,pulse(t,tTapa1+.1f,tGiras,.25f,.15f)*ss(.4f,.7f,Tl));
 lab(1,"tapado",co,pulse(t,tTapa2+.1f,tPersigue-.35f,.25f,.15f)*ss(.4f,.7f,Tr));
 a=pulse(t,tGiras,tTapa2+.05f,.12f,.12f);text(m,blk,"Te giras…",540,340,120,w,a,.5f,-2,.45f);
 a=pulse(t,tTapa2+.05f,tPersigue-.35f,.12f,.15f);text(m,blk,"…y se tapa",540,300,112,w,a,.5f,-2,.45f);text(m,blk,"el otro",540,418,112,co,a,.5f,-2,.45f);
 a=pulse(t,tPersigue-.3f,tNo,.12f,.15f);text(m,blk,"¿Te persigue?",540,350,116,co,a,.5f,-2,.45f);
 a=pulse(t,tNo+.05f,tDe,.15f,.2f);text(m,blk,"No estás malo:",540,300,104,w,a,.5f,-2,.45f);text(m,blk,"es la postura",540,418,112,cy,a,.5f,-2,.45f);
 a=pulse(t,tAbajo-.1f,tAsi,.2f,.2f);text(m,blk,"Abajo se cierra",540,300,100,co,a,.5f,-2,.45f);
 a=pulse(t,tArriba-.1f,tAsi,.2f,.2f);text(m,blk,"arriba se abre",540,412,100,cy,a,.5f,-2,.45f);
 lab(-1,"abajo",co,pulse(t,tAbajo,tAsi,.25f,.2f));lab(1,"arriba",cy,pulse(t,tArriba,tAsi,.25f,.2f));
 a=pulse(t,tAsi+.05f,tLabios,.15f,.2f);text(m,blk,"Al revés:",540,300,112,w,a,.5f,-2,.45f);text(m,blk,"tapado, arriba",540,418,108,oro,a,.5f,-2,.45f);
 // reloj de dos minutos con aro
 a=pulse(t,tLabios+.05f,tGuarda,.2f,.2f);if(a>0){float k=cl((t-tLabios)/(tGuarda-.3f-tLabios));int s=(int)(k*120);float R=120,X=540,Y=360;V3 cc=k>=1?srgb(0x7df0b4):cy;
  for(int y=Y-R-14;y<=Y+R+14;y++)for(int x=X-R-14;x<=X+R+14;x++){float dx=x-X,dy=y-Y,r=sqrtf(dx*dx+dy*dy),e=cl(8.5f-fabsf(r-R));if(e<=0)continue;float an2=atan2f(dx,-dy);if(an2<0)an2+=2*PI;bool on=an2<k*2*PI;m.at(x,y)=mix(m.at(x,y),on?cc:V3(1),e*a*(on?1.f:.18f));}
  char b[8];snprintf(b,8,"%d:%02d",s/60,s%60);text(m,blk,b,X,Y+36,96,w,a,.5f,-2);text(m,bold,"labios cerrados",540,560,54,cy,a,.5f,0,.5f);}
 // tarjeta para guardar
 a=pulse(t,tGuarda+.05f,tSi,.3f,.25f);if(a>0){float s0=(1-a)*60;for(int y=600;y<1180;y++)for(int x=110;x<970;x++){float qx=std::max(fabsf(x-540.f)-430+56,0.f),qy=std::max(fabsf(y-890.f)-290+56,0.f),e=sqrtf(qx*qx+qy*qy)-56;if(e<1)m.at(x,y)=mix(m.at(x,y),e>-4?oro:srgb(0x10204f),cl(1-e)*a*.95f);}
  text(m,bold,"ESTA NOCHE",540,715+s0,44,oro,a,.5f,6);text(m,blk,"Lado tapado,",540,840+s0,92,w,a,.5f,-2);text(m,blk,"hacia arriba",540,945+s0,92,cy,a,.5f,-2);
  text(m,bold,"labios cerrados · 2 minutos",540,1030+s0,44,V3(.85f),a,.5f,0);
  for(int y=0;y<58;y++)for(int x=0;x<42;x++)if(!(y>36&&fabsf(x-21.f)<(y-36)*1.0f))m.at(380+x,1078+y)=mix(m.at(380+x,1078+y),oro,a);text(m,bold,"Guárdalo",446,1126,50,oro,a,0);}
 a=pulse(t,tSi+.05f,tAir-.05f,.15f,.15f);text(m,blk,"¿Aún cerrada?",540,350,116,w,a,.5f,-2,.45f);
 a=pulse(t,tAir-.05f,tManda-.1f,.2f,.2f);text(m,blk,"AirNaze",540,330,130,w,a,.5f,-3,.45f);
 a=pulse(t,tPads-.1f,tManda-.1f,.25f,.2f);text(m,bold,"Pads que se pegan por fuera",540,430,52,w,a,.5f,0,.5f);
 a=pulse(t,tArco-.15f,tManda-.1f,.25f,.2f);text(m,bold,"+ un arco que se conecta",540,500,52,cy,a,.5f,0,.5f);
 a=pulse(t,tManda,tManana-.05f,.2f,.15f);text(m,blk,"Mándaselo a quien",540,300,96,w,a,.5f,-2,.45f);text(m,blk,"da mil vueltas",540,412,110,oro,a,.5f,-2,.45f);
 a=pulse(t,tManana,FIN+1,.2f);text(m,blk,"00:15 en la cama",540,300,104,oro,a,.5f,-2,.45f);text(m,blk,"¿qué lado arriba?",540,418,100,w,a,.5f,-2,.45f);
 static SubStyle S{&blk,1440,72,V3(1),srgb(0xffd27a),.65f};subs(m,t,S,-1,1.25f);}
int main(int c,char**v){init(c,v);tiempos();
 if(c==2){std::vector<Breath>b;for(float s=-.35f;s<FIN;s+=2.4f){float i0=std::max(s,0.f);b.push_back({i0,1.0f,2200,1400,.35f});b.push_back({s+1.1f,1.2f,900,500,.22f});}
  std::vector<Ping>p={{tTapa1,330,.14f,.6f},{tGiras,880,.12f,.4f},{tGiras+.35f,1568,.18f,.10f},{tTapa2,311.1f,.14f,.6f},{tNo,196,.16f,.8f},{tAbajo,293.7f,.12f,.7f},{tArriba,587.3f,.12f,.7f},{tTapado,1568,.16f,.10f},
   {tGuarda,784,.16f,1.f},{tAir,1174.7f,.14f,1.3f},{tManda,659.3f,.13f,.9f},{tManana,880,.12f,1.2f}};
  for(int i=0;i<6;i++)p.push_back({tLabios+i*(tGuarda-.3f-tLabios)/6,587.3f*powf(1.0595f,i*2),.08f,.15f});
  audio(b,{146.8f,185,220,277.2f},.28f,p);}
 return run(c,v,step,draw);}
