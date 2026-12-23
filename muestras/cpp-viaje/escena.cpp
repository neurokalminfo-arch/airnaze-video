// 4 · VIAJE — en primera persona, montado en el aire: fuera, orificio, pelillos, paredes templadas
#include "rm.hpp"
Font blk(INTER("Black")),bold(INTER("Bold"));
float T,CZ;
V3 axis(float z){float k=ss(.3f,3.f,z);return{k*(.42f*sinf(z*.62f)+.12f*sinf(z*1.7f)),k*(.34f*sinf(z*.47f+1.f)-.22f),z};}
float rad(float z,float th){float k=ss(.1f,2.2f,z);return .60f+.10f*(1-ss(-.4f,.5f,z))*0-.05f*expf(-z*z*6)+k*(.10f*sinf(z*1.9f)+.085f*sinf(3*th+z*.9f)+.045f*sinf(5*th-z*1.4f));}
enum{WALLM,EXT,HAIR};
struct Hit{float d;int m;};
static float HT[2][15][3],HS[15][3];void tab(){for(int i=0;i<15;i++)for(int k=0;k<3;k++){HT[0][i][k]=hsh(i,k,4);HT[1][i][k]=hsh(i,k,8);HS[i][k]=.03f*sinf(T*3+i+k);}}
float hairs(V3 p){if(p.z<.15f||p.z>1.75f)return p.z<.15f?.15f-p.z+.05f:p.z-1.75f+.05f;V3 c=axis(p.z);float x=p.x-c.x,y=p.y-c.y;float r=sqrtf(x*x+y*y);if(r<.12f)return .19f-r;float th=atan2f(y,x);float best=1e9;
 for(int k=0;k<3;k++){float z0=.45f+k*.42f;const float N=15;float off=k*.21f;float a=(th+off)/(2*PI)*N;int id=(int)roundf(a);float da=(a-id)/N*2*PI;int idm=((id%15)+15)%15;float h=HT[0][idm][k],h2=HT[1][idm][k];da-=(h2-.5f)*.16f;float L=.24f+.22f*h;float up=.70f-r;float k1=cl(up/L);float bend=(.20f*k1*k1+HS[idm][k]*k1);float dx=r*sinf(da)-.05f*sinf(k1*3+h*6)*k1,dz=p.z-z0-(h-.5f)*.18f-bend;float over=std::max(up-L,0.f);best=std::min(best,sqrtf(dx*dx+dz*dz+over*over)-mix(.017f,.004f,k1));}return best*.7f;}
Hit map(V3 p){V3 c=axis(p.z);float x=p.x-c.x,y=p.y-c.y,r=sqrtf(x*x+y*y);float R=rad(p.z,atan2f(y,x));float a=r-R;
 if(p.z>1.9f)return{-a*.72f,WALLM};
 float a2=len({(p.x+1.52f),(p.y),0})-.56f; if(p.z>1.2f)a2=std::max(a2,p.z-1.2f);
 float ext=el(p,{-.76f,.42f,1.45f},{1.55f,1.25f,1.95f});ext=smin(ext,el(p,{.22f,.02f,1.0f},{.92f,.88f,1.22f}),.35f);ext=smin(ext,el(p,{-1.74f,.02f,1.0f},{.92f,.88f,1.22f}),.35f);ext=smin(ext,1.55f-p.z,.8f);
 float d=smax(ext,-std::min(a,a2),.13f);Hit h{d*.75f,a<.06f&&p.z>.12f?WALLM:EXT};if(a<.02f){float hr=hairs(p);if(hr<h.d)h={hr,HAIR};}return h;}
V3 nrm(V3 p,float e){return norm({map(p+V3(e,0,0)).d-map(p-V3(e,0,0)).d,map(p+V3(0,e,0)).d-map(p-V3(0,e,0)).d,map(p+V3(0,0,e)).d-map(p-V3(0,0,e)).d});}
V3 ro,ww,uu,vv,lp;float FL=1.55f;std::vector<float>Z;
V3 march(V3 rd,float*zo){float t=.03f;Hit h{1,EXT};bool ok=false;float glow=0;for(int i=0;i<130;i++){V3 p=ro+rd*t;h=map(p);if(h.d<.0009f*(1+t)){ok=true;break;}t+=h.d;float q=len(p-lp);glow+=h.d*.05f/(.05f+q*q);if(t>14)break;}
 if(zo)*zo=dot(rd,ww)*t;V3 p=ro+rd*t;float deep=ss(1.0f,8.f,p.z),warm=ss(1.5f,6.5f,CZ+1.2f);V3 lc=mix(hex(0x8fe6ff),hex(0xffb868),warm);
 V3 fog=mix(mix(hex(0x0a1c55),hex(0x3a1c86),ss(0,2.5f,CZ+.5f)),hex(0xe8703a),ss(4.f,10.f,CZ));
 if(!ok){V3 c=CZ<0&&rd.z>0?hex(0x10245f):fog;return c+lc*(glow*.5f);}
 V3 n=nrm(p,.003f);if(h.m!=HAIR&&t<6){float s=h.m==EXT?5.f:7.f,am=h.m==EXT?.010f:.026f;float e=.02f;float f0=fbm(p*s,3);n=norm(n-V3(fbm((p+V3(e,0,0))*s,3)-f0,fbm((p+V3(0,e,0))*s,3)-f0,fbm((p+V3(0,0,e))*s,3)-f0)*(am/e));}
 V3 al;float gl,sh;if(h.m==EXT){{al=mix(hex(0xffb795),hex(0xf08a7c),ss(1.6f,.0f,len({p.x+.76f,p.y+.1f,0}))*.55f);gl=.22f;sh=22;float q=ss(.66f,.545f,len({p.x+1.52f,p.y,0}))*ss(-.1f,.25f,p.z);al=mix(al,mix(hex(0x5a4be0),hex(0x0a0c30),ss(.1f,.95f,p.z)),q);gl*=1-q;}}else if(h.m==HAIR){V3 ax=axis(p.z);float tp=1-cl((len({p.x-ax.x,p.y-ax.y,0})-.2f)/.45f);al=mix(hex(0x3f49c8),hex(0x9df2ff),tp);gl=.4f;sh=24;}
 else{float v=fbm(p*3.1f+V3(4),3);al=mix(mix(hex(0x5a4be0),hex(0xe0608f),ss(.6f,4.2f,p.z)),hex(0xffa25e),ss(3.8f,9.f,p.z));al=mix(al,al*V3(.62f,.5f,.95f),ss(.40f,.62f,v)*.6f);float ve=fabsf(fbm(p*2.2f+V3(9,2,5),3)-.44f);al=mix(al,al*V3(1.5f,1.25f,1.3f),ss(.020f,.0f,ve)*.45f);gl=.42f;sh=26;if(p.z<1.f){V3 ax=axis(p.z);float a=len({p.x-ax.x,p.y-ax.y,0})-rad(p.z,atan2f(p.y-ax.y,p.x-ax.x));al=mix(al,hex(0xffb795),ss(-.035f,.05f,a));}}
 float ao=0;for(int i=1;i<=3;i++){float d=.09f*i;ao+=(d-map(p+n*d).d/.75f)/d*.28f/i;}ao=cl(1-ao,.12f);
 V3 c=al*mix(hex(0x1c2f7a),hex(0x6a3f9a),ss(-.6f,1.5f,CZ))*(.55f*ao);
 {V3 l=ro+vv*.28f-uu*.2f-p;float d=len(l);l=l/d;float at=CZ<-.4f?1.25f:1.15f/(.35f+d*d*.75f);c+=al*V3(1.f,.93f,.88f)*(cl(dot(n,l)*.85f+.15f)*at*ao);V3 hv=norm(l-rd);c+=V3(1,.95f,.92f)*(gl*powf(cl(dot(n,hv)),sh)*std::min(at,1.6f)*1.4f);}
 {V3 l=lp-p;float d=len(l);l=l/d;float at=1.5f/(.12f+d*d);c+=al*lc*(cl(dot(n,l)*.8f+.2f)*at*ao);V3 hv=norm(l-rd);c+=lc*(gl*powf(cl(dot(n,hv)),sh)*std::min(at,3.f)*1.0f);}
 if(CZ<.8f){V3 l=norm(V3(.7f,.5f,-.6f));float k=(h.m==EXT);c+=al*hex(0x4f86ff)*(k*1.5f*cl(dot(n,l)*.7f+.3f)*ao);float fr=powf(1-cl(-dot(n,rd)),3);c+=hex(0x6fa0ff)*(fr*.8f*k);}
 float fg=1-expf(-powf(t/(CZ<-.5f?14.f:6.0f),1.6f));return mix(c,fog*(.65f),fg)+lc*(glow*.42f);}
float camz(float t){return t<2.4f?mix(-4.3f,.05f,ss(.1f,2.9f,t)*1.0f/ss(.1f,2.9f,2.4f)):t<5.2f?mix(.05f,1.25f,ss(0,1,(t-2.4f)/2.8f)*.35f+.65f*(t-2.4f)/2.8f):1.25f+ .55f*(t-5.2f)+.42f*powf(t-5.2f,2.0f);}
void draw(int f,Img&m){float t=f/30.f;T=t;tab();CZ=camz(t);auto pos=[&](float z){V3 a=axis(z);float k=1-ss(-2.6f,-.2f,z);a.x+=-.76f*k*ss(-1.0f,-3.f,z);a.y+=-.55f*ss(-.2f,-3.0f,z);return a;};
 ro=pos(CZ)+V3(.02f*sinf(t*2.1f),.02f*cosf(t*1.7f),0);V3 ta=pos(CZ+(CZ<-.5f?2.2f:1.25f));if(CZ<-1.2f)ta=mix(V3(-.76f,.10f,0),pos(CZ+2.2f),ss(-3.6f,-1.2f,CZ));ww=norm(ta-ro);float roll=.22f*sinf(t*.7f)*ss(0,2,CZ);V3 up(sinf(roll),cosf(roll),0);uu=norm(cross(up,ww));vv=cross(ww,uu);FL=mix(1.75f,1.25f,ss(-1,2,CZ));
 float lz=CZ+(CZ<-.3f?1.0f+0:1.9f+.35f*sinf(t*1.3f));lp=axis(std::max(lz,.75f));if(CZ<0)lp=axis(.95f);lp=lp+V3(.12f*sinf(t*2),.10f*cosf(t*1.6f),0);
 Z.assign(W*H,1e9);
 trace(m,[&](float x,float y){V3 rd=norm(uu*x+vv*y+ww*FL);float z;V3 c=march(rd,&z);int X=x*.5f*H+W*.5f,Y=H*.5f-y*.5f*H;if(X>=0&&Y>=0&&X<W&&Y<H)Z[Y*W+X]=z;return c;});
 auto pr=[&](V3 p){V3 q=p-ro;float z=dot(q,ww);return V3(W*.5f+dot(q,uu)/z*FL*H*.5f,H*.5f-dot(q,vv)/z*FL*H*.5f,z);};
 // hilos de aire que adelantan a la cámara
 float warm=ss(1.5f,6.5f,CZ+1.2f);V3 ac=mix(hex(0x9beaff),hex(0xffc98a),warm);
 for(int i=0;i<620;i++){float h1=hsh(i,1,2),h2=hsh(i,2,2),h3=hsh(i,3,2),sp=1.6f+1.4f*h3;float per=9;float zz=fmodf(h1*per+t*sp,per)-1.2f+CZ;float a0=h2*6.283f+t*.5f,rr=.08f+.40f*hsh(i,4,2);for(int j=0;j<46;j++){float z=zz-j*.0085f*(1+.4f*h3);float sr=rr*(1+1.6f*ss(-.1f,-3.f,z));float a=a0+z*.9f;V3 p=axis(z)+V3(cosf(a)*sr,sinf(a)*sr,0);V3 s=pr(p);if(s.z<.10f)break;int X=s.x,Y=s.y;if(X<1||Y<1||X>=W-1||Y>=H-1||Z[Y*W+X]<s.z)continue;float al=(1-j/46.f)*cl(1.3f-s.z/6)*.30f/(.5f+s.z*.25f);int R=std::max(1.f,3.0f/s.z);for(int yy=-R;yy<=R;yy++)for(int xx=-R;xx<=R;xx++){float g=expf(-(xx*xx+yy*yy)/(R*R*.45f));if(X+xx>=0&&Y+yy>=0&&X+xx<W&&Y+yy<H)m.at(X+xx,Y+yy)+=ac*(al*g/R*1.2f);}}}
 // polvo: entra con el aire y se queda en los pelillos
 for(int i=0;i<130;i++){float h1=hsh(i,1,6),h2=hsh(i,2,6),h3=hsh(i,3,6);float zs=.42f+1.0f*h3;float arr=1.5f+3.2f*h1;float k=cl((t-arr+1.6f)/1.6f);float e=1-(1-k)*(1-k);float z=mix(-1.6f-2.4f*hsh(i,7,6),zs,e);float a=h2*6.283f+(1-e)*2;float r=mix(.35f+1.7f*hsh(i,8,6),.33f+.13f*hsh(i,4,6),e);V3 p=axis(z)+V3(cosf(a)*r,sinf(a)*r,0);V3 s=pr(p);if(s.z<.22f)continue;float R=(.010f+.014f*hsh(i,5,6))/s.z*FL*H*.5f;if(R>60)continue;int X=s.x,Y=s.y;if(X<0||Y<0||X>=W||Y>=H||Z[Y*W+X]<s.z-.12f)continue;
  for(int y=s.y-R*1.4f;y<=s.y+R*1.4f;y++)for(int x=s.x-R*1.4f;x<=s.x+R*1.4f;x++)if(x>=0&&y>=0&&x<W&&y<H){float dx=(x-s.x)/R,dy=(y-s.y)/R;float rr=sqrtf(dx*dx+dy*dy)*(1+.5f*(noise({dx*2.5f+i,dy*2.5f,3})-.5f));float c=ss(1.05f,.90f,rr);if(c<=0)continue;float li=cl(.35f+.75f*(-dx*.5f-dy*.7f+.45f));m.at(x,y)=mix(m.at(x,y),mix(hex(0xb06a2a),hex(0xffe08a),li)*(.45f+.65f*li),c);}}
 float end=ss(9.2f,10.4f,t);if(end>0)for(auto&c:m.p)c=mix(c,hex(0xffc27a)*1.1f,end*.45f);
 bloom(m,.38f,.55f);develop(m,1.0f,.55f,.02f,f);
 auto two=[&](const char*a_,const char*b_,float x0,float x1,unsigned c){float a=pulse(t,x0,x1,.3f,.25f);text(m,blk,a_,540,300,100,V3(1),a,.5f,-2,.55f);text(m,blk,b_,540,408,100,srgb(c),a,.5f,-2,.55f);};
 two("Estás a punto de","entrar en tu nariz",-1,2.35f,0x9deaff);two("Los pelillos","frenan el polvo",2.55f,5.1f,0xffe08a);two("Las paredes","templan el aire",5.35f,7.9f,0xffc08a);two("Y así de suave","llega a ti",8.1f,20,0xffe2b0);}
int main(int c,char**v){init(c,v);if(c==2)audio({{0,2.6f,300,1300,.8f},{2.4f,3.0f,900,700,.35f},{5.2f,4.8f,500,1900,.75f}},{65.4f,98,155.6f,233},.55f,{{2.55f,740,.12f,.9f},{5.35f,622.3f,.14f,1.1f},{8.1f,932.3f,.14f,1.6f},{8.3f,1244.5f,.08f,1.6f}},[](float t){float s=0;for(int i=0;i<9;i++){float k=t-(2.8f+i*.27f+.07f*(i%3));if(k>0&&k<.1f)s+=.12f*expf(-k*60)*sinf(2*PI*(420+90*(i%4))*k);}return s+.10f*sinf(2*PI*41*t)*ss(0,3,t);});return run(c,v,nullptr,draw);}
