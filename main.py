import json,os,urllib.request as Q,random as R
r=range
FL=[(s&3)*2|((s>>2)&1) for s in r(32)]
DR=(1,1,-1,-1);DF=(-1,1,-1,1);ST=[-1]*128;JP=[-1]*128
def q(a,b):return a*4+b//2 if 0<=a<8 and 0<=b<8 else-1
for s in r(32):
 for d in r(4):ST[s*4+d]=q((s>>2)+DR[d],FL[s]+DF[d]);JP[s*4+d]=q((s>>2)+2*DR[d],FL[s]+2*DF[d])
CR=(15<<28,15);DG=((0,1),(2,3),(0,3),(0,3))
VM=[0]*32;VK=[0]*32
for s in r(32):
 a=s>>2;b=FL[s];VM[s]=100+(0,0,2,4,7,11,16,0)[a]-(b%7==0)+(0,0,8,0,4,0,8,0)[b]*(a==0);VK[s]=130+3*(min(b,7-b)+min(a,7-a))-6
_Q=R.Random(0xC0FFEE);Z=[[_Q.getrandbits(64) for _ in r(32)] for _ in r(4)];ZS=_Q.getrandbits(64)
MA=100000;TT=[None]*262144;ND=0;AB=0;HI=[0]*1024
def ge(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W;M=[];C=[];p=us
 while p:
  b=p&-p;sq=b.bit_length()-1;p^=b;k=(K>>sq)&1;d0,d1=DG[k*2+sd];ju(sq,sq,k,d0,d1,oc^b,th,0,M,C,sd)
 if M:return M,C
 p=us
 while p:
  b=p&-p;sq=b.bit_length()-1;p^=b;k=(K>>sq)&1;d0,d1=DG[k*2+sd]
  for d in r(d0,d1+1):
   t=ST[sq*4+d]
   if t>=0 and not(oc>>t)&1:M.append(sq|t<<5|((not k and CR[sd]>>t&1)<<10));C.append(0)
 return M,C
def ju(sq,st,k,d0,d1,oc,th,ta,M,C,sd):
 a=0
 for d in r(d0,d1+1):
  l=JP[sq*4+d]
  if l<0 or(oc>>l)&1:continue
  m=ST[sq*4+d]
  if not(th>>m)&1:continue
  a=1;t=ta|(1<<m)
  if not k and CR[sd]>>l&1:M.append(st|l<<5|1024);C.append(t)
  else:ju(l,st,k,d0,d1,oc&~(1<<m),th&~(1<<m),t,M,C,sd)
 if not a and ta:M.append(st|sq<<5);C.append(ta)
def mk(B,W,K,sd,mv,cp,h):
 f=mv&31;t=(mv>>5)&31;w=(K>>f)&1;n=w or(mv>>10&1);k=K&~cp;h^=ZS^Z[sd*2+w][f]^Z[sd*2+n][t]
 k^=(1<<f)if w else 0;k|=(1<<t)if n else 0
 x=cp
 while x:
  b=x&-x;sq=b.bit_length()-1;x^=b;h^=Z[(1-sd)*2+((K>>sq)&1)][sq]
 if sd==0:return(B^(1<<f))|(1<<t),W&~cp,k,h
 return B&~cp,(W^(1<<f))|(1<<t),k,h
def nx(B,W,K,sd,qu,pl,gp,h,de,al,be):
 global ND,AB
 ND+=1
 if ND>8999:AB=1;return 0
 if qu>=40:return 0
 M,C=ge(B,W,K,sd);n=len(M)
 if n==0:return-MA+pl
 cp=C[0]!=0
 if de<0:de=0
 if de<=0 and not cp:
  a=0
  for m,sg in((B,1),(W,-1)):
   while m:
    b=m&-m;sq=b.bit_length()-1;m^=b;w=(K>>sq)&1;sq=31-sq if sg<0 else sq;a+=sg*(VK[sq]if w else VM[sq])
  s=a+int(a*(24-(B|W).bit_count())/96)+3*n
  return s if sd==0 else-s
 ky=h^qu*2654435761;sl=ky&262143;tm=-1;tc=0;e=TT[sl]
 if e and e[0]==ky:
  tm=e[4];tc=e[5]
  if e[1]>=de:
   v=e[3]
   if e[2]==1 or(e[2]==2 and v>=be)or(e[2]==3 and v<=al):return v
 o=sorted(r(n),key=lambda i:-(6000000 if M[i]==tm else 5000000+C[i].bit_count()+(M[i]>>10&1)if C[i] else HI[M[i]&1023]))
 a0=al;bs=-MA-1;bm=M[0];bc=C[0]
 for i in o:
  mv=M[i];cp=C[i];nb,nw,nk,nh=mk(B,W,K,sd,mv,cp,h)
  sc=-nx(nb,nw,nk,1-sd,0 if cp else qu+1,pl+1,gp+1,nh,de-1,-be,-al)
  if AB:return 0
  if sc>bs:bs=sc;bm=mv;bc=cp
  if sc>al:al=sc
  if al>=be:
   if cp==0:HI[mv&1023]+=de*de+1
   break
 TT[sl]=(ky,de,3 if bs<=a0 else(2 if bs>=be else 1),bs,bm,bc)
 return bs
def se(B,W,K,sd,qu,gp,le,h):
 global ND,AB
 ND=0;AB=0;o=[[*x,0]for x in le];be=o[0];d=1
 while d<=64:
  al=-MA-1
  for x in o:
   nb,nw,nk,nh=mk(B,W,K,sd,x[0],x[1],h)
   x[3]=-nx(nb,nw,nk,1-sd,0 if x[1]else qu+1,1,gp+1,nh,d-1,-MA-1,-al)
   if AB:break
   if x[3]>al:al=x[3]
  if AB:break
  o.sort(key=lambda x:-x[3]);be=o[0]
  d+=1
 return be[2]
def pp(t):
 s_,s2,qu=t.split();B=W=K=0;h=0
 for i in r(32):
  ch=s_[i]
  if ch!='.':
   h^=Z['bBwW'.index(ch)][i]
   (B:=B|1<<i)if ch in'bB'else(W:=W|1<<i)
   if ch.isupper():K|=1<<i
 if s2=='w':h^=ZS
 return B,W,K,0 if s2=='b'else 1,int(qu),h
def pm(t,B,W,K,sd):
 p=[(ord(t[i+1])-49)*4+((ord(t[i])-97)>>1)for i in r(0,len(t),2)];c=0
 for a,b in zip(p,p[1:]):
  if abs((a>>2)-(b>>2))==2:c|=1<<((((a>>2)+(b>>2))>>1)*4+((FL[a]+FL[b])>>2))
 f=p[0];to=p[-1];k=(K>>f)&1;cr=(not k)and(CR[sd]>>to&1)
 return f|to<<5|1024*cr,c,t
def main():
 U=os.getenv('MAKEFUN_ENV_URL')
 def po(p,o):
  return json.loads(Q.urlopen(U+p,json.dumps(o).encode()).read())
 while 1:
  g=po('/game',{})
  if g['status']=='done':return
  n=g['game']
  while g['status']=='your_move':
   B,W,K,sd,qu,hh=pp(g['position']);le=[pm(t,B,W,K,sd)for t in g['legal_moves']];mv=se(B,W,K,sd,qu,g['plies'],le,hh)
   g=po('/move',{'game':n,'move':mv})
main()
