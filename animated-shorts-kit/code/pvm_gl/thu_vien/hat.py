"""Hạt, mảnh vỡ, khói, tia lửa, rung máy. Mọi thứ tính thẳng từ thời gian nên khung nào cũng dựng lại được."""
from studio import *
G=9.4
def flight(o,v,t,floor=.03,bounce=.34):
 """Rơi, nảy hai lần rồi nằm yên. Trả về vị trí và thời gian còn xoay."""
 x,y,z=o;vx,vy,vz=v;left=t
 for k in range(3):
  d=(vy+sqrt(max(0,vy*vy+2*G*(y-floor))))/G
  if left<=d:return V([x+vx*left,y+vy*left-.5*G*left*left,z+vz*left]),t
  x+=vx*d;z+=vz*d;vy=(G*d-vy)*bounce;y=floor;vx*=.55;vz*=.55;left-=d
 return V([x,floor,z]),t-left
def spray(rng,axis,wide):
 a=norm(V(axis)+wide*V([rng.gauss(0,1),abs(rng.gauss(0,1))*.8,rng.gauss(0,1)]))
 return a*rng.uniform(.45,1.)
def debris(t,o,n,seed,power,axis=(0,1,0),wide=.6,size=.06,cols=('8a8f86','5d665e','b9b39c'),spread=(0,0,0),long=1.,outline=1.,kinds='lbb'):
 if t<=0:return
 rng=random.Random(seed)
 for k in range(n):
  v=spray(rng,axis,wide)*power;s=size*rng.uniform(.35,1.25)*(1.6 if k%9==0 else 1)
  p=V(o)+V([rng.uniform(-1,1)*q for q in spread])
  w=[rng.uniform(-13,13) for _ in range(3)];r=[rng.uniform(.5,1.2) for _ in range(3)];c=rng.choice(cols)
  q,a=flight(p,v,t,floor=s*.45)
  kind=kinds[k%3];flat=.22 if kind=='c' else .6
  if kind=='c':r=[1,1,1]
  shape(kind,I,*q,s*r[0]*long,s*r[1]*flat,s*r[2],c,outline if s>.035 else 0,rx=w[0]*a,ry=w[1]*a,rz=w[2]*a)
def sparks(t,o,n,seed,power,axis=(0,1,0),wide=.7,life=.55,spread=(0,0,0),r=.011):
 if t<=0 or t>life*1.4:return
 rng=random.Random(seed)
 for k in range(n):
  L=life*rng.uniform(.45,1.4);v=spray(rng,axis,wide)*power*rng.uniform(.6,1.3)
  p=V(o)+V([rng.uniform(-1,1)*q for q in spread])
  if t>=L:continue
  b,_=flight(p,v,t,.01,.5);a,_=flight(p,v,max(0,t-.045),.01,.5)
  if np.linalg.norm(b-a)<.004:continue
  rod(I,a,b,r*(1-t/L)**.6,'fff0b0' if t<.4*L else 'ffb347',-1)
def puff(x,y,z,a,b,c,col,o):
 """col là màu hex hoặc bộ ba số, lớn hơn 1 thì tự sáng."""
 if o<=.004:return
 batches['puff'].append([*(M(x,y,z,s=(a,b,c))).T.flat,*(rgb(col) if isinstance(col,str) else col),o,10])
def cloud(t,o,n,seed,power,axis=(0,1,0),wide=.8,r=(.18,.75),life=2.2,col='cfae84',alpha=.55,rise=.25,drag=3.2,spread=(0,0,0),fire=0):
 """Cụm bụi phụt mạnh rồi hãm lại, nở ra và tan. fire>0: lõi cháy sáng rồi nguội thành khói."""
 if t<=0:return
 rng=random.Random(seed);base=V(rgb(col))
 for k in range(n):
  d=rng.uniform(0,.10)*life*.4;a=t-d;L=life*rng.uniform(.6,1.15);v=spray(rng,axis,wide)*power
  p=V(o)+V([rng.uniform(-1,1)*q for q in spread]);tone=rng.uniform(.84,1.12);w=rng.uniform(.8,1.2)
  if a<=0 or a>=L:continue
  u=a/L;q=p+v*(1-math.exp(-drag*a))/drag+V([0,rise*a,0]);s=(r[0]+(r[1]-r[0])*(1-math.exp(-3.4*u)))*w
  c=base*tone
  if fire:
   h=max(0,1-a/(fire*w));c=c*(1-h)+V([1.75,.62+.95*h*h,.12+.75*h**4])*h
  puff(q[0],max(q[1],s*.35),q[2],s,s*.86,s,tuple(c),alpha*min(1,a*22)*(1-u)**1.25)
def ring(t,o,power,col='e9d3ae',life=.55,n=26):
 """Vòng bụi lan sát đất sau cú va."""
 if t<=0 or t>=life:return
 u=t/life;R=power*(1-(1-u)**2.4)
 for k in range(n):
  a=k*2*pi/n+.3*sin(k*7);s=.10+.34*u
  puff(o[0]+R*cos(a),.07+.10*u,o[2]+R*sin(a),s*1.25,s*.55,s*1.25,col,.42*(1-u)**1.1)
def fire(t,o,size,seed=1):
 """Lửa cháy liên tục ở xa, chân cột khói."""
 for j in range(9):
  a=((j/9+t*1.35+seed*.37)%1);w=.35*size*sin(j*2.4+seed)
  h=1-a
  puff(o[0]+w*(1-.4*a)+.06*size*sin(t*9+j),o[1]+size*(.12+1.05*a),o[2],size*(.30*h+.05),size*(.42*h+.06),size*.2,(1.8,.55+.9*h*h,.12+.4*h**3),.85*h**.7*min(1,a*7))
def embers(t,o,n,seed,box,up=.55,col='ffb35a'):
 rng=random.Random(seed)
 for k in range(n):
  L=rng.uniform(1.6,3.4);a=((t+rng.random()*L)%L)/L;x,y,z=[rng.uniform(-1,1)*b for b in box]
  s=.011*rng.uniform(.6,1.5)*pulse(a)
  if s>.002:ball(I,o[0]+x+.22*sin(t*2.1+k),o[1]+y+up*a*L,o[2]+z+.2*cos(t*1.7+k),s,s,s,col,-1)
def papers(t,o,n,seed,box,wind=(.55,0,.35)):
 """Lá cây bay lật theo gió (thay giấy bay theo yêu cầu của Minh)."""
 rng=random.Random(seed)
 for k in range(n):
  L=rng.uniform(4,7);a=(t+rng.random()*L)%L;x,y,z=[rng.uniform(-1,1)*b for b in box];w=rng.uniform(2.2,4.4);c=rng.choice(['6f9a3c','8bb04a','c9a53a','d98a35','577f38'])
  h=max(.02,o[1]+y+1.2-.42*a+.16*sin(w*a+k))
  still=h<=.021;g=rng.uniform(.8,1.25)
  m=M(o[0]+x+wind[0]*a+.22*sin(w*a),h,o[2]+z+wind[2]*a,ry=k+(0 if still else w*.4*a),rx=0 if still else .9*sin(w*a+k),rz=0 if still else .7*cos(w*.8*a),s=g)
  for i,(d,e) in enumerate(((-.034,.030),(.0,.042),(.036,.034),(.066,.018))):ball(m,d,.004*(i%2),0,.034,.005,e,c,0)
  rod(m,(-.105,0,0),(.075,.006,0),.0045,'6b5a2c',0)
def box_(m,a,b,c,col,o):put('b',m@M(s=(a,b,c)),col,o)
def shake(f,events):
 """Rung máy tắt dần. events: (khung, lực m, thời gian giảm tính bằng khung)."""
 d=np.zeros(4)
 for e,a,L in events:
  t=f-e
  if t<0 or t>L*4:continue
  k=a*math.exp(-t/L)
  d+=k*V([sin(t*2.3+e)+.5*sin(t*4.1),1.2*cos(t*2.7+e)+.5*sin(t*4.7),.5*sin(t*1.9),.22*sin(t*2.05+1)])
 finish.jolt=d
#--- Lớp phủ 2D
def glint(im,q,size,power,col=(1.,.93,.74),spin=.0):
 """Chớp sao tại một điểm trên khung, cộng sáng."""
 if power<=.01:return im
 h,w=im.shape[:2];R=int(size*h);x,y=q
 x0,x1,y0,y1=max(0,x-R),min(w,x+R),max(0,y-R),min(h,y+R)
 if x0>=x1 or y0>=y1:return im
 Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);X=(X-x)/R;Y=(Y-y)/R
 c,s=cos(spin),sin(spin);X,Y=X*c-Y*s,X*s+Y*c;r=np.sqrt(X*X+Y*Y)
 def ray(a,b,l):return np.exp(-np.abs(b)*(58+40*np.abs(a)))*np.clip(1-np.abs(a)/l,0,1)**1.6
 d=(X+Y)*.7071;e=(X-Y)*.7071
 g=1.5*ray(X,Y,1.)+1.5*ray(Y,X,1.)+.8*ray(d,e,.5)+.8*ray(e,d,.5)+1.3*np.exp(-(r*9)**2)+.28*np.clip(1-r,0,1)**3
 out=im[y0:y1,x0:x1].astype(np.float32)+255*power*g[...,None]*np.float32(col)
 im=im.copy();im[y0:y1,x0:x1]=np.clip(out,0,255).astype(np.uint8);return im
def lift(im,k,col=(1.,.95,.84)):
 """Loé sáng cả khung trong một, hai khung hình."""
 return im if k<=.01 else np.clip(im*(1+.8*k)+np.float32(col)*70*k,0,255).astype(np.uint8)
def rush_lines(im,q,k,seed):
 """Vệt lao từ rìa khung về phía cú va."""
 if k<=.02:return im
 rng=random.Random(seed);h,w=im.shape[:2];o=np.zeros((h//2,w//2,3),np.uint8)
 for j in range(34):
  a=rng.uniform(0,2*pi);r0=rng.uniform(.46,.70)*h/2;r1=r0+rng.uniform(.12,.40)*h/2
  p=lambda r:(int(q[0]/2+r*cos(a)),int(q[1]/2+r*sin(a)))
  cv2.line(o,p(r0),p(r1),(255,246,222),rng.choice([1,1,2,3]),cv2.LINE_AA)
 return cv2.addWeighted(im,1,cv2.resize(cv2.GaussianBlur(o,(0,0),1.1),(w,h)),.55*k,0)
def crisp(im,k=.55):
 """Làm nét vân nhỏ sau khi trộn lát, chặn quầng sáng quanh viền mực."""
 a=np.asarray(im,np.float32);d=a-cv2.GaussianBlur(a,(0,0),1.15*H/1920);d=np.clip(d,-26,26)
 return np.clip(a+k*d,0,255).astype(np.uint8)
#--- Nhoè chuyển động: trộn nhiều lát trong nửa khung màn trập
def shutter(fn,n):
 def go(f):
  k=n(f) if callable(n) else n
  if k<=1:return crisp(fn(f))
  s=np.zeros((H,W,3),np.float32)
  for i in range(k):s+=fn(f+.55*(i/k))
  return crisp(s/k+.5)
 return go
