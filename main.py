import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
SQ=[F[(i%4)*2+(i//4&1)]+str(i//4+1) for i in range(32)]
N=[[] for _ in range(32)]
J=[[] for _ in range(32)]
D={}
for i in range(32):
 r=i//4;c=(i%4)*2+(r&1)
 for dr in(-1,1):
  for dc in(-1,1):
   r2=r+dr;c2=c+dc
   if 0<=r2<8 and 0<=c2<8:
    j=r2*4+(c2-(r2&1))//2;N[i].append((j,dr))
    r3=r+2*dr;c3=c+2*dc
    if 0<=r3<8 and 0<=c3<8:
     k=r3*4+(c3-(r3&1))//2;J[i].append((j,k,dr));D[i*32+k]=j
P=[0]*32;K=[0]*32
for i in range(32):
 r=i//4;c=(i%4)*2+(r&1);P[i]=r*8+(4 if 2<=c<=5 else 0)+(6 if r==0 else 0);K[i]=6 if 2<=c<=5 and 2<=r<=5 else 0
MP={46:0,98:1,66:2,119:3,87:4}
def E(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+P[i]
  elif p==2:s+=300+K[i]
  elif p==3:s-=100+P[31-i]
  elif p==4:s-=300+K[31-i]
 return s
def cp(b,i,pa,w):
 r=[];p=b[i]
 for m,j,d in J[i]:
  if b[m] and ((b[m]<3)!=(w>0)) and not b[j] and (p%2==0 or (d>0)==(w>0)):
   q=bytearray(b);q[j]=p;q[i]=0;q[m]=0;np=pa+(j,)
   if (p==1 and j>27) or (p==3 and j<4):r.append(np)
   else:
    s=cp(bytes(q),j,np,w);r.extend(s if s else [np])
 return r
def gn(b,w):
 c=[]
 for i,p in enumerate(b):
  if p and (p<3)==(w>0):c+=cp(b,i,(i,),w)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p and (p<3)==(w>0):
   for j,d in N[i]:
    if not b[j] and (p%2==0 or (d>0)==(w>0)):o.append((i,j))
 return o
def ap(b,pa):
 q=bytearray(b);p=q[pa[0]];q[pa[0]]=0
 for a,z in zip(pa,pa[1:]):
  if abs(z//4-a//4)==2:q[D[a*32+z]]=0
 if p==1 and pa[-1]>27:p=2
 if p==3 and pa[-1]<4:p=4
 q[pa[-1]]=p;return bytes(q)
def OK(b,m):
 v=0
 for a,z in zip(m,m[1:]):
  if abs(z//4-a//4)==2:v+=300 if b[D[a*32+z]]%2==0 else 100
 p=b[m[0]];a=m[0];z=m[-1]
 if p==1:v+=P[z]-P[a]+(150 if z>27 else 0)
 elif p==3:v+=P[31-z]-P[31-a]+(150 if z<4 else 0)
 else:v+=K[z]-K[a]
 return v
TT={};ND=[0];CAP=55000
class X(Exception):pass
def Q(b,w,a,be,pl):
 ND[0]+=1
 if ND[0]>CAP:raise X
 s=E(b)*w+4
 if pl>20 or s>=be:return be if s>=be else s
 if s>a:a=s
 ms=gn(b,w)
 if not ms:return -10000+pl
 if abs(ms[0][1]//4-ms[0][0]//4)!=2:return a
 ms.sort(key=lambda m:-OK(b,m))
 for m in ms:
  v=-Q(ap(b,m),-w,-be,-a,pl+1)
  if v>a:a=v
  if a>=be:break
 return a
def S(b,w,d,a,be,pl):
 ND[0]+=1
 if ND[0]>CAP:raise X
 if d<=0:return Q(b,w,a,be,pl)
 k=(b,d);e=TT.get(k)
 if e:
  dd,v,f=e
  if dd>=d:
   if f==0:return v
   if f==1:a=max(a,v)
   else:be=min(be,v)
   if a>=be:return v
 ms=gn(b,w)
 if not ms:return -10000+pl
 a0=a;bv=-99999;ms.sort(key=lambda m:-OK(b,m))
 for j,m in enumerate(ms):
  v=-S(ap(b,m),-w,d-1,-a-1,-a,pl+1) if j else -S(ap(b,m),-w,d-1,-be,-a,pl+1)
  if j and a<v<be:v=-S(ap(b,m),-w,d-1,-be,-a,pl+1)
  if v>bv:bv=v
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,bv,0 if a0<bv<be else 1 if bv>=be else 2)
 return bv
def ch(b,w):
 ms=gn(b,w)
 if len(ms)==1:return "".join(SQ[i] for i in ms[0])
 ND[0]=0;TT.clear();best=ms[0];ms.sort(key=lambda m:-OK(b,m))
 for d in(2,4,6,8,10,12):
  try:
   nb=best;vs=-99999
   for m in ms:
    v=-S(ap(b,m),-w,d-1,-99999,99999,1)
    if v>vs:vs=v;nb=m
   best=nb;ms.remove(best);ms.insert(0,best)
  except X:break
 return "".join(SQ[i] for i in best)
def post(p,y):
 r=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as s:return json.load(s)
 except urllib.error.HTTPError as e:return {"status":"err","code":e.code}
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g.get("status")=="your_move":
  pos=g["position"];lg=g["legal_moves"];w=1 if pos.split()[1]=="b" else -1
  b=bytes(MP[ord(c)] for c in pos.split()[0])
  mv=ch(b,w)
  if mv not in lg:mv=lg[0]
  g=post("/move",{"game":g["game"],"move":mv})
  if g.get("status")=="err":
   g=post("/move",{"game":g["game"],"move":lg[0]})
 print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
