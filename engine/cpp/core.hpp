// Motor AirNaze C++ · núcleo común: vectores, ruido, lienzo HDR, texto, bloom, revelado, audio y salida.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <functional>
#include <random>
#define STB_TRUETYPE_IMPLEMENTATION
#include "stb_truetype.h"
constexpr int W=1080,H=1920,FPS=30; constexpr float PI=3.14159265f;
inline int NF=300;            // fotogramas: 10 s, o lo que dure la voz + 0,9 s si hay words.json
inline std::string EP=".";    // carpeta del episodio
struct V3{float x=0,y=0,z=0; V3(){} V3(float a):x(a),y(a),z(a){} V3(float a,float b,float c):x(a),y(b),z(c){}};
inline V3 operator+(V3 a,V3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};} inline V3 operator-(V3 a,V3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
inline V3 operator*(V3 a,V3 b){return{a.x*b.x,a.y*b.y,a.z*b.z};} inline V3 operator*(V3 a,float s){return{a.x*s,a.y*s,a.z*s};}
inline V3 operator*(float s,V3 a){return a*s;} inline V3 operator/(V3 a,float s){return a*(1/s);} inline V3 operator-(V3 a){return{-a.x,-a.y,-a.z};}
inline V3& operator+=(V3&a,V3 b){a=a+b;return a;}
inline float dot(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;} inline float len(V3 a){return sqrtf(dot(a,a));} inline V3 norm(V3 a){return a/(len(a)+1e-9f);}
inline V3 cross(V3 a,V3 b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
inline float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;} inline float mix(float a,float b,float t){return a+(b-a)*t;} inline V3 mix(V3 a,V3 b,float t){return a+(b-a)*t;}
inline float ss(float a,float b,float x){float t=cl((x-a)/(b-a));return t*t*(3-2*t);}
inline float pulse(float t,float a,float b,float fi=.35f,float fo=.35f){return ss(a,a+fi,t)*(1-ss(b-fo,b,t));}
inline V3 hex(unsigned h){auto f=[](int v){return powf(v/255.f,2.2f);};return{f(h>>16&255),f(h>>8&255),f(h&255)};}
inline V3 rotY(V3 p,float a){float c=cosf(a),s=sinf(a);return{c*p.x+s*p.z,p.y,-s*p.x+c*p.z};}
inline V3 rotX(V3 p,float a){float c=cosf(a),s=sinf(a);return{p.x,c*p.y-s*p.z,s*p.y+c*p.z};}
inline V3 rotZ(V3 p,float a){float c=cosf(a),s=sinf(a);return{c*p.x-s*p.y,s*p.x+c*p.y,p.z};}
inline float hsh(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;n^=n>>16;n*=0x85ebca6bu;n^=n>>13;n*=0xc2b2ae35u;n^=n>>16;return (n&0xffffff)/16777215.f;}
inline float noise(V3 p){int X=floorf(p.x),Y=floorf(p.y),Z=floorf(p.z);float u=p.x-X,v=p.y-Y,w=p.z-Z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);
 auto h=[&](int a,int b,int c){return hsh(X+a,Y+b,Z+c);};
 return mix(mix(mix(h(0,0,0),h(1,0,0),u),mix(h(0,1,0),h(1,1,0),u),v),mix(mix(h(0,0,1),h(1,0,1),u),mix(h(0,1,1),h(1,1,1),u),v),w);}
inline float fbm(V3 p,int o=4){float s=0,a=.5;for(int i=0;i<o;i++){s+=a*noise(p);p=p*2.03f+V3(7.1f,3.3f,1.7f);a*=.5;}return s;}
inline float smin(float a,float b,float k){float h=std::max(k-fabsf(a-b),0.f)/k;return std::min(a,b)-h*h*k*.25f;}
inline float smax(float a,float b,float k){return -smin(-a,-b,k);}

struct Img{int w,h;std::vector<V3>p;Img(int w=W,int h=H):w(w),h(h),p(w*h){} V3&at(int x,int y){return p[y*w+x];}
 void add(float x,float y,V3 c){int X=floorf(x),Y=floorf(y);float u=x-X,v=y-Y;if(X<0||Y<0||X>=w-1||Y>=h-1)return;at(X,Y)+=c*((1-u)*(1-v));at(X+1,Y)+=c*(u*(1-v));at(X,Y+1)+=c*((1-u)*v);at(X+1,Y+1)+=c*(u*v);}
 V3 bil(float x,float y)const{x=cl(x,0,w-1.001f);y=cl(y,0,h-1.001f);int X=x,Y=y;float u=x-X,v=y-Y;const V3*q=&p[Y*w+X];return mix(mix(q[0],q[1],u),mix(q[w],q[w+1],u),v);}};
inline void blurbox(Img&a,float sig){ // 3 pasadas de caja ≈ gauss
 int r=std::max(1,(int)(sig*.95f));Img b(a.w,a.h);
 for(int k=0;k<3;k++){
  #pragma omp parallel for
  for(int y=0;y<a.h;y++){V3 s;for(int i=-r;i<=r;i++)s+=a.at(cl(i,0,a.w-1),y);for(int x=0;x<a.w;x++){b.at(x,y)=s/(2*r+1);s+=a.at(std::min(x+r+1,a.w-1),y)-a.at(std::max(x-r,0),y);}}
  #pragma omp parallel for
  for(int x=0;x<a.w;x++){V3 s;for(int i=-r;i<=r;i++)s+=b.at(x,cl(i,0,a.h-1));for(int y=0;y<a.h;y++){a.at(x,y)=s/(2*r+1);s+=b.at(x,std::min(y+r+1,a.h-1))-b.at(x,std::max(y-r,0));}}}}
inline Img down(Img&a,int k){Img b(a.w/k,a.h/k);
 #pragma omp parallel for
 for(int y=0;y<b.h;y++)for(int x=0;x<b.w;x++){V3 s;for(int j=0;j<k;j++)for(int i=0;i<k;i++)s+=a.at(x*k+i,y*k+j);b.at(x,y)=s/(k*k);}return b;}
inline void bloom(Img&a,float amt,float thr=0.f){Img d=down(a,4);for(auto&c:d.p){float l=std::max({c.x,c.y,c.z});c=c*(std::max(l-thr,0.f)/(l+1e-5f));}Img e=d;blurbox(d,5);blurbox(e,26);
 #pragma omp parallel for
 for(int y=0;y<a.h;y++)for(int x=0;x<a.w;x++)a.at(x,y)+=(d.bil(x/4.f-.4f,y/4.f-.4f)*.6f+e.bil(x/4.f-.4f,y/4.f-.4f)*.4f)*amt;}
inline float aces(float x){return cl((x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f));}

struct Font{std::vector<unsigned char>d;stbtt_fontinfo f;Font(const char*p){FILE*fp=fopen(p,"rb");if(!fp){fprintf(stderr,"fuente %s\n",p);exit(1);}fseek(fp,0,2);d.resize(ftell(fp));rewind(fp);if(!fread(d.data(),1,d.size(),fp))exit(1);fclose(fp);stbtt_InitFont(&f,d.data(),stbtt_GetFontOffsetForIndex(d.data(),0));}};
inline std::vector<int> u8(const std::string&s){std::vector<int>o;for(size_t i=0;i<s.size();){unsigned char c=s[i];int n=c<128?1:c<224?2:c<240?3:4;int v=n==1?c:c&(255>>(n+1));for(int k=1;k<n;k++)v=v<<6|(s[i+k]&63);o.push_back(v);i+=n;}return o;}
inline float textw(Font&f,const std::string&s,float sz,float tr=0){float sc=stbtt_ScaleForMappingEmToPixels(&f.f,sz),x=0;auto c=u8(s);for(size_t i=0;i<c.size();i++){int a,l;stbtt_GetCodepointHMetrics(&f.f,c[i],&a,&l);x+=a*sc+tr;if(i+1<c.size())x+=sc*stbtt_GetCodepointKernAdvance(&f.f,c[i],c[i+1]);}return x-tr;}
// align: 0 izq, .5 centro. Pinta en espacio de pantalla (después del revelado) → color sRGB exacto
inline void text(Img&m,Font&f,const std::string&s,float x,float y,float sz,V3 col,float a=1,float align=.5f,float tr=0,float shadow=0){
 if(a<=.003f)return;x-=textw(f,s,sz,tr)*align;float sc=stbtt_ScaleForMappingEmToPixels(&f.f,sz);auto c=u8(s);
 struct G{int w,h,x,y;unsigned char*b;};std::vector<G>g;
 for(size_t i=0;i<c.size();i++){int ad,l;stbtt_GetCodepointHMetrics(&f.f,c[i],&ad,&l);int w,h,ox,oy;float fx=x-floorf(x);unsigned char*b=stbtt_GetCodepointBitmapSubpixel(&f.f,sc,sc,fx,0,c[i],&w,&h,&ox,&oy);if(b)g.push_back({w,h,(int)floorf(x)+ox,(int)y+oy,b});x+=ad*sc+tr;if(i+1<c.size())x+=sc*stbtt_GetCodepointKernAdvance(&f.f,c[i],c[i+1]);}
 if(shadow>0&&g.size()){int x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(auto&q:g){x0=std::min(x0,q.x);y0=std::min(y0,q.y);x1=std::max(x1,q.x+q.w);y1=std::max(y1,q.y+q.h);}int P=60;Img b((x1-x0+2*P)/2+1,(y1-y0+2*P)/2+1);
  for(auto&q:g)for(int j=0;j<q.h;j++)for(int i=0;i<q.w;i++)b.at((q.x-x0+P+i)/2,(q.y-y0+P+j)/2)+=V3(q.b[j*q.w+i]/1020.f);blurbox(b,7);
  for(int j=0;j<b.h*2;j++)for(int i=0;i<b.w*2;i++){int X=x0-P+i,Y=y0-P+j;if(X>=0&&Y>=0&&X<m.w&&Y<m.h)m.at(X,Y)=m.at(X,Y)*(1-cl(b.bil(i/2.f,j/2.f).x*1.6f)*shadow*a);}}
 for(auto&q:g){for(int j=0;j<q.h;j++)for(int i=0;i<q.w;i++){int X=q.x+i,Y=q.y+j;if(X<0||Y<0||X>=m.w||Y>=m.h)continue;m.at(X,Y)=mix(m.at(X,Y),col,q.b[j*q.w+i]/255.f*a);}stbtt_FreeBitmap(q.b,0);}}
inline V3 srgb(unsigned h){return{(h>>16&255)/255.f,(h>>8&255)/255.f,(h&255)/255.f};}
// revelado: HDR lineal → pantalla (0..1)
inline void develop(Img&m,float expo=1,float vig=.35f,float grain=.018f,int f=0,bool tm=true){
 #pragma omp parallel for
 for(int y=0;y<m.h;y++)for(int x=0;x<m.w;x++){V3 c=m.at(x,y)*expo;float u=(x-m.w*.5f)/m.w,v=(y-m.h*.5f)/m.h;c=c*(1-vig*cl((u*u*1.3f+v*v)*2.4f));
  if(tm)c={aces(c.x),aces(c.y),aces(c.z)};float g=(hsh(x,y,f*7+3)+hsh(x+91,y+17,f*7+5)-1)*grain;
  auto q=[&](float a){return cl(powf(cl(a),1/2.2f)+g);};m.at(x,y)={q(c.x),q(c.y),q(c.z)};}}

// ---- sonido: respiraciones (ruido filtrado), colchón armónico, campanitas y reverberación
struct Breath{float t,d,f0,f1,g;}; struct Ping{float t,f,g,dec;};
inline void audio(std::vector<Breath>br,std::vector<float>chord,float padg,std::vector<Ping>pg,std::function<float(float)>extra=nullptr){
 const int SR=48000,N=SR*NF/FPS;std::vector<float>L(N),R(N);std::mt19937 g(7);std::uniform_real_distribution<float>u(-1,1);
 for(int c=0;c<2;c++){auto&B=c?R:L;for(auto&b:br){float lp=0,bp=0;for(int i=0;i<b.d*SR;i++){int n=b.t*SR+i;if(n>=N)break;float k=i/(b.d*SR);float fr=mix(b.f0,b.f1,k);float F=2*sinf(PI*fr/SR),q=.75f;float hp=u(g)-lp-q*bp;bp+=F*hp;lp+=F*bp;float e=powf(sinf(PI*powf(k,.75f)),1.4f);B[n]+=bp*e*b.g;}}
  for(size_t j=0;j<chord.size();j++)for(int i=0;i<N;i++){float t=i/(float)SR,f=chord[j]*(1+(c?1:-1)*.0015f);float e=ss(0,1.2f,t+.6f)*(1-ss(NF/30.f-1.2f,NF/30.f,t))*(.75f+.25f*sinf(t*.9f+j*1.7f));B[i]+=padg*e*(sinf(2*PI*f*t+j)+.28f*sinf(4*PI*f*t)+.1f*sinf(6*PI*f*t))/chord.size();}
  for(auto&p:pg)for(int i=p.t*SR;i<N;i++){float t=i/(float)SR-p.t;if(t>p.dec*6)break;B[i]+=p.g*expf(-t/p.dec)*(sinf(2*PI*p.f*t)+.4f*sinf(2*PI*p.f*2.01f*t)*expf(-t*4))*std::min(1.f,t*400);}
  if(extra)for(int i=0;i<N;i++)B[i]+=extra(i/(float)SR);
  std::vector<float>rv(N);int D[4]={1557,1617,1491,1422};for(int k=0;k<4;k++){int d=(D[k]+c*23)*1.6;std::vector<float>z(N);float l=0;for(int i=0;i<N;i++){float y=i>=d?z[i-d]:0;l=y*.65f+l*.35f;z[i]=B[i]+l*.8f;rv[i]+=y*.25f;}}for(int i=0;i<N;i++)B[i]=B[i]+rv[i]*.32f;}
 FILE*f=fopen((EP+"/final_work/bed.wav").c_str(),"wb");int ds=N*4,rs=36+ds,sr=SR,brt=SR*4,fs=16;short a=1,ch=2,ba=4,bi=16;fwrite("RIFF",1,4,f);fwrite(&rs,4,1,f);fwrite("WAVEfmt ",1,8,f);fwrite(&fs,4,1,f);fwrite(&a,2,1,f);fwrite(&ch,2,1,f);fwrite(&sr,4,1,f);fwrite(&brt,4,1,f);fwrite(&ba,2,1,f);fwrite(&bi,2,1,f);fwrite("data",1,4,f);fwrite(&ds,4,1,f);
 float mx=.001;for(int i=0;i<N;i++)mx=std::max({mx,fabsf(L[i]),fabsf(R[i])});for(int i=0;i<N;i++){float e=std::min(1.f,(N-i)/9600.f);short s[2]={(short)(L[i]/mx*26000*e),(short)(R[i]/mx*26000*e)};fwrite(s,2,2,f);}fclose(f);}

// ---- voz: words.json de tts.py → anclas y subtítulos
struct Word{std::string w;float s,e;}; inline std::vector<Word>WORDS;
inline std::string nrm_(const std::string&w){static const std::map<int,char>ac{{0xe1,'a'},{0xe9,'e'},{0xed,'i'},{0xf3,'o'},{0xfa,'u'},{0xfc,'u'},{0xc1,'a'},{0xc9,'e'},{0xcd,'i'},{0xd3,'o'},{0xda,'u'}};std::string o;for(int c:u8(w)){if(c==0xf1||c==0xd1)o+="ñ";else if(ac.count(c))o+=ac.at(c);else if(c<128&&isalnum(c))o+=tolower(c);}return o;}
inline void init(int c,char**v){if(c>1)EP=v[1];if(system(("mkdir -p "+EP+"/final_work").c_str())){}FILE*f=fopen((EP+"/words.json").c_str(),"rb");if(!f)return;std::string j;char b[4096];size_t n;while((n=fread(b,1,4096,f))>0)j.append(b,n);fclose(f);
 size_t i=1;while((i=j.find("[\"",i))!=std::string::npos){i+=2;std::string w;while(j[i]!='"'){if(j[i]=='\\')i++;w+=j[i++];}i+=2;char*q;float s=strtof(&j[i],&q);while(*q==','||*q==' ')q++;float e=strtof(q,nullptr);WORDS.push_back({w,s,e});}
 if(WORDS.size())NF=ceilf((WORDS.back().e+.9f)*FPS);}
// segundo en que se dice una palabra (sin tildes ni signos), desde `after`
inline float A(const char*w,float after=0){for(auto&x:WORDS)if(x.s>=after-1e-4f&&nrm_(x.w)==nrm_(w))return x.s;fprintf(stderr,"ERROR: la palabra '%s' no está en la voz después de %.2f s\n",w,after);exit(2);}
// subtítulos por palabras (1–4 por golpe); llámalo al final de draw(), después de develop()
struct SubStyle{Font*f;float y=1400,sz=70;V3 col=V3(1),hi=V3(.56f,.91f,1.f);float shadow=.6f;};
inline void subs(Img&m,float t,const SubStyle&S,float hide0=-1,float hide1=-1){if(t>=hide0&&t<hide1)return;static std::vector<std::pair<int,int>>ch;if(ch.empty()){int a=0;for(int i=0;i<(int)WORDS.size();i++){float w=0;for(int k=a;k<=i;k++)w+=textw(*S.f,WORDS[k].w+" ",S.sz);char l=WORDS[i].w.back();bool pu=strchr(".,:;?!",l)||WORDS[i].w.find("…")!=std::string::npos;float nx=i+1<(int)WORDS.size()?textw(*S.f,WORDS[i+1].w,S.sz):0;if(pu||w+nx>820||i-a>=3||i+1==(int)WORDS.size()){ch.push_back({a,i});a=i+1;}}}
 for(size_t k=0;k<ch.size();k++){float s=WORDS[ch[k].first].s-.04f,e=k+1<ch.size()?std::min(WORDS[ch[k+1].first].s-.04f,WORDS[ch[k].second].e+.55f):WORDS[ch[k].second].e+.6f;if(t<s||t>=e)continue;float tot=0,sp=textw(*S.f,"a a",S.sz)-textw(*S.f,"aa",S.sz);for(int i=ch[k].first;i<=ch[k].second;i++)tot+=textw(*S.f,WORDS[i].w,S.sz)+(i<ch[k].second?sp:0);float x=W*.5f-tot/2,pop=1+.0f*t;
  if(S.shadow>0){std::string all;for(int i=ch[k].first;i<=ch[k].second;i++)all+=WORDS[i].w+(i<ch[k].second?" ":"");text(m,*S.f,all,W*.5f,S.y,S.sz,S.col,1,.5f,0,S.shadow);}
  for(int i=ch[k].first;i<=ch[k].second;i++){bool on=t>=WORDS[i].s-.03f&&(i==ch[k].second||t<WORDS[i+1].s-.03f);text(m,*S.f,WORDS[i].w,x,S.y,S.sz,on?S.hi:S.col,1,0);x+=textw(*S.f,WORDS[i].w,S.sz)+sp;}}}
// ---- bucle principal
//  escena <ep>                    → <ep>/final.mp4 (voz + sonido, −14 LUFS)
//  escena <ep> --contacto [n]     → <ep>/final_work/contact.jpg  (n fotogramas repartidos; 15 por defecto)
//  escena <ep> --t 1.2 7 14.5     → contacto solo de esos segundos
inline int run(int c,char**v,std::function<void(int)>step,std::function<void(int,Img&)>draw){
 std::set<int>only;std::string mode=c>2?v[2]:"";if(mode=="--contacto"){int n=c>3?atoi(v[3]):15;for(int i=0;i<n;i++)only.insert(i*(NF-1)/(n-1));}else if(mode=="--t")for(int i=3;i<c;i++)only.insert(std::min(NF-1,(int)(atof(v[i])*FPS)));
 bool voz=WORDS.size();FILE*p=nullptr;std::string wk=EP+"/final_work/";if(only.empty()){std::string a=voz?" -i "+EP+"/voice.mp3 -filter_complex \"[1:a]loudnorm=I=-32:TP=-8:LRA=11,aresample=48000[b0];[2:a]loudnorm=I=-16:TP=-1.5,aresample=48000,aformat=channel_layouts=stereo,apad,asplit=2[v1][v2];[b0][v1]sidechaincompress=threshold=0.03:ratio=2.5:attack=15:release=350[b1];[b1][v2]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]\" -map 0:v -map \"[a]\"":" -af loudnorm=I=-16:TP=-1.5";
  char d[32];snprintf(d,32,"%.3f",NF/(float)FPS);p=popen(("ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i "+wk+"bed.wav"+a+" -ar 48000 -c:v libx264 -preset medium -crf 20 -maxrate 10M -bufsize 16M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 -c:a aac -b:a 192k -t "+d+" -movflags +faststart "+EP+"/final.mp4").c_str(),"w");}
 std::vector<unsigned char>o(W*H*3);int last=only.empty()?NF-1:*only.rbegin(),k=0;
 for(int f=0;f<=last;f++){if(step)step(f);if(!only.empty()&&!only.count(f))continue;Img m;draw(f,m);for(int i=0;i<W*H;i++){o[i*3]=cl(m.p[i].x)*255+.5f;o[i*3+1]=cl(m.p[i].y)*255+.5f;o[i*3+2]=cl(m.p[i].z)*255+.5f;}
  if(p)fwrite(o.data(),1,o.size(),p);else{char b[32];snprintf(b,32,"c_%03d.ppm",k++);FILE*q=fopen((wk+b).c_str(),"wb");fprintf(q,"P6 %d %d 255\n",W,H);fwrite(o.data(),1,o.size(),q);fclose(q);}
  if(f%30==0||!only.empty()){fprintf(stderr,"fotograma %d/%d\n",f,NF);}}
 if(p){int e=pclose(p);fprintf(stderr,e?"ERROR ffmpeg\n":"LISTO final.mp4\n");return e;}
 int cols=std::min(k,8),rows=(k+cols-1)/cols;char b[200];snprintf(b,200,"scale=300:-1,tile=%dx%d",cols,rows);int e=system(("ffmpeg -loglevel error -y -i "+wk+"c_%03d.ppm -vf "+b+" -frames:v 1 "+wk+"contact.jpg && rm -f "+wk+"c_*.ppm").c_str());fprintf(stderr,"hoja: %scontact.jpg\n",wk.c_str());return e;}
inline std::string raiz(){const char*r=getenv("AIRNAZE_ROOT");return r?r:"/home/claude/airnaze-video";}
#define INTER(w) (raiz()+"/assets/fonts/InterDisplay-" w ".otf").c_str()
#define FT(w) (raiz()+"/assets/fonts/" w ".ttf").c_str()
