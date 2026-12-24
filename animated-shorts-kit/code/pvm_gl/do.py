"""Phép đo: chân trụ trượt, máy quay giật, khung cuối, đoạn đứng hình. Không cần xuất ảnh."""
from .canh import *
import studio,cast as _cast
def _chieu(q,VP,k=1080):
 v=VP@V([*q,1.]);return V([v[0]/v[3],v[1]/v[3]*H/W])*k/2 if v[3]>.05 else None
CAU=V([[sin(a)*cos(b),sin(b),cos(a)*cos(b)] for a in np.linspace(0,2*pi,16,False) for b in np.linspace(-pi/2,pi/2,9)])
def do_canh(c):
 T=np.arange(0,c.dai+min(c.noi,6));mat=[];meo=0.;to=0.;VP=[];at=[];eye=[];goc={};bi_cat={};voi_=(0.,0,0);truot=0.;mau=0;ai=None;lat=set()
 for f in T:
  dung(c,int(f))
  for v in batches.values():v.clear()
  finish.static.clear() if hasattr(finish.static,'clear') else None
  vp=studio.VP.copy();VP.append(vp);at.append(V(finish.target,float));eye.append(V(finish.eye,float));lat|=set(_cast.DI_TRUOT)
  M_=[]
  for so,q in _cast.DAU_NGUOI:
   o,truoc=q[:3,3],q[:3,2]/np.linalg.norm(q[:3,2]);C=[_chieu(o+q[:3,:3]@(d*V([.368,.35,.288])),vp) for d in CAU]
   if any(x is None for x in C):continue
   C=V(C);a,b=np.ptp(C,axis=0);g=C.mean(0)
   if abs(g[0])>540 or abs(g[1])>960:continue
   ngoai=max(-540-C[:,0].min(),C[:,0].max()-540,0)/a+max(-960-C[:,1].min(),C[:,1].max()-960,0)/b
   if a>108 and ngoai>.12 and f<c.dai:bi_cat[so]=bi_cat.get(so,0)+1
   n=eye[-1]-o;M_.append((a*b,so,float(truoc@n/np.linalg.norm(n)),a/1080,a/b,tuple(o+q[:3,:3]@V([0,.17,.25]))))
  mat.append(max(M_) if M_ else None)
  if M_:to=max(to,max(M_)[3]);meo=max(meo,max(x[4] for x in M_ if x[3]>.12) if any(x[3]>.12 for x in M_) else 0)
  moi={}
  for a,b,n,p in _cast.DAU_CHAN:
   k=(a,b,n);g=goc.get(k,(f,p))
   if g[0]<f-1:g=(f,p)
   moi[k]=(f,g[1]);u,w=_chieu(p,vp),_chieu(g[1],vp)
   if u is None or w is None or np.abs(u).max()>1100:continue
   mau+=1;e=float(np.linalg.norm(u-w))
   if e>truot:truot=e;ai=(int(f),a)
  goc=moi
  for so,i,d in _cast.TAY_VOI:voi_=max(voi_,(d,int(f),so))
 # tốc độ hình: điểm nhìn cũ trôi trên khung bao nhiêu bề rộng mỗi giây, cộng phần phóng
 v=[]
 for i in range(1,len(T)):
  a,b=_chieu(at[i-1],VP[i-1],1),_chieu(at[i-1],VP[i],1);z=np.linalg.norm(eye[i]-at[i-1])/max(.01,np.linalg.norm(eye[i-1]-at[i-1]))
  v.append(np.concatenate([(b-a) if b is not None and a is not None else [9,9],[.35*np.log(max(z,.01))]])*FPS)
 v=V(v);sp=np.linalg.norm(v,axis=1);j=np.linalg.norm(np.diff(v,axis=0),axis=1)
 giat=float(max(0,(j[1:-1]-np.maximum(j[2:],j[:-2])).max())) if len(j)>2 else 0.
 e0,e1=np.linalg.norm(eye[0]-at[0]),np.linalg.norm(eye[c.dai-1]-at[c.dai-1])
 co=[x for x in mat[:c.dai] if x];thay=np.mean([x[2]>.22 for x in co]) if co else 1.
 diem=[(int(f),*(_chieu(x[5],VP[f]).tolist())) for f,x in enumerate(mat[:c.dai]) if x and x[2]>.45 and x[3]>.10 and f%8==4]
 return dict(tay_voi=(round(float(voi_[0]),2),voi_[1],voi_[2]),dau_cat=round(max(bi_cat.values(),default=0)/FPS,2),thay_mat=round(float(thay),2),dau_to=round(float(to),2),dau_meo=round(float(meo),2),_diem=diem,canh=c.ten,truot_px=round(truot,2),truot_o=ai,mau_chan=mau,di_khong_buoc=sorted(lat),toc_giua=round(float(np.median(sp)),3),toc_max=round(float(sp.max()),2),
  giat=round(giat,2),cuoi=round(float(sp[max(0,c.dai-13):c.dai-1].mean()),3),dung_yen=round(float((sp<.01).mean()),2),tien_gan=bool(e1<e0*.97))
_g=np.random.default_rng(4).normal(size=(70,3));CAU_DAC=_g/np.linalg.norm(_g,axis=1)[:,None]*.9
VONG=V([[.19*sin(a),y,.13*cos(a)] for y in (.03,.2,.38,.55) for a in np.linspace(0,2*pi,12,False)])
def _trong(k,q):
 if k=='b':return (1-np.abs(q)).min(-1)
 if k in 'el':return 1-np.linalg.norm(q,axis=-1)
 return np.minimum(1-np.hypot(q[...,0],q[...,2]),1-np.abs(q[...,1]))
def do_xuyen(c,buoc=8,sau=.03):
 """Đầu, thân, tay chân của người nằm trong khối đặc của bối cảnh, hoặc hai người chồng nhau. [(sâu m, khung, người, phần, vật, màu)]"""
 ra={}
 for f in range(0,c.dai,buoc):
  dung(c,f);G={k:np.float32(v).reshape(len(v),-1) for k,v in batches.items() if len(v)}
  for k,vs in finish.static.items():
   if len(vs):G[k]=np.concatenate([G[k]]+list(vs)) if k in G else np.concatenate(list(vs))      # người luôn nằm ở phần đầu, chỉ số giữ nguyên
  for v in batches.values():v.clear()
  finish.static.clear();lay={k:np.zeros(len(v),bool) for k,v in G.items()};ng=[]
  for _,s,_ in _cast.NGUOI:
   for k,(a,b) in s.items():
    if k in lay:lay[k][a:b]=1
  dac=[]
  for k in 'becl':
   if k not in G:continue
   v=G[k][~lay[k]];m=v[:,:16].reshape(-1,4,4).transpose(0,2,1);z=np.linalg.norm(m[:,:3,:3],axis=1);g=z.min(1)>.012
   if g.any():dac.append((k,np.linalg.inv(m[g]),v[g],z[g],np.linalg.norm(z[g],axis=1)))
  for so,s,ngoi in _cast.NGUOI:
   P=[];T=[];than=dau=None
   if 'garment' in s:than=G['garment'][s['garment'][0]][:16].reshape(4,4).T;P.append(VONG@than[:3,:3].T+than[:3,3]);T+=['thân']*len(VONG)
   if 'e' in s:
    for r in G['e'][s['e'][0]:s['e'][1]]:
     if np.abs(r[16:19]-rgb('fff9ed')).max()<.01 and r[-1]==17:dau=r[:16].reshape(4,4).T;P.append(CAU_DAC@dau[:3,:3].T+dau[:3,3]);T+=['đầu']*len(CAU_DAC)
   if 'limb' in s:
    for i,r in enumerate(G['limb'][s['limb'][0]:s['limb'][1]]):
     a,b,d=r[0:3],r[4:7],r[8:11];t=np.linspace(.15,.8,8)[:,None];P.append((1-t)**2*a+2*t*(1-t)*b+t*t*d);T+=['chân' if i<2 else 'tay']*8
   if not P:continue
   P=np.vstack(P);T=np.array(T);ng.append((so,dau,than));Q=np.c_[P,np.ones(len(P))];tam=P.mean(0);R=np.linalg.norm(P-tam,axis=1).max()
   for k,inv,v,z,xa in dac:
    g=np.linalg.norm(v[:,12:15]-tam,axis=1)<R+xa
    if not g.any():continue
    d=np.clip(_trong(k,np.einsum('nij,pj->npi',inv[g],Q)[...,:3]),0,None)*z[g].min(1)[:,None]
    for i in np.where(d.max(1)>sau)[0]:
     for t in set(T[d[i]>sau]):
      if ngoi and t!='đầu':continue                       # người ngồi thì thân và chân chạm ghế là đúng
      col=''.join(f'{round(float(q)*255):02x}' for q in v[g][i][16:19]);w=(round(float(d[i][T==t].max()),3),f,so,t,'vật',col);K=(so,t,col)
      if K not in ra or w[0]>ra[K][0]:ra[K]=w
  for i,(s1,d1,t1) in enumerate(ng):
   for s2,d2,t2 in ng[i+1:]:
    for ta,a in (('đầu',d1),('thân',t1)):
     for tb,b in (('đầu',d2),('thân',t2)):
      if a is None or b is None:continue
      if ta=='thân':a_=a@M(0,.3,0)@np.diag([.21,.33,.15,1])
      else:a_=a
      b_=b@M(0,.3,0)@np.diag([.21,.33,.15,1]) if tb=='thân' else b
      q=np.c_[CAU_DAC/.9,np.ones(len(CAU_DAC))]@(np.linalg.inv(b_)@a_).T;d=(1-np.linalg.norm(q[:,:3],axis=1)).max()*np.linalg.norm(b_[:3,:3],axis=0).min()
      K=(s1,ta,s2,tb)
      if d>sau and (K not in ra or d>ra[K][0]):ra[K]=(round(float(d),3),f,s1,ta,f'người {s2}',tb)
 return sorted(ra.values(),reverse=True)
def cham(p):
 R=[do_canh(c) for c in p.canh];loi=[];y=[]
 for r in R:
  n=r['canh']
  if r['truot_px']>=2:loi.append(f"{n}: chân trụ trượt {r['truot_px']} điểm ảnh ở khung {r['truot_o'][0]}, người thứ {r['truot_o'][1]}")
  if r['di_khong_buoc']:loi.append(f"{n}: người thứ {r['di_khong_buoc']} đi mà không có bước cố định, dùng hàm di()")
  if r['giat']>.5:loi.append(f"{n}: máy quay giật {r['giat']} bề rộng/giây trong một khung")
  if r['thay_mat']<.5:y.append(f"{n}: người gần máy nhất chỉ thấy mặt {r['thay_mat']:.0%} thời gian")
  if r['dau_meo']>1.15:y.append(f"{n}: đầu bị kéo ngang, rộng gấp {r['dau_meo']} lần cao. Giảm fov hoặc đưa vào giữa khung")
  if r['tay_voi'][0]>.95:y.append(f"{n}: tay người thứ {r['tay_voi'][2]} bị kéo dài {r['tay_voi'][0]} m ở khung {r['tay_voi'][1]}, cho đứng gần đồ vật hơn")
  if r['dau_cat']>.5:y.append(f"{n}: có đầu bị mép khung cắt trong {r['dau_cat']} giây")
  if r['dau_to']>.80:y.append(f"{n}: đầu rộng {r['dau_to']:.0%} khung, dễ lấp hình")
  if r['dung_yen']>.35:y.append(f"{n}: máy đứng yên {r['dung_yen']:.0%} thời gian, Ricks gần như không khóa máy")
 for c in p.canh:
  for d,f,so,t,vat,mau in do_xuyen(c)[:4]:y.append(f"{c.ten}: {t} người thứ {so} chìm {d*100:.0f} cm vào {vat} {mau} ở khung {f}")
 if R[-1]['cuoi']>.07:loi.append(f"Khung cuối còn trôi {R[-1]['cuoi']:.0%} bề rộng/giây, cần dưới 7%")
 if len(R)>=5:
  g=np.mean([r['tien_gan'] for r in R])
  if g<.48:y.append(f'Chỉ {g:.0%} số cảnh tiến máy vào gần, Ricks 48 đến 90%')
  d=[c.dai/FPS for c in p.canh];m=np.median(d)
  if not 1.8<=m<=5.5:y.append(f'Cảnh dài trung vị {m:.1f} giây, Ricks 1,8 đến 5,5')
 return R,loi,y
