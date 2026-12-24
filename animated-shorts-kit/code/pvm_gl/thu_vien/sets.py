from equipment import t54_843,t59_390,torus,hull,tread,wheel,airframe,insignia
from environment import street,grounds,tree,skyline,hall,gallery,study,airport
from cast import *
def map_room(t):
 study()
 box(I,0,-.1,-2,12,.1,10,'935233')
 box(I,0,2.4,-3,11,4.4,.1,'c9964a')
 for j in range(14):box(I,0,.004,-3+j*.47,10,.004,.007,'553533',0)
 for j in (-1,1):
  box(I,4*j,1.9,-2.6,1.58,1.86,.28,'623333')
  for h in range(5):
   box(I,4*j,.22+h*.711,-2.27,1.51,.041,.35,'472637')
   for k in range(12):
    box(I,4*j-1.28+k*.229,.571+h*.711,-2.23,.093,.23+.06*sin(k),.196,['663659','d39035','404a54'][k%3])
 box(I,0,2.38,-2.8,1.38,1.52,.125,'532c2d')
 box(I,0,2.38,-2.65,1.28,1.398,.046,'e5cea2')
 box(I,-2.48,2.48,-2.05,.679,1.6,.048,'ffe9b7',-1)
 for j in range(11):
  box(I,-2.48,1.18+.262*j,-1.93,.69,.029,.05,'7b4743')
  box(I,-2.6+.396*j,.011,.12,.077,.004,1.73,'d59a53',0,ry=.64)
 for i in range(3):
  box(M(0,3.98,-.86,ry=t*4+i*2*pi/3),.88,0,0,.88,.06,.152,'4f2d2c')
 rod(I,(0,3.96,-.86),(0,4.9,-.86),.05,black)
 box(I,-1.81,.77,.35,1.04,.081,.586,'67342e')
 for j in (-1,1):
  for k in (-1,1):box(I,-1.81+j*.87,.36,.35+.47*k,.055,.36,.055,'582836')
 box(I,1.71,.97,-1,.434,.66,.143,'75352b')
 ball(I,1.71,.52,-.7,.451,.18,.46,'663531')
def phone(p,u):
 q=p@M(y=.135*pulse((u-.77)*5),rz=.034*sin(84*u))
 box(q,0,.144,0,.412,.14,.306,'8e2130',3)
 cyl(q,0,.287,0,.211,.019,.21,'e8b553')
 for j in range(10):cyl(q,.157*cos(j*.628),.31,.157*sin(j*.628),.031,.01,.031,black)
 a=pulse((u-.18)*1.65)
 r=q@M(.38*a,.414+.69*a,-.12,rz=a*1.33+sin(u*88)*.091+2*pi*ease((u-.77)*4.4))
 rod(r,(-.346,0,0),(.346,0,0),.064,'471b29',2)
 for j in (-1,1):ball(r,j*.34,-.043,0,.144,.127,.149,'572437',2)
 prev=(-.41,.103,0)
 for j in range(20):
  k=(j+1)/20;pt=(-.45-.19*sin(k*pi)+.04*cos(61*k+u*27)+k*.43*a,.13+k*(.26+a*.436),.022*sin(61*k))
  rod(q,prev,pt,.016,black,0);prev=pt
def corridor(t,z):
 gallery()
 box(I,0,4.81,0,7,.106,32,"3d2a51")
 box(I,0,-.12,-6,5,.12,23,'87513a')
 box(I,0,.006,-6,1.19,.007,22,'942542')
 box(I,0,3,-17,5,3,.1,'5b3a8c')
 for s in (-1,1):
  box(I,3.35*s,2.4,-5,.1,2.4,22,'69406c')
  box(I,1.097*s,.018,-6,.028,.004,22,gold)
  for i in range(-4,5):
   q=M(3.13*s,0,i*3.512)
   box(q,0,1.3,0,.136,1.3,.77,'492740')
   ball(q,0,2.56,0,.13,.75,.77,'492740')
   ball(q,-s*.31,1.244,.558,.077,.077,.077,gold)
   ball(q,-.21*s,2.27,1.63,.155,.32,.146,'ffd275' if int(t*24)%6!=4 else 'd5a157',-1)
   box(q,0,.26,1.65,.11,.25,.899,'432339')
def runway(t):
 box(I,0,-.135,0,105,.13,100,'735969')
 for j in range(-12,13):
  box(I,j*3,.012,2.08,.85,.012,.1,white)
  box(I,j*4,.012,-4,.51,.012,.083,'dca26b')
 airport()
 for side in [-1,1]:
  for j in range(-16,11):
   x=j*4.82;z=side*8.2
   ball(I,x,.11,z,.082,.074,.082,'67bfff',-1)
   if j%4==0 and side<0:
    rod(I,(x,0,z*1.66),(x,5.76,z*1.66),.048,'4a5163')
    box(I,x,5.74,z*1.66,.451,.14,.15,'474358')
    box(I,x,5.72,z*1.66-side*.152,.411,.104,.03,'ffe5af',-1)
 for j in range(-5,6):
  for k in range(9):box(I,j*7.92+(k-4)*.73,2.39,-18.12,.217,.077,.02,'ffc670' if (k+j)%5 else '8ec5ff',-1)

 rod(I,(13,0,-10),(13,4,-10),.055,white)
 for j in range(6):cyl(I,13+j*.245,4-.076*j+.083*sin(t*6+j),-10,.23-j*.02,.135,.23-j*.02,red if j%2 else white,rz=1.52)
def stair_detail():
 # Checker-plate ridges, bolted stringers, mid rails, bracing and wheels.
 for i in range(10):
  x=7.49-.345*i;y=(i+1)*.188
  for k in range(9):
   for l in range(3):box(I,x-.10+.085*l,y+.003,1.99+(k-4)*.126,.026,.004,.007,'d3d6cf',0,ry=.7 if (k+l)%2 else -.7)
  for z in (1.352,2.628):
   for dx in (-.07,.07):cyl(I,x+dx,y-.06,z,.017,.012,.017,'d8d3c0',0,rx=pi/2)
 for z in (1.39,2.59):
  rod(I,(7.66,.47,z),(4.39,2.25,z),.022,'c9c2a8')
  for i in (0,3,6,9):
   x=7.49-.345*i;y=(i+1)*.188
   cyl(I,x,y-.08,z,.058,.012,.058,'8a8f98',.3)
   ball(I,x,y+.79,z,.047,.047,.047,'efe3bf',.4)
  rod(I,(3.64,.25,z),(4.39,1.70,z),.024,'8a8f98',.3);rod(I,(4.39,.25,z),(3.64,1.70,z),.024,'8a8f98',.3)
  for x in (3.64,4.39):
   for s in (-1,1):cyl(I,x,.163,z+.076*s,.075,.008,.075,'b9b39c',0,rx=pi/2)
 for x in (3.64,4.39):rod(I,(x,.62,1.39),(x,.62,2.59),.028,'8a8f98',.3)
 for k in range(12):
  for l in range(5):box(I,3.56+.085*k,1.883,1.921+(l-2)*.25,.026,.004,.007,'d3d6cf',0,ry=.7 if (k+l)%2 else -.7)
def stairs():
 stair_detail()
 for i in range(10):
  x=7.49-.345*i;y=(i+1)*.188
  box(I,x,y-.047,1.99,.174,.047,.611,'b4b7b1')
  box(I,x+.167,y,1.99,.018,.021,.618,'e6ad3b',0)
 box(I,4.023,1.819,1.921,.541,.061,.722,'9c9689')
 for z in [1.39,2.59]:
  for k in range(10):
   box(I,7.494-.345*k,.112+k*.188,z,.193,.108,.034,'a8b2c1',.35,rz=-.49)
  rod(I,(7.69,.006,z),(4.39,1.792,z),.083,'545865')
  rod(I,(7.66,.88,z),(4.39,2.66,z),.039,'efe3bf')
  for i in [0,3,6,9]:
   x=7.49-.345*i;y=(i+1)*.188
   rod(I,(x,y-.11,z),(x,y+.788,z),.032,'efe3bf')
  for x in [3.64,4.39]:
   rod(I,(x,.154,z),(x,1.84,z),.046,iron)
   cyl(I,x,.163,z,.161,.072,.161,black,rx=pi/2)
def flag(p,t,scale=1,can=True):
 q=p@M(s=scale)
 if can:rod(q,(0,-1.88,0),(0,.46,0),.022,'565451')
 fabric(q,t)
 ball(q,0,.489,0,.035,.035,.035,'c7943d',0)
def rider(p,t,motor=False):
 # Travel is local +Z. Spokes, pedals and hands use the same rider frame.
 shade='7c3534' if motor else '39515b'
 r=.323 if motor else .369
 for i in (-1,1):
  q=p@M(0,r,i*.526,ry=pi/2)
  torus(q,r-.024,.044 if motor else .024,'28222b',22)
  torus(q,r-.063,.016,'bab9a7')
  for n in range(7):
   a=n*pi/7+t*6.5
   x,y=(r-.064)*cos(a),(r-.064)*sin(a)
   rod(q,(x,y,0),(-x,-y,0),.006,'b9b7be',0)
  cyl(q,0,0,0,.098 if motor else .052,.081,.098 if motor else .052,'545354',0,rx=pi/2)
  rod(p,(0,r,i*.526),(0,.444,.027),.031,shade)
  rod(p,(0,r,i*.526),(0,.92,.416 if i==1 else -.062),.032,shade)
 rod(p,(0,.366,.06),(0,.92,-.064),.03,shade)
 rod(p,(0,.366,.06),(0,.921,.416),.028,shade)
 rod(p,(0,.847,.423),(0,1.149,.522),.031,'b9b7be')
 rod(p,(-.265,1.149,.522),(.265,1.149,.522),.023,black)
 box(p,0,.903,-.086,.142,.048,.277 if motor else .161,black)
 if motor:
  ball(p,0,.714,.179,.174,.176,.308,'ad4933')
  box(p,0,.471,.058,.139,.113,.168,'65584a')
  cyl(p,0,1.041,.559,.124,.081,.124,'eed8a7',rx=pi/2)
  box(p,0,.738,-.434,.172,.09,.231,'8a372c')
  rod(p,(-.157,.329,.177),(-.158,.358,-.769),.045,'676660')
 human(p,'civil',phase=0 if motor else t*5.6,rider=True,coat='d3ae77' if motor else 'ecdfc7',turn=.23*sin(1.7*t))

def early_street(t,u):
 p=M(3.18,0,-6.9,s=.87)
 box(p,0,.62,0,.807,.305,1.96,'447794')
 box(p,0,.922,0,.82,.025,1.972,'c8d1ce')
 box(p,0,1.174,-.13,.679,.244,1.049,'304955')
 box(p,0,1.45,-.13,.72,.045,1.081,'cfddd9')
 box(p,0,.418,2,.855,.068,.062,'b7c7c7')
 box(p,0,.7,1.969,.43,.113,.028,'283742')
 for k in range(4):box(p,0,.629+.052*k,2,.424,.009,.012,'afbabc')
 for i in [-1,1]:
  cyl(p,i*.604,.707,1.982,.127,.041,.127,'ffe6a8',rx=pi/2)
  for z in [-1.15,-.17,.884]:box(p,i*.681,1.18,z,.028,.245,.031,'b6caca')
  for z in [-1.26,1.26]:
   cyl(p,i*.742,.342,z,.34,.123,.34,'292830',rz=pi/2)
   cyl(p,i*.871,.342,z,.19,.02,.19,'bcbab2',rz=pi/2)
 for x,z,motor in [(3.45,-2.11,True),(2.35,-.75,False),(-3.76,-2,False)]:
  rider(M(x,0,z+u*(4.28 if motor else 2.62),s=.779),t,motor)
 for j in range(13):
  z=2.4-j*1.38
  x=4.37+.32*sin(9*j)
  human(M(x,.014,z,ry=-1.18,s=.71+.065*cos(j)), 'hat' if j%4==0 else 'civil',coat=['d3d7d2','90716a','525863','e5cfab'][j%4],variant=j,turn=.31*sin(1.88*t+j),phase=t*3+j)
 for k in range(3):human(M(-3.7+.64*k,0,-6.46+k*.611+u*1.16,ry=.25,s=.78),'civil',t*7+k,.42,coat='a3b4ad')

@lru_cache(None)
def crowd_places():
 # Seeded marks, then pushed apart until no two heads share space.
 rng=random.Random(1975)
 marks=[]
 for j in range(86):
  i=1 if j%2 else -1
  z=3.3-(j//2)*.403+rng.uniform(-.226,.226)
  x=i*(2.18+.87*((j//2)%3)+rng.uniform(-.27,.27))
  if z>1.38 or z<-9.3:x*=.52+.38*rng.random()
  if -7.45<z<.68:x=i*(2.52+.72*((j//2)%3)+.086*sin(j*2.1))
  marks.append([x,z,rng.uniform(.64,.852)])
 fixed=[(-1.91+.547*j,2.64+.698*sin(j*2.53),.29) for j in range(8)]
 fixed+=[(4.636,-1.39,.48),(-4.64,-5.75,.48),(3.98,-9.3,.48)]
 for step in range(400):
  worst=0
  for j,a in enumerate(marks):
   side=1 if j%2 else -1
   for k in range(len(marks)+len(fixed)):
    if k==j:continue
    b=marks[k] if k<len(marks) else fixed[k-len(marks)]
    need=.405*a[2]+(.405*b[2] if k<len(marks) else b[2])
    dx,dz=a[0]-b[0],a[1]-b[1];d=max(.001,sqrt(dx*dx+dz*dz))
    if d>=need:continue
    worst=max(worst,need-d);w=(need-d)*(.5 if k<len(marks) else 1)
    a[0]+=dx/d*w;a[1]+=dz/d*w
    if k<len(marks):b[0]-=dx/d*w;b[1]-=dz/d*w
   # Keep the tracks clear and stay on this side of the avenue.
   if -7.7<a[1]<.9:a[0]=side*max(2.3,abs(a[0]))
   a[0]=max(-5.6,min(5.6,a[0]))
  if worst<.004:break
 return marks
def crowd(t):
 # Loosely grouped spectators, leaving the tracks and the gun clear.
 for j,(x,z,size) in enumerate(crowd_places()):
  i=1 if j%2 else -1
  # Reaction moves from the near group to the back. Neighbours lead and echo.
  seconds=t-1952/24
  delay=.067*(3.35-z)+.13*(i>0)+.071*(j%3)+.03*sin(j*23)
  dt=seconds-delay
  eyes=ease(dt/.095)
  glance=ease((dt-.075)/.22)
  gather=pulse((dt-.13)/.28)
  cheer=ease((dt-.244)/.278)
  reply=pulse((dt-.45)/.69)
  settle=ease((dt-1.01)/.58)
  yaw=-i*(.69+.68*glance)+.36*sin(7*j)+.16*reply
  lift=.12+.074*sin(j+t*3)
  if j%3 or j%5==2:lift+=cheer*(1.14+.31*sin(dt*8+j)-.32*settle)
  jump=(.079+.053*(j%4))*pulse((dt-.324)/.429)**1.2 if j%3 else 0
  actor=M(x,jump,z,ry=yaw,s=size)
  col=['d7cab1','779b96','fff0ca','b69271','775778','955645','6386a4','e5dfce'][j%8]
  wave=(.82+.158*sin(dt*11+j))*cheer if j%4 in (0,1) else 0
  wrist=human(actor,'hat' if j%5==1 else 'civil',variant=j,coat=col,reach=lift,phase=dt*7+j,turn=i*(.32-.66*glance+.26*reply),wave=wave,look=-i*(eyes-glance),blink=pulse((dt-.09)/.129),emotion=cheer*(.49+.51*pulse((dt-.29)*1.41))*(1-.73*settle) if j%6!=0 else 0,landing=.39*gather+.24*pulse((dt-.754)/.189),return_hand=True)
  if j%5==2:
   flag(M(*wrist,rz=i*(1.13*(1-cheer)+.272*sin((dt-.12)*6+j)),ry=yaw+i*.84)@M(y=.796),t,.476)
  if j in (13,38):human(actor@M(0,1.714-.07*gather,0,s=.56),'civil',coat='d7613d',wave=cheer,emotion=reply)
 for x,z in [(4.636,-1.39),(-4.64,-5.75),(3.98,-9.3)]:
  rider(M(x,0,z+.43*sin(t*1.9),ry=.26,s=.726),t,x<0)
 for j in range(8):
  p=M(-1.91+.547*j,0,2.64+.698*sin(j*2.53),ry=pi+.42*sin(j),s=.66+.08*cos(j*3.57))
  dt=t-1952/24-.09*abs(j-3)
  human(p,'hat' if j%3==1 else 'civil',variant=j,coat=['ad6f58','ede7d6','566876'][j%3],reach=.09+ease(dt/.37)*(1+.376*cos(t*5+j)),turn=.2*sin(j+dt*5),wave=ease((dt-.23)/.4) if j%2 else 0)
def city(t,people=False):
 street(people)
 if people:crowd(t)
def palace_detail(p):
 # Window bars, sills, pilaster caps, slab joints, eaves and door furniture.
 for h in range(3):
  y=.85+1.23*h
  for i in range(-20,21):box(p,.42*i+.21,y,2.997,.012,.484,.012,'d8cdb4',0)
  for dy in (-.17,.20):box(p,0,y+dy,2.997,8.55,.011,.011,'d8cdb4',0)
  box(p,0,y-.50,3.04,8.6,.022,.07,'fff3d9',.4)
  # Curtains and dark rooms behind some panes.
  for i in range(-20,20):
   k=(i*37+h*53)%7
   if k<3:box(p,.42*i+.42,y+.10*(k==1),2.991,.085+.05*(k==2),.37-.10*(k==1),.004,('d9c9a4','a7b7ad','c4a27c')[k],0)
  for i in range(-10,11):
   for dy in (.12,-.12):box(p,.84*i,.26+1.23*h+dy,3.60,.40,.010,.012,'cdb58f',0)
   box(p,.84*i+.42,.26+1.23*h,3.609,.007,.108,.004,'a8957a',0)
 for i in range(-10,11):
  x=.84*i
  for y in (.52,1.10,2.33,3.56,3.90):box(p,x,y,3.29,.070,.028,.122,'fff1d2',.4)
  box(p,x,2.21,3.362,.011,1.66,.006,'cbb794',0)
 for k in range(-36,37):box(p,.245*k,3.835,3.50,.055,.036,.075,'efe0c2',0)
 for z,y in ((3.63,4.10),(3.63,3.92)):box(p,0,y,z,9.12,.014,.018,'cbb794',0)
 for k in range(-11,12):box(p,.8*k,4.0,3.615,.006,.13,.004,'b8a586',0)
 for j in (-8,-6,-4,-2,0,2,4,6,8):box(p,.319*j,4.56,2.352,.010,.24,.008,'d8cdb4',0)
 for j in (-1,0,1):
  for s in (-1,1):
   for k in range(4):box(p,j*.847+s*.18,.42+.27*k,3.447,.13,.10,.007,'5f7f86',0)
  box(p,j*.847,1.50,3.42,.40,.035,.09,'c4a354',.4)
 for s in (-1,1):
  # Planters and lamps at the foot of the steps.
  box(p,s*3.15,.17,4.75,.24,.17,.24,'d9c6a2',.6);box(p,s*3.15,.35,4.75,.27,.025,.27,'f4e6c8',.4)
  for k in range(9):low(p,s*3.15+.15*cos(k*2.4),.46+.07*(k%3),4.75+.15*sin(k*2.4),.13,.13,.13,('528141','6f9a3e','457433')[k%3],0)
  cyl(p,s*2.55,.62,4.85,.024,.58,.024,iron,.3);ball(p,s*2.55,1.25,4.85,.10,.12,.10,'ffe495',-1)
 for i in range(6):box(p,0,.095+.08*i,5.215-.24*i,2.87,.010,.014,'fff3da',0)
def palace(p,wide=False):
 grounds(p,wide)
 palace_detail(p)
 box(p,0,2,0,8.89,2,2.88,'f8e4b9')
 for h in range(3):
  box(p,0,.85+1.23*h,2.921,8.57,.484,.067,'43585c')
  box(p,0,.26+1.23*h,3.14,8.925,.11,.467,'edd7b6')
 # Three courses of tapered concrete screens and recessed central balcony.
 for i in range(-10,11):
  x=.84*i
  box(p,x,2.21,3.26,.048,1.73,.099,'ffeac5')
  if abs(i)>=8:
   box(p,x,2.41,3.17,.394,1.08,.084,'efe4ca')
   box(p,x,2.41,3.28,.163,.846,.034,'344e62')
   for h in [1.93,2.61]:box(p,x,h,3.34,.181,.072,.04,'716859')
 for i in range(-7,7):
  if -1<=i<1:continue
  for k in range(4):
   x=.84*i+.105+k*.21
   for h in [1.638,2.252,2.866]:
    for j in (-1,1):
     cone(p,x,h+.171*j,3.275,.108,.163,.095,'f5ebd5',0,rz=pi if j>0 else 0)
    cyl(p,x,h,3.275,.027,.136,.039,'f5ebd5',0)
 for h in [1.32,1.944,2.56,3.18,3.53]:
  for j in [-1,1]:box(p,j*3.81,h,3.259,2.96,.033,.104,'eee5d4')
 for h in [2.02,2.99]:
  box(p,0,h,3.54,1.21,.073,.443,'efe6d6')
  if h<2.99:
   box(p,0,h+.243,3.94,1.21,.023,.026,'373637')
   for k in range(-10,11):box(p,.117*k,h+.137,3.93,.012,.12,.014,iron,0)
 for j in (-1,1):
  for i in range(6):
   x=j*(3.35+.71*i)
   rod(p,(x,4,1),(x,4.73,1),.029,'725034')
   for k in range(7):low(p@M(x,4.74,1,ry=k*.897),.115,0,0,.183,.046,.065,'528141',0,rz=.27)
 box(p,0,4,0,9.1,.135,3.611,white)
 box(p,0,4.487,0,3.047,.462,2.3,'cfbe99')
 box(p,0,4.96,0,3.26,.08,2.49,white)
 for i in range(6):box(p,0,.04+.04*i,4.95-.24*i,2.86,.05+.04*i,.276,'e6d4b6')

def tank_detail(p):
 # Weld beads, bolts, grab handles, fuel straps, deck grilles, tools and dried mud.
 def rim(a,y,r=1.0):return 1.199*r*sin(a),y,-.167+1.455*r*cos(a)
 for k in range(44):
  a=k*2*pi/44;x,y,z=rim(a,1.52,.998)
  low(p,x,y,z,.036,.013,.036,'8b995a',0)
 for j in (-1,1):
  for k in range(3):
   a=j*(1.15+.42*k);x,y,z=rim(a,1.76,.955)
   b=a+.17;x2,y2,z2=rim(b,1.76,.955);o=.075
   A=(x+o*sin(a),y,z+o*cos(a));B=(x2+o*sin(b),y2,z2+o*cos(b))
   rod(p,(x,y,z),A,.015,'8b995a',.3);rod(p,(x2,y2,z2),B,.015,'8b995a',.3);rod(p,A,B,.015,'8b995a',.3)
  for k in range(16):
   cyl(p,j*(1.21+.40),1.099,-2.17+.268*k,.017,.010,.017,'a0a56c',0)
   cyl(p,j*(1.21-.36),1.099,-2.17+.268*k,.017,.010,.017,'a0a56c',0)
  # Mud thrown up on the skirts and hull sides.
  for k in range(46):
   u=(sin(k*12.9898+j)*43758.5453)%1;w=(sin(k*78.233+j)*12543.123)%1
   low(p,j*1.664,.992+.03*w,-2.1+4.1*u,.006,.006+.016*w,.012+.035*w,('6d6440','7d7048','5f5a3a')[k%3],0,rx=.5*(w-.5))
  for s in (-1,1):
   box(p,j*.70,.90,2.045,.055,.075,.03,'3c4434',.4);torus(p@M(j*.70,.86,2.09),.052,.017,'807c67',14)
  ball(p,j*.80,1.215,1.80,.105,.105,.07,'3c4434',.5);ball(p,j*.80,1.215,1.855,.080,.080,.035,'f3e7b8',0)
  for k in range(5):rod(p,(j*.80-.11+.055*k,1.10,1.90),(j*.80-.11+.055*k,1.33,1.90),.007,'29332a',0)
 # Engine deck louvres.
 for k in range(9):box(p,0,1.275,-1.20-.082*k,.62,.012,.022,'2d352a',0,rx=.45)
 for s in (-1,1):box(p,s*.65,1.275,-1.53,.022,.020,.39,'8b995a',.3)
 # Shovel and crowbar strapped to the left guard, barrel bands.
 rod(p,(-1.52,1.12,.95),(-1.52,1.12,1.72),.019,'8a5a34',.3);box(p,-1.52,1.12,1.83,.065,.010,.10,'59605c',.4)
 rod(p,(-1.42,1.115,.95),(-1.42,1.115,1.85),.013,'59605c',.3)
 for z in (1.15,1.55):box(p,-1.47,1.135,z,.10,.010,.018,'514937',0)
 for k in range(6):
  a=k*pi/3;cyl(p,-.419+.31*cos(a),2.20,-.319+.31*sin(a),.020,.012,.020,'a0a56c',0)
 box(p,-.05,1.86,1.02,.05,.035,.05,'29332a',.3);cyl(p,.23,1.77,1.30,.035,.03,.035,black,0,rx=pi/2)
def tank(p,t,n,dist=0,depart=False):
 hull(p)
 if n!=843:tank_detail(p)
 (t54_843 if n==843 else t59_390)(p)
 for j in [-1,1]:
  q=p@M(1.195*j,.508,0)
  box(q,0,0,0,.29,.428,1.997,'272831')
  for k in range(5):
   w=q@M(0,0,(k-2)*.884,rx=dist/.438)
   for r,col,scale in [(.444,'28242a',.383),(.357,'5d6843',.397),(.149,'29332a',.404),(.082,'81905a',.419)]:
    cyl(w,0,0,0,r,scale,r,col,rz=pi/2)
   wheel(w,j,10 if n==843 else 12)
  L=3.54*2+pi*.934
  for k in range(43):
   s=(k*L/43-dist)%L
   if s<3.54:z,y,a=s-1.77,-.467,0
   elif s<3.54+pi*.467:
    a=(s-3.54)/.467;y=-.467*cos(a);z=1.77+.467*sin(a)
   elif s<7.08+pi*.467:z,y,a=1.77-(s-3.54-pi*.467),.467,pi
   else:
    a=pi+(s-7.08-pi*.467)/.467;y=-.467*cos(a);z=-1.77+.467*sin(a)
   tread(q@M(0,y,z,rx=-a),j,k)
 box(p,0,.798,-.16,1.047,.464,1.864,'414d35')
 box(p,0,.867,1.822,1.022,.362,.21,'465736')
 if n is not None:insignia(p,n)
 cyl(p,0,1.719,2.42,.103,1.83,.103,'56623e',2,rx=pi/2)
 for z in [1.31,1.46,3.96,4.223]:cyl(p,0,1.719,z,.135,.067,.135,olive,rx=pi/2)
 cyl(p,0,1.719,4.295,.091,.017,.091,black,rx=pi/2)
 cyl(p,-.421,2.196,-.32,.327,.009,.327,black)
 cyl(p,.59,1.266,1.431,.257,.02,.258,'4d593e')
 cyl(p,.59,1.29,1.431,.219,.007,.222,black)
 human(p@M(.59,.73,1.431,s=.513),'crew',driver=True)
 if n==843:
  if not depart:
   commander843(p@M(-.421,1.61,-.32,ry=-1.32,s=.666),t,.666,0,turn=1.24+.07*sin(t*2),mounted=True)
 else:
  human(p@M(-.421,1.61,-.32,ry=.069*sin(t*2),s=.666),'crew',phase=t*3,blink=int(int(t*24)%51<2))
  flag(p@M(-.58,3.46,-.86,ry=.39*sin(t*.9)+.36),t*1.65,.896)

def commander843(m,t,size,walk,turn=0,mounted=False,release=1,tilt=.19,transfer=0,pole=None,steps=None,landing=0,air=0,vui=0):
 # The pole is grasped in local hand space from turret through the hall.
 phase=t*15.8
 frame=t*24
 scan=ease((frame-1514)/3)-ease((frame-1529)/6)
 effort=pulse((frame-1525)/18)+pulse((frame-1549)/13)
 hand=human(m,'crew',phase,walk,air=air,emotion=max(effort,vui),look=-scan+.57*air,coat='697343',commander=True,grip=True,steps=steps,landing=landing,turn=turn-.234*pulse((frame-1518)/17),blink=max(pulse((frame-1552)/4),int(int(t*24)%77<2)))
 wind=.043*sin(phase-.47)*walk
 mast=M(*hand,rz=tilt+wind,rx=.12*walk)@M(y=(1.46+.468*(1-release))*size)
 if mounted:mast=M(*hand)@M(y=1.928*size)
 if pole is not None:
  target=V(pole)
  mast=M(*((1-transfer)*mast[:3,3]+transfer*target),rz=tilt*(1-transfer))
 flag(mast@M(ry=.99*(1-ease((t*24-1543)/23)) if t*24<1566 else 0),t*1.26,1.22*size)

def dismount843(p,t,f):
 # Each stage starts at the previous contact point: hatch, fender, ground.
 a=ease((f-1512)/15);b=ease((f-1527)/13);c=sat((f-1540)/13)
 run=max(0,f-1553)/24
 x=-.421-.524*a-.42*b-1.06*c-2.16*ease(run/1.32)
 y=1.61+.466*a-.72*b+.28*pulse(b)+.57*c-1.926*c*c
 z=-.32+.408*b+.493*c+max(0,run-.54)*3.23
 angle=-1.32+1.11*ease(run/1.58)
 scale=.666
 compression=.92*pulse((f-1553)/6)+.67*pulse((f-1539)/6)+.34*pulse((f-1524)/5)
 q=p@M(x,y,z,ry=angle,rz=.07*sin(c*pi),s=scale)
 stride=(max(0,run-.12)*5.6,.85,lambda i:0) if run>.12 else None
 commander843(q,t,scale,.51*pulse(b)+.76*ease(run*5),turn=1.24*(1-a)+.37*a,tilt=.2*a,release=a,steps=stride,landing=compression,air=pulse(c)**1.4)
def gate(p,age,side=False):
 # Locked before contact, articulated steel leaves and ballistic rubble after.
 a=ease(age/.72)**.62*(.22 if side else 1);rng=random.Random(91)
 for i in [-1,1]:
  q=p@M(i*2.84,.065*a,0,ry=i*1.25*a)@M(rx=1.523*a)
  for j in range(11):
   for h in [.39,2.44]:
    torus(q@M(-i*(.234+.231*j),h,0),.105,.015,'807c67',10)
  for k in range(12):
   x=-i*(.115+.231*k)
   r=q@M(x,.051,0,rz=a*.122*sin(k),rx=a*.126*cos(k))
   box(r,0,1.41,0,.036,1.39,.049,iron)
   cone(r,0,2.85,0,.048,.112,.052,iron)
   ball(r,0,2.116,0,.067,.071,.077,'988049')
  for h in [.205,.76,2.285,2.59]:box(q,-1.388*i,h,0,1.38,.061,.068,iron)
  # Hộp khoá thép, mặt đồng, đinh tán, lỗ khoá và xích quấn hai cánh.
  lx=-2.716*i
  box(q,lx,.925,0,.128,.168,.108,'5f5a50')
  box(q,lx,.925,.110,.098,.134,.008,'8a6f42',.6)
  for u in (-1,1):
   for w in (-1,1):ball(q,lx+.112*u,.925+.150*w,.110,.013,.013,.010,'a8a08e',.4)
  if i==1:
   cyl(q,lx,.965,.124,.046,.012,.046,'b08d4e',.6,rx=pi/2);ball(q,lx,.972,.134,.014,.014,.006,black,0);box(q,lx,.950,.136,.006,.020,.003,black,0)
   rod(q,(lx-.03,.85,.125),(lx+.05,.85,.125),.012,'8b8577',.5)
  for u in range(7):
   d=.02+.052*u;sag=.05*sin(pi*(u+.5)/7)
   torus(q@M(lx-i*.128+i*d,1.285-sag,.085+.012*(u%2),rx=0 if u%2 else pi/2,rz=.35*cos(u)),.034,.0095,'8f8a7e',10)
  if side and i<0:continue
  x=i*3.194
  for j in (-1,1):
   for k in (-1,1):box(p,x+.237*j,1.71,.207*k,.028,1.61,.029,'3d4845')
  for k in range(8):
   h=.409+.36*k
   torus(p@M(x,h,.218),.151,.017,'62705e',12)
   for j in (-1,1):rod(p,(x+.225*j,h-.18,.222),(x-.225*j,h+.18,.222),.012,'475449')
  for h in [.21,3.165,3.34]:box(p,x,h,0,.312,.054,.312,'435049')
  for j in (-1,1):torus(p@M(x+j*.115,3.528,0),.118,.019,'475449',14)
  rod(p,(x,3.34,0),(x,3.77,0),.051,'435049')
  ball(p,x,3.86,0,.173,.184,.173,'f5dfaa')
  cone(p,x,4.034,0,.241,.102,.241,'475449')
  # The latch shears off the inner edge. The stone pier stays planted.
  if not side and age>0:
   for n in range(16):
    t=max(0,age-rng.uniform(0,.11));h=rng.choice([.73,2.41])
    v=rng.uniform(.5,2.7);dx=rng.uniform(-.43,.27)
    y=max(.034,h+v*t-6.8*t*t)
    d=min(t,(v+sqrt(v*v+27.2*(h-.034)))/13.6)
    low(p,i*(2.84+d*dx),y,d*v,.054,.033,.047,'475449',0,rx=d*n)
def flock(t,y,z):
 for k in range(20):
  dove(M((k%2-.5)*(1+t*2.1+(k%6)*.7),y+(k%7)*.441+t*(.9+.4*sin(k)),z+k%4,ry=pi*(k%2),s=.71),t*14+k)
def road_dust(x,z,t,heading=0):
 pose=M(x,0,z,ry=heading)
 for side in (-1,1):
  for i in range(28):
   age=(t*.83+i*.618)%1
   r=(.05+.18*age)*pulse(age)**.55
   if r<.001:continue
   dx=side*(1.53+.28*age+.074*sin(i*23))
   dz=1.55-(i%8)*.49-1.05*age
   shape('puff',pose,dx,.036+age*.12,dz,r,.54*r,1.84*r,'bd9f7e',.16)
def dust(age):
 if age<=0:return
 rng=random.Random(773)
 for side in [-1,1]:
  for i in range(105):
   dx,dy,dz,delay,r=[rng.random() for j in range(5)]
   a=age-delay*.23
   if a<=0:continue
   x=side*(2.76+(dx-.61)*a*3.6)
   z=a*(dz*3.7-.77)
   if i<60:
    if a>=2.42:continue
    w=(.25+r*.61)*pulse(a/2.42)**.59
    shape('puff',I,x,.063+a*(dy*.81+.15),z,w,w*.68,w*1.21,'d6bb94',.28)
   else:
    y=max(.017,.34+dy*.7+3.1*dy*a-5*a*a)
    b=min(.98,a);size=.012+.031*r
    low(I,side*(2.82+(dx-.45)*b*3.4),y,b*(dz*4.7-.43),size,.68*size,1.68*size,'c5ac87',0,rz=9*b,rx=b*i)
def interior(t,stairs_only=False):
 hall()
 box(I,0,-.08,0,14,.08,14,'d4bba2')
 for j in range(-8,9):
  box(I,0,.001,j*1.51,14,.002,.014,'937e75');box(I,j*1.51,.001,0,.014,.002,13,'937e75')
 box(I,0,4,-6,13,4,.11,'a6794f')
 for i in range(-5,6):
  box(I,i*2.23,3.84,-5.8,.794,3.385,.088,'fff1bb',-1)
  box(I,i*2.23,3.84,-5.65,.043,3.41,.072,'81524a')
  for h in [1,3,5]:box(I,i*2.23,h,-5.62,.792,.044,.056,'76524a')
 for j in (-1,1):
  for k in range(4):cyl(I,j*4.51,3,-4+k*3.36,.249,3,.249,'f4dcba')
 if stairs_only:return
 rod(I,(0,7,0),(0,4.82,0),.028,gold)
 for j in range(14):ball(I,1.077*cos(.449*j),4.71,1.077*sin(.449*j),.135,.276,.135,'fffad1',-1)


@fixed_set
def office():
 box(I,0,-.084,0,10,.084,9,'a91d32')
 box(I,0,2.68,-3.51,9,2.72,.118,'f2e4d1')
 for j in range(-42,42):
  box(I,j*.137,.536,-3.33,.066,.56,.08,'70422c' if j%3 else '87513a',0)
 for y in [.066,1.079]:box(I,0,y,-3.176,8,.056,.12,'352638')
 for k,(w,h,c) in enumerate([(2.45,1.107,'523523'),(2.41,1.058,'b1844e'),(2.32,.994,'ffd993'),(2.294,.973,'618b9d')]):
  box(I,-.832,2.355,-3.312+.061*k,w,h,.039,c,.32)
 for side in [-1,1]:
  x=side*3.65-.63
  box(I,x,2.13,-3.18,.831,1.99,.054,'fff7cf',-1)
  for i in range(13):
   box(I,x, .408+.276*i,-3.004,.827,.036,.119,'c79d75',.35,rx=.32)
  for i in range(8):
   cyl(I,x+side*(.48+.069*i),2.09,-2.861+.076*cos(i*3),.084,2.11,.105,'a91d32')
  box(I,x+side*.721,1.55,-2.68,.294,.055,.037,'d1ab54')
 # Desk panels, inlaid writing pad and upholstered chair.
 q=M(-.93,0,1.084)
 box(q,0,.771,0,1.928,.071,.702,'472637')
 box(q,0,.844,0,1.904,.014,.687,'e3c599')
 box(q,0,.403,.477,1.712,.308,.071,'946237')
 for k in [-1,1]:
  box(q,k*1.675,.398,0,.096,.397,.531,'70422c')
  box(q,0,.398+.279*k,.567,1.68,.018,.022,'b1844e')
  for j in [-1,1]:box(q,k*.193,.426+j*.018,.58,.142,.013,.027,'4d3929')
 box(q,.698,.863,.025,.569,.006,.352,'5a3b35',0)
 for j in range(4):
  a=q@M(.51+.03*j,.874+j*.007,.076,ry=.045*j)
  box(a,0,0,0,.208,.002,.268,'f2dcb3',0)
  for k in range(6):box(a,-.02,.003,-.187+.047*k,.14,.001,.004,'8b7253',0)
 for j in range(2):rod(q,(.943+j*.06,.89,-.16),(1.07+j*.06,.89,.174),.012,'323445')
 box(I,0,.905,-.67,.542,.678,.122,'502b24')
 ball(I,0,1.56,-.67,.541,.372,.116,'502b24')
 ball(I,0,1.332,-.548,.461,.51,.127,'bd643a')
 for j in (-1,1):
  for i in range(8):ball(I,j*.471,.63+.117*i,-.508,.017,.018,.02,'bda061',0)
 lamp=M(-2.59,.86,1.04)
 cyl(lamp,0,.023,0,.17,.021,.139,'c19a57')
 rod(lamp,(0,.03,0),(0,.472,0),.026,'ad9055')
 ball(lamp,.049,.523,0,.329,.112,.131,'2d6553')
 ball(lamp,.052,.467,.037,.268,.032,.106,'ffdf91',-1)
