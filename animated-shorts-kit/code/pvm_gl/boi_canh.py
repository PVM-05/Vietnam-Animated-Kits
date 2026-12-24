"""Bối cảnh Việt Nam dùng lại được. Gọi trong hàm vẽ: san_lang(), phong_que(), cho_que(), dong_lua().
Gốc tọa độ là chỗ diễn, máy đứng phía +z nhìn về -z. Chừa trống khoảng |x|<1,8 và -1<z<4 cho nhân vật."""
from phim_truong import *
from .canh import fixed_set
def _dat(col='b19d7c',rong=30):box(I,0,-.12,-4,rong,.12,rong,col,0)
def _co(n,seed,tranh=lambda x,z:False,x0=9,z0=-14,z1=4):
 r=random.Random(seed)
 for k in range(n):
  x,z=r.uniform(-x0,x0),r.uniform(z0,z1);h=r.uniform(.14,.34)
  if not tranh(x,z):shape('tuft',I,x,0,z,.22,h,.22,r.choice(['58844c','6a8a45','7d9a4c']),0,ry=k)
def mai_ngoi(q,y,rong,sau,hang=9,z=-.2,mau=('b5563a','a4492f')):
 for s in (-1,1):
  for j in range(hang):ink(q,0,y-.155*j,s*(.10+(sau/hang)*j)+z,rong,.050,.135*sau/1.93,mau[j%2],.012,'b',rx=s*.62)
def nha_ba_gian(q,tuong='e6d6b4',ngoi=('b5563a','a4492f'),cua='5f7a5a',den=(0,0)):
 ink(q,0,.14,0,3.5,.14,1.9,'a08a6a',.02,'b');ink(q,0,1.35,-.3,3.1,1.1,1.3,tuong,.025,'b');mai_ngoi(q,3.42,3.65,1.93,mau=ngoi)
 for x in (-2.7,-.95,.95,2.7):ink(q,x,1.28,1.45,.085,1.02,.085,'7a4a2c',.012,'c')
 ink(q,0,1.10,1.02,.62,.86,.05,'6b3a26',.014,'b');box(q,0,1.10,1.08,.012,.84,.01,'3a1d1a',0)
 for x in (-1.85,1.85):
  ink(q,x,1.35,1.02,.46,.42,.05,cua,.012,'b')
  if den[x>0]:box(q,x,1.35,1.08,.38,.34,.012,'ffd98a',-1)
  for k in range(0 if den[x>0] else 5):box(q,x-.33+.165*k,1.35,1.08,.018,.38,.012,'3f553d',0)
def chum_nuoc(p,s=1.):
 q=p@M(s=s);ink(q,0,.36,0,.36,.36,.36,'8a5a44',.016);ink(q,0,.70,0,.24,.05,.24,'9a6a50',.012,'c');cyl(q,0,.745,0,.20,.01,.20,'3f6f86',0)
def chong_tre(p):
 for x in (-.72,.72):
  for z in (-.34,.34):ink(p,x,.20,z,.045,.20,.045,'a8894e',.010,'c')
 ink(p,0,.42,0,.86,.035,.46,'c9a964',.014,'b')
 for k in range(9):box(p,-.76+.19*k,.458,0,.006,.004,.45,'8f7038',0)
def cay_chuoi(p,seed=0):
 r=random.Random(seed);ink(p,0,.72,0,.11,.72,.11,'7f9a52',.012,'c')
 for k in range(7):
  a=k*2*pi/7+r.uniform(-.2,.2);q=p@M(0,1.40,0,ry=a)
  for j in range(6):u=j/5;ink(q,0,.42*sin(u*2.5)-.12*u,.16+1.05*u,.17*sin(pi*(.12+.80*u)),.014,.14,('5c8f3f','6fa348')[k%2],.007,'b',rx=.9*(u-.42))
@fixed_set
def san_lang(rao=False):
 """Sân đất trước nhà ba gian mái ngói, cây quanh sân, chum nước, chõng tre, bụi chuối."""
 _dat();_co(240,4,lambda x,z:abs(x)<1.2 or -10.8<z<-6 and abs(x)<4);nha_ba_gian(M(0,0,-8.6))
 for x,z,k in [(-6.2,-9.5,3),(6.0,-10.5,5),(-8.5,-5.2,7),(8.2,-6.3,9),(3.9,-13,11),(-3.6,-13.5,13)]:tree(M(x,0,z,s=.95),k)
 cay_chuoi(M(-3.9,0,-4.6),1);cay_chuoi(M(-4.7,0,-5.4,s=.85),2);chum_nuoc(M(2.9,0,-5.4),1.15);chum_nuoc(M(3.75,0,-5.2),.9);chong_tre(M(-2.0,0,-5.4,ry=.1))
 if rao:
  for s in (-1,1):
   for k in range(12):ink(I,s*(1.45+.36*k),.55,-2.2,.055,.55+.04*(k%3),.04,('b89a5c','a5884c')[k%2],.010,'b')
   for y in (.35,.85):ink(I,s*3.43,y,-2.15,2.1,.03,.03,'8f7038',.008,'b')
@fixed_set
def phong_que(dem=False):
 """Trong nhà: tường vôi, nền gạch hoa, cửa sổ sáng, bàn trà, tủ thờ gọn, phích nước. Dùng sang='trong_nha', máy đặt trong khoảng z<5."""
 box(I,0,-.05,0,4.2,.05,5,'c08a5c',0)
 for i in range(14):
  for j in range(16):box(I,-3.9+.6*i,.003,-4.5+.6*j,.285,.004,.285,('b5653f','d9b384')[(i+j)%2],0)
 box(I,0,2.0,-3.1,4.2,2.0,.08,'dfd2a8',0);box(I,0,5.0,-3.1,4.2,1.1,.08,'d3c596',0)
 ink(I,0,3.72,-2.86,4.2,.11,.11,'6b3a26',.014,'b')                       # xà ngang, trên là mái dốc lộ rui
 for k in range(9):ink(I,-3.2+.8*k,4.35,-1.75,.05,.05,1.35,'7a4a2c',.010,'b',rx=-.42)
 box(I,0,4.50,-1.75,4.2,.03,1.45,'a4492f',0,rx=-.42)
 box(I,0,.42,-3.01,4.2,.42,.02,'6f9a8c',0);box(I,0,.86,-3.0,4.2,.018,.03,'4f7468',0)
 for s in (-1,1):box(I,s*3.3,2.0,0,.08,2.0,4.2,'d3c596',0);box(I,s*3.21,.42,0,.02,.42,4.2,'6f9a8c',0)
 for x in (-1.35,):
  ink(I,x,1.95,-3.0,.72,.70,.05,'7a4a2c',.016,'b');box(I,x,1.95,-2.94,.62,.60,.01,'2c4274' if dem else 'bfe3f2',-1)
  for k in range(5):rod(I,(x-.50+.25*k,1.36,-2.90),(x-.50+.25*k,2.54,-2.90),.018,'5a3a26')
  for s in (-1,1):ink(I,x+s*1.02,1.95,-2.86,.30,.68,.03,'5f8a7a',.012,'b',ry=s*.35)
 q=M(1.55,0,-2.55)                                                      # tủ
 ink(q,0,.62,0,.80,.56,.30,'7a4327',.020,'b')
 for s in (-1,1):ink(q,s*.39,.62,.30,.36,.46,.02,'8f5433',.012,'b');ball(q,s*.08,.64,.34,.025,.025,.02,'d1ab54',.4)
 for s in (-1,1):ink(q,s*.70,.06,.18,.05,.06,.05,'5a2f1c',.01,'b')
 ink(q,-.45,1.36,0,.10,.18,.10,'c7473c',.012,'c');ink(q,-.45,1.57,0,.055,.05,.055,'e6d6b4',.010,'c')        # phích
 ink(q,.32,1.42,-.08,.30,.22,.025,'d1ab54',.012,'b');box(q,.32,1.42,-.05,.25,.17,.01,'f1e6c8',0)               # khung ảnh trống
 t=M(-1.9,0,-1.55)                                                      # bàn trà
 ink(t,0,.56,0,.62,.035,.42,'8f5433',.016,'b')
 for x in (-.5,.5):
  for z in (-.32,.32):ink(t,x,.27,z,.035,.27,.035,'6b3a26',.010,'b')
 ink(t,0,.68,0,.13,.09,.13,'e8e2d0',.010);rod(t,(.11,.68,0),(.22,.74,0),.022,'e8e2d0')
 for a in (.4,2.3,4.2):cyl(t,.32*cos(a),.625,.24*sin(a),.045,.03,.045,'e8e2d0',.5)
@fixed_set
def cho_que():
 """Chợ quê ban ngày: hai dãy sạp mái bạt, rổ rau quả, đèn lồng nhỏ, nhà phía xa."""
 _dat('b59b78');_co(60,8,lambda x,z:abs(x)<5 and z>-9);r=random.Random(3)
 for s in (-1,1):
  for i in range(4):
   q=M(s*3.05,0,.6-2.7*i,ry=-s*pi/2);mau=[('c7473c','f1e6c8'),('3f7f8f','f1e6c8'),('d1903a','f1e6c8'),('5f8a4c','f1e6c8')][(i+(s>0))%4]
   ink(q,0,.40,.30,1.0,.40,.36,'9a6a42',.018,'b');ink(q,0,.83,.32,1.06,.04,.42,'b98556',.014,'b')
   for x in (-1.0,1.0):
    for z in (-.55,.72):ink(q,x,1.02,z,.04,1.02,.04,'7a4a2c',.010,'c')
   for k in range(8):ink(q,-1.02+.292*k,2.12,.12,.146,.025,.86,mau[k%2],.010,'b',rx=.24);ball(q,-1.02+.292*k,1.92,.955,.146,.085,.02,mau[k%2],.5)
   for k in range(3):
    x=-.66+.66*k;ink(q,x,.93,.36,.27,.07,.25,'c9a964',.012,'c');loai=(i+k+(s>0))%4
    for j in range(9):
     a=j*2.4;d=.17*sqrt(j/9);c=[('d8492f','e25a38'),('e39a2e','f0b13e'),('5c8f3f','79ab4c'),('7d4a86','93589c')][loai][j%2]
     ball(q,x+d*cos(a),1.03+.05*(1-d/.17),.36+d*sin(a),.066,.066 if loai!=2 else .10,.066,c,.6)
 nha_ba_gian(M(-3.9,0,-14.5,ry=.12));nha_ba_gian(M(4.1,0,-15.5,ry=-.12))
 for x,z,k in ((0,-17,7),(-8.5,-16,9),(8.8,-17,12)):tree(M(x,0,z,s=1.1),k)
 for x,z,k in ((-6.6,-8,3),(6.6,-9,5)):tree(M(x,0,z),k)
@fixed_set
def dong_lua():
 """Đồng lúa: bờ ruộng ở giữa, lúa hai bên, rặng cây và núi xa."""
 _dat('86984f',40);ink(I,0,.05,-6,1.25,.06,14,'a98a5c',.0,'b');r=random.Random(9)
 for k in range(1500):
  x=r.uniform(1.45,9.5)*r.choice((-1,1));z=r.uniform(-15,3.2);h=r.uniform(.38,.58);shape('tuft',I,x,0,z,.27,h,.27,r.choice(['8fae3f','a7b843','c0b848','7f9f3c']),0,ry=k)
 _co(70,2,lambda x,z:abs(x)>1.2 or abs(x)<.75,1.2)
 for k in range(9):tree(M(-12+3*k+r.uniform(-.6,.6),0,-17-r.uniform(0,2),s=1.05),20+k)
 for x,z,a,b,c in ((-13,-46,15,8,'7f9fb0'),(7,-52,19,11,'8faebc'),(24,-46,13,7,'7f9fb0')):ball(I,x,-1,z,a,b,5,c,0)
def con_trau(p,t,di_=0.):
 """Trâu đứng, vẫy tai và đuôi. Dài khoảng 1,9 m."""
 g='5b5560';ink(p,0,.92,0,.40,.40,.78,g,.022);ink(p,0,1.0,.45,.36,.36,.40,g,.0)
 for i,(x,z) in enumerate(((-.24,.52),(.24,.52),(-.24,-.52),(.24,-.52))):ink(p,x,.32,z,.085,.34,.085,'4d4852',.014,'c');cyl(p,x,.05,z,.095,.05,.095,'2c2832',0)
 h=p@M(0,1.14+.02*sin(t*1.7),1.02,rx=.25);ink(h,0,0,0,.23,.22,.32,g,.020);ink(h,0,-.07,.28,.17,.13,.12,'7a727c',.014)
 for s in (-1,1):
  ball(h,s*.07,-.04,.39,.022,.026,.015,'2c2832',0);ball(h,s*.175,.07,.20,.040,.045,.030,'fff9ed',0);ball(h,s*.19,.07,.225,.020,.026,.015,'200f1d',0)
  ink(h@M(s*.25,.06,-.05,rz=s*(-.35+.18*sin(t*3+s))),s*.12,0,0,.14,.055,.045,'6a636e',.010)
  a=[(.12,.17,-.05),(.36,.27,-.10),(.54,.42,-.16),(.52,.60,-.18)]
  for q,w,k in zip(a,a[1:],(.055,.042,.026)):rod(h,(s*q[0],q[1],q[2]),(s*w[0],w[1],w[2]),k,'cbbfa2')
 v=.16*sin(t*2.2);rod(p,(0,1.10,-.76),(v,.62,-.92),.022,g);ball(p,v,.56,-.93,.045,.09,.045,'2c2832',0)
