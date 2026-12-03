import urllib.request as u,json as j,os
U=os.environ['MAKEFUN_ENV_URL']
def P(p,o):
 q=u.Request(U+p,data=j.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return j.load(u.urlopen(q))
V=(1,2,-1,-2)
def parse(t):
 a=t.split();b=[0]*64
 for k,c in enumerate(a[0]):
  if c!='.':
   r=k//4;f=2*(k%4)+1+r%2;b[r*8+f-1]=V['bBwW'.index(c)]
 return b,1 if a[1]=='b' else -1
def nm(g):return chr(97+g%8)+str(g//8+1)
DR=((7,-1,1),(9,1,1),(-7,1,-1),(-9,-1,-1))
def cap(b,s,i,p,o):
 f=0;fl=i%8;r=i//8
 for d,fd,rd in (DR if abs(b[i])>1 else ((7*s,-s,s),(9*s,s,s))):
  m=i+d;w=i+2*d
  if 0<=fl+2*fd<8 and 0<=r+2*rd<8 and b[m]*s<0 and b[w]==0:
   f=1
   if abs(b[i])==1 and r+2*rd==(7 if s>0 else 0):o.append(tuple(p+[w]))
   else:
    n=b[:];n[w]=b[i];n[i]=0;n[m]=0;cap(n,s,w,p+[w],o)
 if not f and len(p)>1:o.append(tuple(p))
def gen(b,s):
 c=[]
 for i,x in enumerate(b):
  if x*s>0:cap(b,s,i,[i],c)
 if c:return c
 q=[]
 for i,x in enumerate(b):
  if x*s>0:
   fl=i%8;r=i//8
   for d,fd,rd in (DR if abs(x)>1 else ((7*s,-s,s),(9*s,s,s))):
    w=i+d
    if 0<=fl+fd<8 and 0<=r+rd<8 and b[w]==0:q.append((i,w))
 return q
def app(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for k in range(1,len(m)):
  if abs(m[k]-m[k-1])>9:n[(m[k-1]+m[k])//2]=0
 z=m[-1]
 if abs(p)==1 and z//8==(7 if p>0 else 0):p=2 if p>0 else -2
 n[z]=p;return n
def ev(b,s):
 t=0;n=0
 for i,x in enumerate(b):
  if x:
   n+=1;r=i//8;f=i%8
   v=100 if abs(x)==1 else 200
   if abs(x)==1:
    v+=(r if x>0 else 7-r)*6
    v+=4 if 1<f<6 else -3 if f%7==0 else 0
    if (x>0 and r==0) or (x<0 and r==7):v+=8
   else:v+=(3-abs(f-3)-abs(r-3))*2
   t+=v if x>0 else -v
 return (t+t*(24-n)//48)*s+8
T={}
N=[0]
B=16000
K=[[] for _ in range(40)]
class D(Exception):pass
def ab(b,s,d,a,e):
 N[0]+=1
 if N[0]>B:raise D
 k=(tuple(b),s);en=T.get(k)
 if en and en[0]>=d:
  q,w,f,y=en
  if f==0:return w
  if f==1 and w>=e:return w
  if f==2 and w<=a:return w
 ms=gen(b,s)
 if not ms:return -10000-d
 if d<=0:
  c=[m for m in ms if len(m)>2]
  if not c:return ev(b,s)
  z=-99999
  for m in c:
   v=-ab(app(b,m),-s,0,-e,-a)
   if v>z:z=v
   if z>=e:return z
   if z>a:a=z
  return z
 t=en[3] if en else None
 if t and t in ms:ms=[t]+[m for m in ms if m!=t]
 if len(ms[0])>2:ms.sort(key=len,reverse=True)
 else:
  for kk in K[d]:
   if kk in ms:ms.remove(kk);ms.insert(0,kk)
 z=-99999;y=None;ao=a;eo=e
 for j,m in enumerate(ms):
  if j==0:v=-ab(app(b,m),-s,d-1,-e,-a)
  else:
   v=-ab(app(b,m),-s,d-1,-a-1,-a)
   if a<v<e:v=-ab(app(b,m),-s,d-1,-e,-a)
  if v>z:z=v;y=m
  if z>=e:break
  if z>a:a=z
 T[k]=(d,z,2 if z<=ao else(1 if z>=eo else 0),y)
 if z>=eo and len(y)==2 and y not in K[d]:K[d]=[y]+K[d][:1]
 return z
def root(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 N[0]=0;best=ms[0]
 try:
  for d in range(1,30):
   a=-99999;cur=None;bs=-99999
   for m in ms:
    v=-ab(app(b,m),-s,d-1,-99999,-a)
    if v>bs:bs=v;cur=m
    if bs>a:a=bs
   best=cur;ms=[cur]+[m for m in ms if m!=cur]
 except D:pass
 return best
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  b,s=parse(g['position'])
  mv=root(b,s)
  try:g=P('/move',{'game':g['game'],'move':''.join(nm(x) for x in mv)})
  except Exception:g=P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
