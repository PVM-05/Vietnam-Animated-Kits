"""Bối cảnh, xe, đồ vật và hàm hỗ trợ dùng chung, tách từ phim chuyen-bay bằng máy. Sửa ở đây, không sửa ngược lại phim cũ."""
from sets import *
from cast import *
from hat import *
from environment import street,house
def glide(x):
 x=sat(x);return x*x*x*(x*(6*x-15)+10)
@fixed_set
def gate_street():
 from environment import house
 skyline(M(0,-.7,-32))
 rng=random.Random(651)
 for j in range(-5,6):
  house(M(4.7*j,0,-24-1.5*cos(j*3.7)),1+(j%3),j)
  if j%2:tree(M(4.7*j,0,-18,s=1.26),j+71,True)
 for side in [-1,1]:
  x=side*6.3
  rod(I,(x,0,-11),(x,7,-11),.083,'53392a')
  box(I,x,6,-11,.76,.063,.061,'53392a')
  for i in range(3):
   def pt(n):return (x*n/10,6.08-.62*cos(n*pi/20),-11+i*.35)
   for n in range(10):rod(I,pt(n),pt(n+1),.016,'29332a',0)
  for i in range(360):
   x=side*rng.uniform(.3,9)
   z=rng.uniform(-5,7);r=rng.uniform(.018,.071)
   if abs(x)<2.7 and i%6:continue
   low(I,x,.01,z,r,.009,r*.42,rng.choice(['876541','a47941','978046','796340']),0,ry=i)
@fixed_set
def front_steps():
 palace(I,wide=False)
 skyline(M(0,-1.78,38,ry=pi),seed=46)
 for i in range(-10,11):
  tree(M(i*3.04,0,26+.96*cos(i),s=1.13+.19*cos(i*12)),i+212,True)
  if i%2==0:tree(M(18,0,i*2.82,s=1.31),i+115,True)
 for j in range(9):
  box(I,0,.001,5.61+j*.51,4.66,.002,.009,'7a6553',0)
@fixed_set
def grand_hall():
 # Two carpeted flights, glazed gallery and green stone columns.
 for x in range(-10,11):
  for z in range(-10,11):
   box(I,x,-.059,z,.496,.058,.496,'dad6bd' if (x+z)%2 else 'b1bcb4',0)
   if (x+z)%2==0:box(I,x,.001,z,.218,.002,.218,'546674',0,ry=pi/4)
 for j in range(-12,13):
  box(I,j*.85,3.31,-9.3,.416,3.39,.081,'b9e0e4',-1)
  box(I,j*.85-.411,3.31,-9.18,.034,3.42,.072,'445357')
 for h in (1.8,3.6,5.4):box(I,0,h,-9.1,10,.055,.072,'426266')
 box(I,0,1.722,-4.97,8.61,.125,3.245,'e1dac1')
 for side in (-1,1):
  box(I,side*8.92,3.21,0,.14,3.29,10,'e9ddc1')
  for k in range(7):
   z=-7.9+2.55*k
   box(I,side*8.68,2.9,z,.08,2.64,1.01,'c5dbda',-1)
   box(I,side*8.54,1.97,z,.07,.083,1.125,'754736')
   box(I,side*8.54,2.98,z,.07,2.62,.035,'625349')
   box(I,side*8.52,.54,z,.023,.42,1.164,'735544')
  for z in (-7,-3.3,1.81,5.77):
   x=5.05*side
   cyl(I,x,3.1,z,.301,3.12,.301,'72b8b7')
   for h in (.12,5.81):cyl(I,x,h,z,.334,.101,.334,'46777c')
   for j in (-1,1):box(I,x+.175*j,3.84,z+.293,.06,.413,.071,'ffeab1',-1)
  for k in range(12):
   x=side*2.86;z=2.75-.398*k;h=.154*(k+1)
   box(I,x,h-.067,z,1.248,.066,.219,'4c4540')
   box(I,x,h-.058,z,.994,.079,.221,'ab1831')
   for j in (-1,1):
    box(I,x+.927*j,h+.023,z,.01,.006,.216,'daa567',0)
    a=x+1.164*j
    rod(I,(a,h,z),(a,h+.706,z),.021,'77b0ad')
    rod(I,(a,h+.627,z+.204),(a,h+.787,z-.204),.044,'763328')
  for j in range(5):
   box(I,side*(j*.79+.25),2.221,-1.69,.019,.374,.023,'496061')
  for z in (-2.89,3.73):
   q=M(side*4.559,1.85 if z<0 else 0,z)
   cyl(q,0,.256,0,.248,.245,.248,'b4926e')
   for k in range(14):low(q,.22*sin(k),.879,.22*cos(k),.117,.512,.173,'528141',0,rz=.51*sin(k))
 for j in (-1,1):
  for k in range(4):
   x=j*(.49+.294*k)
   cyl(I,x,2.003,-2.29,.124,.15,.126,'e4dfcb')
   for h in range(6):low(I,x+.091*sin(h),2.265+.062*sin(k),-2.28+.12*cos(h),.08,.183,.093,'528141',0,rz=.51*sin(h))
 box(I,0,2.607,-1.69,1.65,.032,.038,'763328')
 for i in range(3):
  box(I,0,6.37-i*.142,0,11,.074,11-i*1.9,'e6dabb')
 rod(I,(0,6.15,0),(0,4.92,0),.042,'bb9153')
 for k in range(18):
  q=M(ry=k*pi/9)
  rod(q,(0,4.98,0),(1.192,4.78,0),.027,'bb9153')
  cyl(q,1.169,4.74,0,.085,.213,.085,'ffe6a4',-1)
  ball(q,.731,4.55,0,.082,.187,.083,'ffecba',-1)
@fixed_set
def palace_yard():
 palace(M(0,0,32,ry=pi,s=1.38),wide=True)
 # Keep the approach clear between the gate, fountain and palace steps.
 box(I,0,.006,11.48,11.83,.007,6.92,'6a8745',0)
 for side in (-1,1):
  box(I,side*7.83,.012,21.42,2.96,.015,3.21,'6a8745',0)
  for k in range(7):
   x=side*(4.89+k*.918)
   box(I,x,.047,24.67,.451,.043,.081,'e1c391',0)
   for j in range(3):
    low(I,x+.311*(j-1),.214,24.38,.226,.229,.243,'528141',0)
    ball(I,x+.311*(j-1),.426,24.38,.063,.052,.071,'f1ac65',0)
 
 rng=random.Random(2405)
 for k in range(1047):
  x=rng.uniform(-10.54,10.54);z=rng.uniform(4.67,17.58)
  if -8<x<2 and z<12:continue
  continue
 for k in range(8200):
  x=rng.triangular(-10.5,10.5,0);z=4.62+13.7*rng.random()**1.15
  s=rng.uniform(.085,.135)
  q=M(x,.010,z,ry=rng.uniform(-pi,pi));q[:3,:3]=q[:3,:3]*V([s,s*rng.uniform(.65,1.1),s])
  batches['tuft'].append([*q.T.flat,*rgb(rng.choice(['7f9a3c','8aa644','6b8a37','94a94c','5f7d33'])),0,23])
 def blade(x,y,z,a=.075,b=.12):
  s=rng.uniform(a,b);q=M(x,y,z,ry=rng.uniform(-pi,pi));q[:3,:3]=q[:3,:3]*V([s,s*rng.uniform(.65,1.05),s])
  batches['tuft'].append([*q.T.flat,*rgb(rng.choice(['7f9a3c','8aa644','6b8a37','94a94c','5f7d33'])),0,23])
 for k in range(2600):
  a=rng.uniform(-pi,pi);r=sqrt(rng.uniform(1.86**2,3.56**2));blade(r*sin(a),.105,20.84+.965*r*cos(a))
 for k in range(2600):blade(rng.choice((-1,1))*rng.uniform(4.92,10.75),.026,rng.uniform(18.3,24.2))
 for k in range(70):
  a=k*2*pi/70;r=2.02+.10*(k%2)
  for j in range(3):low(I,r*sin(a)+.05*cos(j*2.1),.20,20.84+r*cos(a)+.05*sin(j*2.1),.035,.028,.035,('e2574b','f6c34a','fff3d6')[k%3],0)
 for k in range(150):
  x=rng.uniform(-9,9);z=rng.uniform(4.8,18)
  for j in range(5):low(I,x+.020*cos(j*1.257),.112,z+.020*sin(j*1.257),.013,.005,.013,'f3e6cf' if k%3 else 'e9b04a',0)
  low(I,x,.117,z,.010,.007,.010,'d98a2b',0)
 skyline(M(35,-2.3,10,ry=-pi/2),seed=78)
 for side in (-1,1):
  for j in range(7):
   tree(M(side*(12.51+.47*sin(j)),0,2.5+j*3.7,s=1.16),311+side*j,True)
  for j in range(8):
   box(I,side*10.91,.046,4.85+j*1.79,.051,.055,.875,'b2a386',0)
  for k in range(14):
   low(I,side*(4.48+k*.431),.21,17.83,.354,.22,.28,'528141',0)
@fixed_set
def avenue_end():palace(M(z=-24))
rng=np.random.default_rng(23)
grain=rng.normal(0,1.13,(H,W)).astype('int16')
yy,xx=np.ogrid[-1:1:H*1j,-1:1:W*1j]
vig=np.uint8(255*(1-.133*(xx**2+yy**2)/2))
paper=cv2.merge([np.uint8(np.clip(vig+grain,0,255))]*3)
def key(f,ks):
 """Đường máy: mỗi đoạn giữa hai mốc tăng giảm tốc êm, cộng một phần trôi đều."""
 for (a,p),(b,q) in zip(ks,ks[1:]):
  if f<=b:
   x=sat((f-a)/(b-a));w=.22*x+.78*glide(x);return V(p,dtype=float)*(1-w)+V(q,dtype=float)*w
 return V(ks[-1][1],dtype=float)
def hop(f,a,b):return pulse((f-a)/(b-a))
def ramp(f,a,b):return ease((f-a)/(b-a))
def flat_case(p,mouth,eat=0):
 """Vali nằm, nắp mở như cái miệng."""
 ink(p,0,.13,0,.50,.13,.33,'7f4025',.012,'b')
 box(p,0,.262,0,.455,.006,.29,'3a1d1a',0)
 for j in range(3):
  # Áo sơ mi gấp, cổ áo và hàng khuy.
  q=p@M(-.29+.29*j,.262,.02*(-1)**j,ry=.06*(-1)**j);c=['d8d2c4','7f97a6','c96f5e'][j]
  ink(q,0,.012,0,.128,.022,.205,c,.008,'b')
  ink(q,0,.045,0,.120,.012,.195,c,.007,'b')
  for i in (-1,1):ink(q,.043*i,.066,-.135,.046,.010,.026,'fff6e2',.006,'b',ry=.5*i)
  for k in range(3):ball(q,0,.060,-.05+.075*k,.010,.006,.010,'3a2a2a',0)
 for i in (-1,1):
  box(p,i*.31,.13,.335,.036,.13,.010,'57342a',.5)
  for y in (.05,.11):brass(p,i*.31,y,.348)
  ink(p,i*.31,.215,.346,.050,.036,.010,'d1ab54',.006,'b')
  box(p,i*.31,.228,.360,.022,.018,.007,'f0d488',0)
  for z in (-1,1):
   for y in (.012,.236):ball(p,i*.482,y,z*.314,.042,.034,.040,'d1ab54',.5)
  cyl(p,i*.13,.13,.335,.036,.010,.036,'d1ab54',.4,rx=pi/2)
  rod(p,(i*.13,.13,.33),(i*.13,.13,.42),.022,'2f1f1a')
 rod(p,(-.13,.13,.42),(.13,.13,.42),.030,'4b2c20')
 for j in range(5):cyl(p,-.09+.045*j,.13,.42,.032,.004,.032,'2f1f1a',0,rz=pi/2)
 q=p@M(0,.27,-.33,rx=-mouth)
 ink(q,0,.055,.33,.505,.055,.335,'ac5f35',.012,'b')
 # Quilted lining with an elastic pocket.
 box(q,0,-.004,.33,.455,.006,.29,'7a3038',0)
 for k in range(-5,6):
  for l in range(-3,4):ball(q,k*.082+.041*(l%2),-.011,.33+l*.082,.008,.004,.008,'e0b46a',0)
 box(q,0,-.012,.20,.44,.006,.13,'8f3c42',.4)
 rod(q,(-.44,-.018,.33),(.44,-.018,.33),.012,'d9b98a',0)
 for i in (-1,1):
  box(q,i*.31,.055,.33,.037,.059,.339,'57342a',.5)
  for z in (0.02,.64):ball(q,i*.486,.09,z,.042,.034,.040,'d1ab54',.5)
  for z in (.10,.24,.42,.56):ball(q,i*.31,.117,z,.012,.007,.012,'d9b45a',0)
def microphones(p,f):
 for x,h,c in [(-.17,.34,'4b4f5c'),(.0,.40,'2f3240'),(.17,.33,'5b4a44')]:
  cyl(p,x,.02,0,.085,.02,.085,'2b2c38')
  rod(p,(x,.02,0),(x*.62,h,-.10),.014,'8d929e')
  ball(p,x*.62,h+.03,-.12,.05,.066,.05,c,2)
  box(p,x*.62,h-.035,-.105,.044,.013,.044,gold,0)
def tv_camera(p,f):
 on=int(f/12)%2==0
 for a in (0,2.1,4.2):rod(p,(0,1.12,0),(.46*sin(a+.5),0,.46*cos(a+.5)),.03,'3a3d4a')
 cyl(p,0,1.15,0,.13,.05,.13,'2b2c38',2)
 box(p,0,1.42,.06,.21,.2,.36,'69707f',3)
 box(p,.215,1.42,.06,.008,.13,.26,'8a92a1',0)
 cyl(p,0,1.42,-.42,.12,.13,.12,'2b2c38',2,rx=pi/2)
 cyl(p,0,1.42,-.55,.095,.02,.095,'7fb3cf',0,rx=pi/2)
 for z in (-.12,.22):cyl(p,0,1.73,z,.15,.035,.15,'4a4f5e',2,rz=pi/2)
 ball(p,.13,1.66,-.27,.032,.032,.032,'ff4034' if on else '6d2320',-1)
def studio_light(p,f):
 rod(p,(0,0,0),(0,2.2,0),.026,'3a3d4a')
 for a in (0,2.1,4.2):rod(p,(0,.4,0),(.32*sin(a),0,.32*cos(a)),.02,'3a3d4a')
 q=p@M(0,2.25,0,rx=.3)
 cyl(q,0,0,-.05,.27,.14,.27,'4a4f5e',2,rx=pi/2)
 cyl(q,0,0,-.2,.235,.012,.235,'fff3c4',-1,rx=pi/2)
@fixed_set
def desk_still():
 # Đồ trên bàn và chi tiết phòng: hộp xì gà, gạt tàn, tách trà, sách, phào tường, tay nắm đồng.
 y=.858
 q=M(.52,y,.86,ry=-.25);ink(q,0,.035,0,.13,.035,.085,'6b3a26',.007,'b');ink(q,0,.078,0,.134,.009,.089,'ac5f35',.006,'b');brass(q,0,.055,.088,.012)
 q=M(.30,y,1.38);ink(q,0,.014,0,.085,.014,.085,'7d8f94',.006,'c');cyl(q,0,.03,0,.064,.004,.064,'39343b',0)
 rod(q,(-.02,.035,0),(.10,.052,.035),.012,'7a4a2c',.4);ball(q,-.026,.034,-.002,.012,.012,.012,'e8743a',-1)
 q=M(-.72,y,1.36);ink(q,0,.008,0,.085,.007,.085,'f4ecde',.006,'c');ink(q,0,.045,0,.046,.034,.046,'f4ecde',.006,'c');cyl(q,0,.080,0,.039,.002,.039,'7a3b1e',0)
 for k in range(5):a0,a1=-1.2+k*.48,-1.2+(k+1)*.48;rod(q,(.046+.026*cos(a0),.045+.024*sin(a0),0),(.046+.026*cos(a1),.045+.024*sin(a1),0),.006,'f4ecde',0)
 for k,(w,c) in enumerate([(.17,'7a3038'),(.155,'35445c'),(.16,'6b3a26')]):
  q=M(-2.30,y+.026+.052*k,.62,ry=.1*(k-1));ink(q,0,0,0,w,.024,.115,c,.006,'b');box(q,.006,0,.004,w-.004,.017,.116,'efe3c4',0)
  for i in (-1,1):box(q,i*w*.6,0,.117,.006,.025,.002,'d1ab54',0)
 # Phào trần, gờ khung tranh, ổ điện nhỏ, nẹp chân tường.
 for h,d,c in [(4.86,.10,'efe0c2'),(4.76,.06,'d9c39c'),(3.72,.035,'d1ab54')]:box(I,0,h,-3.36+d*.5,8.9,.035,d,c,0)
 for i in (-1,1):
  for k in (-1,1):
   for j in range(3):ball(I,-.832+i*(2.36-.09*j*(j<2)),2.355+k*(1.02-.09*(j==2)),-3.08,.07,.06,.03,'d1ab54',.4)
 q=M(-.93,0,1.084)
 for i in (-1,1):
  for h in (.30,.52):
   for k in (-1,1):ball(q,i*.62+k*.09,h,.578,.018,.018,.014,'d1ab54',.3)
   rod(q,(i*.62-.09,h-.012,.600),(i*.62+.09,h-.012,.600),.011,'d1ab54',.3)
  box(q,i*.62,.41,.552,.46,.006,.004,'3a1d1a',0)
  for k in (-1,1):box(q,i*.62+k*.46,.41,.552,.005,.24,.004,'3a1d1a',0)
  ink(q,i*1.915,.771,.690,.022,.075,.022,'d1ab54',.004,'b')
def desk_things(t):
 desk_still()
 for j in range(7):
  a=(j/7+t*.16)%1
  shape('puff',I,.42+.05*sin(a*7+j),.90+.62*a,1.41+.03*cos(a*5),.018+.055*a,.03+.06*a,.018+.05*a,'d9d4d0',.20*(1-a)*min(1,a*8))
@fixed_set
def yard():
 box(I,0,-.12,12,26,.12,34,'b19d7c',0)
 palace_yard()
def smoke(x,z,t):
 for j in range(9):
  a=((j/9+t*.05)%1)
  shape('puff',I,x+1.9*a+.25*sin(j*2.3),.8+6.5*a,z,.35+1.25*a,.35+1.1*a,.35+1.2*a,'5b5563',.62*(1-a)**.8*min(1,a*9))
def loft(name,rings,n=3.4,N=40):
 def pt(i,j):
  z,y,w,h=rings[i];a=j*2*pi/N;c,s=cos(a),sin(a)
  return V([w*np.sign(c)*abs(c)**(2/n),y+h*np.sign(s)*abs(s)**(2/n),z])
 def vx(i,j):
  d=pt(i,j+1)-pt(i,j-1);u=pt(min(i+1,len(rings)-1),j)-pt(max(0,i-1),j)
  return (*pt(i,j),*norm(np.cross(d,u)))
 v=[]
 for i in range(len(rings)-1):
  for j in range(N):
   a,b,c,d=vx(i,j),vx(i,j+1),vx(i+1,j+1),vx(i+1,j);v.extend((a,b,c,a,c,d))
 mesh(name,v)
CHROME='b9b39c'
def xe(p,t,dist,guong=True,den=True,bien=True,trong=False,truoc=True):
 if trong:return noi_that(p,truoc)
 inked('xe_than',p,'34406a',.022,0);inked('xe_noc',p,'34406a',.020,0)
 for s in (-1,1):
  for a,b in [((.60,.90,.95),(.53,1.58,.46)),((.60,.90,-1.55),(.52,1.58,-1.08)),((.66,.92,-.32),(.60,1.60,-.32))]:rod(p,(s*a[0],a[1],a[2]),(s*b[0],b[1],b[2]),.030,'2c3350',1)
  rod(p,(s*.855,.70,-1.75),(s*.855,.70,1.55),.013,CHROME,0)
  rod(p,(s*.79,.915,-1.5),(s*.79,.915,.95),.013,CHROME,0)
  for z in (-.75,.10):box(p,s*.858,.80,z,.012,.014,.075,CHROME,.4)
  for z in (-.32,.62,-1.2):box(p,s*.853,.66,z,.004,.24,.005,'171a2b',0)
  for z in (-1.36,1.32):
   ball(p,s*.76,.42,z,.105,.37,.42,'1c2036',.6)
   w=p@M(s*.75,.31,z,rx=dist/.33)
   cyl(w,0,0,0,.31,.10,.31,'24222b',.8,rz=pi/2);cyl(w,s*.10,0,0,.20,.02,.20,CHROME,.5,rz=pi/2);ball(w,s*.12,0,0,.03,.075,.075,'d8d3c0',0)
   for k in range(6):box(w,s*.118,.13*cos(k*pi/3),.13*sin(k*pi/3),.006,.022,.022,'4a4f5e',0)
  cyl(p,s*.54,.66,2.085,.125,.03,.125,CHROME,.6,rx=pi/2);cyl(p,s*.54,.66,2.112,.098,.012,.098,'fff3c4' if den else '6d7488',-1 if den else 0,rx=pi/2)
  ball(p,s*.62,.68,-2.13,.09,.055,.03,'ff4034' if den else '6d2320',-1 if den else 0)
 for z,s in ((2.16,1),(-2.21,-1)):
  box(p,0,.44,z,.80,.055,.045,CHROME,.8)
  for k in (-1,1):box(p,k*.35,.46,z+.05*s,.035,.095,.03,CHROME,.5)
 for k in range(7):box(p,0,.555+.032*k,2.118,.36,.007,.010,CHROME,0)
 rod(p,(0,.92,.92),(0,1.58,.47),.010,'171a2b',0)
 tay_lai(p)
 if guong:rod(p,(.12,1.49,.36),(.12,1.56,.42),.010,iron,0);box(p,.12,1.47,.35,.10,.028,.012,'8d929e',.5)
LAI=M(-.30,1.075,.36,rx=.62)
def tay_lai(p,sang=False):
 """Vô lăng nghiêng về phía người lái, có trục nối xuống bảng đồng hồ."""
 q=p@LAI;c='4a2f2a' if sang else '3a3540'
 rod(p,(-.30,1.075,.36),(-.30,.90,.62),.022,'3a3540')
 torus(q,.165,.021 if sang else .017,c,24)
 for a in (pi/2,pi/2+2.2,pi/2-2.2):rod(q,(0,0,0),(.158*cos(a+pi),.158*sin(a+pi),0),.011,'b9b39c',0)
 for s in (-1,1):
  cyl(q,0,0,.006*s,.042,.012,.042,'b9b39c',.5,rx=pi/2);cyl(q,0,0,.014*s,.026,.010,.026,'8f2f3a',0,rx=pi/2)
def tay_cam(p,g=0):
 """Hai điểm nắm trên vô lăng, trong không gian cảnh."""
 q=p@LAI;return [(q@V([s*.165*cos(.55),.165*sin(.55)+.01*g*s,.012,1]))[:3] for s in (-1,1)]
def noi_that(p,truoc=True):
 """Khoang xe nhìn từ trong: sàn, ghế da, cửa, bảng điều khiển, trần. Không vẽ khối vỏ đặc."""
 inked('xe_noc',p,'34406a',.020,0);da='d08a58';da2='e3a878'
 box(p,0,.40,-.3,.82,.04,1.5,'2b2433',0);box(p,0,1.572,-.30,.60,.012,.76,'d9c9a4',0)
 ball(p,0,1.555,-.42,.075,.022,.075,'ffe7ae',-1)
 for j in range(5):puff(p[0,3],p[1,3]+1.50-.06*j,p[2,3]-.42,.10+.05*j,.06,.10+.05*j,(1.2,.92,.56),.20)
 # Trần nỉ có đường may, tấm che nắng, tay vịn, cửa kính sau có rèm.
 box(p,0,1.548,-.32-.28*truoc,.585,.006,.80-.28*truoc,'8f7a5e',-1)
 for k in range(4 if truoc else 6):box(p,0,1.540,-1.02+.27*k,.575,.003,.005,'6b5842',-1)
 for s in (-1,1):
  if not truoc:ink(p,s*.30,1.538,.30,.225,.005,.075,'a98a64',.004,'b');box(p,s*.30,1.531,.30,.190,.002,.003,'6b5842',-1)
  for z in (-.72,) if truoc else (-.72,.02):
   rod(p,(s*.545,1.500,z-.09),(s*.525,1.455,z-.05),.011,'d8cba8',0);rod(p,(s*.525,1.455,z-.05),(s*.525,1.455,z+.05),.013,'d8cba8',0);rod(p,(s*.525,1.455,z+.05),(s*.545,1.500,z+.09),.011,'d8cba8',0)
 cyl(p,0,1.540,-.42,.105,.010,.105,'b9b39c',.4);ball(p,0,1.528,-.42,.078,.018,.078,'ffe7ae',-1)
 rod(p,(-.55,1.500,-1.17),(.55,1.500,-1.17),.010,'c9a24b',.3)
 for s in (-1,1):
  for k in range(5):ink(p,s*(.53-.047*k),1.315-.004*k,-1.19+.014*(k%2),.026,.185,.018,('6f8a92','7f9ba2')[k%2],.005)
  rod(p,(s*.53,1.27,-1.165),(s*.33,1.27,-1.165),.012,'c9a24b',0)
 # Băng trước và băng sau, nệm khâu dọc.
 for z,h,b in ((-.06,.98,-.33),(-1.06,1.04,-1.38))[0 if truoc else 1:]:
  ink(p,0,.665,z,.64,.085,.26,da,.012,'b');ink(p,0,h-.12,b,.64,.25,.065,da,.014,'b')
  for k in range(-4,5):
   box(p,.14*k,h-.12,b+.068,.004,.235,.004,'6b3a26',0);box(p,.14*k,.753,z,.004,.004,.25,'6b3a26',0)
  rod(p,(-.63,h+.13,b),(.63,h+.13,b),.040,da2)
  # Nút nệm, viền chỉ sáng, mép nệm trước và chân ghế.
  for k in range(-4,4):
   for y in (h-.02,h-.20):ball(p,.14*k+.07,y,b+.070,.013,.013,.008,'8a4f32',0)
  for y in (.748,.590):rod(p,(-.63,y,z+.262),(.63,y,z+.262),.007,'f0cfa0',0)
  for k in range(-4,5):box(p,.14*k,.668,z+.263,.003,.075,.003,'6b3a26',0)
  box(p,0,.515,z+.02,.60,.065,.21,'3a2a2c',0)
  for s in (-1,1):ink(p,s*.665,.865,z-.02,.040,.032,.20,'a8683f',.008);ink(p,s*.665,.800,z-.02,.024,.055,.150,'8a5a42',.006,'b')
 # Thảm sàn có gân, bật lửa, tờ báo gấp và mũ trên kệ sau.
 for z in (.28,-.62):
  box(p,0,.446,z,.60,.006,.17,'6b3034',.2)
  for k in range(-6,7):box(p,.092*k,.453,z,.006,.003,.155,'8a4346',0)
 q=p@M(-.40,1.02,-1.62,ry=.3);box(q,0,0,0,.15,.012,.10,'e9e0c8',0)
 for k in range(4):box(q,-.03,.013,-.06+.035*k,.09,.002,.006,'7a7468',0)
 for s in (-1,1):
  # Cửa: vỏ xanh, tấm ốp, tay nắm, tay quay kính.
  ink(p,s*.80,.72,-.35,.045,.24,1.25,'34406a',.012,'b');box(p,s*.750,.70,-.35,.008,.19,1.2,'8a5a42',0)
  box(p,s*.745,.965,-.35,.055,.018,1.25,'b9b39c',.4)
  for k in range(9):box(p,s*.741,.70,-1.30+.235*k,.003,.165,.004,'6b4230',0)
  ink(p,s*.725,.605,-.62,.020,.060,.20,'7a4a34',.006,'b');box(p,s*.700,.690,-.62,.012,.040,.13,'d9cfae',0)
  for z in (.10,-.85):box(p,s*.735,.78,z,.018,.018,.10,'b9b39c',.4);cyl(p,s*.735,.66,z+.22,.030,.012,.030,'b9b39c',.4,rz=pi/2)
  for a,b in [((.72,.96,.86),(.55,1.58,.46)),((.72,.96,-1.55),(.52,1.58,-1.08)),((.74,.96,-.34),(.60,1.60,-.34))]:rod(p,(s*a[0],a[1],a[2]),(s*b[0],b[1],b[2]),.026,'2c3350',1)
 # Bảng điều khiển, nắp cốp sau.
 ink(p,0,.82,.72,.72,.105,.10,'34406a',.014,'b');ink(p,0,.930,.70,.72,.020,.12,'b98058',.010,'b')
 box(p,.05,.86,.572,.14,.050,.008,'b9b39c',0)
 for k in range(5):box(p,.05,.83+.016*k,.562,.12,.003,.004,'3a3540',0)
 ink(p,0,.93,-1.80,.74,.040,.36,'34406a',.012,'b')
 # Đồng hồ, máy thu thanh, ngăn đựng đồ, cần số.
 for x,rr in ((-.42,.060),(-.26,.050),(-.12,.036)):
  cyl(p,x,.850,.612,rr,.010,rr,'d9c9a4',.3,rx=pi/2);cyl(p,x,.850,.600,rr*.84,.008,rr*.84,'fff0c8',-1,rx=pi/2);rod(p,(x,.850,.590),(x+rr*.45,.850+rr*.50,.590),.005,'c1352c',0)
 for k in range(5):cyl(p,-.03+.04*k,.795,.606,.012,.012,.012,'d8d3c0',.3,rx=pi/2)
 ink(p,.42,.845,.612,.19,.060,.010,'2b3558',.006,'b');ball(p,.42,.880,.596,.022,.012,.010,'c9a24b',0)
 tay_lai(p,True)
def den_pha(p,k=1):
 o=p[:3,3]
 for s in (-1,1):
  for j in range(9):
   d=2.5+j*.62;puff(o[0]+s*(.54+.05*j),max(.10,o[1]+.60-.045*j),o[2]+d,.13+.085*j,.10+.045*j,.42,(1.25,1.05,.66),.26*k*(1-j/10))
def ba_vali(p,t,rung):
 """Hành lý ở băng sau: xếp chồng, nảy theo xe."""
 for j,(x,y,z,r,s) in enumerate([(-.30,.92,-.98,0,.74),(.32,.92,-.95,.05,.82),(.02,1.12,-1.30,-.06,.70)]):
  h=rung*abs(sin(t*21+j*1.9))*.030
  case(p@M(x,y+h,z,ry=.10*(j-1),rz=r+.05*rung*sin(t*17+j*2),s=s))
def duong(z0=0):
 from environment import street
 street(False)
def vong_hoa(p,t,rung=0):
 for a,b in [((-.30,0,.05),(0,1.15,0)),((.30,0,.05),(0,1.15,0)),((0,0,-.45),(0,1.15,0))]:rod(p,a,b,.020,'6b3a26')
 q=p@M(0,.86,.07,rx=-.08);rng=random.Random(4)
 for k in range(64):
  a=k*2*pi/64;r=.36+rng.uniform(-.07,.07)
  low(q,r*cos(a),r*sin(a),rng.uniform(-.01,.05),.075,.050,.045,rng.choice(['58844c','456940','66843d']),.5,rz=a+rng.uniform(-.6,.6))
 for k in range(22):
  a=k*2*pi/22;x,y=.36*cos(a),.36*sin(a);fall=rung*sat((k*7%22)/22+rung-.55)
  if k*7%22/22+rung>1.25:continue
  for j in range(6):ball(q,x+.036*cos(j*1.047),y+.036*sin(j*1.047),.085,.028,.028,.014,'f7f1e6',.4)
  ball(q,x,y,.10,.020,.020,.014,'e8c25a',0)
 for s in (-1,1):box(q,s*.10,-.42,.09,.055,.24,.008,'2b2433',.6,rz=.22*s)
 ball(q,0,-.24,.11,.085,.060,.035,'2b2433',.6)
KET=84;XG=6.465
def ben_duong():
 from film import gate_street
 gate_street()
@fixed_set
def hang_rao():
 for side in (-1,1):
  for h in range(9):
   for x in ([-(3.9+1.22*h)] if side<0 else [XG+3.75+1.22*h]):
    box(I,x,.34,0,.60,.34,.16,'e6d6b4',.8);box(I,x,.70,0,.62,.035,.20,'f5e8ca',.5)
    for j in range(5):rod(I,(x-.48+.24*j,.72,0),(x-.48+.24*j,2.35,0),.022,iron,.3)
@fixed_set
def noc_dinh():
 box(I,0,-.13,0,9,.13,4,'d0c6af');box(I,0,1.43,-3.69,7.66,1.44,.17,'35445c');box(I,0,3.08,-2.75,8.04,.138,1.49,'f4ecde')
 for j in range(-8,9):
  box(I,j*.916,1.48,-3.38,.052,1.48,.113,'eadfc2');box(I,j*.916,.39,1.64,.022,.41,.028,'45463a')
  if abs(j)>2:cyl(I,j*.916,.267,-1.31,.31,.272,.31,'a37051')
 box(I,0,.812,1.64,8.01,.027,.024,'45463a');box(I,0,.138,1.71,8.01,.138,.14,'f4ecde')
 rod(I,(0,0,0),(0,7.751,0),.053,'4a5557');ball(I,0,7.79,0,.085,.085,.085,'c7943d')
def den_duong(x,z,k=1.):
 finish.den.append((x+.75,3.0,z,4.6*k))
 rod(I,(x,0,z),(x,3.5,z),.05,'4a5163');rod(I,(x,3.5,z),(x+.7,3.65,z),.035,'4a5163');box(I,x+.75,3.60,z,.20,.05,.10,'474358');box(I,x+.75,3.54,z,.16,.02,.08,'ffe5af',-1)
 for j in range(8):puff(x+.75,3.4-.40*j,z,.16+.085*j,.24,.16+.085*j,(1.0,.80,.48),.085*k*(1-j/11))
def bui(x,z,s,seed):
 r=random.Random(seed)
 for k in range(46):
  a=r.uniform(0,2*pi);d=r.uniform(0,.75)*s;h=r.uniform(.12,.98)*s*(1-.45*(d/s)**2)
  shape('crownLeaf',I,x+d*cos(a),h,z+.6*d*sin(a),r.uniform(.16,.26)*s,r.uniform(.12,.20)*s,r.uniform(.16,.24)*s,r.choice(['315a42','457433','547642','528141','516e39']),0,ry=a,rz=r.uniform(-.5,.5))
@fixed_set
def pho_dem():
 street(False)
 for x,z,s,k in [(-3.6,-3.2,1.0,3),(-4.2,-1.4,.9,5),(3.9,-6.5,1.1,9)]:bui(x,z,s,k)
def phao(f,ks,y=3.8,z=-34):
 for j,(k,x0) in enumerate(ks):
  a=(f-k)/24
  if 0<a<.9:
   h=(1-a/.9)**2
   for i in range(5):puff(x0+2.0*(i-2),y+.7*sin(i*2+j),z,2.4,1.9+.6*sin(i),1.,(1.6*h+.05,.76*h+.05,.32*h+.08),.55*h)
def suong(t,x,z,n=8,k=.16):
 for j in range(n):
  a=(t*.35+j/n)%1;puff(x-2.6+.75*j,.10+.5*a,z+1.0*cos(j*5),.35+.6*a,.12+.3*a,.35+.6*a,'8d95ad',k*pulse(a))
def chong_vali(p,n,t=0,rung=0):
 """Vali chất trên nắp cốp."""
 for j,(x,y,z,r,s) in enumerate([(-.34,1.02,-1.72,.08,.70),(.36,1.02,-1.70,-.10,.72),(.02,1.26,-1.74,.20,.70),(.05,1.48,-1.72,-.15,.62)][:n]):
  case(p@M(x,y+.02*rung*abs(sin(t*19+j)),z,ry=r)@M(rx=-pi/2,s=s))
@fixed_set
def ban_cong():
 """Ban công Dinh theo khung phim tư liệu: lan can trắng, cột trắng, cửa kính tối có rèm xanh."""
 v='d6d2c8';box(I,0,.42,.62,6,.42,.13,v,.8);box(I,0,.86,.62,6,.035,.18,'e4dfd2',.6);box(I,0,.03,-.4,6,.05,1.2,'d0c6af',0)
 for x in (-3.9,-1.95,2.15,4.1):
  box(I,x,2.3,-.45,.24,2.3,.26,v,.8);box(I,x-.10,2.3,-.18,.015,2.3,.01,'d8cdb4',0)
 box(I,0,2.3,-1.75,6,2.4,.06,'e6dcc6',0);box(I,.10,1.75,-1.66,1.72,1.72,.05,'35505c',0)
 for x in (-1.62,-.52,.62,1.82):box(I,x,1.75,-1.58,.045,1.72,.05,'2b2c36',.4)
 for y in (3.45,2.55):box(I,.10,y,-1.58,1.72,.045,.05,'2b2c36',.4)
 for k in range(15):box(I,-.45+.068*k,1.72+.0*k,-1.545+.022*(k%2),.036,.86,.018,('8fb0a8','7b9f98')[k%2],0,rz=.012*sin(k*2))
 box(I,0,4.55,-.6,6,.16,1.5,v,.8);box(I,0,4.35,.86,6,.03,.03,'d8cdb4',0)
 for k in range(-7,8):box(I,.82*k,4.55,.905,.012,.15,.006,'cbb794',0)
 for y in (-.35,-1.55,-2.75):
  box(I,0,y,.60,6,.10,.16,'edd7b6',.8);box(I,0,y-.6,.40,6,.5,.05,'43585c',0)
  for k in range(-9,10):box(I,.62*k,y-.6,.56,.06,.5,.08,'fff1d2',.6)
def vay_co(m,w,t,v,s=1.,co=1.,mu_='pith'):
 """Phất cờ bằng hai tay: cán quét hình số tám, vải luôn bay ngược chiều quét, người ngả theo."""
 th=.44*sin(w)+.02;vt=cos(w);yaw=-pi/2*(1+math.tanh(2.6*vt)/.99)
 k=np.linalg.norm(m[:3,0]);u=m@M(rz=-.10*sin(w),rx=.05+.03*cos(2*w))
 o=u@M(.40+.10*sin(w),1.20+.05*cos(2*w),.36);cot=o@M(rx=.16+.10*cos(w),rz=-th)
 g1=(cot@V([0,.0,0,1]))[:3];g2=(cot@V([0,.42,0,1]))[:3]
 human(u,'army',variant=v,carry='none',emotion=.8,anchor=g1,anchor2=g2,phase=w*2,turn=.45*sin(w-.4)+.2,look=.5*sin(w))
 L_=1.72;rod(cot,(0,-.45,0),(0,L_+.55*co,0),.024,'9a6a42');flag(cot@M(0,L_,0,ry=yaw),t*1.7,co,False)
def dan_chu(im,goc,txt,mau,co=1.,font=None,size=150,net=0):
 """Dán chữ lên một mặt phẳng trong cảnh: goc = 4 điểm không gian (trên trái, trên phải, dưới phải, dưới trái)."""
 h,w=im.shape[:2];d=(goc if isinstance(goc,np.ndarray) else np.float32([project(p) for p in goc]))*np.float32([w/W,h/H]);A_,B_=1200,300
 a=Image.new('L',(A_,B_));ImageDraw.Draw(a).text((A_/2 if net==0 else 20,B_/2),txt,font=ImageFont.truetype(font or 'C:/Windows/Fonts/arialbd.ttf',size),anchor='mm' if net==0 else 'lm',fill=255);a=np.array(a)
 if co<1:a[:,int(A_*co):]=0
 k=cv2.warpPerspective(a,cv2.getPerspectiveTransform(np.float32([[0,0],[A_,0],[A_,B_],[0,B_]]),d),(w,h),flags=cv2.INTER_AREA)[...,None]/255.*.92
 return (im*(1-k)+V(mau)*k).astype(np.uint8)
def dan_anh(im,a,goc):
 h,w=im.shape[:2];H_,W_=a.shape[:2];d=np.float32([project(p) for p in goc])*np.float32([w/W,h/H]);A=a[...,3:]/255
 e=int(max(1,W_/max(8,np.linalg.norm(d[1]-d[0]))));q=np.concatenate([a[...,:3]*A,A],2);q=cv2.blur(q,(e,e)) if e>1 else q
 k=cv2.warpPerspective(q,cv2.getPerspectiveTransform(np.float32([[0,0],[W_,0],[W_,H_],[0,H_]]),d),(w,h),flags=cv2.INTER_LINEAR);return np.clip(im*(1-k[...,3:])+k[...,:3],0,255).astype(np.uint8)
