// grid router, 2 layers. input: W H (cells) ; pads; nets. rip-up by re-ordering + cost for crossing (negotiated congestion light)
#include <bits/stdc++.h>
using namespace std; int W,H; double g=.05; 
struct Pad{int net;int lay;double x,y,hw,hh,rot;int tht;}; struct Con{int net,a,b;double w;};
struct Seg{int net,l;double x1,y1,x2,y2,w;}; struct Via{int net;double x,y;};
vector<Pad> P; vector<Con> C; const double CL=.155, VR=.3; 
double dpad(const Pad&p,double x,double y){double a=p.rot*M_PI/180,dx=x-p.x,dy=y-p.y,u=dx*cos(a)-dy*sin(a),v=dx*sin(a)+dy*cos(a);double ax=max(0.,fabs(u)-p.hw),ay=max(0.,fabs(v)-p.hh);return hypot(ax,ay);}
int main(){int np,nc;cin>>W>>H>>np;P.resize(np);for(auto&p:P)cin>>p.net>>p.lay>>p.x>>p.y>>p.hw>>p.hh>>p.rot>>p.tht;cin>>nc;C.resize(nc);for(auto&c:C)cin>>c.net>>c.a>>c.b>>c.w;
 size_t N=(size_t)W*H; auto I=[&](int l,int x,int y){return l*N+(size_t)y*W+x;};
 vector<vector<Seg>> R(nc); vector<vector<Via>> RV(nc); vector<float> hist(N*2,0);
 for(int it=0;it<9;it++){ int bad=0; double pf=it*1.2+.6; vector<int> ord(nc);iota(ord.begin(),ord.end(),0); 
  for(int ci:ord){ Con&c=C[ci]; if(it>0){ // reroute only if in conflict
     bool conf=R[ci].empty(); for(int o=0;o<nc&&!conf;o++)if(C[o].net!=c.net){ for(auto&s:R[ci]){ for(auto&t:R[o])if(s.l==t.l){ // sample
        int n=max(1,(int)(hypot(s.x2-s.x1,s.y2-s.y1)/.05)); for(int k=0;k<=n&&!conf;k++){double x=s.x1+(s.x2-s.x1)*k/n,y=s.y1+(s.y2-s.y1)*k/n,dx=t.x2-t.x1,dy=t.y2-t.y1,L=dx*dx+dy*dy,u=L?max(0.,min(1.,((x-t.x1)*dx+(y-t.y1)*dy)/L)):0; if(hypot(x-t.x1-u*dx,y-t.y1-u*dy)<s.w/2+t.w/2+CL-.012)conf=1;}} if(conf)break;
        for(auto&v:RV[o]){double dx=s.x2-s.x1,dy=s.y2-s.y1,L=dx*dx+dy*dy,u=L?max(0.,min(1.,((v.x-s.x1)*dx+(v.y-s.y1)*dy)/L)):0; if(hypot(v.x-s.x1-u*dx,v.y-s.y1-u*dy)<s.w/2+VR+CL-.012)conf=1;}}
       for(auto&v:RV[ci]){for(auto&q:RV[o])if(hypot(v.x-q.x,v.y-q.y)<2*VR+CL)conf=1; for(auto&s:R[o]){double dx=s.x2-s.x1,dy=s.y2-s.y1,L=dx*dx+dy*dy,u=L?max(0.,min(1.,((v.x-s.x1)*dx+(v.y-s.y1)*dy)/L)):0; if(hypot(v.x-s.x1-u*dx,v.y-s.y1-u*dy)<s.w/2+VR+CL-.012)conf=1;}}}
     if(!conf)continue; bad++; for(auto&s:R[ci]){int n=max(1,(int)(hypot(s.x2-s.x1,s.y2-s.y1)/.05));for(int k=0;k<=n;k++){int x=lround((s.x1+(s.x2-s.x1)*k/n)/g),y=lround((s.y1+(s.y2-s.y1)*k/n)/g);for(int a=-3;a<=3;a++)for(int b=-3;b<=3;b++)if(x+a>=0&&y+b>=0&&x+a<W&&y+b<H)hist[I(s.l,x+a,y+b)]+=.5;}} R[ci].clear();RV[ci].clear(); }
   double hw=c.w/2; vector<unsigned char> blk(N*2,0),vb(N,0); vector<float> soft(N*2,0),vs(N,0);
   auto edge=(int)ceil((.35+hw)/g); for(int l=0;l<2;l++)for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(x<edge||y<edge||x>=W-edge||y>=H-edge)blk[I(l,x,y)]=1;
   for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(x<14||y<14||x>=W-14||y>=H-14)vb[(size_t)y*W+x]=1;
   for(auto&p:P){bool own=p.net==c.net; double m=max(p.hw,p.hh)*1.5+1; int x0=max(0,(int)((p.x-m)/g)),x1=min(W-1,(int)((p.x+m)/g)),y0=max(0,(int)((p.y-m)/g)),y1=min(H-1,(int)((p.y+m)/g)); double cl=p.net==-2?.25:CL;
     for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){double d=dpad(p,x*g,y*g); if(!own&&d<hw+cl)for(int l=0;l<2;l++)if(p.lay==2||p.lay==l)blk[I(l,x,y)]=1; if(d<VR+(own?.05:cl)&&!(own&&0))vb[(size_t)y*W+x]=1;}}
   auto mark=[&](double x1,double y1,double x2,double y2,double r,double rv,int l){int a=max(0,(int)((min(x1,x2)-rv)/g)),b=min(W-1,(int)((max(x1,x2)+rv)/g)+1),e=max(0,(int)((min(y1,y2)-rv)/g)),f=min(H-1,(int)((max(y1,y2)+rv)/g)+1);double dx=x2-x1,dy=y2-y1,L=dx*dx+dy*dy;
     for(int y=e;y<=f;y++)for(int x=a;x<=b;x++){double X=x*g,Y=y*g,u=L?max(0.,min(1.,((X-x1)*dx+(Y-y1)*dy)/L)):0,d=hypot(X-x1-u*dx,Y-y1-u*dy); if(d<r)for(int q=0;q<2;q++)if(l==2||l==q)soft[I(q,x,y)]+=1; if(d<rv)vs[(size_t)y*W+x]+=1;}};
   for(int o=0;o<nc;o++)if(C[o].net!=c.net){for(auto&s:R[o])mark(s.x1,s.y1,s.x2,s.y2,s.w/2+hw+CL,s.w/2+VR+CL,s.l);for(auto&v:RV[o])mark(v.x,v.y,v.x,v.y,VR+hw+CL,2*VR+CL,2);}
   // dijkstra from pad a to pad b (or to any own copper)
   vector<float> D(N*2,1e18); vector<int> F(N*2,-1); typedef pair<float,int> Q; priority_queue<Q,vector<Q>,greater<Q>> q; Pad&A=P[c.a],&B=P[c.b];
   vector<unsigned char> goal(N*2,0); auto fillp=[&](Pad&p,function<void(size_t)> f){double m=max(p.hw,p.hh)*1.5; for(int y=max(0,(int)((p.y-m)/g));y<=min(H-1,(int)((p.y+m)/g)+1);y++)for(int x=max(0,(int)((p.x-m)/g));x<=min(W-1,(int)((p.x+m)/g)+1);x++){double a=p.rot*M_PI/180,dx=x*g-p.x,dy=y*g-p.y,u=fabs(dx*cos(a)-dy*sin(a)),v=fabs(dx*sin(a)+dy*cos(a)); double k=p.tht?.6:1; if(u<=max(.03,p.hw*k-.6*hw)&&v<=max(.03,p.hh*k-.6*hw))for(int l=0;l<2;l++)if(p.lay==2||p.lay==l)f(I(l,x,y));}};
   fillp(A,[&](size_t k){D[k]=0;q.push({0,(int)k});blk[k]=0;}); fillp(B,[&](size_t k){goal[k]=1;blk[k]=0;});
   int end=-1; int dx[8]={1,-1,0,0,1,1,-1,-1},dy[8]={0,0,1,-1,1,-1,1,-1};
   while(!q.empty()){auto[d,k]=q.top();q.pop();if(d>D[k])continue;if(goal[k]){end=k;break;}int l=k/N,y=(k%N)/W,x=(k%N)%W; int pd=-1; if(F[k]>=0&&(size_t)F[k]/N==(size_t)l){int pk=F[k]%N;int px=pk%W,py=pk/W;for(int e=0;e<8;e++)if(px+dx[e]==x&&py+dy[e]==y)pd=e;}
     for(int e=0;e<8;e++){int X=x+dx[e],Y=y+dy[e];if(X<0||Y<0||X>=W||Y>=H)continue;size_t t=I(l,X,Y);if(blk[t])continue;double s=e<4?1:1.414; double turn=0; if(pd>=0&&pd!=e){int dot=dx[pd]*dx[e]+dy[pd]*dy[e]; if(dot<=0&&!(dot==0&&0))turn=dot<0?50:4; else turn=1.2;} float nd=d+s*(1+(l?.25:0)+soft[t]*pf*4+hist[t]*.5)+turn;if(nd<D[t]){D[t]=nd;F[t]=k;q.push({nd,(int)t});}}
     size_t o=k%N;if(!vb[o]&&!blk[I(1-l,x,y)]){size_t t=I(1-l,x,y);float nd=d+28+vs[o]*pf*40;if(nd<D[t]){D[t]=nd;F[t]=k;q.push({nd,(int)t});}}}
   if(end<0){if(it==8)cerr<<"FAIL "<<c.net<<" "<<c.a<<" "<<c.b<<"\n";bad++;continue;}
   vector<int> path;for(int k=end;k>=0;k=F[k])path.push_back(k);reverse(path.begin(),path.end()); size_t s=0; 
   for(size_t i=1;i<path.size();i++){int l0=path[i-1]/N,l1=path[i]/N; auto xy=[&](int k){return pair<int,int>((k%N)%W,(k%N)/W);}; if(l0!=l1){auto[x,y]=xy(path[i]);if(i-1>s){auto[a,b]=xy(path[s]);auto[e,f]=xy(path[i-1]);R[ci].push_back({c.net,l0,a*g,b*g,e*g,f*g,c.w});}RV[ci].push_back({c.net,x*g,y*g});s=i;continue;}
     if(i-1>s){auto[x0,y0]=xy(path[i-2]);auto[x1,y1]=xy(path[i-1]);auto[x2,y2]=xy(path[i]);if(x1-x0!=x2-x1||y1-y0!=y2-y1){auto[a,b]=xy(path[s]);R[ci].push_back({c.net,l0,a*g,b*g,x1*g,y1*g,c.w});s=i-1;}}}
   if(path.size()-1>s){int k=path[s],e=path.back();R[ci].push_back({c.net,(int)(k/N),(k%N)%W*g,(k%N)/W*g,(e%N)%W*g,(e%N)/W*g,c.w});} }
  cerr<<"it "<<it<<" bad "<<bad<<"\n"; if(it>0&&!bad)break; }
 for(auto&r:R)for(auto&s:r)printf("S %d %d %.3f %.3f %.3f %.3f %.2f\n",s.net,s.l,s.x1,s.y1,s.x2,s.y2,s.w); for(auto&r:RV)for(auto&v:r)printf("V %d %.3f %.3f\n",v.net,v.x,v.y);}
