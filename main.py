import json as J,os,urllib.request as u
E=0x0F0F0F0F;O=0xF0F0F0F0;F=0xFEFEFEFE;H=0x7F7F7F7F;Y=0xFFFFFFFF;fl=lambda x:(x%4)*2+x//4%2
A=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=s//4,fl(s)
 for d,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:A[s][d]=x*4+y//2
RM=[15<<(4*r) for r in range(8)];KV=130;D=(0,3,6,10,14,19,25,0)
ne=lambda x:(x&E)<<4|(x&O&H)<<5;nw=lambda x:(x&E&F)<<3|(x&O)<<4
se=lambda x:(x&E)>>4|(x&O&H)>>3;sw=lambda x:(x&E&F)>>5|(x&O)>>4
def j(o,p,e,i):return o&i(p)&i(i(e))
def c(B,W,K,s):
 o=B if s==0 else W;p=W if s==0 else B;e=~(B|W)&Y;n=o&~K;k=o&K;u=0
 u=j(n,p,e,sw)|j(n,p,e,se) if s==0 else j(n,p,e,ne)|j(n,p,e,nw)
 if k:u|=j(k,p,e,sw)|j(k,p,e,se)|j(k,p,e,ne)|j(k,p,e,nw)
 return u&Y
def d(o,p,k,q,t,s,w,r):
 f=False
 for x in range(4):
  if not w and((s==0 and x>=2)or(s==1 and x<2)):continue
  a=A[t][x];u=A[a][x] if a>=0 else -1
  if a<0 or not p>>a&1 or u<0 or o>>u&1 or p>>u&1:continue
  v=o^1<<t^1<<u;z=p^1<<a;y=k
  if k>>t&1:y=k^1<<t^1<<u
  if not w and((s==0 and u//4==7)or(s==1 and u//4==0)):r.append(q+(u,));f=True;continue
  f=True;d(v,z,y,q+(u,),u,s,w,r)
 if not f and len(q)>1:r.append(q)
def g(B,W,K,s):
 o=B if s==0 else W;p=W if s==0 else B;u=c(B,W,K,s)
 if u:
  v=[]
  while u:
   b=u&-u;u^=b;z=b.bit_length()-1;r=[];d(o,p,K,(z,),z,s,(K>>z)&1,r);v+=r
  return [(x,len(x)-1) for x in v]
 m=[]
 while o:
  b=o&-o;z=b.bit_length()-1;o^=b;w=(K>>z)&1
  for x in range(4):
   if not w and((s==0 and x>=2)or(s==1 and x<2)):continue
   a=A[z][x]
   if a>=0 and not (B|W)>>a&1:m.append(((z,a),0))
 return m
def y(B,W,K,s,q):
 o=B if s==0 else W;p=W if s==0 else B;a,e=q[0],q[-1];o^=1<<a^1<<e;w=(K>>a)&1
 if w:K^=1<<a^1<<e
 for x,z in zip(q,q[1:]):
  if x//4-z//4 in(2,-2):
   t=(x//4+z//4)//2*4+(fl(x)+fl(z))//4
   if p>>t&1:p^=1<<t;K&=~(1<<t)
 v=e//4
 if not w and((s==0 and v==7)or(s==1 and v==0)):K|=1<<e
 return(o,p,K) if s==0 else(p,o,K)
def v(B,W,K,s):
 a=B&~K;b=W&~K;t=(a.bit_count()-b.bit_count())*100+((B&K).bit_count()-(W&K).bit_count())*KV
 for r in range(8):t+=((a&RM[r]).bit_count()-(b&RM[7-r]).bit_count())*D[r]
 if(B|W).bit_count()<9:t+=t//2
 return t if s==0 else -t
TT={};ND=[0];LM=[20000];MA=100000
def S(B,W,K,s,e,a,b,p):
 ND[0]+=1
 if ND[0]>LM[0]:raise ValueError
 q=(B,W,K,s);E=TT.get(q);t=E[3] if E else None
 if E and E[0]>=e:
  x,z=E[1],E[2]
  if x==0 or x==1 and z>=b or x==2 and z<=a:return z
 if e<=0 and not c(B,W,K,s):return v(B,W,K,s)
 M=g(B,W,K,s)
 if not M:return -MA+p
 M=sorted(M,key=lambda q:-(100000*(q[0]==t)+q[1]*1000));be=-MA;bm=M[0][0];aa=a
 for z2,nc in M:
  B2,W2,K2=y(B,W,K,s,z2);sc=-S(B2,W2,K2,1-s,e-1,-b,-aa,p+1)
  if sc>be:be=sc;bm=z2
  if sc>aa:aa=sc
  if aa>=b:break
 x=2 if be<=a else 1 if be>=b else 0
 TT[q]=(e,x,be,bm);return be
def R(B,W,K,s,lg,md,lm):
 ND[0]=0;LM[0]=lm;be=lg[0];bs=-MA
 for e in range(1,md+1):
  try:
   cb=None;cs=-MA
   for q in lg:
    B2,W2,K2=y(B,W,K,s,q);sc=-S(B2,W2,K2,1-s,e-1,-MA,MA,1)
    if sc>cs:cs=sc;cb=q
   be,bs=cb,cs
  except ValueError:break
 return be,bs
def z(t):
 a,b,d=t.split();B=W=K=0
 for i,ch in enumerate(a):
  if ch in 'bB':B|=1<<i
  if ch in 'wW':W|=1<<i
  if ch in 'BW':K|=1<<i
 return B,W,K,0 if b=='b' else 1,int(d)
def n(q):return ''.join("abcdefgh"[fl(x)]+str(x//4+1) for x in q)
def h(m):return tuple((int(m[i+1])-1)*4+(ord(m[i])-97)//2 for i in range(0,len(m),2))
V=os.environ["MAKEFUN_ENV_URL"]
def P(a,b):
 q=u.Request(V+a,data=J.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return J.load(r),0
 except Exception:return None,0
while True:
 G,_=P("/game",{})
 if not G or G["status"]=="done":break
 while G["status"]=="your_move":
  B,W,K,s,ncp=z(G["position"]);lg=G["legal_moves"];ps=[h(m) for m in lg]
  if len(ps)==1:mv=lg[0];sc=0
  else:
   np=(B|W).bit_count();lm=3000 if ncp>=30 else(20000,30000,20000)[(np<12)+(np<20)]
   be,sc=R(B,W,K,s,ps,14,lm);mv=n(be)
   if sc<-400 and G["plies"]>10:
    G,_=P("/resign",{"game":G["game"]});break
  G2,er=P("/move",{"game":G["game"],"move":mv})
  if G2 is None:G,_=P("/resign",{"game":G["game"]});break
  G=G2
