import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
SQ=[F[(i%4)*2+(i//4&1)]+str(i//4+1) for i in range(32)]
def X(r,f): return r*4+(f-(r&1))//2
DR=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);d=[]
 for a,b in ((1,-1),(1,1),(-1,-1),(-1,1)):
  r2=r+a;f2=f+b;r3=r+2*a;f3=f+2*b
  if 0<=r2<8 and 0<=f2<8:d.append((X(r2,f2),X(r3,f3) if 0<=r3<8 and 0<=f3<8 else -1,a))
 DR.append(d)
PM=[0]*32
for i in range(32):
 r=i//4;PM[i]=r*6+(6 if r==0 else 0)
V=[0,100,300,100,300]
TT={};K={};H=[0]*1024
N=[0];B=40000;INF=10**9
class AB(Exception):pass
def df(b,cur,p,path,caps,out,s):
 fwd=1 if s==0 else -1;king=p%2==0;found=False
 for a,l,d in DR[cur]:
  if not king and d!=fwd: continue
  q=b[a]
  if l>=0 and q and (q-1)//2!=s and b[l]==0:
   b[a]=0;b[cur]=0;b[l]=p;r=l//4
   if not king and ((s==0 and r==7) or (s==1 and r==0)):out.append((tuple(path+[l]),tuple(caps+[(a,q)])))
   else:df(b,l,p,path+[l],caps+[(a,q)],out,s)
   b[a]=q;b[cur]=p;b[l]=0;found=True
 if not found and len(path)>1:out.append((tuple(path),tuple(caps)))
def gn(b,s):
 caps=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:df(b,i,p,[i],[],caps,s)
 if caps:return caps
 mv=[];fwd=1 if s==0 else -1
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   king=p%2==0
   for a,l,d in DR[i]:
    if (king or d==fwd) and b[a]==0:mv.append(((i,a),()))
 return mv
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i];n+=1
  elif p==2:s+=300;n+=1
  elif p==3:s-=100+PM[31-i];n+=1
  elif p==4:s-=300;n+=1
 return s+s*(24-n)//32
def ap(m,b):
 pth,cap=m;nb=b[:];pc=nb[pth[0]];nb[pth[0]]=0
 for q,v in cap:nb[q]=0
 r=pth[-1]//4
 if pc%2==1 and ((pc==1 and r==7) or (pc==3 and r==0)):pc+=1
 nb[pth[-1]]=pc;return nb
def od(ms,tm,ply):
 kl=K.get(ply,())
 def k(m):
  p,c=m
  if m==tm:return (-1,0,0)
  if c:
   v=0
   for _,q in c:v+=V[q]
   return (0,-v,-len(p))
  if m in kl:return (1,0,0)
  return (2,0,-H[p[0]*32+p[1]])
 return sorted(ms,key=k)
def q(b,al,be,s,ply):
 N[0]+=1
 if N[0]>B:raise AB
 st=ev(b);st=st if s==0 else -st;st+=5
 if st>=be:return be
 if st>al:al=st
 caps=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:df(b,i,p,[i],[],caps,s)
 if not caps or ply>40:return al
 for m in od(caps,None,ply):
  v=-q(ap(m,b),-be,-al,1-s,ply+1)
  if v>=be:return be
  if v>al:al=v
 return al
def sc(b,d,al,be,s,ply):
 N[0]+=1
 if N[0]>B:raise AB
 key=(bytes(b),s);e=TT.get(key);tm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
  tm=e[3]
 if d<=0:return q(b,al,be,s,ply)
 ms=gn(b,s)
 if not ms:
  if len(TT)<400000:TT[key]=(d,-99999+ply,0,None)
  return -99999+ply
 ms=od(ms,tm,ply);best=-INF;bm=None;ao=al
 for m in ms:
  v=-sc(ap(m,b),d-1,-be,-al,1-s,ply+1)
  if v>best:best=v;bm=m
  if v>al:al=v
  if al>=be:
   if not m[1]:
    kl=K.setdefault(ply,[])
    if m not in kl:kl.insert(0,m);del kl[2:]
    H[m[0][0]*32+m[0][1]]+=d*d
   break
 if len(TT)<400000:
  fl=0
  if best<=ao:fl=2
  elif best>=be:fl=1
  TT[key]=(d,best,fl,bm)
 return best
def ch(b,s):
 ms=gn(b,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 ms=od(ms,None,0);best=ms[0];N[0]=0
 for d in range(1,65):
  try:
   sc(b,d,-INF,INF,s,0)
   e=TT.get((bytes(b),s))
   if e and e[3]:
    best=e[3]
    if abs(e[1])>90000:break
  except AB:break
 return best
def pt(p,body):
 req=u.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(req) as r:return json.load(r)
 except e.HTTPError as x:sys.exit(f"{p}: HTTP {x.code}")
def main():
 while True:
  g=pt("/game",{})
  if g["status"]=="done":break
  TT.clear();K.clear();H[:]=[0]*1024
  while g["status"]=="your_move":
   t=g["position"].split();b=[]
   for ch2 in t[0]:b.append(0 if ch2=='.' else 1 if ch2=='b' else 2 if ch2=='B' else 3 if ch2=='w' else 4)
   s=0 if t[1]=='b' else 1;legal=g["legal_moves"];m=ch(b,s)
   ms="".join(SQ[i] for i in m[0]) if m else legal[0]
   if ms not in legal:ms=legal[0]
   g=pt("/move",{"game":g["game"],"move":ms})
if __name__=="__main__":main()
