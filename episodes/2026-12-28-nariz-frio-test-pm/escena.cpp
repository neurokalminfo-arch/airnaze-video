// Reel "¿Qué te hace la nariz con el frío?" · estilo VIAJE · test A/B/C (gotea, se tapa, se seca)
// Fuera nieva; dentro: A gotitas en las paredes (frío, violeta-cian), B las paredes se hinchan (coral), C pared reseca y dorada.
#include "rm.hpp"
Font blk(INTER("Black")),bold(INTER("Bold"));
float T,CZ,SW=0,DRY=0;
float tO,tElige,tA,tCond,tB,tHinch,tC,tCalef,tGuarda,tHoy,tSi,tAir,tPads,tArco,tManda,FIN;
void tiempos(){tO=A("o");tElige=A("elige");tA=A("a",tElige);tCond=A("condensa");tB=A("b");tHinch=A("hinchan");tC=A("c");tCalef=A("calefaccion");tGuarda=A("guardalo");tHoy=A("hoy");tSi=A("si",tHoy);tAir=A("airnaze");tPads=A("pads");tArco=A("arco");tManda=A("mandaselo");FIN=NF/30.f;}
V3 axis(float z){float k=ss(.3f,3.f,z);return{k*(.42f*sinf(z*.62f)+.12f*sinf(z*1.7f)),k*(.34f*sinf(z*.47f+1.f)-.22f),z};}
float rad(float z,float th){float k=ss(.1f,2.2f,z);return .60f-.05f*expf(-z*z*6)+k*(.10f*sinf(z*1.9f)+.085f*sinf(3*th+z*.9f)+.045f*sinf(5*th-z*1.4f));}
enum{WALLM,EXT,HAIR};
struct Hit{float d;int m;};
static float HT[2][15][3],HS[15][3];void tab(){for(int i=0;i<15;i++)for(int k=0;k<3;k++){HT[0][i][k]=hsh(i,k,4);HT[1][i][k]=hsh(i,k,8);HS[i][k]=.03f*sinf(T*3+i+k);}}
float hairs(V3 p){if(p.z<.15f||p.z>1.75f)return p.z<.15f?.15f-p.z+.05f:p.z-1.75f+.05f;V3 c=axis(p.z);float x=p.x-c.x,y=p.y-c.y;float r=sqrtf(x*x+y*y);if(r<.12f)return .19f-r;float th=atan2f(y,x);float best=1e9;
 for(int k=0;k<3;k++){float z0=.45f+k*.42f;const float N=15;float off=k*.21f;float a=(th+off)/(2*PI)*N;int id=(int)roundf(a);float da=(a-id)/N*2*PI;int idm=((id%15)+15)%15;float h=HT[0][idm][k],h2=HT[1][idm][k];da-=(h2-.5f)*.16f;float L=.24f+.22f*h;float up=.70f-r;float k1=cl(up/L);float bend=(.20f*k1*k1+HS[idm][k]*k1);float dx=r*sinf(da)-.05f*sinf(k1*3+h*6)*k1,dz=p.z-z0-(h-.5f)*.18f-bend;float over=std::max(up-L,0.f);best=std::min(best,sqrtf(dx*dx+dz*dz+over*over)-mix(.017f,.004f,k1));}return best*.7f;}
// paredes hinchadas (B): solo dentro, ondulando
float swell(float z,float th){return SW*ss(2.4f,3.6f,z)*(.30f+.07f*sinf(th*4+z*3+T*1.5f));}
Hit map(V3 p){V3 c=axis(p.z);float x=p.x-c.x,y=p.y-c.y,r=sqrtf(x*x+y*y);float th=atan2f(y,x);float R=rad(p.z,th)*(1-swell(p.z,th));float a=r-R;
 if(p.z>1.9f)return{-a*.72f,WALLM};
 float a2=len({(p.x+1.52f),(p.y),0})-.56f; if(p.z>1.2f)a2=std::max(a2,p.z-1.2f);
 float ext=el(p,{-.76f,.42f,1.45f},{1.55f,1.25f,1.95f});ext=smin(ext,el(p,{.22f,.02f,1.0f},{.92f,.88f,1.22f}),.35f);ext=smin(ext,el(p,{-1.74f,.02f,1.0f},{.92f,.88f,1.22f}),.35f);ext=smin(ext,1.55f-p.z,.8f);
 float d=smax(ext,-std::min(a,a2),.13f);Hit h{d*.75f,a<.06f&&p.z>.12f?WALLM:EXT};if(a<.02f){float hr=hairs(p);if(hr<h.d)h={hr,HAIR};}return h;}
V3 nrm(V3 p,float e){return norm({map(p+V3(e,0,0)).d-map(p-V3(e,0,0)).d,map(p+V3(0,e,0)).d-map(p-V3(0,e,0)).d,map(p+V3(0,0,e)).d-map(p-V3(0,0,e)).d});}
V3 ro,ww,uu,vv,lp;float FL=1.55f;std::vector<float>Z;
V3 march(V3 rd,float*zo){float t=.03f;Hit h{1,EXT};bool ok=false;float glow=0;for(int i=0;i<130;i++){V3 p=ro+rd*t;h=map(p);if(h.d<.0009f*(1+t)){ok=true;break;}t+=h.d;float q=len(p-lp);glow+=h.d*.05f/(.05f+q*q);if(t>14)break;}
 if(zo)*zo=dot(rd,ww)*t;V3 p=ro+rd*t;float warm=ss(1.5f,6.5f,CZ+1.2f);V3 lc=mix(hex(0x8fe6ff),hex(0xffb868),warm);
 V3 fog=mix(mix(hex(0x0a1c55),hex(0x3a1c86),ss(0,2.5f,CZ+.5f)),hex(0xe8703a),ss(4.f,10.f,CZ));
 if(!ok){V3 c=CZ<0&&rd.z>0?hex(0x10245f):fog;return c+lc*(glow*.5f);}
 V3 n=nrm(p,.003f);if(h.m!=HAIR&&t<6){float s=h.m==EXT?5.f:7.f,am=h.m==EXT?.010f:.026f;float e=.02f;float f0=fbm(p*s,3);n=norm(n-V3(fbm((p+V3(e,0,0))*s,3)-f0,fbm((p+V3(0,e,0))*s,3)-f0,fbm((p+V3(0,0,e))*s,3)-f0)*(am/e));}
 V3 al;float gl,sh;if(h.m==EXT){al=mix(hex(0xffb795),hex(0xf08a7c),ss(1.6f,.0f,len({p.x+.76f,p.y+.1f,0}))*.55f);gl=.22f;sh=22;float q=ss(.66f,.545f,len({p.x+1.52f,p.y,0}))*ss(-.1f,.25f,p.z);al=mix(al,mix(hex(0x5a4be0),hex(0x0a0c30),ss(.1f,.95f,p.z)),q);gl*=1-q;}
 else if(h.m==HAIR){V3 ax=axis(p.z);float tp=1-cl((len({p.x-ax.x,p.y-ax.y,0})-.2f)/.45f);al=mix(hex(0x3f49c8),hex(0x9df2ff),tp);gl=.4f;sh=24;}
 else{float v=fbm(p*3.1f+V3(4),3);al=mix(mix(hex(0x5a4be0),hex(0xe0608f),ss(.6f,4.2f,p.z)),hex(0xffa25e),ss(3.8f,9.f,p.z));al=mix(al,al*V3(.62f,.5f,.95f),ss(.40f,.62f,v)*.6f);float ve=fabsf(fbm(p*2.2f+V3(9,2,5),3)-.44f);al=mix(al,al*V3(1.5f,1.25f,1.3f),ss(.020f,.0f,ve)*.45f);gl=.42f;sh=26;
  // C: pared reseca → arena dorada, mate, con grietas finas
  float dk=DRY*ss(5.6f,7.6f,p.z);if(dk>0){float cr=fabsf(fbm(p*6.5f+V3(3,7,1),3)-.47f);V3 sand=mix(hex(0xf6cf86),hex(0xd9954a),ss(.3f,.7f,v));sand=sand*(1-.55f*ss(.022f,.0f,cr));al=mix(al,sand,dk);gl=mix(gl,.08f,dk);sh=mix(sh,8.f,dk);}
  if(p.z<1.f){V3 ax=axis(p.z);float a=len({p.x-ax.x,p.y-ax.y,0})-rad(p.z,atan2f(p.y-ax.y,p.x-ax.x));al=mix(al,hex(0xffb795),ss(-.035f,.05f,a));}}
 float ao=0;for(int i=1;i<=3;i++){float d=.09f*i;ao+=(d-map(p+n*d).d/.75f)/d*.28f/i;}ao=cl(1-ao,.12f);
 V3 c=al*mix(hex(0x1c2f7a),hex(0x6a3f9a),ss(-.6f,1.5f,CZ))*(.55f*ao);
 {V3 l=ro+vv*.28f-uu*.2f-p;float d=len(l);l=l/d;float at=CZ<-.4f?1.25f:1.15f/(.35f+d*d*.75f);c+=al*V3(1.f,.93f,.88f)*(cl(dot(n,l)*.85f+.15f)*at*ao);V3 hv=norm(l-rd);c+=V3(1,.95f,.92f)*(gl*powf(cl(dot(n,hv)),sh)*std::min(at,1.6f)*1.4f);}
 {V3 l=lp-p;float d=len(l);l=l/d;float at=1.5f/(.12f+d*d);c+=al*lc*(cl(dot(n,l)*.8f+.2f)*at*ao);V3 hv=norm(l-rd);c+=lc*(gl*powf(cl(dot(n,hv)),sh)*std::min(at,3.f)*1.0f);}
 if(CZ<.8f){V3 l=norm(V3(.7f,.5f,-.6f));float k=(h.m==EXT);c+=al*hex(0x4f86ff)*(k*1.5f*cl(dot(n,l)*.7f+.3f)*ao);float fr=powf(1-cl(-dot(n,rd)),3);c+=hex(0x6fa0ff)*(fr*.8f*k);}
 float fg=1-expf(-powf(t/(CZ<-.5f?14.f:6.0f),1.6f));return mix(c,fog*(.65f),fg)+lc*(glow*.42f);}
// cámara: claves (segundo, profundidad) suavizadas; al final, corte fuera con nieve (enlaza con el principio)
float lin(float t){std::vector<std::pair<float,float>>K={{-1,-4.1f},{0,-4.0f},{tElige,-1.5f},{tA+.2f,-.25f},{tA+1.6f,.75f},{tB,2.9f},{tC,6.4f},{tGuarda,9.6f},{tSi,11.4f},{tManda,13.6f},{tManda+5,15.f}};
 for(size_t i=0;i+1<K.size();i++)if(t<K[i+1].first){float k=(t-K[i].first)/(K[i+1].first-K[i].first);return mix(K[i].second,K[i+1].second,cl(k));}return K.back().second;}
float camz(float t){if(t>=tManda)return -4.0f+.32f*(t-tManda);float s=0;for(int k=-3;k<=3;k++)s+=lin(std::min(t+k*.16f,tManda-.01f));return s/7;}
V3 pos(float z){V3 a=axis(z);float k=1-ss(-2.6f,-.2f,z);a.x+=-.76f*k*ss(-1.0f,-3.f,z);a.y+=-.55f*ss(-.2f,-3.0f,z);return a;}
void disc(Img&m,float X,float Y,float R,V3 c,float a,float ring=0){for(int y=Y-R-2;y<=Y+R+2;y++)for(int x=X-R-2;x<=X+R+2;x++){if(x<0||y<0||x>=W||y>=H)continue;float r=sqrtf((x-X)*(x-X)+(y-Y)*(y-Y));float e=ring>0?cl(ring*.5f+.5f-fabsf(r-R+ring*.5f)):cl(R-r+.5f);if(e>0)m.at(x,y)=mix(m.at(x,y),c,e*a);}}
void draw(int f,Img&m){float t=f/30.f;T=t;tab();CZ=camz(t);
 SW=pulse(t,tB+.15f,tC+.6f,1.1f,.9f);DRY=ss(tC,tC+1.2f,t);
 ro=pos(CZ)+V3(.02f*sinf(t*2.1f),.02f*cosf(t*1.7f),0);V3 ta=pos(CZ+(CZ<-.5f?2.2f:1.25f));if(CZ<-1.2f)ta=mix(V3(-.76f,.10f,0),pos(CZ+2.2f),ss(-3.6f,-1.2f,CZ));ww=norm(ta-ro);float roll=.22f*sinf(t*.7f)*ss(0,2,CZ);V3 up(sinf(roll),cosf(roll),0);uu=norm(cross(up,ww));vv=cross(ww,uu);FL=mix(1.75f,1.25f,ss(-1,2,CZ));
 float lz=CZ+(CZ<-.3f?1.0f:1.9f+.35f*sinf(t*1.3f));lp=axis(std::max(lz,.75f));if(CZ<0)lp=axis(.95f);lp=lp+V3(.12f*sinf(t*2),.10f*cosf(t*1.6f),0);
 Z.assign(W*H,1e9);
 trace(m,[&](float x,float y){V3 rd=norm(uu*x+vv*y+ww*FL);float z;V3 c=march(rd,&z);int X=x*.5f*H+W*.5f,Y=H*.5f-y*.5f*H;if(X>=0&&Y>=0&&X<W&&Y<H)Z[Y*W+X]=z;return c;});
 auto pr=[&](V3 p){V3 q=p-ro;float z=dot(q,ww);return V3(W*.5f+dot(q,uu)/z*FL*H*.5f,H*.5f-dot(q,vv)/z*FL*H*.5f,z);};
 // hilos de aire: fríos (cian) fuera y en A, cálidos al fondo
 float warm=ss(1.5f,6.5f,CZ+1.2f);V3 ac=mix(hex(0x9beaff),hex(0xffc98a),warm);
 for(int i=0;i<560;i++){float h1=hsh(i,1,2),h2=hsh(i,2,2),h3=hsh(i,3,2),sp=1.6f+1.4f*h3;float per=9;float zz=fmodf(h1*per+t*sp,per)-1.2f+CZ;float a0=h2*6.283f+t*.5f,rr=.08f+.40f*hsh(i,4,2)*(1-.4f*SW);for(int j=0;j<46;j++){float z=zz-j*.0085f*(1+.4f*h3);float sr=rr*(1+1.6f*ss(-.1f,-3.f,z));float a=a0+z*.9f;V3 p=axis(z)+V3(cosf(a)*sr,sinf(a)*sr,0);V3 s=pr(p);if(s.z<.10f)break;int X=s.x,Y=s.y;if(X<1||Y<1||X>=W-1||Y>=H-1||Z[Y*W+X]<s.z)continue;float al=(1-j/46.f)*cl(1.3f-s.z/6)*.30f/(.5f+s.z*.25f);int R=std::max(1.f,3.0f/s.z);for(int yy=-R;yy<=R;yy++)for(int xx=-R;xx<=R;xx++){float g=expf(-(xx*xx+yy*yy)/(R*R*.45f));if(X+xx>=0&&Y+yy>=0&&X+xx<W&&Y+yy<H)m.at(X+xx,Y+yy)+=ac*(al*g/R*1.2f);}}}
 // copos que entra el aire y se funden en la entrada (desde el primer segundo)
 if(CZ<1.2f)for(int i=0;i<150;i++){float h1=hsh(i,1,6),h2=hsh(i,2,6),h3=hsh(i,3,6);float base=t>=tManda?tManda:0;float arr=base+.2f+(t>=tManda?3.5f:6.0f)*h1;float k=cl((t-arr+1.8f)/1.8f);if(k<=0||k>=1)continue;float e=1-(1-k)*(1-k);float z=mix(-1.4f-2.6f*hsh(i,7,6),.25f+.5f*h3,e);float a=h2*6.283f+(1-e)*2;float r=mix(.35f+1.7f*hsh(i,8,6),.15f+.25f*hsh(i,4,6),e);V3 p=axis(z)+V3(cosf(a)*r,sinf(a)*r,0);V3 s=pr(p);if(s.z<.22f)continue;float melt=1-ss(.75f,1.f,k);float R=(.012f+.016f*hsh(i,5,6))*melt/s.z*FL*H*.5f;if(R>50||R<.6f)continue;int X=s.x,Y=s.y;if(X<0||Y<0||X>=W||Y>=H||Z[Y*W+X]<s.z-.12f)continue;
  for(int y=s.y-R*1.4f;y<=s.y+R*1.4f;y++)for(int x=s.x-R*1.4f;x<=s.x+R*1.4f;x++)if(x>=0&&y>=0&&x<W&&y<H){float dx=(x-s.x)/R,dy=(y-s.y)/R;float rr=sqrtf(dx*dx+dy*dy);float ang=atan2f(dy,dx);float star=.75f+.25f*cosf(6*ang+i);float c=ss(1.0f*star,.55f*star,rr);if(c<=0)continue;m.at(x,y)=mix(m.at(x,y),hex(0xeaf6ff)*1.6f,c*.9f);}}
 // A: gotitas que aparecen y engordan en las paredes
 {float g0=pulse(t,tA+.3f,tB+.6f,.9f,.6f);if(g0>0)for(int i=0;i<240;i++){float h1=hsh(i,1,9),h2=hsh(i,2,9),h3=hsh(i,3,9);float z=1.3f+3.6f*h1,th=h2*6.283f;float born=tA+.3f+(tCond+.6f-tA)*h3;float g=ss(born,born+.9f,t)*g0;if(g<=0)continue;V3 c=axis(z);float r=rad(z,th)*(1-swell(z,th))*.975f;float sl=.06f*ss(born+1.f,born+4.f,t)*hsh(i,6,9);V3 p=c+V3(cosf(th)*r,sinf(th)*r,0)+V3(0,-sl,0);V3 s=pr(p);if(s.z<.2f)continue;float R=(.016f+.022f*hsh(i,5,9))*g/s.z*FL*H*.5f;if(R<1||R>70)continue;int X=s.x,Y=s.y;if(X<0||Y<0||X>=W||Y>=H||Z[Y*W+X]<s.z-.08f)continue;float fade=cl(1.4f-s.z/4.5f);
  for(int y=s.y-R-1;y<=s.y+R+1;y++)for(int x=s.x-R*1.1f-1;x<=s.x+R*1.1f+1;x++)if(x>=0&&y>=0&&x<W&&y<H){float dx=(x-s.x)/R/1.1f,dy=(y-s.y)/R;float rr=sqrtf(dx*dx+dy*dy);float c=cl((1-rr)*R*.8f);if(c<=0)continue;V3 base=m.at(x,y);V3 in=base*.55f+hex(0x9fe6ff)*(.25f+.5f*ss(.55f,1.f,rr));float hl=ss(.42f,.12f,len({dx+.35f,dy+.38f,0}));m.at(x,y)=mix(base,in+V3(1.f,1.f,1.f)*(hl*2.4f),c*fade);}}}
 // C: polvillo seco dorado flotando
 if(DRY>0)for(int i=0;i<200;i++){float h1=hsh(i,1,11),h2=hsh(i,2,11);float z=CZ+.4f+fmodf(h1*5+t*.35f,5.f);float th=h2*6.283f+t*.2f;float r=.15f+.38f*hsh(i,3,11);V3 p=axis(z)+V3(cosf(th)*r,sinf(th)*r,0);V3 s=pr(p);if(s.z<.2f)continue;int X=s.x,Y=s.y;if(X<1||Y<1||X>=W-1||Y>=H-1||Z[Y*W+X]<s.z)continue;float a=DRY*(1-ss(tManda-.4f,tManda,t))*cl(1.2f-s.z/5)*(.6f+.4f*sinf(t*5+i));int R=std::max(1.f,2.2f/s.z);for(int yy=-R;yy<=R;yy++)for(int xx=-R;xx<=R;xx++)if(X+xx>=0&&Y+yy>=0&&X+xx<W&&Y+yy<H)m.at(X+xx,Y+yy)+=hex(0xffd690)*(a*expf(-(xx*xx+yy*yy)/(R*R*.5f))*1.4f);}
 // nieve en pantalla mientras estamos fuera
 {float ext=1-ss(-1.1f,-.2f,CZ);if(ext>0)for(int i=0;i<230;i++){float h1=hsh(i,1,13),h2=hsh(i,2,13),h3=hsh(i,3,13);float d=.35f+.65f*h3;float x=fmodf(h1*W+sinf(t*.8f+i)*28*d+t*18*d,W+40)-20,y=fmodf(h2*(H+60)+t*(70+170*d),H+60)-30;float R=1.5f+5.5f*d*d;for(int yy=-R-1;yy<=R+1;yy++)for(int xx=-R-1;xx<=R+1;xx++){int X=x+xx,Y=y+yy;if(X<0||Y<0||X>=W||Y>=H)continue;float r=sqrtf(xx*xx+yy*yy);float c=cl(R-r+.5f)*(.35f+.65f*d)*ext;if(c>0)m.at(X,Y)=mix(m.at(X,Y),hex(0xeef6ff)*1.3f,c*.85f);}}}
 // tarjeta: oscurece el fondo
 {float k=pulse(t,tHoy,tSi+.1f,.35f,.3f)+.45f*pulse(t,tGuarda,tHoy+.1f,.3f,.2f);if(k>0)for(auto&c:m.p)c=c*(1-.68f*std::min(k,1.f));}
 bloom(m,.38f,.55f);develop(m,1.0f,.55f,.02f,f);
 // ---- texto
 V3 w(1),cyn=srgb(0x9deaff),cor=srgb(0xff9d8a),oro=srgb(0xffd98a);
 auto L=[&](const char*s,float y,float sz,V3 c,float a,Font&fo=blk){float k=std::min(1.f,940/textw(fo,s,sz,-2));text(m,fo,s,540,y,sz*k,c,a,.5f,-2,.55f);};
 float a;
 a=pulse(t,-1,tO,.1f,.2f);L("¿Sales al frío y",300,112,w,a);L("te gotea la nariz?",418,112,cyn,a);
 a=pulse(t,tO,tElige,.2f,.2f);L("¿O se te tapa?",300,112,cor,a*ss(tO,tO+.2f,t));if(t>A("o",tO+.1f)-.05f)L("¿O se seca?",418,112,oro,a);
 // elige tu letra: tres letras
 {a=pulse(t,tElige,tA+.05f,.25f,.2f);L("Elige tu letra",320,112,w,a);const char*Lt[3]={"A","B","C"};const char*Ds[3]={"gotea","se tapa","se seca"};V3 cc[3]={cyn,cor,oro};for(int i=0;i<3;i++){float ai=a*ss(tElige+.15f+i*.18f,tElige+.4f+i*.18f,t);if(ai<=0)continue;float X=230+i*310,Y=560;disc(m,X,Y,92,srgb(0x0d1a4a),ai*.85f);disc(m,X,Y,92,cc[i],ai,7);text(m,blk,Lt[i],X,Y+40,112,cc[i],ai,.5f,0);text(m,bold,Ds[i],X,Y+160,50,w,ai,.5f,0,.5f);}}
 // A / B / C
 auto letra=[&](const char*l,const char*ti,const char*sub,V3 c,float t0,float t1){float a=pulse(t,t0,t1,.25f,.2f);if(a<=0)return;float X=150,Y=325;disc(m,X,Y,72,srgb(0x0d1a4a),a*.8f);disc(m,X,Y,72,c,a,7);text(m,blk,l,X,Y+32,88,c,a,.5f,0);text(m,blk,ti,250,357,104,c,a,0,-2,.55f);text(m,bold,sub,540,480,52,w,a,.5f,0,.6f);};
 letra("A","Gotea","más agua + vaho en la punta",cyn,tA,tB);letra("B","Se tapa","las paredes se hinchan",cor,tB,tC);letra("C","Se seca","aire frío seco + calefacción",oro,tC,tGuarda);
 // guárdalo a mitad
 a=pulse(t,tGuarda,tHoy,.25f,.2f);L("Guárdalo:",300,116,w,a);L("vale para las tres",416,96,oro,a);
 // tarjeta HOY
 a=pulse(t,tHoy,tSi,.3f,.25f);if(a>0){float s0=(1-a)*60;for(int y=560;y<1190;y++)for(int x=110;x<970;x++){float qx=std::max(fabsf(x-540.f)-430+56,0.f),qy=std::max(fabsf(y-875.f)-315+56,0.f),e=sqrtf(qx*qx+qy*qy)-56;if(e<1)m.at(x,y)=mix(m.at(x,y),e>-4?cyn:srgb(0x0d1a4a),cl(1-e)*a*.94f);}
  text(m,bold,"HOY, AL SALIR",540,680+s0,44,cyn,a,.5f,6);text(m,blk,"Bufanda sobre",190,800+s0,68,w,a,0,-1);text(m,blk,"la nariz",190,880+s0,68,w,a,0,-1);text(m,blk,"Labios cerrados",190,990+s0,68,cyn,a,0,-1);text(m,bold,"los primeros minutos",190,1060+s0,48,w,a*ss(A("primeros")-.2f,A("primeros")+.1f,t),0,0);
  for(int y=0;y<64;y++)for(int x=0;x<46;x++)if(!(y>40&&fabsf(x-23.f)<(y-40)*1.0f))m.at(640+x,1096+y-10)=mix(m.at(640+x,1096+y-10),oro,a);text(m,bold,"Guárdalo",712,1136,46,oro,a,0);
  }
 // AirNaze, una vez
 a=pulse(t,tSi,tAir-.05f,.25f,.2f);L("¿Al entrar",300,112,w,a);L("la notas cerrada?",418,104,cor,a);
 a=pulse(t,tAir-.05f,tManda-.15f,.25f,.25f);L("AirNaze",360,150,w,a);a=pulse(t,tPads-.1f,tManda-.15f,.25f,.25f);L("Pads que se pegan por fuera",500,54,w,a,bold);a=pulse(t,tArco-.15f,tManda-.15f,.25f,.25f);L("+ un arco que se conecta",576,54,oro,a,bold);
 // cierre (vuelve fuera, con nieve: enlaza con el principio)
 {a=pulse(t,tManda,FIN+1,.2f);L("Mándaselo a quien",300,100,w,a);L("va con el pañuelo",412,104,cyn,a);float a2=a*ss(A("letra",tManda)-.3f,A("letra",tManda),t);const char*Lt[3]={"A","B","C"};V3 cc[3]={cyn,cor,oro};for(int i=0;i<3;i++){float X=360+i*180,Y=570;disc(m,X,Y,62,srgb(0x0d1a4a),a2*.85f);disc(m,X,Y,62,cc[i],a2,6);text(m,blk,Lt[i],X,Y+28,76,cc[i],a2,.5f,0);}}
 static SubStyle S{&blk,1440,72,V3(1),srgb(0x9deaff),.7f};subs(m,t,S,-1,tO);}
int main(int c,char**v){init(c,v);tiempos();if(c==2){
  std::vector<Breath>b={{0,2.6f,250,800,.45f},{tA-.3f,1.8f,500,1700,.8f},{tB,1.4f,700,500,.5f},{tC,1.6f,400,1500,.6f},{tManda,FIN-tManda,250,800,.45f}};
  std::vector<Ping>p={{tElige,659.3f,.12f,.7f},{tA,880,.14f,.9f},{tB,587.3f,.14f,.9f},{tC,739.9f,.14f,.9f},{tGuarda,784,.16f,1.f},{tHoy,987.8f,.12f,.9f},{tAir,1174.7f,.14f,1.4f},{tManda,659.3f,.14f,1.f}};
  float ta=tA,tb=tB;audio(b,{73.4f,110,146.8f,185},.5f,p,[ta,tb](float t){float s=0;for(int i=0;i<8;i++){float k=t-(ta+.7f+i*.68f+.11f*(i%3));if(k>0&&k<.25f&&ta+.7f+i*.68f<tb)s+=.10f*expf(-k*22)*sinf(2*PI*(1500-2600*k+130*(i%4))*k);}return s;});}
 return run(c,v,nullptr,draw);}
