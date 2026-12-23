"""Đo nhân vật chèn vào model. python clearance.py [bước khung] [đầu cuối]
Lấy điểm trên đầu, thân, tay chân rồi thử nằm trong các khối đặc của bối cảnh."""
import os,sys
os.environ['CB_DRAFT']='1'
import film,cast,sets,studio
from studio import *
who=[];stack=[0];serial=[0]
real=cast.human
def tagged(*a,**k):
 serial[0]+=1
 start={n:len(v) for n,v in batches.items()}
 r=real(*a,**k)
 role=a[1] if len(a)>1 else k.get('role','chief')
 who.append((serial[0],role,{n:(start.get(n,0),len(v)) for n,v in batches.items() if len(v)>start.get(n,0)}))
 return r
for m in (cast,sets,film):m.human=tagged
grab={}
def fake(sky):
 grab.clear();grab.update({k:np.float32(v).reshape(len(v),-1) if len(v) else None for k,v in batches.items()})
 for v in batches.values():v.clear()
 return np.zeros((8,8,3),np.uint8)
film.render=fake
g=np.random.default_rng(4).normal(size=(90,3));sphere=g/np.linalg.norm(g,axis=1)[:,None]*.9
ring=V([[.19*sin(a),y,.13*cos(a)] for y in (.03,.2,.38,.55) for a in np.linspace(0,2*pi,12,False)])
box_pts=V([[x,y,z] for x in np.linspace(-1,1,9) for y in np.linspace(-1,1,7) for z in (-1,0,1)])
def inside(kind,q):
 if kind=='b':return (np.abs(q)<1).all(-1),(1-np.abs(q)).min(-1)
 if kind in 'el':r=np.linalg.norm(q,axis=-1);return r<1,1-r
 r=np.hypot(q[...,0],q[...,2]);return (r<1)&(np.abs(q[...,1])<1),np.minimum(1-r,1-np.abs(q[...,1]))
def check(f):
 who.clear();film.draw(f);out=[]
 taken={k:np.zeros(0 if v is None else len(v),bool) for k,v in grab.items()}
 for _,_,s in who:
  for k,(a,b) in s.items():taken[k][a:b]=1
 solids=[]
 for k in 'becl':
  v=grab.get(k)
  if v is None:continue
  v=v[~taken[k]]
  m=v[:,:16].reshape(-1,4,4).transpose(0,2,1)
  size=np.linalg.norm(m[:,:3,:3],axis=1)
  keep=(size.min(1)>.012)
  if keep.any():solids.append((k,np.linalg.inv(m[keep]),v[keep],size[keep],np.linalg.norm(size[keep],axis=1)))
 for n,role,s in who:
  pts=[]
  if 'garment' in s:
   m=grab['garment'][s['garment'][0]][:16].reshape(4,4).T
   pts+=[('than',*p) for p in ring@m[:3,:3].T+m[:3,3]]
  e=grab['e'][s['e'][0]:s['e'][1]]
  big=[r[:16].reshape(4,4).T for r in e if abs(r[16]-rgb('fff9ed')[0])<.01 and abs(r[18]-rgb('fff9ed')[2])<.01]
  for m in big:pts+=[('dau',*p) for p in sphere@m[:3,:3].T+m[:3,3]]
  l=grab['limb'][s['limb'][0]:s['limb'][1]]
  for i,r in enumerate(l):
   a,b,c=r[0:3],r[4:7],r[8:11]
   tag='chan' if i<2 else 'tay'
   # Bỏ hai đầu: bàn chân chạm đất, bàn tay chạm đạo cụ.
   for t in np.linspace(.15,.8,8):
    q=(1-t)**2*a+2*t*(1-t)*b+t*t*c if t else a
    pts.append((tag,*q))
  P=V([p[1:] for p in pts]);T=np.array([p[0] for p in pts])
  H=np.c_[P,np.ones(len(P))]
  mid=P.mean(0);far=np.linalg.norm(P-mid,axis=1).max()
  for k,inv,v,size,reach in solids:
   near=np.linalg.norm(v[:,12:15]-mid,axis=1)<far+reach
   if not near.any():continue
   inv,v,size=inv[near],v[near],size[near]
   q=np.einsum('nij,pj->npi',inv,H)[...,:3]
   hit,depth=inside(k,q)
   d=np.where(hit,depth*size.min(1)[:,None],0)
   for i in np.where(d.max(1)>.018)[0]:
    for tag in sorted(set(T[d[i]>.018])):
     col=''.join(f'{round(float(c)*255):02x}' for c in v[i][16:19])
     out.append((round(float(d[i][T==tag].max()),3),n-who[0][0],role,tag,k,col,np.round(v[i][12:15],2).tolist()))
 # Đầu và thân của hai người chồng nhau, vali xách tay chạm khối đặc.
 parts=[]
 for n,role,s in who:
  e=grab['e'][s['e'][0]:s['e'][1]]
  hs=[r[:16].reshape(4,4).T for r in e if abs(r[16]-rgb('fff9ed')[0])<.01 and abs(r[18]-rgb('fff9ed')[2])<.01][:1]
  gm=grab['garment'][s['garment'][0]][:16].reshape(4,4).T
  body=gm@M(0,.3,0)@np.diag([.21,.33,.15,1])
  parts.append((n,role,[('dau',m) for m in hs]+[('than',body)]))
  if 'b' in s:
   for r in grab['b'][s['b'][0]:s['b'][1]]:
    if np.abs(r[16:19]-rgb('804126')).max()<.01:
     m=r[:16].reshape(4,4).T
     P=box_pts@m[:3,:3].T+m[:3,3]
     for k,inv,v,size,reach in solids:
      hit,depth=inside(k,np.einsum('nij,pj->npi',inv,np.c_[P,np.ones(len(P))])[...,:3])
      d=np.where(hit,depth*size.min(1)[:,None],0).max(1)
      for i in np.where(d>.01)[0]:out.append((round(float(d[i]),3),n-who[0][0],role,'vali',k,''.join(f'{round(float(c)*255):02x}' for c in v[i][16:19]),np.round(v[i][12:15],2).tolist()))
 for i,(n,ra,A) in enumerate(parts):
  for n2,rb,B in parts[i+1:]:
   if np.linalg.norm(A[0][1][:3,3]-B[0][1][:3,3])>1:continue
   for ta,a in A:
    for tb,b in B:
     q=np.c_[sphere/.9,np.ones(90)]@(np.linalg.inv(b)@a).T
     d=(1-np.linalg.norm(q[:,:3],axis=1)).max()*np.linalg.norm(b[:3,:3],axis=0).min()
     if d>.03:out.append((round(float(d),3),n-who[0][0],ra,ta,rb,tb,n2-who[0][0]))
 return sorted(out,key=lambda x:-x[0])
if __name__=='__main__':
 step=int(sys.argv[1]) if len(sys.argv)>1 else 6
 a,b=map(int,sys.argv[2:4]) if len(sys.argv)>3 else (0,2160)
 worst={}
 for f in range(a,b,step):
  if film.moment(f)[0] in ('15','72','73'):continue
  for d,n,role,tag,k,col,at in check(f):
   # Kíp xe đứng trong khoang: phần dưới miệng cửa bị vỏ xe che là đúng.
   if role=='crew' and col in ('697441','414d35','4e5934'):continue
   key=(film.moment(f)[0],role,tag,k,col)
   w=worst.setdefault(key,[0,0,None,0]);w[3]+=1
   if d>w[0]:w[:3]=[d,f,(n,at)]
 for key,w in sorted(worst.items(),key=lambda x:(x[0][0],-x[1][0])):print(*key,'sau',w[0],'f',w[1],w[2],'x',w[3])
 print('Tong',len(worst))
