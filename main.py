import json as J,os,sys
from urllib.request import Request,urlopen
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("x")
F="abcdefgh";I=10**9;M=10**6;K=175;N=32000;A=14
NB=[];JP=[];SN=[];V=[];W=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;SN.append(F[f]+str(r+1));V.append(r*(r+1))
 W.append(3 if 2<=r<=5 and 2<=f<=5 else 0)
 nb=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b
  nb.append(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else-1)
 NB.append(tuple(nb))
for i in range(32):JP.append(tuple(NB[NB[i][k]][k] if NB[i][k]>=0 else-1 for k in range(4)))
T={};L={};H={};n=0;D={1:(0,1),-1:(2,3),2:(0,1,2,3),-2:(0,1,2,3)}
class X(Exception):pass
def C(b,s,q,p,c,o):
 e=b[q];d=D[e];f=0
 for k in d:
  m=NB[q][k];l=JP[q][k]
  if m>=0 and l>=0 and not b[l] and b[m]*s<0:
   f=1;v=b[m];b[m]=0;b[l]=e;b[q]=0
   if(e==1 and l>=28)or(e==-1 and l<4):o.append((p+(l,),c+(m,)))
   else:C(b,s,l,p+(l,),c+(m,),o)
   b[q]=e;b[l]=0;b[m]=v
 if not f and c:o.append((p,c))
def G(b,s):
 o=[]
 for q in range(32):
  if b[q]*s>0:C(b,s,q,(q,),(),o)
 if o:return o
 for q in range(32):
  e=b[q]
  if e*s>0:
   for k in D[e]:
    t=NB[q][k]
    if t>=0 and not b[t]:o.append(((q,t),()))
 return o
def Y(b,m):
 p,c=m;e=b[p[0]];o=e;v=[]
 for x in c:v.append(b[x]);b[x]=0
 b[p[0]]=0
 if e==1 and p[-1]>=28:e=2
 elif e==-1 and p[-1]<4:e=-2
 b[p[-1]]=e
 return(p,c,tuple(v),o)
def Z(b,r):
 p,c,v,o=r;b[p[-1]]=0;b[p[0]]=o
 for x,y in zip(c,v):b[x]=y
def R(b,s):
 t=0;n=0;k=0;m=0
 for i,p in enumerate(b):
  if p:
   n+=1;j=i if p>0 else 31-i;g=1 if p>0 else-1;a=abs(p)
   t+=(100+V[j] if a==1 else K+W[j])*g
   if a==2:k+=g
   c=0
   for q in D[p]:
    u=NB[i][q]
    if u>=0 and not b[u]:m+=g;c=1
   if not c:m-=8*g
 if n<16:t+=k*(16-n)*3
 return(t+m*3)*s+3
def Q(b,s,a,z,y):
 global n;n+=1
 if n>N:raise X
 t=R(b,s)
 if t>=z:return z
 if t>a:a=t
 if y>60:return a
 o=[];w=0
 for q in range(32):
  p=b[q]
  if p*s>0:
   C(b,s,q,(q,),(),o)
   if not w:
    for k in D[p]:
     u=NB[q][k]
     if u>=0 and not b[u]:w=1;break
 if not o:return-M+y if not w else a
 o.sort(key=lambda m:-len(m[1]))
 for m in o:
  r=Y(b,m)
  try:v=-Q(b,-s,-z,-a,y+1)
  finally:Z(b,r)
  if v>=z:return z
  if v>a:a=v
 return a
def S(b,s,d,a,z,y):
 global n;n+=1
 if n>N:raise X
 if d<=0:return Q(b,s,a,z,y)
 k=(tuple(b),s);e=T.get(k);t=None
 if e and e[0]>=d:
  t=e[3]
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=z:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 m=G(b,s)
 if not m:return-M+y
 def o(x):
  v=0
  if x==t:v+=100000
  if x[1]:v+=1000*len(x[1])
  w=L.get(y)
  if w and x in w:v+=500
  return-(v+H.get((s,x[0][0],x[0][-1]),0))
 m.sort(key=o)
 g=-I;f=m[0];h=a
 for x in m:
  r=Y(b,x)
  try:v=-S(b,-s,d-1,-z,-h,y+1)
  finally:Z(b,r)
  if v>g:g=v;f=x
  if v>h:h=v
  if h>=z:
   w=L.setdefault(y,[])
   if x not in w:w.insert(0,x);del w[2:]
   if not x[1]:H[(s,x[0][0],x[0][-1])]=H.get((s,x[0][0],x[0][-1]),0)+d*d
   if len(T)>300000:T.clear()
   T[k]=(d,g,1,f);return g
 if len(T)>300000:T.clear()
 T[k]=(d,g,2 if g<=a else 0,f);return g
def B(b,s):
 global n
 m=G(b,s)
 if len(m)==1:return m[0]
 c={};f=m[0];n=0
 try:
  for d in range(2,A+1):
   m.sort(key=lambda x:-c.get(x,0))
   h=-I;u=None
   for x in m:
    r=Y(b,x)
    try:v=-S(b,-s,d-1,-I,-h,1)
    finally:Z(b,r)
    c[x]=v
    if v>h:h=v;u=x
   f=u
 except X:pass
 return f
def P(p,y):
 q=Request(E+p,data=J.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q)as r:return J.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
# LOOP
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[x]for x in t[0]];s=1 if t[1]=="b" else-1
  m=B(b,s);v="".join(SN[x]for x in m[0])
  if v not in g["legal_moves"]:v=g["legal_moves"][0]
  print(v,n,file=sys.stderr)
  g=P("/move",{"game":g["game"],"move":v})
 print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
