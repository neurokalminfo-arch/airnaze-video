// Estilo HUMO REAL — simulación de fluidos (Navier-Stokes 2D, 540×960) con tinta a 1080×1920 y perfil de cara.
// Uso:  humoShape(abertura 0..1)  → forma de la cara (solo cuando cambia)
//       humoStep(f, emisiones, disipación coral, disipación cian, remolinos)  → 2 subpasos por fotograma
//       boca(...) / nariz(...) dentro de la lambda de emisiones;  perfil(m, cara) pinta fondo + cara + humo en HDR
//       camara(m, cx, cy, zoom) encuadra (≤1,9) ANTES de bloom/develop y del texto
#pragma once
#include "../core.hpp"
const int GW=540,GH=960;typedef std::vector<float>F;
F u(GW*GH),v(GW*GH),u2,v2,p(GW*GH),dv(GW*GH),sd(GW*GH);F d[2]={F(W*H),F(W*H)};
struct P{float x,y;int jaw;};
std::vector<P>base={{1300,470,0},{1000,418,0},{830,478,0},{725,600,0},{688,700,0},{676,780,0},{688,835,0},{655,895,0},{606,965,0},{572,1012,0},{570,1042,0},{600,1062,0},{645,1064,0},{660,1088,0},{642,1122,0},{630,1146,0},{668,1160,0},{668,1164,1},{640,1180,1},{650,1210,1},{684,1232,1},{668,1275,1},{680,1325,1},{745,1366,1},{850,1400,0},{905,1450,0},{915,1560,0},{880,1660,0},{760,1730,0},{620,1800,0},{560,2000,0},{1300,2000,0}};
std::vector<V3>poly;bool solido=true;
void humoShape(float o){poly.clear();auto q=base;for(auto&k:q)if(k.jaw){float a=o*.20f;float dx=k.x-930,dy=k.y-1090;k.x=930+dx*cosf(a)+dy*sinf(a);k.y=1090-dx*sinf(a)+dy*cosf(a);}
 int n=q.size();for(int i=0;i<n;i++){auto a=q[(i+n-1)%n],b=q[i],c=q[(i+1)%n],e=q[(i+2)%n];bool lin=i>=n-3;for(int s=0;s<6;s++){float t=s/6.f,t2=t*t,t3=t2*t;auto cr=[&](float A,float B,float C,float D){return lin?mix(B,C,t):.5f*(2*B+(C-A)*t+(2*A-5*B+4*C-D)*t2+(3*B-A-3*C+D)*t3);};poly.push_back({cr(a.x,b.x,c.x,e.x),cr(a.y,b.y,c.y,e.y),0});}}
 #pragma omp parallel for
 for(int y=0;y<GH;y++)for(int x=0;x<GW;x++){float X=x*2+1,Y=y*2+1,m=1e9;bool in=0;int n=poly.size();for(int i=0,j=n-1;i<n;j=i++){V3 a=poly[j],b=poly[i];float ex=b.x-a.x,ey=b.y-a.y,wx=X-a.x,wy=Y-a.y;float t=cl((wx*ex+wy*ey)/(ex*ex+ey*ey+1e-6f));float qx=wx-ex*t,qy=wy-ey*t;m=std::min(m,qx*qx+qy*qy);if((a.y>Y)!=(b.y>Y)&&X<(b.x-a.x)*(Y-a.y)/(b.y-a.y)+a.x)in=!in;}sd[y*GW+x]=(in?-1:1)*sqrtf(m);}}
inline float smp(const F&a,int w,int h,float x,float y){x=cl(x,0,w-1.001f);y=cl(y,0,h-1.001f);int X=x,Y=y;float s=x-X,t=y-Y;const float*q=&a[Y*w+X];return (q[0]*(1-s)+q[1]*s)*(1-t)+(q[w]*(1-s)+q[w+1]*s)*t;}
void adv(F&a,int w,int h,float k,float decay){ // MacCormack; k = escala de malla respecto a velocidad
 static std::map<int,std::pair<F,F>>tmp;auto&T=tmp[w];auto&f=T.first;auto&g=T.second;f.resize(w*h);g.resize(w*h);float r=w/(float)GW;
 #pragma omp parallel for
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){float X=x/r,Y=y/r;f[y*w+x]=smp(a,w,h,x-r*smp(u2,GW,GH,X,Y),y-r*smp(v2,GW,GH,X,Y));}
 #pragma omp parallel for
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){float X=x/r,Y=y/r;float U=r*smp(u2,GW,GH,X,Y),VV=r*smp(v2,GW,GH,X,Y);if(U*U+VV*VV<1e-5f){g[y*w+x]=a[y*w+x]*decay;continue;}float b=smp(f,w,h,x+U,y+VV);float c=f[y*w+x]+.5f*(a[y*w+x]-b);float px=cl(x-U,0,w-1.001f),py=cl(y-VV,0,h-1.001f);const float*q=&a[(int)py*w+(int)px];float lo=std::min({q[0],q[1],q[w],q[w+1]}),hi=std::max({q[0],q[1],q[w],q[w+1]});g[y*w+x]=cl(c,lo,hi)*decay;}
 a.swap(g);}
void emit(float cx,float cy,float dx,float dy,float r,float sp,float dye,int ch,int f){for(int y=(cy-r*3)/2;y<(cy+r*3)/2;y++)for(int x=(cx-r*3)/2;x<(cx+r*3)/2;x++){if(x<1||y<1||x>=GW-1||y>=GH-1)continue;float q=((x*2-cx)*(x*2-cx)+(y*2-cy)*(y*2-cy))/(r*r),g=expf(-q*1.6f);if(g<.03f)continue;int i=y*GW+x;u[i]=mix(u[i],dx*sp,cl(g*1.3f));v[i]=mix(v[i],dy*sp,cl(g*1.3f));for(int k=0;k<4;k++){int j=(y*2+k/2)*W+x*2+k%2;d[ch][j]=std::max(d[ch][j],dye*g*1.2f*(.55f+.75f*noise({x*.12f,y*.12f,f*.35f})));}}}

inline void boca(float g,float t,int sub,int f){if(g<.01f)return;float w=.22f*sinf(t*9+sub)+.18f*sinf(t*23);emit(622,1184,-cosf(.12f+w),sinf(.12f+w),32,9.5f*g,1.7f*g,0,f);}
inline void nariz(float g,float t,int sub,int f){if(g<.01f)return;float w=.04f*sinf(t*5);emit(592,1080,-sinf(.95f+w),cosf(.95f+w),8,7.6f*g,1.6f*g,1,f);}
inline void humoStep(int f,std::function<void(int)>em,float d0=.9965f,float d1=.9885f,float ce=.3f){
 for(int sub=0;sub<2;sub++){em(sub);
  // vorticidad
  static F w_(GW*GH);
  #pragma omp parallel for
  for(int y=1;y<GH-1;y++)for(int x=1;x<GW-1;x++){int i=y*GW+x;w_[i]=(v[i+1]-v[i-1]-u[i+GW]+u[i-GW])*.5f;}
  
  #pragma omp parallel for
  for(int y=2;y<GH-2;y++)for(int x=2;x<GW-2;x++){int i=y*GW+x;float gx=(fabsf(w_[i+1])-fabsf(w_[i-1]))*.5f,gy=(fabsf(w_[i+GW])-fabsf(w_[i-GW]))*.5f,l=sqrtf(gx*gx+gy*gy)+1e-4f;u[i]+=ce*gy/l*w_[i];v[i]-=ce*gx/l*w_[i];float D=d[0][y*2*W+x*2]+d[1][y*2*W+x*2];v[i]-=D*.018f;}
  #pragma omp parallel for
  for(int i=0;i<GW*GH;i++)if((solido&&sd[i]<0)){u[i]=v[i]=0;}
  #pragma omp parallel for
  for(int y=1;y<GH-1;y++)for(int x=1;x<GW-1;x++){int i=y*GW+x;dv[i]=(u[i+1]-u[i-1]+v[i+GW]-v[i-GW])*.5f;}
  for(int k=0;k<44;k++)for(int c=0;c<2;c++){
   #pragma omp parallel for
   for(int y=1;y<GH-1;y++)for(int x=1+((y+c)&1);x<GW-1;x+=2){int i=y*GW+x;if((solido&&sd[i]<0))continue;auto P=[&](int j){return (solido&&sd[j]<0)?p[i]:p[j];};float n=(P(i-1)+P(i+1)+P(i-GW)+P(i+GW)-dv[i])*.25f;p[i]+=1.72f*(n-p[i]);}}
  #pragma omp parallel for
  for(int y=1;y<GH-1;y++)for(int x=1;x<GW-1;x++){int i=y*GW+x;if((solido&&sd[i]<0))continue;auto P=[&](int j){return (solido&&sd[j]<0)?p[i]:p[j];};u[i]-=.5f*(P(i+1)-P(i-1));v[i]-=.5f*(P(i+GW)-P(i-GW));}
  u2=u;v2=v;adv(u,GW,GH,1,.9985f);adv(v,GW,GH,1,.9985f);adv(d[0],W,H,2,d0);adv(d[1],W,H,2,d1);}}
inline void humoLimpia(float k=0){for(auto&x:d[0])x*=k;for(auto&x:d[1])x*=k;for(auto&x:u)x*=k;for(auto&x:v)x*=k;}
void perfil(Img&m,bool cara=true){Img s;
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;auto lit=[&](F&a){int l=std::max(x-3,0),r=std::min(x+3,W-1),T=std::max(y-3,0),b=std::min(y+3,H-1);float gx=a[y*W+r]-a[y*W+l],gy=a[b*W+x]-a[T*W+x];return cl(1+1.1f*(-gx*.5f-gy*.85f),.35f,2.1f);};
  float a=d[0][i],b=d[1][i];V3 c;if(a>.002f){float k=1-expf(-a*2.3f);c+=mix(hex(0x8a1238),hex(0xffb58a),k*k)*(k*lit(d[0])*1.0f);}if(b>.002f){float k=1-expf(-b*2.6f);c+=mix(hex(0x0b49c9),hex(0xbdf6ff),k*k)*(k*lit(d[1])*1.25f);}s.p[i]=c;}
 Img g=down(s,8);blurbox(g,16);Img g2=down(s,8);blurbox(g2,5);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float Y=y/(float)H;V3 bg=mix(hex(0x0a1030),hex(0x03050f),Y);bg+=hex(0x24489c)*(.22f*expf(-(powf((x-900)/520.f,2)+powf((y-820)/560.f,2))));
  float D=smp(sd,GW,GH,x/2.f-.25f,y/2.f-.25f);V3 L=g.bil(x/8.f-.4f,y/8.f-.4f),L2=g2.bil(x/8.f-.4f,y/8.f-.4f);float in=ss(1.2f,-1.2f,D);
  V3 face=hex(0x070b1e);float Dn=std::min(D,0.f),r1=expf(Dn/7.f),r2=expf(Dn/60.f),n=.8f+.4f*noise({x*.03f,y*.03f,2});float vis=cara;face+=hex(0x6f9bff)*vis*(r1*.55f+r2*.10f*n)*(1-ss(1250,1900,y)*.6f);face+=L*(r2*2.2f*n+.25f)+L2*(r1*2.6f);
  if(!cara)in=0;V3 out=bg+L*.35f+s.at(x,y);m.at(x,y)=mix(out,face+s.at(x,y)*.12f,in);
  // ojo cerrado
  {float ex=752-14*0,ey=838;float qx=(x-ex)/44.f;if(cara&&fabsf(qx)<1){float yy=ey+15*(1-qx*qx)-6*qx;float w=4.6f*(1-qx*qx*.8f);float k=ss(w+1.5f,w-1.5f,fabsf(y-yy));m.at(x,y)=mix(m.at(x,y),hex(0x7fa5ff)*.55f+L*3,k*.9f);}}}
}
inline void camara(Img&m,float cx,float cy,float z){Img o(W,H);cx=cl(cx,W/2/z,W-W/2/z);cy=cl(cy,H/2/z,H-H/2/z);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)o.at(x,y)=m.bil(cx+(x-W*.5f)/z,cy+(y-H*.5f)/z);m=std::move(o);}
