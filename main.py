import os,json,urllib.request as U
E=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080')
def P(p,d):return json.loads(U.urlopen(U.Request(E+p,json.dumps(d).encode(),{'Content-Type':'application/json'})).read())
C=[];T=[[0]*32 for _ in range(5)];A=[[[]for _ in range(32)]for _ in range(5)];B=[[[]for _ in range(32)]for _ in range(5)]
for i in range(32):
 r=i//4;f=2*(i%4)+r%2;C.append((r,f))
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:
   n=x*4+y//2
   for p in(2,-2,a):B[p][i].append(n)
   x+=a;y+=b
   if 0<=x<8 and 0<=y<8:
    for p in(2,-2,a):A[p][i].append((n,x*4+y//2))
 c=1<r<6 and 1<f<6
 T[1][i]=100+3*r+6*(r<1)+4*c;T[2][i]=150+8*c
for i in range(32):T[-1][i]=-T[1][31-i];T[-2][i]=-T[2][31-i]
K=[[p]*32 for p in(0,1,2,-2,-1)];K[1][28:]=[2]*4;K[-1][:4]=[-2]*4
def jm(b,i,p,w,R):
 f=0
 for n,t in A[p][i]:
  if b[n]*p<0 and b[t]==0:
   c=b[:];c[n]=c[i]=0;q=K[p][t];c[t]=q;f=1
   if q!=p:R.append((w+(t,),c))
   else:jm(c,t,p,w+(t,),R)
 if not f:R.append((w,b))
def G(b,s):
 R=[]
 for i,p in enumerate(b):
  if p*s>0:
   for n,t in A[p][i]:
    if b[n]*p<0 and b[t]==0:jm(b,i,p,(i,),R);break
 if R:return R,1
 for i,p in enumerate(b):
  if p*s>0:
   for n in B[p][i]:
    if b[n]==0:c=b[:];c[i]=0;c[n]=K[p][n];R.append(((i,n),c))
 return R,0
def V(b,s):
 e=0;n=0
 for i,p in enumerate(b):
  if p:e+=T[p][i];n+=1
 e+=e*(24-n)//40
 if n<11 and abs(e)>60:
  g=1 if e>0 else -1
  for i,p in enumerate(b):
   if p==2*g:r,f=C[i];e-=g*sum(max(abs(r-C[k][0]),abs(f-C[k][1]))for k,q in enumerate(b)if q*g<0)
   if p==-2*g and i in(3,7,24,28):e-=g*9
 return e*s
class X(Exception):pass
def S(b,s,z,d,a,be,h):
 global Q
 Q+=1
 if Q>L:raise X
 if z>39:return 0
 M,c=G(b,s)
 if not M:return h-9999
 if d<1 and not c:return V(b,s)
 k=(tuple(b),s);t=H.get(k);m=None
 if t:
  if t[0]>=d:
   if t[2]==0 or t[2]>0 and t[1]>=be or t[2]<0 and t[1]<=a:return t[1]
  m=t[3]
 M.sort(key=lambda x:(x[0]==m,x[0]in Kl[h],Hi.get(x[0],0)),reverse=True)
 if len(M)==1:d+=1
 o=a;bv=-99999;bm=M[0][0]
 for w,cb in M:
  v=-S(cb,-s,0 if c else z+1,d-1,-be,-a,h+1)
  if v>bv:bv=v;bm=w
  if v>a:a=v
  if a>=be:
   if not c:
    Kl[h]=[w]+Kl[h][:1];Hi[w]=Hi.get(w,0)+d*d
   break
 H[k]=(d,bv,1 if bv>=be else -1 if bv<=o else 0,bm)
 return bv
def think(b,s,z,lim):
 global Q,L,H,Hi,Kl
 M,c=G(b,s);Q=0
 if len(M)==1:return M[0][0]
 L=lim;H={};Hi={};Kl=[[] for _ in range(200)];best=M[0][0]
 try:
  for d in range(1,64):
   a=-99999
   M.sort(key=lambda x:x[0]==best,reverse=True)
   for w,cb in M:
    v=-S(cb,-s,0 if c else z+1,d-1,-99999,-a,1)
    if v>a:a=v;best=w
   if abs(a)>9000:break
 except X:pass
 return best
def nm(i):r,f=C[i];return 'abcdefgh'[f]+str(r+1)
Z={'.':0,'b':1,'B':2,'w':-1,'W':-2}
def run():
 W=14*10**6;g=P('/game',{})
 while g.get('status')!='done':
  if g.get('status')=='your_move':
   q=g['position'].split();b=[Z[x]for x in q[0]];s=1 if q[1]=='b' else -1
   lm=g['legal_moves'];lim=max(2000,min(40000,W//(35*(g['games']-g['game']+1))))
   c=g.get('clock_left_ms',1e9)
   if c<12e4:lim=min(lim,c//60)
   try:mv=''.join(map(nm,think(b,s,int(q[2]),lim)));W-=Q
   except Exception:mv=lm[0]
   if mv not in lm:mv=lm[0]
   try:g=P('/move',{'game':g['game'],'move':mv})
   except Exception:g=P('/game',{})
  else:g=P('/game',{})
if __name__=='__main__':run()
