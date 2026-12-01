import json,os,random,urllib.request as H
U=os.environ["MAKEFUN_ENV_URL"]
A=[[]for _ in range(32)];B=[[]for _ in range(32)]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:
   t=x*4+(y>>1);A[s].append(t);v=r+2*a;w=f+2*b
   if 0<=v<8 and 0<=w<8:B[s].append((t,v*4+(w>>1)))
G=random.Random(1)
Z=[[G.getrandbits(64)for _ in range(32)]for _ in range(4)];z=G.getrandbits(64)
PA=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1];PK=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
V=[[100+PA[s],130+PK[s],-100-PA[31-s],-130-PK[31-s]]for s in range(32)]
I=[3,2,0,0,1];W=[-130,-100,0,100,130];M=0;C=0
def j(b,s,p,d):
 o=[]
 for m,l in B[s]:
  q=b[m]
  if q*d<0 and b[l]==0 and(p*p==4 or(d>0)==(l>s)):
   b[s]=0;b[m]=0;b[l]=p
   if(p==1 and l>27)or(p==-1 and l<4):o.append(((s,l),(m,)))
   else:o+=[((s,)+a,(m,)+c)for a,c in j(b,l,p,d)]or[((s,l),(m,))]
   b[s]=p;b[m]=q;b[l]=0
 return o
def g(b,d):
 c=[]
 for s,p in enumerate(b):
  if p*d>0:c+=j(b,s,p,d)
 if c:return c
 m=[]
 for s,p in enumerate(b):
  if p*d>0:
   for t in A[s]:
    if b[t]==0 and(p*p==4 or(d>0)==(t>s)):m.append(((s,t),()))
 return m
def m(b,h,E,pa,ca):
 global M,C
 s=pa[0];p=b[s];e=pa[-1];h^=Z[I[p+2]][s];E-=V[s][I[p+2]];b[s]=0;M-=W[p+2];cv=[]
 for x in ca:
  q=b[x];cv.append(q);h^=Z[I[q+2]][x];E-=V[x][I[q+2]];b[x]=0;M-=W[q+2]
 np=p*2 if((p==1 and e>27)or(p==-1 and e<4))else p;b[e]=np;h^=Z[I[np+2]][e];E+=V[e][I[np+2]];M+=W[np+2];C-=len(ca)
 return h^z,E,(p,np,tuple(cv))
def u(b,pa,ca,info):
 global M,C
 p,np,cv=info;s=pa[0];e=pa[-1];b[e]=0;M-=W[np+2]
 for x,q in zip(ca,cv):b[x]=q;M+=W[q+2]
 b[s]=p;M+=W[p+2];C+=len(ca)
N=0;L=20000;Y={};K=[[None,None]for _ in range(256)]
class X(Exception):pass
def e(E):return E+M*(24-C)//96
def s(b,h,E,d,dep,al,be,pl,nc,ply):
 global N
 N+=1
 if N&511==0 and N>L:raise X
 if nc>=40:return 0
 t=Y.get((h,nc));mv=None
 if t:
  if t[0]>=dep:
   if t[1]==0:return t[2]
   if t[1]==1 and t[2]>=be:return t[2]
   if t[1]==-1 and t[2]<=al:return t[2]
  mv=t[3]
 ms=g(b,d)
 if not ms:return -9999+ply
 if dep<=0 and not ms[0][1]:
  st=e(E)*d
  if st>=be:return be
  if st>al:al=st
  return al
 a0=al;best=-10**9;bm=None
 def k(mc):
  pa,ca=mc;v=0
  if mc==mv:v+=10**7
  if ca:v+=10000+len(ca)*1000+sum(abs(W[b[x]+2])for x in ca)
  elif mc==K[ply][0] or mc==K[ply][1]:v+=5000
  return v
 ms.sort(key=k,reverse=True)
 for i,(pa,ca) in enumerate(ms):
  h2,E2,info=m(b,h,E,pa,ca);nn=0 if ca else nc+1
  if i==0:v=-s(b,h2,E2,-d,dep-1,-be,-al,pl+1,nn,ply+1)
  else:
   v=-s(b,h2,E2,-d,dep-1,-al-1,-al,pl+1,nn,ply+1)
   if al<v<be:v=-s(b,h2,E2,-d,dep-1,-be,-al,pl+1,nn,ply+1)
  u(b,pa,ca,info)
  if v>best:best=v;bm=(pa,ca)
  if v>al:al=v
  if al>=be:break
 fl=-1 if best<=a0 else 1 if best>=be else 0
 Y[(h,nc)]=(dep,fl,best,bm)
 if fl==1 and bm and not bm[1]:
  kk=K[ply]
  if bm!=kk[0]:kk[1]=kk[0];kk[0]=bm
 return best
def c(b,h,E,d,pl,nc):
 global N,L
 ms=g(b,d)
 if len(ms)==1:return ms[0]
 L=15000 if pl<120 else 12000 if pl<200 else 8000;N=0;best=ms[0]
 for dep in range(1,64):
  try:s(b,h,E,d,dep,-10**9,10**9,pl,nc,0)
  except X:break
  t=Y.get((h,nc))
  if t:best=t[3]
 return best
F="abcdefgh"
def n(s):return F[(s&3)*2+((s>>2)&1)]+str((s>>2)+1)
def w(mv):return "".join(n(s) for s in mv[0])
def p(g):
 t=g["position"].split();mp={".":0,"b":1,"B":2,"w":-1,"W":-2};b=[mp[ch] for ch in t[0]]
 return b,1 if t[1]=="b" else -1,int(t[2]),g["plies"]
def o(p,y):
 try:
  q=H.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
  with H.urlopen(q) as r:return json.load(r)
 except Exception:return {}
def Q():
 global M,C
 while 1:
  g=o("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   b,d,nc,pl=p(g);h=E=M=C=0
   for i,pp in enumerate(b):
    if pp:h^=Z[I[pp+2]][i];E+=V[i][I[pp+2]];M+=W[pp+2];C+=1
   if d<0:h^=z
   mv=c(b,h,E,d,pl,nc);g2=o("/move",{"game":g["game"],"move":w(mv)})
   if g2.get("status") in("your_move","over"):g=g2
   else:g=o("/game",{})
if __name__=="__main__":Q()
