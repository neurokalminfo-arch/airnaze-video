// 3 · UNA LÍNEA — tinta sobre papel: una sola línea dibuja a alguien dormido y te marca la respiración
#include "core.hpp"
Font serif(FT("DMSerifDisplay-Italic")),med(INTER("Medium"));
std::vector<V3> cr(std::vector<V3>q,int sub){std::vector<V3>o;int n=q.size();for(int i=0;i+1<n;i++){V3 a=q[std::max(i-1,0)],b=q[i],c=q[i+1],d=q[std::min(i+2,n-1)];for(int s=0;s<sub;s++){float t=s/(float)sub;o.push_back((b*2+(c-a)*t+(a*2-b*5+c*4-d)*(t*t)+(b*3-a-c*3+d)*(t*t*t))*.5f);}}o.push_back(q.back());return o;}
const int M=1400;
std::vector<V3> resamp(const std::vector<V3>&q){std::vector<float>L(q.size());for(size_t i=1;i<q.size();i++)L[i]=L[i-1]+len(q[i]-q[i-1]);std::vector<V3>o(M);size_t j=0;for(int i=0;i<M;i++){float s=L.back()*i/(M-1);while(j+2<q.size()&&L[j+1]<s)j++;o[i]=mix(q[j],q[j+1],cl((s-L[j])/(L[j+1]-L[j]+1e-6f)));}return o;}
// figura tumbada boca arriba: pies a la izquierda, cabeza a la derecha
std::vector<V3> body(float br){float b=br*46;std::vector<V3>q={{-60,1300,0},{40,1296,0},{95,1270,0},{120,1214,0},{146,1196,0},{172,1222,0},{215,1236,0},{300,1218,0},{385,1196-b*.35f,0},{470,1165-b*.95f,0},{545,1140-b,0},{615,1142-b*.7f,0},{668,1172-b*.22f,0},{700,1190,0},{718,1168,0},{742,1140,0},{757,1138,0},{768,1147,0},{776,1140,0},{788,1130,0},{797,1137,0},{803,1131,0},{815,1120,0},{825,1124,0},{836,1122,0},{838,1100,0},{846,1077,0},{858,1070,0},{870,1080,0},{888,1106,0},{905,1112,0},{930,1106,0},{960,1116,0},{990,1145,0},{1006,1190,0},{1000,1232,0},{1016,1262,0},{1050,1276,0},{1140,1284,0}};return resamp(cr(q,14));}
std::vector<V3> sea(float t){std::vector<V3>q;for(int i=0;i<=60;i++){float x=-60+1200*i/60.f;q.push_back({x,1200+34*sinf(x*.0098f-t*1.25f)+13*sinf(x*.021f+t*.9f),0});}return resamp(cr(q,10));}
void stroke(std::vector<float>&c,const std::vector<V3>&q,float w,int f,float upto=1,float taper=0){int n=q.size()*upto;for(int i=0;i+1<n;i++){V3 a=q[i],b=q[i+1];int k=std::max(1,(int)(len(b-a)/.8f));for(int s=0;s<k;s++){V3 p=mix(a,b,s/(float)k);float r=w*(.82f+.36f*noise({p.x*.013f,p.y*.02f,(float)(f/4)*.6f}));if(taper>0)r*=sinf(PI*cl((i+s/(float)k)/n)); p.y+=1.3f*(noise({p.x*.02f,9,(float)(f/4)})-.5f);
  for(int y=p.y-r-2;y<=p.y+r+2;y++)for(int x=p.x-r-2;x<=p.x+r+2;x++){if(x<0||y<0||x>=W||y>=H)continue;float d=sqrtf((x-p.x)*(x-p.x)+(y-p.y)*(y-p.y));float v=cl(r+.6f-d);float&o=c[y*W+x];o=std::max(o,v);}}}}
float breath(float t){ // sube 2.2–4.7, baja 4.9–8.2
 if(t<2.2f)return .25f*(.5f-.5f*cosf(t/2.2f*2*PI))*.6f;return ss(2.2f,4.7f,t)*(1-ss(4.95f,8.1f,t));}
std::vector<float>paper;
void draw(int f,Img&m){float t=f/30.f;if(paper.empty()){paper.resize(W*H);
  #pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++)paper[y*W+x]=(fbm({x*.35f,y*.35f,1},3)-.44f)*.10f+(fbm({x*.006f,y*.006f,4},3)-.44f)*.07f+(noise({x*.02f,y*.9f,7})-.5f)*.018f;}
 float br=breath(t),mo=ss(8.1f,9.5f,t);auto A=body(br),B=sea(t);std::vector<V3>L(M);for(int i=0;i<M;i++){float k=ss(0,1,cl(mo*1.7f-.7f*i/M));L[i]=mix(A[i],B[i],k);}
 float draw_=.30f+.70f*ss(-.6f,2.0f,t);if(t>=2)draw_=1;
 std::vector<float>ink(W*H),red(W*H);stroke(ink,L,5.6f,f,draw_);
 // techo de la aguada: altura de la línea por columna
 std::vector<float>top(W,1e9);for(int i=0;i+1<M*draw_;i++){V3 a=L[i],b=L[i+1];int x0=std::min(a.x,b.x),x1=std::max(a.x,b.x)+1;for(int x=std::max(x0,0);x<=std::min(x1,W-1);x++)top[x]=std::min(top[x],mix(a.y,b.y,fabsf(b.x-a.x)>.01f?cl((x-a.x)/(b.x-a.x)):0));}
 std::vector<float>tb=top;for(int x=0;x<W;x++){float s=0;int n=0;for(int k=-70;k<=70;k+=5){int q=x+k;if(q>=0&&q<W&&top[q]<1e8f){s+=top[q];n++;}}if(n)tb[x]=s/n;}
 float tipx=draw_>=1?1e6:L[(int)((M-1)*draw_)].x;
 float eyeA=1-mo; if(draw_>.86f&&eyeA>0){std::vector<V3>e;for(int i=0;i<=20;i++){float k=i/20.f;e.push_back({926+16*sinf(k*PI),1130+44*k,0});}for(auto&p:e)p.x+=0;stroke(red,e,3.6f*eyeA,f,ss(1.35f,1.8f,t)<.02f?.02f:ss(1.35f,1.8f,t),1);}
 // aire: trazos que entran (sube) y salen (baja) por la nariz
 std::vector<float>air(W*H);auto curl=[&](float ph,float s,bool in,float a0){float k=in?1-ph:ph;std::vector<V3>c;for(int i=0;i<=40;i++){float q=k*1.5f-i/40.f*.55f;if(q<0||q>1)continue;float an=a0+q*2.6f*s;float r=26+q*400;c.push_back({838+cosf(an)*r*.8f+s*20*q,1062-sinf(an)*r,0});}if(c.size()>2)stroke(air,c,5.4f*sinf(PI*cl(ph)),f,1,1);};
 for(int j=0;j<9;j++){float p1=(t-2.2f-j*.27f)/1.5f,p2=(t-4.95f-j*.33f)/1.9f;float s=(j%2?-1:1)*(.35f+.11f*j),a0=1.75f+.10f*(j-3);if(p1>0&&p1<1)curl(p1,s,true,a0);if(p2>0&&p2<1)curl(p2,s,false,a0);}
 // luna que guía la respiración
 float my=mix(1000,655,br),mr=mix(66,104,br)*(1+.0f*t);float mx=300;my=mix(my,900,mo);mx=mix(mx,540,mo);mr=mix(mr,118,mo);float ma=ss(1.2f,2.0f,t);
 V3 P=srgb(0xf6efe0),INK=srgb(0x15204a),SKY=srgb(0xbfd0ee),CO=srgb(0xf0654a),DEEP=srgb(0x2b4fb8);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;float g=paper[i];V3 c=P;float edge=6*(noise({x*.03f,y*.03f,3})-.5f);
  // aguada azul bajo la línea, con borde desplazado (registro de riso)
  float ty=top[std::min(x+0,W-1)];if(ty<1e8f){float k=ss(8,13,y-ty+edge)*ss(0,150,tipx-x+edge*8);float deep=ss(0,620,y-tb[x]);float gr=.78f+.5f*(fbm({x*.008f,y*.014f,2},3)-.4f)+g*2.2f;V3 w=mix(SKY,DEEP,cl(deep*.95f));c=mix(c,c*mix(V3(1),w,cl(gr)),k);}
  float d=sqrtf((x-mx)*(x-mx)+(y-my)*(y-my))+edge*.5f;float mk=ss(mr+1.2f,mr-1.2f,d)*ma;if(ty<1e8f)mk*=ss(7,2,y-ty);c=mix(c,CO*(.93f+g*2.5f),mk*.95f);
  float hal=ma*expf(-powf(std::max(d-mr,0.f)/(60+70*br),2))*(1-mk)*.20f;c=c*mix(V3(1),srgb(0xffc4a8),hal*2);
  c=c*(1+g*1.1f);c=mix(c,INK,std::max(ink[i],red[i])*(.93f+g));c=mix(c,mix(DEEP,INK,.1f),air[i]*.85f*ss(2,14,ty-y));
  float u=(x-540)/540.f,v=(y-960)/960.f;c=c*(1-.07f*(u*u+v*v));float n=(hsh(x,y,f/4)-.5f)*.03f;m.at(x,y)=c+V3(n);}
 V3 I=INK;float a=pulse(t,-1,2.0f,.1f,.35f);text(m,serif,"Respira al ritmo",540,310,112,I,a);text(m,serif,"de esta línea",540,425,112,I,a);
 a=pulse(t,2.15f,4.85f,.3f,.3f);text(m,serif,"Sube…",540,330,150,I,a);text(m,med,"coge aire por la nariz",540,410,46,I,a);
 a=pulse(t,4.95f,8.1f,.3f,.35f);text(m,serif,"…y baja",540,330,150,I,a);text(m,med,"suéltalo despacio",540,410,46,I,a);
 a=pulse(t,8.7f,20,.45f);text(m,serif,"Buenas noches",540,370,132,I,a);}
int main(int c,char**v){init(c,v);if(c==2)audio({{2.2f,2.5f,700,1500,.62f},{4.95f,3.3f,900,380,.6f}},{130.8f,196,246.9f,329.6f},.42f,{{.05f,659.3f,.10f,1.0f},{2.2f,784,.16f,1.1f},{4.95f,587.3f,.16f,1.2f},{8.6f,523.3f,.16f,1.6f},{8.85f,659.3f,.10f,1.4f}});return run(c,v,nullptr,draw);}
