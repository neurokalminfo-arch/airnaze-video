#pragma once
#include "core.hpp"
// trazado de rayos con suavizado adaptativo: 1 muestra por píxel y 4 más solo donde hay borde
template<class S>void trace(Img&m,S sh){
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)m.at(x,y)=sh((x+.5f-W*.5f)/H*2,(H*.5f-y-.5f)/H*2);
 std::vector<char>e(W*H);auto L=[&](int x,int y){V3 c=m.at(x,y);return aces(dot(c,V3(.3f,.6f,.1f)));};
 #pragma omp parallel for
 for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){float l=L(x,y);float d=std::max({fabsf(l-L(x-1,y)),fabsf(l-L(x+1,y)),fabsf(l-L(x,y-1)),fabsf(l-L(x,y+1))});e[y*W+x]=d>.07f;}
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(e[y*W+x]){V3 s;const float o[4][2]={{.125f,.375f},{.375f,.875f},{.625f,.125f},{.875f,.625f}};for(auto&q:o){V3 c=sh((x+q[0]-W*.5f)/H*2,(H*.5f-y-q[1])/H*2);s+=c/(1+std::max({c.x,c.y,c.z}));}s=s/4;m.at(x,y)=s/(1-std::min(.999f,std::max({s.x,s.y,s.z})));}}
inline float el(V3 p,V3 c,V3 r){p=p-c;float k0=len({p.x/r.x,p.y/r.y,p.z/r.z}),k1=len({p.x/r.x/r.x,p.y/r.y/r.y,p.z/r.z/r.z});return k0*(k0-1)/(k1+1e-6f);}
inline float cap(V3 p,V3 a,V3 b,float r0,float r1){V3 d=b-a;float t=cl(dot(p-a,d)/dot(d,d));return len(p-a-d*t)-mix(r0,r1,t);}
inline float rbox(V3 p,V3 c,V3 b,float r){p=p-c;V3 q{fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r};return len({std::max(q.x,0.f),std::max(q.y,0.f),std::max(q.z,0.f)})+std::min(std::max({q.x,q.y,q.z}),0.f)-r;}
