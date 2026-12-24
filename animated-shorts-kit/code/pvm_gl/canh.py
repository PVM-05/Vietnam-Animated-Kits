"""Phim, Cảnh, đặt sáng, đường máy, bước đi và hậu kỳ."""
from dataclasses import dataclass,field
from phim_truong import *
import cast as _cast
FPS=24
# số cảnh trong bộ ánh sáng, hướng nắng, bề rộng bóng, độ tương phản, có phải trong nhà
SANG=dict(ngay=('51',(-.62,.62,.52),20,.42,0),chieu=('21',None,None,.40,0),dem=('31',None,None,.38,0),trong_nha=('11',None,None,.32,1),
 pho_ngay=('41',None,None,.40,0),tren_cao=('61',None,None,.38,0),nguoc_nang=('51',(-.55,.62,-.56),20,.40,0))
TROI=dict(ngay='8fb7dd',chieu='d79a72',dem='101a32',trong_nha='4fa3d9',pho_ngay='62b3df',tren_cao='62b3df',nguoc_nang='8fb7dd')
@dataclass
class Canh:
 """ten: tên ngắn. dai: số khung. ve(f): dựng khung f và gọi cam(...). sang: khóa trong SANG.
 noi: số khung hòa hình sang cảnh sau (0 là cắt thẳng). nhanh: các đoạn khung cần trộn nhiều lát."""
 ten:str;dai:int;ve:object;sang:str='ngay';noi:int=6;nhanh:tuple=();chop:tuple=()
@dataclass
class Phim:
 """canh: danh sách Canh. loi: [(khung bắt đầu, 'Câu |chia cụm|')]. tieng: hàm(ban_phoi) đặt tiếng động. nhac: (tệp, giây bắt đầu, mức)."""
 ten:str;canh:list;loi:list=field(default_factory=list);tieng:object=None;nhac:tuple=None;phu_de:bool=False
 def __post_init__(s):
  t=0;s.dau={};s._L=s.loi if isinstance(s.loi,Loi) else None
  if s._L:s.loi=s._L.phim
  assert len({c.ten for c in s.canh})==len(s.canh),'Tên cảnh bị trùng'
  for c in s.canh:
   assert c.sang in SANG,f'{c.ten}: ánh sáng phải là một trong {list(SANG)}';assert 0<=c.noi<=12<=c.dai,f'{c.ten}: cảnh ít nhất 12 khung, hòa hình 0 đến 12 khung'
   s.dau[c.ten]=t;t+=c.dai
  s.tong=t
  if s._L:s.loi=[x for x in s.loi if x[0]<t]      # phim mới dựng một đoạn: chỉ lấy lời của đoạn đó
 def lay(s,ten):return next(c for c in s.canh if c.ten==ten)
def may(f,ks,giu=10):
 """Đường máy một nét qua mọi mốc [(khung, mắt, điểm nhìn, fov)], không khựng ở mốc giữa, tự lắng lại ở `giu` khung cuối."""
 T=[k[0] for k in ks];P=V([[*k[1],*k[2],k[3] if len(k)>3 else 54] for k in ks],float)
 if len(T)==1:p=P[0];cam(p[:3],p[3:6],p[6]);return
 cuoi=T[-1];x=min(max(f,T[0]),cuoi)
 if giu and cuoi-T[0]>2*giu and x>cuoi-giu:           # vận tốc giảm đều về gần không
  u=(x-cuoi+giu)/giu;x=cuoi-giu+giu*(u+u*u*(1-u)*.9)
 i=max(0,min(len(T)-2,int(np.searchsorted(T,x,side='right'))-1));h=T[i+1]-T[i];u=(x-T[i])/h
 def doc(j):
  if j in (0,len(T)-1):return (P[1]-P[0])/(T[1]-T[0])*.55 if j==0 else (P[-1]-P[-2])/(T[-1]-T[-2])*.25
  return ((P[j+1]-P[j])/(T[j+1]-T[j])+(P[j]-P[j-1])/(T[j]-T[j-1]))*.5
 a,b=doc(i)*h,doc(i+1)*h
 p=(2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*a+(3*u*u-2*u**3)*P[i+1]+(u**3-u*u)*b
 cam(p[:3],p[3:6],p[6])
def di(x,z,ry,f,bat=0,dung=999,buoc_giay=2.3,sai=.62,s=1.):
 """Đi bộ chân trụ đứng yên. Trả (ma trận, tham số cho human). Người đi theo hướng ry, dừng êm ở khung `dung`."""
 r=buoc_giay/FPS;q=min(max(0,f-bat),max(0,dung-bat));L=min(14,max(1,dung-bat));d=max(0,dung-bat)
 n=q*r if q<d-L else r*(d-L)+r*L*((q-d+L)/L-((q-d+L)/L)**2/2) if dung<999 else q*r
 con=1. if dung>=999 else 1-ease((f-dung+L)/L)
 m=M(x+sin(ry)*n*sai*s,0,z+cos(ry)*n*sai*s,ry=ry,s=s)
 return m,dict(walk=.9*con*ease((f-bat)/4+.25)*(f>=bat),steps=(n,sai,lambda k:0),stand=1-con if f>=bat else 1,phase=n*pi)
def di_vong(cx,cz,R,f,a0=0.,buoc_giay=2.6,sai=.55,s=1.,chieu=1):
 """Đi vòng quanh điểm (cx,cz) bán kính R. Trả (ma trận, tham số human, góc)."""
 n=f*buoc_giay/FPS;a=a0+chieu*n*sai*s/R
 return M(cx+R*sin(a),0,cz+R*cos(a),ry=a+chieu*pi/2,s=s),dict(walk=.9,steps=(n,sai,lambda k:0,.405,chieu*s/R),phase=n*pi),a
def dat_sang(ten,f):
 sc,nang,rong,do,trong=SANG[ten];begin_scene(sc);finish.time=f/FPS;finish.sundir=nang;finish.spanset=rong;finish.grade=do;finish.jolt=np.zeros(4);finish.hot=finish.bite=(0,0);return bool(trong)
def dung(c,f):
 """Dựng hình khối của cảnh c ở khung f (có thể lẻ), chưa xuất ảnh."""
 DAU=_cast.DAU_CHAN;DAU.clear();_cast.DI_TRUOT.clear();_cast.DAU_NGUOI.clear();_cast.NGUOI.clear();_cast.TAY_VOI.clear();_cast.SO_NGUOI[0]=0
 trong=dat_sang(c.sang,f);c.ve(f);return trong
def anh(c,f):
 trong=dung(c,f);im=render(TROI[c.sang])
 nho=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA).astype(np.float32);q=nho*np.clip((nho.mean(2,keepdims=True)-166)/83,0,1)**2
 im=cv2.add(im,cv2.resize(cv2.GaussianBlur(q,(0,0),3)*.066+cv2.GaussianBlur(q,(0,0),17)*.078,(W,H))*np.float32([1,.88,.68]),dtype=cv2.CV_8U)
 if not trong:
  l=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA).astype(np.float32);b=l*np.clip((l.max(2,keepdims=True)-151)/88,0,1)**2
  im=cv2.add(im,cv2.resize((.40 if finish.scene in (4,5,6) else 1.)*(.21*cv2.GaussianBlur(b,(0,0),2)+.24*cv2.GaussianBlur(b,(0,0),9)),(W,H)),dtype=cv2.CV_8U)
 if c.sang=='dem':im=cv2.LUT(im,(255*(np.arange(256)/255)**.76).astype(np.uint8))
 for k in c.chop:                 # chớp sao ở điểm finish.hot do cảnh đặt
  if 0<=f-k<5:im=glint(im,finish.hot,.24,1.0*(1-(f-k)/5)**1.4,spin=.1)
 return cv2.multiply(im,paper,scale=1/255)
def khung(c):
 """Hàm khung(f) đã nhòe chuyển động: 6 lát ở đoạn nhanh, 3 lát ở đoạn thường."""
 return shutter(lambda f:anh(c,f),lambda f:6 if any(a<=f<b for a,b in c.nhanh) else 3)
@lru_cache(None)
def _loi(d):
 w=Path(d)/'loi.wav';j=Path(d)/'loi.json'
 if not (w.exists() and j.exists()):return None,None
 raw=subprocess.run(['ffmpeg','-v','error','-i',str(w),'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True,check=True).stdout
 z=np.frombuffer(raw,np.float32);e=V([np.sqrt((z[i*1000:(i+1)*1000]**2).mean()) for i in range(len(z)//1000)]);e/=np.percentile(e,95)
 return np.clip((e-.18)/.7,0,1),json.load(open(j,encoding='utf8'))
def mieng(thu_muc,cau,g):
 """Độ mở miệng 0 đến 1 ở khung thứ g tính từ đầu câu. Chỉ dùng cho câu nói về lời của nhân vật. Chưa có giọng thì trả 0."""
 e,L=_loi(str(thu_muc))
 if e is None or g<0:return 0.
 k=int(L[cau]['start']*FPS+g);return float(e[k]) if k<min(L[cau]['end']*FPS,len(e)) else 0.

class Loi:
 """Lời kể làm đồng hồ cho cả phim. Có loi.json thì theo giọng thật, chưa có thì ước theo số tiếng để dựng nháp.
 L=Loi(D); Phim(..., loi=L); L.tu('cạy ổ khóa') là khung phim lúc người kể đọc tới cụm đó; L.cau(3) là (khung đầu, khung cuối). chi=[0,3] chỉ lấy vài câu để dựng đoạn thử. them={3:12} chừa thêm 12 khung trước câu 3."""
 def __init__(s,d,bat=2,nghi=4,them=None,chi=None):
  from . import doc_loi as dl
  d=Path(d);s.that=(d/'loi.json').exists();K=dl.cau((d/'kich-ban.txt').read_text('utf-8-sig'));s.phim=[];s._c={};s.J=[];s.T={};s._t=[];f=bat
  if s.that:
   J=json.load(open(d/'loi.json',encoding='utf8'));T=json.load(open(d/'loi-tu.json',encoding='utf8')) if (d/'loi-tu.json').exists() else {}
   if [dl.tron(j['text']).split() for j in J]!=[dl.tron(k).split() for k in K]:raise SystemExit('kich-ban.txt khác lời đã đọc. Chạy lệnh doc cho các câu đã sửa.')
  for i,c in enumerate(K):
   if chi is not None and i not in chi:continue
   w=dl.tron(c).split();n=(J[i]['end']-J[i]['start'])*FPS if s.that else len(w)/4.2*FPS
   t=[x*FPS for x in T[str(i)]] if s.that and str(i) in T else [n*k/len(w) for k in range(len(w))]
   if s.that and str(i) in T:s.T[str(len(s.phim))]=T[str(i)]
   f+=(them or {}).get(i,0);s.phim.append((round(f),c));s._c[i]=(round(f),round(f+n));s.J+=[J[i]] if s.that else [];s._t+=[(dl.chuan(x),round(f)+y,x) for x,y in zip(w,t)];f=round(f)+n+nghi
  s.dai=round(f-nghi)
 def cau(s,i):return s._c[i]
 def tu(s,cum,lan=1):
  from .doc_loi import chuan
  q=[chuan(x) for x in cum.split()];a=[k for k in range(len(s._t)-len(q)+1) if [x[0] for x in s._t[k:k+len(q)]]==q]
  if len(a)<lan:raise SystemExit(f'"{cum}" có {len(a)} lần trong lời, không có lần {lan}')
  return round(s._t[a[lan-1]][1])
 def doan(s,a,b):return ' '.join(x for _,f,x in s._t if a<=f<b)
