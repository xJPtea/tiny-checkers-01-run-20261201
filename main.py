import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
SQ=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;SQ.append(F[f]+str(r+1))
D=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;d=[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=r+dr,f+df
  if 0<=x<8 and 0<=y<8:
   j=x*4+(y-x%2)//2;x2,y2=r+2*dr,f+2*df
   k=x2*4+(y2-x2%2)//2 if 0<=x2<8 and 0<=y2<8 else -1
   d.append((j,k,dr))
 D.append(d)
A=(0,3,6,10,14,19,26,0)
C=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;C.append(max(0,5-int(abs(r-3.5)+abs(f-3.5))))
class X(Exception):pass
ND=[0];BD=30000;TT={};DD=[0];KL=[[0,0] for _ in range(16)];HS={}
def bd(p):
 v={'b':1,'B':2,'w':-1,'W':-2,'.':0};return [v[c] for c in p.split()[0]]
def jp(B,s,i,p,pa,ca,o):
 a=0
 for j,k,dr in D[i]:
  if k>=0 and B[j]*s<0 and B[k]==0 and (abs(p)==2 or dr==s):
   a=1;q=B[j];B[j]=0;B[i]=0
   c=p==s and k//4==(7 if s>0 else 0)
   B[k]=2*s if c else p
   if c:o.append((pa+(k,),ca+(j,)))
   else:jp(B,s,k,p,pa+(k,),ca+(j,),o)
   B[i]=p;B[j]=q;B[k]=0
 if not a and ca:o.append((pa,ca))
def gn(B,s):
 o=[]
 for i,p in enumerate(B):
  if p*s>0:jp(B,s,i,p,(i,),(),o)
 if o:return o
 for i,p in enumerate(B):
  if p*s>0:
   for j,k,dr in D[i]:
    if B[j]==0 and (abs(p)==2 or dr==s):o.append(((i,j),()))
 return o
def do(B,m,s):
 p=B[m[0][0]];B[m[0][0]]=0;cs=[B[c] for c in m[1]]
 for c in m[1]:B[c]=0
 e=m[0][-1];B[e]=2*s if p==s and e//4==(7 if s>0 else 0) else p
 return p,cs
def un(B,m,s,u):
 p,cs=u;B[m[0][-1]]=0;B[m[0][0]]=p
 for c,v in zip(m[1],cs):B[c]=v
def ev(B,s,c):
 t=0;n=0;m=0
 for i,p in enumerate(B):
  if p:
   n+=1
   if p>0:m+=100 if p==1 else 130;t+=A[i//4] if p==1 else C[i]
   else:m-=100 if p==-1 else 130;t-=A[7-i//4] if p==-1 else C[i]
 e=m+t
 if n<=8:e+=e//8
 e-=e*c//40
 return e*s
def od(B,s,ms,kl=()):
 ms.sort(key=lambda m:-(sum(100 if abs(B[c])==1 else 300 for c in m[1])+(500 if B[m[0][0]]==s and m[0][-1]//4==(7 if s>0 else 0) else 0)+(400 if m[0][0]*32+m[0][-1] in kl else 0)+min(HS.get(m[0][0]*32+m[0][-1],0),200)))
def qs(B,s,a,b,c):
 ND[0]+=1
 if ND[0]>BD:raise X
 ms=gn(B,s)
 if not ms:return-9999
 st=ev(B,s,c)
 if st>=b:return b
 if st>a:a=st
 if not ms[0][1]:return a
 od(B,s,ms)
 for m in ms:
  u=do(B,m,s);v=-qs(B,-s,-b,-a,0 if m[1] else c+1);un(B,m,s,u)
  if v>=b:return b
  if v>a:a=v
 return a
def sr(B,s,d,a,b,pl,c):
 ND[0]+=1
 if ND[0]>BD:raise X
 if d<=0:return qs(B,s,a,b,c)
 k=(tuple(B),s,d,c);e=TT.get(k)
 if e:
  f,v,mv=e
  if f==0:return v
  if f==1 and v>=b:return v
  if f==2 and v<=a:return v
 ms=gn(B,s)
 if not ms:return-9999+pl
 od(B,s,ms,(KL[pl][0],KL[pl][1]))
 if e and e[2] in ms:ms.remove(e[2]);ms.insert(0,e[2])
 be=-10**9;bm=ms[0];ao=a
 for m in ms:
  u=do(B,m,s);v=-sr(B,-s,d-1,-b,-a,pl+1,0 if m[1] else c+1);un(B,m,s,u)
  if v>be:be=v;bm=m
  if v>a:a=v
  if a>=b:
   if not m[1]:
    x=m[0][0]*32+m[0][-1]
    KL[pl][1]=KL[pl][0];KL[pl][0]=x;HS[x]=min(HS.get(x,0)+(1<<d),500)
   break
 TT[k]=(1 if be>=b else 2 if be<=ao else 0,be,bm)
 return be
def rt(B,s,d,c):
 a=-10**9;bv=-10**9;bm=None;ms=gn(B,s);od(B,s,ms,(KL[1][0],KL[1][1]))
 for m in ms:
  u=do(B,m,s);v=-sr(B,-s,d-1,-10**9,-a,1,c);un(B,m,s,u)
  if v>bv:bv=v;bm=m
  if v>a:a=v
 return bv,bm
def ch(B,s,lg,c=0):
 ms=gn(B,s)
 if not ms:return lg[0]
 if len(ms)==1:return "".join(SQ[i] for i in ms[0][0])
 ND[0]=0
 if len(TT)>300000:TT.clear()
 be=ms[0]
 for d in range(1,11):
  try:
   v,bm=rt(B,s,d,c);be=bm;DD[0]=d
  except X:break
 return "".join(SQ[i] for i in be[0])
def post(p,b):
 for t in range(3):
  try:
   q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
   with urllib.request.urlopen(q) as r:return json.load(r)
  except Exception:
   if t==2:raise
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   p=g["position"].split();B=bd(g["position"]);s=1 if p[1]=="b" else -1
   lg=g["legal_moves"];mv=ch(B,s,lg,int(p[2]))
   if mv not in lg:mv=lg[0]
   g=post("/move",{"game":g["game"],"move":mv})
