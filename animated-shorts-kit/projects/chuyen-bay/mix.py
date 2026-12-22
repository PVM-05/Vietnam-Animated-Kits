"""Locally synthesized score, effects and Vietnamese voice master."""
import numpy as np,math,json,wave,subprocess
from pathlib import Path
from scipy.signal import butter,sosfilt
R=48000;N=90*R
rng=np.random.default_rng(1975)
score,fx,voice=np.zeros((3,N),np.float32)
def add(buf,t,a):
 i=round(t*R);n=min(len(a),N-i)
 if n>0:buf[i:i+n]+=a[:n]
def tone(t,f,d,v,kind='pluck',end=None):
 x=np.arange(round(R*d))/R;u=x/d
 phase=2*np.pi*(f*x+(end-f)*x*u*.5 if end else f*x)
 if kind in ('strings','horn','wah'):
  phase+=.091*np.sin(34*x)
  s=np.sin(phase)+.28*np.sin(phase*2)+.175*np.sin(phase*3)+.092*np.sin(phase*5)
  if kind=='strings':s=.63*s+.23*np.sin(phase*1.009)+.23*np.sin(phase*.991)
  if kind=='wah':s+=.48*np.sin(phase*3.005)*np.sin(np.pi*u)
  env=np.minimum(1,u*9)*np.minimum(1,(1-u)*5)
 else:
  s=np.sin(phase)+.28*np.sin(phase*2)+.12*np.sin(phase*3)
  env=np.exp(-5*u)*np.minimum(1,x*460)*np.minimum(1,(1-u)*18)
 add(score if kind in ('strings','horn','wah','pluck') else fx,t,v*s*env)
def noise(t,d,v,lo,hi,mode=0):
 n=round(R*d);u=np.arange(n)/n
 w=sosfilt(butter(2,[lo,hi],fs=R,btype='band',output='sos'),rng.standard_normal(n))
 env=np.sin(np.pi*u)**.7 if mode else np.exp(-6*u)*np.minimum(1,u*500)
 add(fx,t,w*v*env/(w.std()+.00001))
def freq(n):return 440*2**((n-69)/12)
def beat(t,v=.1):
 tone(t,109,.25,v,'drum',36);noise(t,.113,v*.36,120,650)
def impact(t,v):
 beat(t,v);noise(t,.4,v*.69,140,4100)
 for i in range(4):tone(t+.012*i,242+i*177,.43,v*.12,'metal')
def comp():
 t=0;i=0
 while t<39.67:
  dt=.299 if t<12 else .27-.0028*(t-12) if t<28 else .266
  root=[45,50,47,40,45,41,47,40][i//8%8]
  n=[0,12,15,19,7,15,19,22][i%8]
  tone(t,freq(root+n),dt*1.42,.078 if i%2==0 else .047)
  if i%4==1:
   for k in [12,15,19]:tone(t,freq(root+k),dt*.93,.023)
   noise(t,.09,.014,2500,9000)
  if i%8==0:beat(t,.044)
  if i%16==10:tone(t,293,dt*2,.048,'wah',167)
  t+=dt;i+=1
 for a,end,bar,level in [(40,52,3,.031),(54,58.65,1.18,.031),(59,67.5,2.12,.043),(68,80,3,.033),(80,88.5,2.125,.043)]:
  j=0
  while a<end-.02:
   d=min(bar,end-a)
   for k,n in enumerate([[50,57,62,66],[45,52,61,64],[47,54,62,66],[43,50,59,62]][j%4]):
    tone(a,freq(n),d,level,'strings')
    if a>=74:tone(a,freq(n+12),d,.013,'strings')
   if a>=54 or a<52:
    for x in np.arange(0,d-.06,.39 if 54<=a<59 else .75):beat(a+x,.057)
   j+=1;a+=bar
 for i,n in enumerate([57,62,64,66,69,66,67,69,74,73,69,66,62,64,66,62]):
  tone(74+.86*i,freq(n),.849,.062,'horn')
 for t in [1.4,2.0,7,7.39,7.77]:
  for f in [942,1193,1704]:tone(t,f,.31,.044,'ring')
 for t in [3.45,5.8,6.03,11.57,15.8,21.82,23.63,23.92,24.2,24.51,24.78,27.24,34.17,88.86]:
  tone(t,710,.32,.137,'pop',112);tone(t,227,.23,.073,'boing',618)
 for t in [7.81,7.96,8.1,8.21,8.38,8.55,18.2,18.31]:
  tone(t,298,.135,.055,'talk',rng.uniform(352,760))
 for t in [8.65,11.8,21.76,22.03,31.57,31.92,32.23,32.58,32.86,34.51,55.74,57.57,88.97]:impact(t,.137)
 for t in [8.96,11,16.9,21.96,24.86,27.31,33.45,35.08,39.53,47,65.24,84.12]:noise(t,.42,.063,210,3800,1)
 for t in np.arange(12,21,.29):
  noise(t,.104,.046,450,1380);tone(t,759,.094,.034,'sq',1120)
 for t in np.arange(30,33,.305):beat(t,.093)
 noise(20.14,1.18,.041,151,561,1)
 for t,d in [(28,11.9),(40,11.94),(55.1,3.49),(59,8.42)]:
  noise(t,d,.052,51,483,1)
  x=np.arange(round(d*R))/R
  add(fx,t,.044*np.sin(x*np.pi*2*(51+6*x/d))*(1+.39*np.sin(74*x))*np.sin(np.pi*x/d))
  if t>39:
   for a in np.arange(t,t+d-.16,.14):noise(a,.077,.037,201,2720)
 for t in [45,80,82]:
  noise(t,2.98,.031,470,942,1)
  for j in range(21):tone(t+.127*j,rng.uniform(350,730),.234,.006,'crowd',rng.uniform(310,658))
 for t in np.arange(45.1,46.9,.22):noise(t,.113,.037,1689,4740,1)
 for t in [52.24,52.49,53.19,53.44]:beat(t,.094)
 for t in np.arange(55.01,58.66,.071):noise(t,.092,.024+.016*(t-55),278,6060)
 impact(59,.53);tone(59,66,1.7,.53,'boom',28);noise(59,2.35,.188,45,272)
 for i in range(37):impact(59.1+rng.random()*2.75,.014+rng.random()*.05)
 for t in np.arange(68.04,71,.192):
  impact(t,.065);beat(t+.142,.028)
 for t in [47,59.65,65.18,74,77,80]:
  noise(t,2.41,.024,222,2113,1)
  for j in range(8):noise(t+j*.23,.145,.026,452,3064,1)
 for buf in [fx,score]:
  for a,b in [(58.81,59),(67.5,68),(88.52,88.87)]:buf[round(a*R):round(b*R)]=0
def speech():
 beats=json.load(open('voice.json',encoding='utf8'))['scenes'][0]['beats']
 with wave.open('host.wav') as w:
  a=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2')/32768.
 i=0;duck=np.ones(N)
 for b in beats:
  n=b['frames']*2000;off=b['first']*2000
  part=a[i:i+n];i+=n
  part=part*.169/max(.001,np.mean(part**2)**.5)
  add(voice,off/R,np.tanh(part))
  l=max(0,off-7500);r=min(N,off+n+10200)
  gain=.44+.56*np.maximum(np.clip((off-np.arange(l,r))/7500,0,1),np.clip((np.arange(l,r)-off-n)/10200,0,1))
  duck[l:r]=np.minimum(duck[l:r],gain)
 assert i==len(a)
 score[:]*=duck;fx[:]*=.66+.34*duck
def save(file,a):
 with wave.open(file,'wb') as w:
  w.setparams((1,2,R,0,'NONE','not compressed'));w.writeframes(np.int16(np.clip(a,-.998,.998)*32767).tobytes())
if __name__=='__main__':
 comp()
 save('score.wav',score);save('effects.wav',fx)
 if Path('host.wav').exists():
  speech();save('narrator.wav',voice)
  mix=np.tanh(voice+score*.88+fx*.83)*.927
  mix[-2000:]*=np.linspace(1,0,2000)
  save('mix.wav',mix)

