// 2 · ROSTRO DE LUZ — nube de un millón de puntos sobre un busto SDF; se ve el recorrido del aire
#include "core.hpp"
#include <omp.h>
Font bold(INTER("Bold")),med(INTER("Medium")),mono(FT("SpaceMono-Bold"));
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
void nube(){const int N=1000000;std::vector<Pt>o(N);
 #pragma omp parallel
 {std::mt19937 g(17+
 #ifdef _OPENMP
 omp_get_thread_num()*7
 #else
 0
 #endif
 );std::uniform_real_distribution<float>u(0,1);
 #pragma omp for
 for(int i=0;i<N;i++){for(;;){V3 p((u(g)*2-1)*1.6f,-3.0f+4.35f*u(g),-1.2f+2.5f*u(g));V3 e=p-V3(0,-.12f,.95f);float wt=.10f+.90f*expf(-(e.x*e.x/.36f+e.y*e.y/.42f+e.z*e.z/.45f));if(u(g)>wt)continue;if(fabsf(head(p))>.11f)continue;for(int k=0;k<5;k++)p=p-grad(p)*head(p);if(fabsf(head(p))>.004f)continue;
  // organiza en láminas horizontales (aspecto de escáner)
  float ly=.016f;float yq=roundf(p.y/ly)*ly;p.y=mix(p.y,yq,.86f);V3 n=grad(p);p=p-n*head(p);float ao=cl(head(p+n*.12f)/.12f);o[i]={p,n,u(g),ao*ao};break;}}}
 pts=o;for(int i=0;i<16000;i++){float k=U()*2-1;int sd=U()<.5f?-1:1;V3 p(sd*(.278f+.135f*k),.022f-.048f*(1-k*k)+(U()-.5f)*.010f,.86f-.05f*k*k);for(int j=0;j<6;j++)p=p-grad(p)*head(p);pts.push_back({p,grad(p),2.2f+U(),1});}path={{.062f,-.36f,.98f},{.062f,-.20f,.86f},{.045f,-.10f,.62f},{.02f,-.14f,.30f},{0,-.34f,.05f},{0,-.70f,-.05f},{0,-1.15f,-.18f},{0,-1.52f,-.20f}};
 float s=0;for(int m=0;m<2;m++){s=0;for(size_t i=0;i+1<path.size();i++){V3 a=path[std::max((int)i-1,0)],b=path[i],c=path[i+1],d=path[std::min(i+2,path.size()-1)];float L=len(c-b);int n=L*5200;for(int k=0;k<n;k++){float t=U();V3 q=(b*2+(c-a)*t+(a*2-b*5+c*4-d)*(t*t)+(b*3-a-c*3+d)*(t*t*t))*.5f;if(m&&q.y>-.6f)q.x=-q.x;float w=mix(.030f,.052f,cl(s/1.2f));V3 r=norm(V3(U()-.5f,U()-.5f,U()-.5f))*w;tree.push_back({q+r,s+L*t,w});}s+=L;}}
 rg.seed(12);for(int sd=-1;sd<=1;sd+=2)branch(path.back(),norm(V3(sd*.80f,-.75f,.05f)),.40f,.052f,s,8);}
void draw(int f,Img&m){if(pts.empty())nube();float t=f/30.f;float in=ss(1.0f,4.6f,t),ex=ss(5.6f,9.3f,t),br=in-ex*.9f;float ang=mix(.72f,-.42f,ss(-1,10.5f,t));float S=338;
 auto cam=[&](V3 p){float c=cl((-1.3f-p.y)/1.2f);p.z+=br*.10f*c;p.x*=1+br*.045f*c;p.y+=br*.035f*c;p=rotY(p,ang);p=rotX(p,-.04f);float z=7.4f-p.z;float k=7.4f/z*S;return V3(540+p.x*k,960-(p.y+.02f)*k,z);};
 const int dq=6;std::vector<float>zb((W/dq+1)*(H/dq+1),1e9);std::vector<V3>q(pts.size());
 #pragma omp parallel for
 for(size_t i=0;i<pts.size();i++)q[i]=cam(pts[i].p);
 for(size_t i=0;i<pts.size();i++){int x=q[i].x/dq,y=q[i].y/dq;if(x>=0&&y>=0&&x<=W/dq&&y<=H/dq){float&z=zb[y*(W/dq+1)+x];z=std::min(z,q[i].z);}}
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float r=sqrtf(powf((x-540)/700.f,2)+powf((y-820)/800.f,2));m.at(x,y)=mix(hex(0x0c1f55),hex(0x02040d),cl(r))*.55f;}
 V3 cyan=hex(0x7fe9ff),blue=hex(0x2a5bff),gold=hex(0xffb35c);V3 L1=norm(V3(-.5f,.45f,.75f));
 float front=in*4.6f; // avance del aire por el árbol
 for(size_t i=0;i<pts.size();i++){auto&P=pts[i];V3 n=rotY(P.n,ang);float x=q[i].x,y=q[i].y;if(n.z<.02f)continue;int X=x/dq,Y=y/dq;if(X<0||Y<0||X>W/dq||Y>H/dq)continue;if(q[i].z>zb[Y*(W/dq+1)+X]+.10f)continue;
  float dif=cl(dot(n,L1)),rim=powf(1-cl(n.z),2.2f);float sc=.5f+.5f*sinf(P.p.y*7-t*2.4f);float chest=cl((-1.25f-P.p.y)/.7f);float a=(.05f+.62f*dif*dif+.75f*rim)*(.35f+.65f*P.ao)*(1-.62f*chest);bool lash=P.r>1.5f;if(lash)a=.9f;a*=lash?1:.65f+.7f*P.r;float tw=!lash&&P.r>.985f?3.f:1.f;
  float nz=expf(-powf(len(P.p-V3(0,-.24f,1.0f))/.30f,2))*br;V3 c=mix(blue,cyan,cl(dif*1.1f+rim*.5f+sc*.12f))*(a*.23f*tw)+gold*(nz*.16f);
  float en=cl(1-(t+.35f)/.9f-.0f);x+=en*60*(hsh(i,5,3)-.5f);y+=en*en*90*(hsh(i,2,3)-.5f);m.add(x,y,c);}
 for(auto&b:tree){V3 s=cam(b.p);float on=ss(b.s+.10f,b.s-.25f,front-0>0?0:0);float lit=cl((front-b.s)*3.f);float head_=expf(-powf((front-b.s)/.22f,2))*(in>0&&in<1);float ef=ex*4.9f;float off=cl((4.7f-b.s-ef)*2.2f+0.4f);float wave=expf(-powf((4.7f-ef-b.s)/.22f,2))*(ex>0&&ex<1);float g=lit*off;float fl=.75f+.35f*sinf(b.s*9-t*9*(ex>0?-1:1));V3 c=mix(cyan,gold,ss(.9f,2.4f,b.s))*(g*.26f*fl)+V3(1,.95f,.85f)*((head_+wave)*.55f)+blue*.012f;m.add(s.x,s.y,c);}
 // aire exterior: líneas de corriente que convergen en los orificios (y salen después)
 for(int i=0;i<5200;i++){float h1=hsh(i,1,1),h2=hsh(i,2,1),h3=hsh(i,3,1),h4=hsh(i,4,1);int sd=h4<.5f?-1:1;float t0=1.0f+h3*2.7f,d=1.0f+.5f*h1;bool out=false;float k=(t-t0)/d;if(t>5.4f){out=true;t0=5.6f+h3*2.7f;k=(t-t0)/(d*1.25f);}if(k<0||k>1)continue;float a=h1*2*PI,R=(.25f+1.05f*sqrtf(h2));
  for(int j=0;j<9;j++){float kk=k-j*.009f;if(kk<0)break;float e=out?1-powf(1-kk,1.6f):powf(1-kk,1.55f);float tw=a+e*1.6f*sd;V3 p{sd*.062f+cosf(tw)*R*e*.62f,-.36f-(out?1.05f:.75f)*e+sinf(tw)*R*e*.42f,.98f+(out?.75f:1.15f)*e};V3 s=cam(p);float al=sinf(PI*cl(kk))*(1-j/9.f);V3 c=(out?mix(gold,cyan,kk):cyan)*(al*1.5f);m.add(s.x,s.y,c);if(h2>.5f)m.add(s.x+1,s.y,c*.6f);}}
 bloom(m,1.0f,.05f);develop(m,1.25f,.35f,.02f,f);
 float a=pulse(t,-1,3.0f,.1f,.35f);text(m,bold,"Mira por dónde",540,290,96,V3(1),a,.5f,-1,.4f);text(m,bold,"pasa tu aire",540,396,96,srgb(0x9deeff),a,.5f,-1,.4f);
 a=pulse(t,3.2f,5.2f,.35f);text(m,bold,"Entra por la nariz…",540,330,90,V3(1),a,.5f,-1,.4f);
 a=pulse(t,5.5f,20,.35f);text(m,bold,"…y sale despacio",540,330,90,srgb(0xffcf96),a,.5f,-1,.4f);}
int main(int c,char**v){init(c,v);if(c==2)audio({{1.0f,3.7f,700,1700,.6f},{5.6f,3.8f,1000,380,.6f}},{98,146.8f,220,293.7f},.45f,{{.02f,1174.7f,.08f,.8f},{3.2f,880,.10f,1.0f},{5.5f,587.3f,.12f,1.4f}});return run(c,v,nullptr,draw);}
