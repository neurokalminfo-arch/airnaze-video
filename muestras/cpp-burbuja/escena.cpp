// 5 · LA BURBUJA — personaje blando en 3D (raymarching SDF) con burbuja irisada que crece al roncar
#include "rm.hpp"
Font blk(INTER("Black")),bold(INTER("Bold"));
float T,Br,Mo,Rb,Jig,Eye,Smile;V3 Bc; // estado del fotograma
const float POP=5.9f;
enum{SKIN,NOSE,CAP,BAND,POM,PILL,BLAN,HEM,MOUTH,WALL,HAND};
struct Hit{float d;int m;};
Hit map(V3 p){Hit h{1e9,WALL};auto U=[&](float d,int m){if(d<h.d)h={d,m};};
 V3 q=p;q=rotZ(q,.07f+.012f*sinf(T*1.5f));q.y-=Jig*.05f*sinf(T*34);q.y-=.03f*Br;
 float hd=el(q,{0,0,0},{1.16f,1.0f,.98f});hd=smin(hd,el(q,{0,-.30f,.10f},{1.20f,.74f,.95f}),.3f);
 hd=smin(hd,len({fabsf(q.x)-1.17f,q.y+.10f,q.z+.02f})-.20f,.06f);
 if(Mo>.01f){float mh=el(q,{0,-.60f,.98f},{.12f+.12f*Mo,.03f+.17f*Mo,.34f});if(-mh>hd-.02f&&mh<.02f)U(smax(hd,-mh,.05f),mh<.012f?MOUTH:SKIN);else U(smax(hd,-mh,.05f),SKIN);}else U(hd,SKIN);
 float sq=1+.05f*Br+.12f*Jig*sinf(T*30);U(el(q,{0,-.12f,1.06f},{.31f*sq,.27f/sq,.28f}),NOSE);
 // gorro: cono blando que cae a la derecha
 {float c=smax(el(q,{0,.10f,-.06f},{1.22f,1.10f,1.06f}),.52f-q.y-.10f*q.z*0,.08f);c=smin(c,cap(q,{.05f,1.05f,-.1f},{.75f,1.42f,-.05f},.50f,.30f),.35f);c=smin(c,cap(q,{.75f,1.42f,-.05f},{1.32f,1.02f+.02f*sinf(T*1.5f),.15f},.27f,.14f),.22f);U(c,CAP);
  V3 b{q.x/1.16f,q.y-.52f,q.z/1.03f+.05f};float r=sqrtf(b.x*b.x+b.z*b.z)-.93f;U(sqrtf(r*r+b.y*b.y*.55f)-.135f,BAND);
  V3 pc{1.42f,.86f+.03f*sinf(T*1.5f),.22f};float pd=len(q-pc);if(pd<.6f)U((pd-.23f-.035f*noise(q*16)),POM);else U(pd-.27f,POM);}
 {V3 a=rotZ(p,-.05f);float w=.03f*sinf(a.x*3+1)*sinf(a.y*4);U(rbox(a,{0,.02f,-1.02f},{2.02f,1.22f,.52f},.42f)-w-.10f*cl(1-fabsf(a.x)/2),PILL);}
 float bz=.10f*Br;V3 bp=p;bp.y+=.05f*sinf(p.x*2.2f+.6f)+.03f*sinf(p.x*5.1f+p.z*2);
 float bl=rbox(bp,{0,-3.05f,.35f},{3.6f,1.9f,1.25f},.55f);bl=smin(bl,el(bp,{0,-2.35f,1.05f},{1.45f,1.18f,.95f+bz}),.7f);U(bl*.85f,BLAN);
 {float zz=1.12f+.36f*expf(-p.x*p.x*.7f)+bz*.35f;float y=-1.18f-.05f*sinf(p.x*2.2f+.6f)+.02f*Br;float dy=(p.y-y)*.72f,dz=p.z-zz;U((sqrtf(dy*dy+dz*dz)-.215f-.012f*sinf(p.x*11))*.85f,HEM);}
 for(int s=-1;s<=1;s+=2)U(el(p,{s*.62f,-1.10f+.02f*Br,1.60f},{.23f,.20f,.19f}),HAND);
 U(p.z+2.0f,WALL);return h;}
V3 nrm(V3 p){float e=.0025f;return norm({map(p+V3(e,0,0)).d-map(p-V3(e,0,0)).d,map(p+V3(0,e,0)).d-map(p-V3(0,e,0)).d,map(p+V3(0,0,e)).d-map(p-V3(0,0,e)).d});}
float shad(V3 p,V3 l,float mx,float k){float r=1,t=.03f;for(int i=0;i<26&&t<mx;i++){float d=map(p+l*t).d;r=std::min(r,.5f+.5f*k*d/t);if(r<0)break;t+=cl(d,.03f,.35f);}r=cl(r);return r*r*(3-2*r);}
V3 ro,ww,uu,vv;const float FL=2.35f;
V3 scene(V3 o,V3 rd){float t=2.f;Hit h;bool ok=false;for(int i=0;i<110;i++){h=map(o+rd*t);if(h.d<.0008f*t){ok=true;break;}t+=h.d*.92f;if(t>16)break;}
 V3 p=o+rd*t;if(!ok&&t>16)return hex(0x1a1c52)*.3f;V3 n=nrm(p);V3 q=rotZ(p,.07f+.012f*sinf(T*1.5f));q.y-=.03f*Br;V3 al;float sss=0,gl=.15f,sh=24;
 switch(h.m){case SKIN:{al=hex(0xf7b799);float bx=fabsf(q.x)-.66f,by=q.y+.30f;al=mix(al,hex(0xf0655f),.62f*expf(-(bx*bx+by*by*1.6f)/.045f)*(q.z>0));sss=.55f;
   // ojos: arcos cerrados; el derecho se abre tras el "pop"
   for(int s=-1;s<=1;s+=2){float ex=(q.x-s*.42f),ey=q.y-.12f;if(q.z>0){float op=s>0?Eye:Eye*.0f;if(op>.05f){float r=sqrtf(ex*ex+powf(ey/op,2));if(r<.135f){al=r<.075f&&true?hex(0x141433):V3(.95f);sss=0;gl=.6f;float hx=ex+.03f,hy=ey-.035f;if(hx*hx+hy*hy<.0006f)al=V3(1.6f);}}
     else{float yy=ey+.055f*(1-ex*ex/.026f);float w=.027f*(1-.5f*ex*ex/.026f);if(fabsf(ex)<.16f&&fabsf(yy)<w){al=hex(0x12081c);sss=0;gl=0;}}}}
   if(Smile>.01f&&q.z>0){float ex=q.x,yy=q.y+.60f-.07f*Smile*(ex*ex/.04f);if(fabsf(ex)<.22f*Smile&&fabsf(yy)<.02f){al=hex(0x5a1f3a);sss=0;}}}break;
  case NOSE:al=hex(0xf28a78);sss=.7f;gl=.5f;sh=40;break;case HAND:al=hex(0xf7b799);sss=.5f;break;
  case MOUTH:al=mix(hex(0x5e1030),hex(0xe8607a),ss(-.68f,-.80f,q.y)*.8f);gl=.4f;break;
  case CAP:{float st=sinf((q.x*1.0f+q.y*1.6f)*7);al=mix(hex(0x2f55d8),hex(0x3f6cf0),ss(-.1f,.1f,st));gl=.05f;}break;
  case BAND:case POM:al=hex(0xf6f0e6);gl=.02f;break;case PILL:al=hex(0xdfe6ff);gl=.04f;break;
  case HEM:al=hex(0xe9eeff);gl=.04f;break;
  case BLAN:{al=hex(0x2b46b8);float a=p.x*3.0f,b=(p.y*1.0f-p.z*.8f)*3.0f;float cx=a-roundf(a),cy=b-roundf(b);int id=(int)roundf(a)+(int)roundf(b);float d=sqrtf(cx*cx+cy*cy);if((id&1)==0)al=mix(al,hex(0xffd27a),ss(.17f,.15f,d));gl=.04f;}break;
  default:{al=mix(hex(0x23277a),hex(0x3a3aa0),cl(p.y*.18f+.4f));float a=p.x*1.15f+.3f,b=p.y*1.15f;float cx=a-roundf(a),cy=b-roundf(b);float an=atan2f(cy,cx),r=sqrtf(cx*cx+cy*cy);if(hsh(roundf(a)+50,roundf(b)+50,1)>.42f){float R=.085f*(1+.42f*cosf(5*an+1.57f*3));al=mix(al,hex(0x5a62c4),ss(R+.01f,R-.01f,r));}gl=0;}}
 V3 L1=norm(V3(-.62f,.62f,.72f)),L2=norm(V3(.9f,.35f,.25f));float s1=shad(p+n*.01f,L1,5,9);
 float ao=0;for(int i=1;i<=4;i++){float d=.07f*i*i*.5f;ao+=(d-map(p+n*d).d)/d*(.36f/i);}ao=cl(1-ao);
 float d1=dot(n,L1),w1=cl((d1+sss*.45f)/(1+sss*.45f));V3 key=hex(0xffd0a0)*3.0f,fil=hex(0x5f86ff)*1.15f,am=hex(0x5a5fc8)*.62f;
 V3 c=al*(key*(w1*mix(s1,1,sss*.12f))+fil*cl(dot(n,L2)*.7f+.3f)*ao+am*(.55f+.45f*n.y)*ao+hex(0xff9a70)*(.16f*cl(-n.y*.5f+.5f)*ao));
 if(sss>0)c+=al*V3(1.f,.25f,.18f)*(sss*.55f*expf(-powf((d1-.02f)/.24f,2))*(.3f+.7f*s1));
 V3 hv=norm(L1-rd);c+=V3(1,.9f,.8f)*(gl*powf(cl(dot(n,hv)),sh)*s1*2.2f);float fr=powf(1-cl(-dot(n,rd)),3.5f);c+=hex(0x86a4ff)*(fr*.55f*ao*(h.m!=WALL));return c;}
V3 irid(float x){return V3(.5f+.5f*cosf(6.28f*(x)),.5f+.5f*cosf(6.28f*(x+.33f)),.5f+.5f*cosf(6.28f*(x+.67f)));}
V3 shade(float x,float y){V3 rd=norm(uu*x+vv*y+ww*FL);
 if(Rb>.01f){V3 o=ro-Bc;float b=dot(o,rd),c=dot(o,o)-Rb*Rb,D=b*b-c;if(D>0){float t=-b-sqrtf(D);V3 p=ro+rd*t,n=(p-Bc)/Rb;float nv=cl(-dot(n,rd));float fr=.04f+.96f*powf(1-nv,3.2f);
   V3 r2=norm(rd-n*(.055f*(1-nv)));V3 bg=scene(ro,r2);float th=nv*1.5f+.35f*fbm(n*2.2f+V3(0,T*.35f,0),3)+n.y*.35f+T*.05f;V3 ir=irid(th);
   V3 col=bg*(1-fr*.55f)+ir*(.10f+.62f*fr)+hex(0xbfe4ff)*(fr*.45f);
   V3 r=rd-n*(2*dot(rd,n));auto win=[&](V3 d,V3 dir,float s,V3 cc){float k=dot(d,norm(dir));if(k>1-s)col+=cc*ss(1-s,1-s*.72f,k);};win(r,{-.62f,.72f,.60f},.035f,V3(2.6f,2.3f,1.9f));win(r,{-.45f,.60f,.75f},.004f,V3(2));
   V3 nb=(ro+rd*(-b+sqrtf(D))-Bc)/Rb;V3 rb=rd-nb*(2*dot(rd,nb));win(rb,{.5f,-.6f,.62f},.03f,V3(.5f,.65f,1.0f));return col;}}
 return scene(ro,rd);}
void draw(int f,Img&m){float t=f/30.f;T=t;
 auto wave=[](float t){float k=fmodf(t+.35f,2.15f)/2.15f;return k<.45f?ss(0,.45f,k):1-ss(.45f,1,k);};
 float af=ss(POP,POP+1.6f,t);Br=t<POP?wave(t):(.5f-.5f*cosf((t-POP-.8f)*2.0f))*ss(POP+1.2f,POP+2.2f,t);Mo=t<POP?.35f+.65f*Br:.9f*(1-ss(POP+.55f,POP+1.1f,t));if(Mo<.02f)Mo=0;
 float grow=mix(.40f,.92f,ss(0,POP,t));Rb=t<POP?(.20f+grow*(1-Br)*.80f+.12f*grow):0;if(t<POP&&t>POP-.45f)Rb=mix(Rb,1.02f,ss(POP-.45f,POP,t));
 Bc=V3(.17f,-.34f,1.24f)+norm(V3(.62f,-.42f,.60f))*Rb*.985f+V3(.012f*sinf(t*5),.012f*cosf(t*6),0);Jig=t>POP?expf(-(t-POP)*5.5f):0;
 Eye=pulse(t,POP+.05f,POP+1.75f,.10f,.25f);Smile=ss(POP+1.1f,POP+1.6f,t);
 float an=-.10f+.012f*t;float D=9.2f-.09f*t;V3 ta(.10f,-.10f,0);ro=ta+V3(D*sinf(an),.75f,D*cosf(an));ww=norm(ta-ro);uu=norm(cross(ww,V3(0,1,0)));vv=cross(uu,ww);
 trace(m,shade);
 auto pr=[&](V3 p){V3 q=p-ro;float z=dot(q,ww);return V3(W*.5f+dot(q,uu)/z*FL*H*.5f,H*.5f-dot(q,vv)/z*FL*H*.5f,H*.5f*FL/z);};
 if(t>=POP&&t<POP+.8f){float a=t-POP;V3 c=V3(.17f,-.34f,1.24f)+norm(V3(.62f,-.42f,.60f))*1.0f;for(int i=0;i<90;i++){float z=hsh(i,1,9)*2-1,ph=hsh(i,2,9)*6.283f,s=sqrtf(1-z*z);V3 d(s*cosf(ph),s*sinf(ph),z);float sp=.5f+1.1f*hsh(i,3,9);V3 p=c+d*(1.0f+sp*(1-expf(-a*5))*.8f)+V3(0,-1.9f*a*a,0);V3 q=pr(p);float r=(.018f+.035f*hsh(i,4,9))*q.z*(1-a/.8f);V3 cc=irid(hsh(i,5,9))*.7f+V3(.6f);
   for(int y=q.y-r-1;y<=q.y+r+1;y++)for(int x=q.x-r-1;x<=q.x+r+1;x++)if(x>=0&&y>=0&&x<W&&y<H){float e=sqrtf((x-q.x)*(x-q.x)+(y-q.y)*(y-q.y));m.at(x,y)=mix(m.at(x,y),cc*(1.2f),cl(r+.5f-e)*.85f);}}}
 bloom(m,.16f,.8f);develop(m,.86f,.35f,.014f,f);
 float a=pulse(t,-1,POP-.05f,.1f,.08f);V3 w(1);text(m,blk,"Tú, a las 3",540,290,118,w,a,.5f,-2,.35f);text(m,blk,"de la mañana",540,412,118,srgb(0xffd98a),a,.5f,-2,.35f);
 float pk=cl((t-POP)/.16f);a=pulse(t,POP,POP+1.25f,.05f,.25f);text(m,blk,"¡POP!",540,400,130+110*sinf(pk*PI*.62f),srgb(0xffd98a),a,.5f,-2,.35f);
 a=pulse(t,POP+1.4f,20,.35f);text(m,blk,"Boca cerrada.",540,290,112,w,a,.5f,-2,.35f);text(m,blk,"Nariz al mando.",540,408,112,srgb(0xffd98a),a,.5f,-2,.35f);}
int main(int c,char**v){init(c,v);if(c==2){std::vector<Breath>b;for(int i=0;i<3;i++){float s=-.35f+2.15f*i;if(s<0)s=0;b.push_back({s,.95f,160,240,2.2f});b.push_back({-.35f+2.15f*i+1.0f,1.0f,700,380,.55f});}b.push_back({7.3f,1.5f,900,500,.45f});
  audio(b,{130.8f,164.8f,196,246.9f},.26f,{{POP,1568,.35f,.12f},{POP+.03f,2093,.2f,.2f},{7.3f,523.3f,.18f,.9f},{7.5f,659.3f,.16f,.9f},{7.7f,784,.16f,1.2f}},[](float t){float s=0;for(int i=0;i<3;i++){float k=(t-(-.35f+2.15f*i))/.95f;if(k>0&&k<1){float r=.5f+.5f*sinf(2*PI*27*t);s+=.34f*sinf(PI*k)*r*r*(sinf(2*PI*88*t)+.6f*sinf(2*PI*176*t+1)+.35f*sinf(2*PI*264*t));}float e=(t-(-.35f+2.15f*i+1.0f))/1.05f;if(e>0&&e<1)s+=.05f*sinf(PI*e)*sinf(2*PI*(700*t+60*sinf(t*4)));}return t<5.9f?s:0;});}
 return run(c,v,nullptr,draw);}
