"""Phối tiếng: lời kể ở giữa, nhạc và tiếng động lùi dưới lời, nén cho đều kiểu Ricks (-14 LUFS, dao động 1,6 đến 3,5 LU).
Bộ tạo tiếng (boom, whoosh, clang...) tách từ phim chuyen-bay."""
import subprocess,random,wave,json,re
import numpy as np
from pathlib import Path
from scipy.signal import butter,sosfilt,fftconvolve
R=48000;K=Path(__file__).resolve().parents[2];A=K/'library/audio/audio';X=K/'code/public/sfx'
rng=np.random.default_rng(75);pick=random.Random(75)
def load(p):
 raw=subprocess.run(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout
 a=np.frombuffer(raw,np.float32).copy();i=np.flatnonzero(np.abs(a)>.02*np.abs(a).max())
 return a[max(0,i[0]-60):] if len(i) else a
def pitch(a,k):return np.interp(np.arange(0,len(a)-1,k),np.arange(len(a)),a).astype(np.float32)
def band(a,lo,hi):return sosfilt(butter(2,[lo,hi],fs=R,btype='band',output='sos'),a)
def low(a,f):return sosfilt(butter(2,f,fs=R,output='sos'),a)
def unit(a):return a/(np.abs(a).max()+1e-9)
def env(n,a,d):
 x=np.arange(n)/R;return np.minimum(1,x/max(a,1e-4))*np.exp(-x/d)
def noise(sec,lo,hi):return unit(band(rng.standard_normal(int(R*sec)),lo,hi))
def boom(sec=1.6,f=62,to=27,d=.42):
 n=int(R*sec);x=np.arange(n)/R;fr=to+(f-to)*np.exp(-x*7)
 return unit(np.tanh(1.8*np.sin(2*np.pi*np.cumsum(fr)/R)*env(n,.002,d))+.30*noise(sec,60,900)*env(n,.001,.12))
def clang(f,sec=1.3,d=.38):
 n=int(R*sec);x=np.arange(n)/R;s=0
 for k,r in enumerate((1,1.52,2.31,2.97,4.12,5.43,6.8)):s=s+np.sin(2*np.pi*f*r*x+k)*np.exp(-x/(d/(1+.45*k)))/(1+.4*k)
 return unit(s*np.minimum(1,x*3000)+.5*noise(sec,1500,9000)*env(n,.0005,.03))
def whoosh(sec,lo=300,hi=3500,peak=.6):
 n=int(R*sec);u=np.arange(n)/n
 return noise(sec,lo,hi)*np.where(u<peak,(u/peak)**2.4,((1-u)/(1-peak))**1.6)
class BanPhoi:
 """put(khung, mảng, mức, lệch trái phải, room) đặt tiếng động theo khung phim."""
 def __init__(s,khung):s.n=int(R*khung/24);s.fx=np.zeros((s.n,2));s.mu=np.zeros((s.n,2));s.vo=np.zeros(s.n)
 def put(s,f,a,g,pan=0.,bus='fx',room=0.):
  i=int(f/24*R);a=np.asarray(a,float)
  if room:a=np.concatenate([a,np.zeros(int(.5*R))]);t=np.arange(int(.45*R))/R;a=a+room*fftconvolve(a,rng.standard_normal(len(t))*np.exp(-t*11)*.03)[:len(a)]
  if i<0:a=a[-i:];i=0
  a=a[:max(0,s.n-i)];b=getattr(s,bus);pan*=.45;l,r=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414
  b[i:i+len(a)]+=g*np.stack([a*l,a*r],1)
 def tiep(s,f0,f1,ten,g):
  """Lớp nền lặp liên tục từ khung f0 tới f1, lấy trong code/public/sfx."""
  a=unit(load(X/ten));n=int((f1-f0)/24*R);a=np.tile(a,n//len(a)+1)[:n];k=min(n//2,int(.08*R));a[:k]*=np.linspace(0,1,k);a[-k:]*=np.linspace(1,0,k);s.put(f0,a,g)
 def loi(s,wav,moc,cho):
  z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(wav),'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
  for m,f in zip(moc,cho):
   v=z[int(max(0,m['start']-.02)*R):int((m['end']+.05)*R)].copy();k=int(.015*R);v[:k]*=np.linspace(0,1,k);v[-k:]*=np.linspace(1,0,k)
   v=np.tanh(v*.13/np.sqrt(np.mean(v[np.abs(v)>.02]**2))*1.15);i=int(f/24*R);v=v[:max(0,s.n-i)];s.vo[i:i+len(v)]+=v
 def xuat(s,path):
  e=np.sqrt(np.maximum(0,low(s.vo**2,7)));k=np.clip(e/.07,0,1)[:,None]
  m=s.vo[:,None]+s.mu*(1-.50*k)+s.fx*(1-.46*k)
  q=int(.012*R);m[-q:]*=np.linspace(1,0,q)[:,None]      # không tắt dần, chỉ chặn tiếng lách tách
  m=np.tanh(m*1.1);tam=str(path)+'.tho.wav'
  with wave.open(tam,'wb') as w:w.setparams((2,2,R,0,'NONE',''));w.writeframes((np.clip(m,-.99,.99)*32767).astype('<i2').tobytes())
  nen='acompressor=threshold=-24dB:ratio=3:attack=15:release=250:makeup=2.5';db=0.
  for _ in range(3):                                     # chỉnh mức cho tới khi đạt -14 LUFS
   loc=f'{nen},volume={db:.2f}dB,alimiter=limit=.75:level=0:attack=3:release=60,aresample={R}'
   subprocess.run(['ffmpeg','-v','error','-y','-i',tam,'-af',loc,'-ar',str(R),str(path)],check=True);r=do_tieng(path)
   if abs(r['lufs']+14)<.3 or r['lufs']<-60:break
   db+=-14-r['lufs']
  Path(tam).unlink();return r
def do_tieng(p):
 """Âm lượng, dao động và đỉnh của một tệp tiếng hoặc phim."""
 t=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(p),'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True).stderr.decode('utf8','ignore').rsplit('Summary:',1)[-1]
 g=lambda k:float(re.search(k+r':\s*(-?[\d.]+|-inf)',t)[1]);return dict(lufs=g('I'),lra=g('LRA'),dinh=g('Peak'))
def music(name,start,sec):
 a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-t',str(sec),'-i',str(A/'music'/name),'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
 return a/np.sqrt(np.mean(a**2))
def fam(d,p):return [load(q) for q in sorted((A/d).glob(p))]
