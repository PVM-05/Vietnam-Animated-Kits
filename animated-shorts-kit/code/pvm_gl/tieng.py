"""Tiếng động gọi theo sự việc: T=Tieng(b); T('buoc_dat',khung,.5,-.3). Mỗi loại có nhiều bản ghi thật, lần gọi sau không trùng bản trước,
cao độ và độ to lệch nhẹ mỗi lần. T.nen('dem_que',f0,f1,.2) là lớp nền liên tục theo nơi chốn. T.bao_cao() đếm độ đa dạng.
Mọi bản ghi lấy trong library/audio, giấy phép ghi ở library/audio/CREDITS.md."""
from .am import *
from .am import low
_K,_I,_G,_O,_H='kenney-rpg/','kenney-impact/','rubberduck-general-100-2/**/sfx100v2_','owlish-home-202/**/','antoine-nature/**/'
def _khoa(*so):return [f'{_O}Key_Lock_Door_{k:02d}.wav' for k in so]
# tên: ([mẫu tệp], cao độ gốc, dài tối đa giây)
LOAI=dict(
 buoc_dat=([_H+'FootstepGrass0*.wav',_I+'footstep_grass_*.ogg'],1.,.45),buoc_cung=([_I+'footstep_concrete_*.ogg',_K+'footstep0*.ogg'],1.,.4),buoc_go=([_I+'footstep_wood_*.ogg',_G+'footstep_wood_*.ogg'],1.,.4),
 chum_chia=(_khoa(6,7,8,9,10,12,13,16,18,20,21,22),1.,1.1),vao_khoa=(_khoa(4,30,32,34,39)+[_K+'metalClick.ogg'],1.,.6),sap_khoa=([_K+'metalLatch.ogg',_G+'lock_open_01.ogg',_G+'metal_hit_02.ogg'],.92,.6),
 giat_cong=([_I+'impactWood_medium_*.ogg',_I+'impactPlank_medium_*.ogg'],.9,.6),cot_ket=([_K+'creak*.ogg'],1.,.9),cua=([_G+'door_0*.ogg',_K+'doorClose_*.ogg'],1.,.9),mo_cua=([_K+'doorOpen_*.ogg'],1.1,.8),
 noi=([_K+'metalPot*.ogg'],1.,1.4),bat_dia=([_O+'Kitchen_%02d.wav'%k for k in (2,3,9,10,12,18)],1.,.9),sat_nho=([_G+'metal_0*.ogg',_I+'impactMetal_light_*.ogg'],1.,.6),sat_nang=([_I+'impactMetal_heavy_*.ogg',_G+'metal_hit_01.ogg'],1.,.9),thiec=([_I+'impactTin_medium_*.ogg'],1.,.6),
 gach=([_G+'stones_0*.ogg',_I+'impactMining_*.ogg'],.85,.6),thuy_tinh=([_I+'impactGlass_light_*.ogg',_G+'glass_0*.ogg'],1.15,.6),vo=([_I+'impactGlass_heavy_*.ogg'],1.,1.),
 dap_nang=([_I+'impactPunch_heavy_*.ogg',_I+'impactSoft_heavy_*.ogg'],.8,.7),dap_nhe=([_I+'impactSoft_medium_*.ogg',_I+'impactPunch_medium_*.ogg'],1.,.5),go_nang=([_I+'impactWood_heavy_*.ogg',_G+'wood_hit_0*.ogg'],.85,.7),go_nhe=([_I+'impactWood_light_*.ogg',_G+'wood_0*.ogg'],1.,.5),
 vut=(['artisticdude-swishes/swish-*.wav'],1.,.6),gio_vut=([_G+'air_0*.ogg'],1.,.9),vai=([_K+'cloth[1-4].ogg'],1.,.7),bao=([_K+'dropLeather.ogg',_K+'handleSmallLeather*.ogg',_K+'clothBelt*.ogg'],.8,.7),la=([_H+'Foliage0*.wav'],1.,.9),
 xu=([_O+'Money_%02d.wav'%k for k in range(1,20)]+[_K+'handleCoins*.ogg'],1.,1.1),cho_sua=(['pauliuw-dog/**/Dog Bark*.wav'],1.,.5),cho_ren=(['pauliuw-dog/**/Sad Dog*.wav'],1.25,1.4),cho_gam=(['pauliuw-dog/**/Dog 2.wav'],.9,1.6),
 chit=(['bart-squeak-toys/**/*squeak[1235].wav'],1.9,.35),boing=(['ez-boings/b*.mp3','bf-cartoon-bounce/*.flac'],1.,.9),lo_xo=(['aeva-boing/*.flac'],1.,1.3),sao_roi=(['joedeshon-slide-whistle/*.wav'],1.25,1.1),trong_hai=(['kevin-rimshot/*dum.wav','kevin-rimshot/*keesh.wav'],1.,1.6),
 cuoi=(['supergeek-laughter/*.ogg'],1.,2.),dam_dong=(['starninjas-crowd/*.ogg'],1.,3.),pup=(['kenney-interface/bong_001.ogg','kenney-interface/drop_00*.ogg'],1.,.4),nuoc=(['rubberduck-water-40/**/splash_*.ogg'],1.,.9))
def _tim(mau):return sorted({str(q) for m in mau for q in A.glob(m) if q.is_file()})
def _chuan(a,dai):
 """Bỏ ù trầm của bản thu tay, cắt đuôi, chỉnh cho mọi bản ghi to như nhau theo 50 mili giây to nhất."""
 a=sosfilt(butter(2,70,fs=R,btype='high',output='sos'),a)[:int(dai*R)];k=min(len(a),int(.04*R));a[-k:]*=np.linspace(1,0,k);n=int(.05*R);m=max(1,len(a)//n)
 e=np.sqrt(max(np.mean(a[i*n:(i+1)*n]**2) for i in range(m)))+1e-9;return np.tanh(a*.24/e)
def de_keu(sec,seed=3):
 """Dế: ba nhịp ngắn một tiếng, vài con ở xa gần khác nhau."""
 g=np.random.default_rng(seed);n=int(sec*R);x=np.arange(n)/R;o=np.zeros(n)
 for f,ky,muc in ((4350,.62,1.),(4720,.81,.55),(3950,1.07,.45),(5200,.50,.25)):
  ph=(x+g.uniform(0,2))%ky;o+=muc*np.sin(2*np.pi*f*x+.4*np.sin(2*np.pi*31*x))*np.where(ph<.21,np.maximum(0,np.sin(2*np.pi*ph/.07))**1.5,0)*(.75+.25*np.sin(2*np.pi*x/(3.1+ky)))
 return o*.30
def ech_keu(sec,seed=5):
 g=np.random.default_rng(seed);n=int(sec*R);o=np.zeros(n);t=.8
 while t<sec-.5:
  m=int(.26*R);x=np.arange(m)/R;f=g.uniform(150,230);v=unit((np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*2.7*x))*(.5+.5*np.sign(np.sin(2*np.pi*27*x)))*np.sin(np.pi*x/.26));i=int(t*R);o[i:i+m]+=v*g.uniform(.10,.24);t+=g.choice([.38,.42,g.uniform(1.4,3.2)])
 return o
def ngay_ngu(sec=1.5):
 """Tiếng ngáy: hít rung, thở xì."""
 n=int(sec*R);u=np.arange(n)/n;x=np.arange(n)/R;hit=np.where(u<.5,np.abs(np.sin(np.pi*u/.5))**1.3,0);tho=np.where(u>=.55,np.abs(np.sin(np.pi*np.clip((u-.55)/.45,0,1)))**1.5,0)
 return unit(noise(sec,90,900)*hit*(.35+.65*np.maximum(0,np.sin(2*np.pi*31*x)))+.30*noise(sec,500,3200)*tho)
def _lap(ten,sec,bat=0.):
 a=_chuan(load(next(A.glob(ten)))[int(bat*R):],600);n=int(sec*R);k=int(.4*R)
 while len(a)<n:a=np.concatenate([a[:-k],a[-k:]*np.linspace(1,0,k)+a[:k]*np.linspace(0,1,k),a[k:]])      # nối vòng không hở
 return a[:n]
def gio_nen(sec,seed=7):
 g=np.random.default_rng(seed);n=int(sec*R);z=g.standard_normal(n);x=np.arange(n)/R;return unit(band(z,120,700))*(.45+.25*np.sin(2*np.pi*x/5.3)+.18*np.sin(2*np.pi*x/2.1+1))
NEN=dict(dem_que=lambda s:de_keu(s)+ech_keu(s)+.10*gio_nen(s),ngay_que=lambda s:.55*_lap('isaiah-birds/*.ogg',s,2)+.22*gio_nen(s),trong_nha_dem=lambda s:.30*low(de_keu(s),3600)+.10*gio_nen(s)+_tich_tac(s),
 mua=lambda s:.9*_lap('ylmir-rain/2.ogg',s,2),gio=lambda s:gio_nen(s),dam_dong=lambda s:.8*_lap('starninjas-crowd/*.ogg',s,3))
def _tich_tac(sec):
 o=np.zeros(int(sec*R));t=.15;k=0
 while t<sec-.1:
  m=int(.03*R);v=noise(.03,1500 if k%2 else 2100,6000)*env(m,.0005,.006);i=int(t*R);o[i:i+m]+=.16*v;t+=.5;k+=1
 return o
class Tieng:
 def __init__(s,b,seed=1):s.b=b;s.r=random.Random(seed);s.kho={};s.tui={};s.dem={};s.tep={}
 def lay(s,ten):
  """Một bản ghi của loại `ten`: rút hết túi rồi mới xáo lại, không lặp hai lần liền."""
  mau,cao,dai=LOAI[ten]
  if ten not in s.kho:
   s.kho[ten]=_tim(mau)
   if not s.kho[ten]:raise SystemExit(f'Loại tiếng "{ten}" không có tệp nào')
  if not s.tui.get(ten):
   q=s.kho[ten][:];s.r.shuffle(q)
   if len(q)>1 and q[-1]==s.dem.get(ten,[None])[-1]:q[0],q[-1]=q[-1],q[0]
   s.tui[ten]=q
  p=s.tui[ten].pop();s.dem.setdefault(ten,[]).append(p)
  if p not in s.tep:s.tep[p]=load(p)
  return s.tep[p],cao,dai
 def __call__(s,ten,f,g=.5,ben=0.,cao=1.,vang=0.,dai=None):
  a,c,d=s.lay(ten);a=pitch(a,c*cao*s.r.uniform(.94,1.06));s.b.put(f,_chuan(a,dai or d),g*s.r.uniform(.88,1.10),ben,room=vang)
 def tu_tao(s,ten,f,a,g=.5,ben=0.):s.dem.setdefault(ten,[]).append('tự tạo');s.b.put(f,a,g,ben)
 def nen(s,ten,f0,f1,g=.2,hoa=8):
  """Lớp nền từ khung f0 tới f1, vào ra êm trong `hoa` khung, chồng lên lớp kế bên nên không có chỗ im bặt."""
  f0,f1=max(0,f0-hoa//2),f1+hoa//2;a=NEN[ten]((f1-f0)/24).copy();k=min(len(a)//2,int(hoa/24*R));a[:k]*=np.sin(np.linspace(0,np.pi/2,k));a[-k:]*=np.cos(np.linspace(0,np.pi/2,k));s.b.put(f0,a,g);s.dem.setdefault('nền '+ten,[]).append(ten)
 def bao_cao(s):
  n=sum(map(len,s.dem.values()));l,m=max(s.dem.items(),key=lambda x:len(x[1]));return f'Tiếng động: {n} lần, {len(s.dem)} loại, {len({p for v in s.dem.values() for p in v})} bản ghi. Nhiều nhất là {l} ({len(m)/n:.0%}).'
