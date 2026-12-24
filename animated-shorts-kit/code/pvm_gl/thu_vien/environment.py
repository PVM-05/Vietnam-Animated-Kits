"""Deterministic set dressing. No shot-local overlays."""
from studio import *
def canopy_mesh():
 # Smooth normals across the undulating leaf mass. Fine shoots break the rim.
 verts=[]
 def point(i,j):
  a=i*pi/10;b=j*pi/12-pi/2
  x,y,z=cos(a)*cos(b),sin(b),sin(a)*cos(b)
  h=1+.088*sin(7*x+3*y)*sin(7*z+2*x)+.074*cos(8*y-5*z)*cos(5*x)
  return [x*h,y*h,z*h,x,y,z]
 for i in range(20):
  for j in range(12):
   for x,y in [(0,0),(0,1),(1,1),(0,0),(1,1),(1,0)]:verts.append(point(i+x,j+y))
 mesh('crownLeaf',verts)
canopy_mesh()
def leaves(p,x,y,z,r,rng):
 # Leaf sprays over the crown so its edge reads as foliage, not a smooth ball.
 for k in range(34):
  a=rng.uniform(-pi,pi);u=rng.uniform(-.55,1);w=sqrt(1-u*u);n=V([w*cos(a),u,w*sin(a)])
  q=p@M(x+n[0]*r*1.22,y+n[1]*r*.86,z+n[2]*r*1.08)
  up=norm(n+V([0,.35,0]));t=norm(np.cross(up,[sin(a*3),.2,cos(a*3)]));s=rng.uniform(.36,.54)
  q[:3,:3]=q[:3,:3]@np.stack([t,up,np.cross(t,up)],1)*s
  c=rng.choice(['6f9a3e','85a43c','97af4b','5d8a3a'] if u>.1 else ['3f6d31','4d7a36','2f5a2e'])
  batches['spray'].append([*q.T.flat,*rgb(c),0,27])
def tree(p,seed,small=False):
 rng=random.Random(seed);U=rng.uniform
 skin='53392a';base=U(3.4,4.3)
 for j in range(5):
  a=j*1.257
  rod(p,(.06,1.1,0),(.33*cos(a),.07,.31*sin(a)),.087,skin,0)
 rod(p,(0,.08,0),(.097,base*.71,.083),.169,skin,.6)
 rod(p,(.097,base*.68,.083),(-.144,base+.13,.023),.101,skin,0)
 for i in range(8 if not small else 6):
  a=i*2.4+seed*1.073
  d=U(1,2.18) if i>1 else .58
  x=d*cos(a);z=d*sin(a);y=base+U(.07,1.74)+(i<2)*1.38
  pa=(.047,base*.59+.118*i,0);pb=(x*.73,y-.99,z*.61)
  rod(p,pa,pb,.084 if i<6 else .064,skin,.3)
  rod(p,pb,(x,y+.03,z),.048,skin,0)
  rod(p,pb,(x+.48,y-.02,z+.44),.032,skin,0)
  # Broken silhouettes, light-catching upper crowns, grouped leaflets on the perimeter.
  for j in range(4 if not small else 3):
   xx=x+U(-.78,.78);yy=y+U(-.424,.467);zz=z+U(-.67,.67)
   r=U(.55,1.056)
   shape("crownLeaf",p,xx,yy,zz,r*1.15,r*U(.59,.89),r*U(.73,1.16),rng.choice(['315a42','457433','547642','528141','516e39']),0,ry=a,rz=U(-.48,.48))
   leaves(p,xx,yy,zz,r,rng)
   for k in range(3 if small else 7):
    b=U(-pi,pi);rr=U(.66,1.07)*r
    xx1=xx+rr*cos(b);zz1=zz+rr*sin(b);yy1=yy+U(-.49,.46)
    c=rng.choice(['78a447','85a43c','97af4b','528141'] if yy1>yy else ['457433','315a42','516e39'])
    low(p,xx1,yy1,zz1,.362,.187,.287,c,0,ry=-b,rz=U(-.57,.57))
    for l in range(2 if small else 5):
     low(p,xx1+U(-.31,.31),yy1+U(-.17,.17),zz1+U(-.33,.33),.129,.032,.078,c,0,ry=U(-pi,pi),rz=U(-.94,.94))
   if seed%5==0:
    for l in range(5):low(p,xx+U(-.72,.72),yy+U(-.1,.63),zz+U(-.72,.72),.142,.109,.095,rng.choice(['cb4c28','e2732a','bc4325']),0)
def shop_letters(txt):
 from PIL import Image,ImageDraw,ImageFont
 key='shop'+txt
 if key in meshes:return key
 im=Image.new('L',(180,46))
 ImageDraw.Draw(im).text((90,23),txt,font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',31),fill=255,anchor='mm')
 v=[]
 for y,row in enumerate(np.array(im)>127):
  for a,b in np.where(np.diff(np.r_[False,row,False]))[0].reshape(-1,2):
   v.extend([(x-90,23-h,0,0,0,1) for x,h in ((a,y),(a,y+1),(b,y+1),(a,y),(b,y+1),(b,y))])
 mesh(key,v)
 return key

def house(p,i,j):
 rng=random.Random(47+i*3+j*3)
 floors=rng.choice([2,2,3,3,4])
 h=2.46*floors;w=2.21
 plaster=rng.choice(['e5ad71','b87b52','dfc495','7dada1','e0b884','a3b6bd'])
 canvas=rng.choice(['8e4136','4f8872','43657c','b36a39'])
 box(p,0,h/2,0,w,h/2,1.9,plaster)
 for n in range(floors):
  y=n*2.46
  box(p,0,y+2.39,2.03,w+.095,.102,.297,'f5dcac')
  for k in [-1,0,1]:
   x=k*1.368
   box(p,x,y+1.23,1.93,.493,.736,.078,'344e62')
   for s in [-1,1]:
    box(p,x+.538*s,y+1.23,2.015,.047,.81,.06,'e1c391')
    box(p,x+.585*s,y+1.23,2.103,.106,.736,.021,canvas,ry=-.68*s)
   box(p,x,y+.468,2.033,.61,.062,.088,'ffcda1')
   box(p,x,y+1.65,2.011,.48,.029,.027,'927454')
  if n and (j+n)%3!=0:
   box(p,0,y+.126,2.179,2.08,.089,.54,'e1c391')
   box(p,0,y+.94,2.666,2.11,.036,.045,iron)
   for k in range(-9,10):box(p,k*.223,y+.57,2.666,.017,.378,.02,iron,0)
   for k in [-1,1]:
    cyl(p,k*1.647,y+.37,2.345,.162,.19,.162,'97492d')
    low(p,k*1.645,y+.645,2.345,.246,.176,.222,'457433')
 if j%3 and abs(j)<6:
  label=['CÀ PHÊ','MAY','PHỞ','ẢNH','VẢI','TIỆM TÓC','TRÀ'][(j+i+2)%7]
  q=p@M(.83,2.97,3.06,ry=pi*.5*i)
  box(q,0,0,0,.965,.32,.047,'ffe1a5')
  box(q,0,0,.05,.93,.286,.011,['96352c','176560','274765'][j%3])
  put(shop_letters(label),q@M(0,.01,.067,s=.011),'fff3ce',0)
  box(q,0,.355,0,1.09,.025,.041,iron)
 stall=j%3==0
 for j in range(14):
  x=(j-6.5)*.313
  col=canvas if j%2 else 'efd7a7'
  box(p,x,2.437,2.503,.156,.025,.751,col,.3,rx=.318)
  box(p,x,2.132,3.213,.155,.097,.023,col,.3)
 if stall:
  box(p,0,.36,2.298,1.86,.344,.332,'694731')
  for k in range(5):box(p,0,.11+k*.13,2.637,1.887,.008,.007,'392b24',0)
  for k in range(9):low(p,.389*(k-4),.842,2.293,.191,.169,.17,rng.choice(['f19233','9dae4f','d65d31']),.4)
 box(p,0,h+.11,0,w+.12,.149,2.2,'8c553b')
@fixed_set
def street(people):
 rng=random.Random(602)
 box(I,0,-.094,-4,50,.09,54,'8f8b83')
 for side in (-1,1):
  box(I,7*side,.029,0,2,.052,39,'cfb796')
  for j in range(-6,5):
   z=j*4.7
   house(M(10.6*side,0,z,ry=-pi*.5*side),side,j)
   for k in range(5):
    box(I,4.93*side,.036,z+k*.94,.119,.086,.463,'9c9689',.7)
   if j%2==0:
    tree(M(5.73*side,0,z,s=.995+.085*sin(j)),j+41*side,abs(j)>3)
    for k in range(13):box(I,4.592*side,.001,z+.072*k,.172,.012,.022,'37404a',.23)
   pole=6.75*side
   rod(I,(pole,0,z),(pole,6.34,z),.072,'53392a')
   box(I,pole,5.79,z,.71,.047,.051,'53392a')
   for k in range(3):
    x=pole+(k-1)*.526
    cyl(I,x,5.914,z,.071,.109,.071,'cdb28c',0)
    for l in range(7):
     def point(n):return (x,5.976-.19*sin(n*pi/7),z+4.7*n/7)
     rod(I,point(l),point(l+1),.012,black,0)
   if j%3==0:
    for h in [3.63,4.11]:
     cone(I,pole-side*.316,h,z,.311,.316,.318,'727970',1,rz=-side*pi/2)
     cyl(I,pole-side*.641,h,z,.29,.016,.29,iron,1,rz=pi/2)
  for k in range(540):
   r=rng.uniform(.025,.084)
   low(I,side*(4.84-rng.random()**3*4.34),.016,rng.uniform(-17,11),r,.007,r*.441,rng.choice(['a5823f','baa93e','795749','927140','7e8135']),0,ry=k)
  for k in range(18):
   box(I,side*3.02,.003,k*2.68-28,.046,.007,.63,'c8b790',0)
  for i in range(5):tree(M(side*(1.783*i+.36),0,-31-rng.random()*4,s=1.3),i+98,True)
def skyline(p,seed=18):
 rng=random.Random(seed)
 for j in range(-25,26):
  h=rng.uniform(2,8);w=rng.uniform(.9,1.85)
  q=p@M(j*3.7,0,-rng.random()*6)
  box(q,0,h/2,0,w,h/2,1.7,rng.choice(['947756','c7a98b','b8b5ad','a57059','754c4b']),0)
  box(q,0,h,0,w+.09,.075,1.822,'dfc692',0)
  for y in range(1,int(h)):
   box(q,0,y,1.733,w*.861,.144,.056,'43585c',0)
  if j%3==0:rod(q,(0,h,0),(0,h+1.64,0),.028,iron)
def grounds(p,wide=False):
 border=7.96 if wide else 5.26
 skyline(p@M(z=-16))
 for k in range(22):
  tree(p@M(-27+2.54*k,0,-10-.8*sin(k),s=.94+.21*sin(k)),k+83,True)
 rng=random.Random(57)
 for side in [-1,1]:
  for k in range(14):
   tree(p@M(side*(10.08+3.41*(k%4)),0,-6+2.73*k,s=.88+rng.random()*.45),k+side*54,True)
  box(p,side*(border+17.9)*.5,.016,11.21,(17.9-border)*.5,.027,7.326,'6a8745')
  for j in range(22):
   for x,z in [(side*border,4.464+.657*j),(side*(border+.053+.674*j),18.38)]:
    low(p,x,.257,z,.426,.26,.433,rng.choice(['457433','528141','516e39']),0)
    for k in range(3):
     low(p,x+rng.uniform(-.285,.285),.437,z+rng.uniform(-.241,.241),.089,.083,.069,rng.choice(['df6231','ffb23d','fff3b0']),0)
  for j in range(4):
   tree(p@M((border+2.3)*side,0,5.76+j*3.67,s=.642),j+105,True)
  for j in range(12):
   box(p,side*(border-.153),.014,4.5+j*1.21,.076,.037,.593,'e1c391')
  for j in range(6):
   x=side*(border-.32);z=5.8+j*2.502
   cyl(p,x,.289,z,.073,.293,.073,iron)
   ball(p,x,.623,z,.117,.141,.114,'ffe495',-1)
 # Lawn island and fountain surrounded by the drive.
 q=p@M(0,.042,8.09 if wide else 10.78)
 cyl(q,0,0,0,2.71,.037,2.61,'6a8745' if wide else '789347')
 if wide:
  for k in range(40):
   a=k*pi/20;box(q@M(ry=a),0,.02,2.66,.19,.055,.05,'d9c8a6' if k%2 else 'c9b592',.3)
  for k in range(28):box(q@M(ry=k*pi/14),0,.265,1.20,.125,.022,.075,'e6d3ac' if k%2 else 'd6c094',.3)
 cyl(q,0,.127,0,1.256,.134,1.256,'cfb08a')
 cyl(q,0,.27,0,1.161,.022,1.161,'65969c')
 for i in range(24):
  b=q@M(ry=i*pi/12)
  h=.63+.18*sin(i*23)
  for k in range(10):
   def jet(a):return (.14+.91*a,.28+4*a*(1-a)*h,0)
   rod(b,jet(k/10),jet((k+1)/10),.009,'c5e6ef',0)
  ball(b,.11,.85,0,.024,1.01+.26*sin(i*37),.023,'d5f4f5',0)
 for j in range(-8,9):
  box(p,.319*j,4.56,2.318,.119,.237,.029,'344e62')
 for j in [-1,0,1]:
  box(p,j*.847,.85,3.37,.352,.639,.071,'344e62')
  for s in [-1,1]:box(p,j*.847+s*.109,.79,3.46,.018,.127,.025,'c4a354')
 cyl(p,0,5.95,0,.037,1.032,.037,'a48d71')

def airport():
 skyline(M(0,-1.5,-32))
 for j in range(-5,6):
  q=M(j*7.92,0,-21)
  box(q,0,1.461,0,3.816,1.457,2.72,'956e64')
  for k in [-1,1]:
   box(q,k*1.91,3.294,0,1.982,.098,2.83,'645569',1,rz=-k*.207)
   box(q,1.694*k,1.423,2.766,1.577,1.297,.067,'4f4857')
   for l in range(5):box(q,1.69*k,.46+l*.447,2.852,1.572,.016,.009,'958483',0)
  for l in range(10):box(q,l*.734-3.32,2.39,2.852,.293,.198,.021,'e3ab77')
 q=M(-12.032,0,-15.2)
 cyl(q,0,2.622,0,.687,2.624,.687,'c98a69')
 for j in range(6):
  cyl(q,0,.336+j*.716,0,.701,.057,.701,'9a4b3a')
 cyl(q,0,4.81,0,1.518,.144,1.518,'673c49')
 cyl(q,0,5.367,0,1.235,.514,1.235,'344e62')
 for j in range(15):
  x=1.254*cos(.419*j);z=1.254*sin(.419*j)
  rod(q,(x,4.9,z),(x,5.87,z),.043,'754748')
  rod(q,(x*1.168,4.9,z*1.168),(x*1.168,5.24,z*1.168),.013,'50383b')
 cyl(q,0,5.865,0,1.462,.072,1.462,'683646')
 for j in range(4):rod(q,(j*.38-.69,5.8,0),(j*.38-.69,7.72+.7*sin(j),0),.021,iron)
 ball(q,.07,8.33,0,.081,.081,.081,'ff5037',-1)
 for x in range(-12,18):
  box(I,x*2.38,.012,-2.86,.84,.009,.062,'ffdcaa')
  for s in [-1,1]:
   cyl(I,x*2.38,.071,4.23*s,.071,.066,.071,iron)
   ball(I,x*2.38,.16,4.23*s,.063,.051,.063,'ffd878',-1)
 for j in range(-8,10):box(I,0,.004,j*1.462,62,.005,.011,'694953',0)
 for j in range(-6,7):box(I,2.9*j,.007,0,.009,.004,22,'524750',0)
def hall():
 for i in [-1,1]:
  for k in range(4):
   p=M(i*4.51,0,-4+k*3.36)
   for h,r in [(.105,.419),(.241,.357),(.404,.294),(4.321,.35),(4.421,.38)]:
    cyl(p,0,h,0,r,.058,r,'c89858',.41)
  for k in range(-4,5):box(I,i*(3.19+.062*(k%2)),.009,k*1.513,.024,.005,.753,'ba8a48',.22)
 for k in range(-4,5):
  box(I,0,.009,1.51*k+.053,12,.003,.013,'dfb571',0)
 for k in range(-5,6):
  q=M(k*2.23,0,-5.52)
  for j in [-1,1]:
   for i in range(5):
    cyl(q,(.73+i*.071)*j,3.444,0,.079,3.421,.064,'8f4630' if i%2 else 'ad6244',.4)
   box(q,.88*j,1.87,.076,.171,.061,.039,'cf9343')
  box(q,0,.16,.09,1.119,.166,.082,'7b493a')
def gallery():
 for s in [-1,1]:
  for j in range(-4,4):
   p=M(s*3.049,0,3.512*j)
   box(p,0,.093,0,.124,.067,1.717,'dbad5e',.54)
   box(p,0,.882,0,.12,.044,1.717,'9a6948',.4)
   for i in [-1,1]:
    box(p,.027*s,1.31,i*.739,.079,1.304,.051,'be9155',.46)
    box(p,.043*s,1.269,i*.364,.049,1.061,.324,'673a38')
   for l in range(13):
    a=pi*l/12
    box(p,.008*s,2.55+.748*sin(a),.748*cos(a),.058,.064,.113,'bd8250',.29,rx=-a-1.57)
   box(p,-s*.064,2.27,1.618,.062,.416,.214,'503337')
   cyl(p,-s*.132,1.972,1.618,.202,.038,.21,'cd984f')
  for i in range(4):
   box(I,s*(.971+i*.048),.0187,0,.011,.002,22,'dda949',0)
  for j in range(-49,49):
   box(I,s*.861,.019,j*.322,.078,.003,.078,'bf8747',0,ry=pi/4)
def study():
 for i in range(-5,6):
  box(I,.225*i,2.38,-2.586,.0028,1.317,.004,'b6916b',0)
  box(I,0,2.38+.234*i,-2.585,1.2,.003,.004,'b6916b',0)
 for j in range(7):
  p=M(-1.819+.078*j,.902+.011*j,.614,ry=.246*sin(j))
  box(p,0,0,0,.191,.005,.16,'d3ac70')
  for i in range(6):box(p,0,.005,.041*i-.13,.101,.001,.005,'774e3b',0)
 for i in [-1,1]:
  for h in [1.124,3.639]:box(I,1.282*i,h,-2.533,.056,.056,.019,'c39355')
  box(I,i*1.359,2.393,-2.561,.023,1.461,.023,'c89b52')
 for i in range(9):box(I,-2.48,1.316+i*.319,-1.876,.667,.022,.078,'a57847',1,rx=-.313)

