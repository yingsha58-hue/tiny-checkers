import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
ST=[-1]*128;JU=[-1]*128
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d in range(4):
  dr=(1,1,-1,-1)[d];df=(-1,1,-1,1)[d];r1=r+dr;f1=f+df
  if 0<=r1<8 and 0<=f1<8:ST[s*4+d]=r1*4+f1//2
  r2=r+2*dr;f2=f+2*df
  if 0<=r2<8 and 0<=f2<8:JU[s*4+d]=r2*4+f2//2
def ix(n):
 r=int(n[1])-1;f=ord(n[0])-97;return r*4+(f-(r&1))//2
def nm(s):return F[(s%4)*2+(s//4)%2]+str(s//4+1)
ADV=(0,2,5,9,14,20,27,0)
PM=[];PK=[]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 v=ADV[r]+(4 if 2<=r<=5 and 2<=f<=5 else 0)+(6 if r==0 else 0)-(2 if f in(0,7) else 0)
 PM.append(v);PK.append(2*(min(f,7-f)+min(r,7-r))-2)
PM=tuple(PM);PK=tuple(PK)
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(p+": HTTP "+str(e.code))
def gen(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W;mv=[]
 def jp(s0,s,kg,oc,th,tk):
  a=0
  for d in range(4) if kg else (range(2) if sd==0 else range(2,4)):
   l=JU[s*4+d]
   if l<0 or oc>>l&1:continue
   m=ST[s*4+d]
   if not th>>m&1:continue
   a=1;t=tk|1<<m
   if not kg and (l>=28 if sd==0 else l<4):mv.append((s0|l<<5|1024,t))
   else:jp(s0,l,kg,oc&~(1<<m),th&~(1<<m),t)
  if not a and tk:mv.append((s0|s<<5,tk))
 u=us
 while u:
  b=u&-u;s=b.bit_length()-1;u^=b;jp(s,s,K>>s&1,oc&~(1<<s),th,0)
 if mv:return mv
 u=us
 while u:
  b=u&-u;s=b.bit_length()-1;u^=b;kg=K>>s&1
  for d in range(4) if kg else (range(2) if sd==0 else range(2,4)):
   t=ST[s*4+d]
   if t>=0 and not oc>>t&1:mv.append((s|t<<5|(1024 if not kg and (t>=28 if sd==0 else t<4) else 0),0))
 return mv
def ev(B,W,K,sd):
 mt=0;ps=0;n=0;m=B
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;n+=1
  if K>>s&1:mt+=130;ps+=PK[s]
  else:mt+=100;ps+=PM[s]
 m=W
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;n+=1
  if K>>s&1:mt-=130;ps-=PK[31-s]
  else:mt-=100;ps-=PM[31-s]
 sc=mt+ps+mt*(24-n)//96
 return sc if sd==0 else -sc
MATE=100000;N=[0];AB=[0];LIM=[10**9];TT={}
HIS=[0]*2048;KIL=[0]*256
def neg(B,W,K,sd,q,d,a,b,pl,gp):
 N[0]+=1
 if N[0]>=LIM[0]:AB[0]=1;return 0
 if q>=40:return 0
 mv=gen(B,W,K,sd)
 if not mv:return -MATE+pl
 if gp>=400:return 0
 cap=mv[0][1]!=0
 if pl>=128 or d<=0 and not cap:return ev(B,W,K,sd)
 if d<0:d=0
 key=(B,W,K,sd,q);e=TT.get(key);tm=-1;tc=0
 if e and e[0]>=d:
  s=e[1];fl=e[2];tm=e[3];tc=e[4]
  if s>MATE-128:s-=pl
  elif s<-MATE+128:s+=pl
  if fl==1 or fl==2 and s>=b or fl==3 and s<=a:return s
 ms=[]
 for m,c in mv:
  s=0
  if m==tm and c==tc:s=600000
  elif c:s=500000+c.bit_count()*20+(c&K).bit_count()*10+(1024 if m&1024 else 0)
  elif m&1024:s=400000
  elif m==KIL[pl*2]:s=300000
  elif m==KIL[pl*2+1]:s=200000
  else:s=HIS[sd*1024+(m&1023)]
  ms.append((s,m,c))
 ms.sort(key=lambda x:-x[0])
 a0=a;best=-MATE-1;bm=ms[0][1];bc=ms[0][2]
 for _,m,c in ms:
  f=m&31;t=m>>5&31;cr=m&1024;wk=K>>f&1
  if sd==0:nB=(B^1<<f)|1<<t;nW=W&~c
  else:nW=(W^1<<f)|1<<t;nB=B&~c
  nK=K&~c
  if wk:nK^=(1<<f)|(1<<t)
  elif cr:nK|=1<<t
  sc=-neg(nB,nW,nK,sd^1,0 if c else q+1,d-1,-b,-a,pl+1,gp+1)
  if AB[0]:return 0
  if sc>best:best=sc;bm=m;bc=c
  if sc>a:a=sc
  if a>=b:
   if not c and not cr:
    if KIL[pl*2]!=m:KIL[pl*2+1]=KIL[pl*2];KIL[pl*2]=m
    HIS[sd*1024+(m&1023)]+=d*d+1
   break
 s=best+pl if best>MATE-128 else best-pl if best<-MATE+128 else best
 TT[key]=(d,s,1 if best<=a0 else 2 if best>=b else 3,bm,bc)
 return best
BUD=15000
def root(B,W,K,sd,q,gp,legal):
 if len(legal)==1:return legal[0]
 TT.clear();N[0]=0;AB[0]=0
 order=legal[:];best=order[0]
 for d in range(1,13):
  LIM[0]=10**9 if d==1 else BUD
  a=-MATE-1;sc=[0]*len(order)
  for i,(m,c) in enumerate(order):
   f=m&31;t=m>>5&31;cr=m&1024;wk=K>>f&1
   if sd==0:nB=(B^1<<f)|1<<t;nW=W&~c
   else:nW=(W^1<<f)|1<<t;nB=B&~c
   nK=K&~c
   if wk:nK^=(1<<f)|(1<<t)
   elif cr:nK|=1<<t
   sc[i]=-neg(nB,nW,nK,sd^1,0 if c else q+1,d-1,-MATE-1,-a,1,gp+1)
   if AB[0]:break
   if sc[i]>a:a=sc[i]
  if AB[0]:break
  bs=max(sc)
  order=[o for _,o in sorted(zip(sc,order),key=lambda x:-x[0])]
  best=order[0]
  if bs>=MATE-128:break
 return best
def parse(pos):
 p=pos.split();B=W=K=0
 for i,ch in enumerate(p[0]):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 return B,W,K,0 if p[1]=='b' else 1,int(p[2])
def capset(sq):
 tk=0
 for a,b in zip(sq,sq[1:]):
  if abs(a//4-b//4)==2:
   r=(a//4+b//4)//2;f=((a%4)*2+(a//4)%2+(b%4)*2+(b//4)%2)//2;tk|=1<<(r*4+(f-(r&1))//2)
 return tk
def legal_moves(pos,legal):
 B,W,K,sd,q=parse(pos);out=[]
 for t in legal:
  sq=[ix(t[i:i+2]) for i in range(0,len(t),2)]
  f0=sq[0];t0=sq[-1];cr=0
  if not K>>f0&1 and (t0>=28 if sd==0 else t0<4):cr=1024
  out.append((f0|t0<<5|cr,capset(sq)))
 return B,W,K,sd,q,out
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,sd,q,legal=legal_moves(g["position"],g["legal_moves"])
  m,c=root(B,W,K,sd,q,len(g["moves"]),legal)
  mv=None
  for s in g["legal_moves"]:
   sq=[ix(s[i:i+2]) for i in range(0,len(s),2)]
   if sq[0]==(m&31) and sq[-1]==(m>>5&31) and capset(sq)==c:mv=s;break
  g=post("/move",{"game":g["game"],"move":mv})
 print("game "+str(g["game"])+": "+g["outcome"]+" by "+g["reason"],file=sys.stderr)
print("done: "+str(g.get("wins"))+" won, "+str(g.get("draws"))+" drawn, "+str(g.get("losses"))+" lost",file=sys.stderr)
