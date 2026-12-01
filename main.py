import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
N=[[]for _ in range(32)];J=[[]for _ in range(32)];D={}
for i in range(32):
 r=i//4;c=(i%4)*2+(r&1)
 for a in(-1,1):
  for b in(-1,1):
   r2=r+a;c2=c+b
   if 0<=r2<8 and 0<=c2<8:
    k=r2*4+(c2-(r2&1))//2;N[i].append((k,a))
    r3=r+2*a;c3=c+2*b
    if 0<=r3<8 and 0<=c3<8:
     l=r3*4+(c3-(r3&1))//2;J[i].append((k,l,a));D[i*32+l]=k
P=[ord(c)-49 for c in"09591110266358847;;8<??;@AAA1110"]
K=[ord(c)-54 for c in"06936<936<?9<B?99?B<9?<639<63960"]
V=[0]*160;M=[0,100,130,-100,-130]
for i in range(32):
 V[32+i]=100+P[i];V[64+i]=130+K[i];V[96+i]=-100-P[31-i];V[128+i]=-130-K[31-i]
B=bytearray(32);S=1;E=T=O=Z=L=0;H=[];Y={};F=[0]
def n(i):
 return"abcdefgh"[(i%4)*2+(i//4&1)]+str(i//4+1)
def y(a,b):
 t=a*b;return t//96 if t>=0 else -((-t)//96)
def j(i,p,o):
 k=B[i];f=0
 for m,l,a in J[i]:
  if B[m] and((B[m]<3)!=(S>0))and not B[l]and(k%2==0 or(a>0)==(S>0)):
   f=1;c=B[m];B[m]=0;B[i]=0;B[l]=k
   if(k==1 and l>27)or(k==3 and l<4):o.append(p+(l,))
   else:j(l,p+(l,),o)
   B[l]=0;B[i]=k;B[m]=c
 if not f and len(p)>1:o.append(p)
def G():
 c=[];o=[]
 for i,k in enumerate(B):
  if k and(k<3)==(S>0):
   j(i,(i,),c)
   for t,a in N[i]:
    if not B[t]and(k%2==0 or(a>0)==(S>0)):o.append((i,t))
 return c,o
def o(m):
 a=m[0];z=m[-1];k=B[a];d=-V[k*32+a];e=-M[k];n=0
 for s,t in zip(m,m[1:]):
  if abs(t//4-s//4)==2:
   h=D[s*32+t];d-=V[B[h]*32+h];e-=M[B[h]];n+=1
 c=2 if(k==1 and z>27)else 4 if(k==3 and z<4)else k
 d+=V[c*32+z];e+=M[c]
 return((d+y(T+e,24-O+n)-y(T,24-O))*S,d,e)
def a(m,s):
 global S,E,T,O,Z
 x=m[0];z=m[-1];k=B[x];w=[]
 B[x]=0
 for t,u in zip(m,m[1:]):
  if abs(u//4-t//4)==2:
   h=D[t*32+u];w.append((h,B[h]));B[h]=0
 c=2 if(k==1 and z>27)else 4 if(k==3 and z<4)else k
 B[z]=c
 H.append((x,z,k,w,E,T,O,Z,S))
 E+=s[1];T+=s[2];O-=len(w);Z=0 if w else Z+1;S=-S
def r():
 global S,E,T,O,Z
 x,z,k,w,e,t,o,q,s=H.pop()
 B[z]=0;B[x]=k
 for h,v in w:B[h]=v
 E,T,O,Z,S=e,t,o,q,s
class X(Exception):pass
def q(v,l,h,p):
 F[0]+=1
 if F[0]>55000:raise X
 s=v+4
 if s>=h:return h
 if p>20:return s
 if s>l:l=s
 c,e=G()
 if not c:return l if e else -10000+p
 for s2,t in sorted(((o(t),t)for t in c),reverse=True):
  a(t,s2);w=-q(-(v+s2[0]),-h,-l,p+1);r()
  if w>l:l=w
  if l>=h:break
 return l
def w(ms,p,t):
 n=[]
 for m in ms:
  s=o(m);u=s[0]
  if m==t:u+=100000
  n.append((u,s,m))
 n.sort(reverse=True)
 return n
def f(d,l,h,p,v):
 F[0]+=1
 if F[0]>55000:raise X
 if Z>=40 or L+p>=400:return 0
 if d<=0:return q(v,l,h,p)
 k=(bytes(B),d,Z);e=Y.get(k);t=e[3]if e else None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:l=max(l,e[1])
  else:h=min(h,e[1])
  if l>=h:return e[1]
 c,b=G()
 m=c or b
 if not m:return -10000+p
 m=w(m,p,t)
 l0=l;b2=-10001;t=m[0][2]
 for n,(s2,s,t2) in enumerate(m):
  a(t2,s);v2=-(v+s[0])
  if n:
   w2=-f(d-1,-l-1,-l,p+1,v2)
   if l<w2<h:w2=-f(d-1,-h,-l,p+1,v2)
  else:w2=-f(d-1,-h,-l,p+1,v2)
  r()
  if w2>b2:b2=w2;t=t2
  if w2>l:l=w2
  if l>=h:break
 Y[k]=(d,b2,0 if l0<b2<h else 1 if b2>=h else 2,t)
 return b2
def d():
 c,h=G()
 m=c or h
 if len(m)==1:return"".join(map(n,m[0]))
 F[0]=0;Y.clear()
 v=(E+y(T,24-O))*S
 b=m[0];m.sort(key=lambda t:-o(t)[0])
 for k in(2,4,6,8,10,12):
  try:
   e=b;u=-10001
   for t in m:
    s=o(t);a(t,s);w2=-f(k-1,-99999,99999,1,-(v+s[0]));r()
    if w2>u:u=w2;e=t
   b=e;m.remove(b);m.insert(0,b)
  except X:break
 return"".join(map(n,b))
def v(s,p=0):
 global S,E,T,O,Z,L,H
 q,z,o=s.split()
 S=1 if z=="b" else -1;Z=int(o);L=p;H=[]
 for i in range(32):B[i]=0
 E=T=O=0
 for i,c in enumerate(q):
  if c==".":continue
  k="bBwW".index(c)+1
  B[i]=k;E+=V[k*32+i];T+=M[k];O+=1
 return d()
def p(s,y):
 try:
  with urllib.request.urlopen(U+s,json.dumps(y).encode())as t:return json.load(t)
 except:return{"status":"error"}
while True:
 g=p("/game",{})
 if g["status"]=="done":break
 while g.get("status")=="your_move":
  l=g["legal_moves"];m=v(g["position"],g["plies"])
  if m not in l:m=l[0]
  g=p("/move",{"game":g["game"],"move":m})
  if g.get("status")=="error":g=p("/move",{"game":g["game"],"move":l[0]})
