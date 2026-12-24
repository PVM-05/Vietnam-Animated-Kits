"""Đồ vật, con vật và đồ rải nền dùng lại được. Mọi hàm nhận p là ma trận đặt chỗ, gốc ở mặt đất, mặt trước nhìn về +z."""
from phim_truong import *
from .canh import fixed_set
def roi_nay(g,cao=3.,T=7,nay=.16):
 """Độ cao của vật rơi: g khung sau khi thả, chạm đất ở khung T, nảy hai lần rồi nằm yên. Trước khi thả trả về `cao`."""
 if g<0:return cao
 if g<T:return cao*(1-(g/T)**2)
 h,d,g=cao*nay,T*.9,g-T
 for _ in range(2):
  if g<d:return h*4*(g/d)*(1-g/d)
  g-=d;h*=.3;d*=.6
 return 0.
def nem(g,T,a,b,cao=1.):
 """Vật bị ném từ a tới b trong T khung theo đường cong, vọt cao thêm `cao` mét."""
 u=sat(g/T);return mix(V(a),V(b),u)+V([0,4*cao*u*(1-u),0])
def vo_tan(p,g,mau,n=16,seed=0,luc=1.,co=.10):
 """Vật vỡ thành n mảnh văng ra rồi rơi xuống đất. g là số khung sau khi vỡ."""
 if g<0:return
 r=random.Random(seed);t=g/24.
 for k in range(n):
  a=r.uniform(0,2*pi);v=r.uniform(.8,2.2)*luc;u=r.uniform(1.6,4.2)*luc;y0=r.uniform(.1,.6);td=(u+sqrt(u*u+2*9.8*y0))/9.8;q=min(t,td);c=co*r.uniform(.5,1.3);w=r.uniform(-9,9)
  ink(p,v*cos(a)*q,max(c*.3,y0+u*q-4.9*q*q),v*sin(a)*q,c,c*.45,c*.8,mau[k%len(mau)],.010,'b',rx=w*q,ry=a,rz=w*.7*q if t<td else 0)
def bui_dat(x,z,g,s=1.,mau='d8bd92'):
 """Bụi tung khi vật nặng chạm đất, tan trong khoảng 12 khung."""
 if not 0<=g<13:return
 u=g/13.
 for j in range(9):
  a=j*2*pi/9;shape('puff',I,x+s*(.25+.9*u)*cos(a),.10+.30*u*s,z+s*(.18+.6*u)*sin(a),.26*s*(1+u),.20*s*(1+u),.26*s*(1+u),mau,.60*(1-u)**1.3)
def con_cho(p,t,mau='9a6238',gam=0.,mung=0.,ngoam=False,nhay=0.):
 """Chó. gam: 0 hiền, 1 gầm nhe răng. mung: vẫy đuôi, lè lưỡi. ngoam: ngậm xương. Dài khoảng 1 m."""
 toi='5e3a24';rung=.010*gam*sin(t*40);q=p@M(rung,0,0);ha=-.10*gam*ease(1)
 for i,(x,z) in enumerate(((-.15,.32),(.15,.32),(-.15,-.36),(.15,-.36))):
  dx=.05*(1 if z>0 else 0)*gam;ink(q,x*(1+.3*gam),.20,z+dx,.052,.22,.060,mau,.013,'c');ink(q,x*(1+.3*gam),.045,z+dx+.03,.065,.042,.085,toi,.010)
 ink(q,0,.50,-.05,.215,.205,.46,mau,.020);ink(q,0,.55+ha*.4,.26,.215,.225,.24,mau,.0)
 ink(q,0,.42,.30,.13,.13,.10,'e9d3ae',.0)
 for k in range(12):a=k*pi/6;ink(q,.175*sin(a),.71+ha*.6+.03*cos(a),.40+.06*cos(a),.045,.040,.045,'a83a34',.008)
 h=q@M(0,.86+ha+.02*sin(t*3),.52+.05*gam,rx=.10*gam+.03*sin(t*2.1),rz=.05*sin(t*1.7)*(1-gam));ink(h,0,0,0,.205,.185,.20,mau,.020)
 mo=max(.55*gam*(.7+.3*sin(t*24)),.45*mung);m=h@M(0,-.045,.15);ink(m,0,.015,.10,.105,.070,.15,'c89a68',.014);ball(m,0,.055,.235,.046,.034,.030,'221a22',.6)
 j=m@M(0,-.055,.0,rx=.62*mo);ink(j,0,-.018,.10,.088,.034,.135,'c89a68',.012);ball(j,0,.012,.105,.066,.014,.112,'7a2430',-1)
 for s in (-1,1):
  if gam>.2 or mung<.1:
   cone(m,s*.062,-.050,.19,.018,.036,.018,'fff8e6',-1,rx=pi)
   if gam>.2:
    cone(m,s*.030,-.048,.215,.013,.024,.013,'fff8e6',-1,rx=pi);cone(j,s*.055,.035,.18,.014,.026,.014,'fff8e6',-1)
  ball(h,s*.078,.045,.165,.048,.046,.034,'fff9ed',-1);ball(h,s*.072,.042,.197,.020,.026,.014,'1c1420',-1)
  if gam>.2:ink(h,s*.080,.096,.175,.062,.020,.030,toi,.006,'b',rz=s*.55)
  ink(h@M(s*.155,.13,-.03,rz=-s*(.35+.5*(1-gam)),rx=-.35*gam),0,.07,0,.060,.115,.035,toi,.012)
 if mung>.1:ink(j,.02,-.01,.23,.040,.012,.085,'e27a86',.007,rx=.55)
 if ngoam:khuc_xuong(m@M(0,-.045,.17,ry=pi/2),.72)
 v=.75*sin(t*(20 if mung>.1 else 5))*(.25+.75*mung);a,b=V([0,.60,-.48]),V([.22*v,.92-.18*gam,-.66]);rod(q,tuple(a),tuple(b),.034,mau);ink(q,*b,.045,.070,.045,toi,.010,rz=-v)
def khuc_xuong(p,s=1.):
 q=p@M(s=s);rod(q,(0,0,-.17),(0,0,.17),.038,'f5ead0')
 for z in (-.19,.19):
  for x in (-.042,.042):ink(q,x,0,z,.052,.046,.050,'f5ead0',.010)
def con_ga(p,t,buoc=1.):
 """Gà đi, đầu gật theo bước."""
 g=.05*sin(t*11)*buoc;q=p@M(0,.0,0);ink(q,0,.30,0,.13,.125,.18,'d9803a',.014);ink(q,0,.43,.12+g,.070,.13,.075,'e59a4a',.012,rx=.3);ink(q,0,.55,.17+g,.072,.068,.072,'e59a4a',.012)
 cone(q,0,.545,.27+g,.026,.055,.026,'e8b730',.3,rx=pi/2);ink(q,0,.60,.19+g,.014,.050,.055,'c8322b',.008);ink(q,0,.485,.225+g,.018,.035,.018,'c8322b',.006)
 for s in (-1,1):
  ball(q,s*.052,.565,.205+g,.014,.016,.012,'1c1420',-1);a=s*.45*sin(t*11)*buoc;rod(q,(s*.05,.20,0),(s*.05,.03+max(0,a)*.12,a*.20),.014,'d9a02c');ink(q,s*.05,.02+max(0,a)*.12,a*.20+.03,.040,.010,.050,'d9a02c',.006)
  ink(q,s*.120,.31,-.02,.030,.075,.120,'b8632a',.010)
 for k in range(5):ink(q,(-.06+.03*k),.42+.05*sin(k*1.3),-.20,.020,.13,.045,('2f4a44','3f6a56','8a3a2c')[k%3],.008,rx=-.7+.05*k)
def tuong_gach(p,rong=2.6,hang=10,thay=lambda k:0.,chai=lambda j:1.,cao=.21):
 """Tường gạch. thay(k): hàng thứ k còn cách chỗ nằm bao nhiêu mét (None là chưa có). chai(j): độ hiện của mảnh chai thứ j, 0 đến 1."""
 r=random.Random(12);n=int(rong/.27)
 for k in range(hang):
  d=thay(k)
  if d is None:continue
  for j in range(-n,n+1):
   x=.54*j/1.+(.27 if k%2 else 0)
   if abs(x)>rong:continue
   ink(p,x*.5*1.,.105+cao*k+d,0,.129,.095,.13,('b5563a','a94c34','c2654a','9d4530')[r.randrange(4)],.012,'b')
 top=cao*hang;d=thay(hang)
 if d is not None:ink(p,0,top+.05+d,0,rong*.5+.10,.055,.19,'cdbb98',.014,'b')
 for j in range(int(rong*5)+1):
  u=chai(j)
  if u<=0:continue
  x=-rong*.5+.04+.2*j;ink(p,x,top+.10+.14*u,.03*(-1)**j,.048,.15*u,.030,('5f9f6a','7fb6a0','8a6a3a')[j%3],.008,'cone',rz=.22*(-1)**j,ry=j)
def bao_tai(p,day=1.,mau='b98f5a'):
 """Bao tải đeo vai hoặc để đất. day: 0 lép tới 1,4 căng phồng."""
 s=.35+.65*day;ink(p,0,.30*s,0,.34*s,.32*s,.30*s,mau,.018);ink(p,0,.62*s,0,.10,.08,.10,mau,.014);rod(p,(-.10,.61*s,.02),(.10,.61*s,.02),.030,'7a5a34');ink(p,0,.74*s,0,.15,.06,.13,mau,.012)
 ink(p,.12*s,.30*s,.255*s,.09,.08,.02,'a47a48',.008,'b',rz=.2)
def duoc(p,t,k=0):
 """Đuốc tre, lửa ở y=1,0. Cầm ở y=.45."""
 rod(p,(0,0,0),(0,.88,0),.030,'8a6238');ink(p,0,.90,0,.060,.09,.060,'5a3a26',.010,'c')
 for j,(a,c) in enumerate(((.115,'f0702a'),(.082,'ffb03a'),(.045,'fff0a8'))):
  w=.03*sin(t*17+k+j);ball(p,w,1.06+.03*j*.5,0,a,a*1.7+.03*sin(t*23+k*2),a,c,-1)
def giuong(p,chan='7fa3b5'):
 """Giường gỗ, đầu giường ở phía -x. Mặt nệm cao .50."""
 for x in (-1.05,1.05):
  for z in (-.48,.48):ink(p,x,.24+(.22 if x<0 else 0),z,.055,.26+(.22 if x<0 else 0),.055,'7a4327',.012,'b')
 ink(p,-1.05,.72,0,.045,.20,.50,'8f5433',.014,'b');ink(p,0,.34,0,1.05,.06,.50,'8f5433',.014,'b');ink(p,0,.45,0,1.00,.075,.46,'f0e6d2',.012,'b');ink(p,-.74,.57,0,.20,.075,.32,'fff6e4',.014)
def noi_va_vung(p,g=0.):
 """Nồi nhôm có quai, để gõ. g: rung sau cú gõ."""
 q=p@M(rz=.12*g);ink(q,0,0,0,.21,.13,.21,'a9b0bc',.016,'c');ink(q,0,.125,0,.225,.016,.225,'c9ced8',.010,'c')
 for s in (-1,1):rod(q,(s*.20,.05,-.04),(s*.29,.05,0),.018,'7f8794');rod(q,(s*.29,.05,0),(s*.20,.05,.04),.018,'7f8794')
def dong_vang(p,t,n=60,seed=2):
 """Đống vàng tưởng tượng: tiền, thỏi, vòng, có chớp lấp lánh."""
 r=random.Random(seed)
 for k in range(n):
  d=sqrt(k/n)*1.15;a=k*2.4;y=.62*(1-(d/1.2)**1.5);ink(p,d*cos(a),y,d*.75*sin(a),.13,.030,.13,('f3c640','e0a52c','ffd95e')[k%3],.008,'c',rx=r.uniform(-.7,.7),rz=r.uniform(-.7,.7))
 for k in range(7):a=k*.9;ink(p,.62*cos(a),.36+.1*(k%2),.50*sin(a)+.1,.20,.060,.095,'ffd04a',.010,'b',ry=k*1.3,rz=.2*(-1)**k)
 for k in range(5):
  u=(t*1.3+k*.37)%1;s=.10*sin(pi*u);x,y,z=.85*cos(k*2.1),.35+.32*((k*7)%3)/2,.65
  if s>.01:
   for b in (0,pi/2):ball(p,x,y,z,.013,s,.013,'fffbe0',-1,rz=b)
def rai_nen(seed=1,x0=3.6,z0=-1.,z1=5.5,tranh=lambda x,z:False,n=46):
 """Rải đồ nhỏ cho nền khỏi trống: sỏi, lá khô, rơm, cỏ, vài món đồ sân vườn sát máy. Gọi trong @fixed_set."""
 r=random.Random(seed)
 for k in range(n):
  x,z=r.uniform(-x0,x0),r.uniform(z0,z1)
  if tranh(x,z):continue
  c=k%5
  if c==0:ink(I,x,.03,z,r.uniform(.05,.11),r.uniform(.03,.06),r.uniform(.05,.09),r.choice(['9a8f82','b3a796','857a70']),.010,ry=k)
  elif c in (1,2):
   q=M(x,.012,z,ry=k*1.7)
   for i,(d,e) in enumerate(((-.05,.040),(.0,.055),(.05,.040))):ball(q,d,.003*i,0,.045,.006,e,r.choice(['c98a35','a9632c','8f9a3c']),0)
  elif c==3:
   for j in range(4):rod(I,(x+r.uniform(-.05,.05),.012,z),(x+r.uniform(-.22,.22),.018,z+r.uniform(-.18,.18)),.008,'d9bf72',0)
  else:
   for j in range(3):shape('tuft',I,x+.10*j,0,z+.05*(j%2),.15,r.uniform(.12,.24),.15,r.choice(['58844c','7d9a4c','6a8a45']),0,ry=k+j)
def ro_rau(p,seed=0):
 r=random.Random(seed);ink(p,0,.12,0,.26,.12,.26,'c9a45c',.014,'c');ink(p,0,.23,0,.285,.022,.285,'a8823e',.010,'c')
 for k in range(9):a=k*2.4;d=.16*sqrt(k/9);ink(p,d*cos(a),.27+.05*(1-d/.16),d*sin(a),.085,.070,.085,r.choice(['7fa84a','d8492f','e39a2e','93b85a']),.009)
def choi_tre(p):
 rod(p,(0,.42,0),(0,1.45,0),.022,'b08a4c')
 for k in range(9):rod(p,(0,.46,0),(-.16+.04*k,.02,.03*(k%3-1)),.016,'a57c3c')
def den_dau(p):
 """Đèn dầu trên ghế gỗ, cao 1,15 m. Ánh sáng thật thêm bằng finish.den.append((x,y,z,bán kính))."""
 ink(p,0,.62,0,.22,.03,.22,'8f5433',.012,'b')
 for x in (-.16,.16):
  for z in (-.16,.16):ink(p,x,.30,z,.025,.30,.025,'6b3a26',.008,'b')
 ink(p,0,.72,0,.085,.06,.085,'d1ab54',.010);ink(p,0,.79,0,.045,.025,.045,'8a6a2c',.008,'c');ball(p,0,.90,0,.030,.070,.030,'fff0a8',-1);ball(p,0,.89,0,.050,.095,.050,'ffb548',-1)
 for a in range(4):rod(p,(.062*cos(a*pi/2+.4),.80,.062*sin(a*pi/2+.4)),(.045*cos(a*pi/2+.4),1.06,.045*sin(a*pi/2+.4)),.006,'e8f0f4',0)
 for j in range(4):puff(p[0,3],p[1,3]+.9,p[2,3],.20+.16*j,.20+.16*j,.20+.16*j,(1.0,.74,.36),.10)
def do_nghe(p,k):
 """Một món đồ nghề của kẻ trộm. k: 0 búa, 1 cưa, 2 xà beng, 3 thụt bồn cầu, 4 kìm, 5 đèn bão. Gốc ở giữa món đồ."""
 k%=6
 if k==0:rod(p,(0,-.24,0),(0,.20,0),.024,'a9713f');ink(p,0,.23,0,.13,.050,.050,'8d97a6',.012,'b')
 elif k==1:
  ink(p,.0,.08,0,.055,.26,.008,'c9ced8',.010,'b');ink(p,0,-.24,0,.075,.080,.024,'b5533c',.012,'b')
  for j in range(9):cone(p,.066,-.14+.055*j,0,.012,.016,.006,'c9ced8',.3,rz=-pi/2)
 elif k==2:rod(p,(0,-.34,0),(0,.28,0),.022,'5d6675');rod(p,(0,.28,0),(.09,.36,0),.022,'5d6675');rod(p,(.09,.36,0),(.13,.31,0),.018,'5d6675')
 elif k==3:rod(p,(0,-.10,0),(0,.36,0),.022,'d8b070');ink(p,0,-.17,0,.12,.085,.12,'c8402e',.014)
 elif k==4:
  for s in (-1,1):rod(p,(s*.09,-.22,0),(0,.05,0),.024,'c8402e');rod(p,(0,.05,0),(s*.045,.18,0),.024,'8d97a6')
 else:
  ink(p,0,-.14,0,.11,.030,.11,'4d6a5a',.012,'c');ball(p,0,0,0,.075,.105,.075,'ffcf6a',-1);ink(p,0,.13,0,.08,.030,.08,'4d6a5a',.012,'c')
  for a in range(4):rod(p,(.09*cos(a*pi/2),-.12,.09*sin(a*pi/2)),(.06*cos(a*pi/2),.12,.06*sin(a*pi/2)),.008,'3a4f44')
def cong_le(p,khoa=1.,mau=('8a5a3c','9a6a42'),tru='c9b48e',rung=0.):
 """Một cái cổng gỗ đứng một mình, không rào, có ổ khóa. Trả ma trận ổ khóa."""
 for s in (-1,1):
  ink(p,s*1.12,1.05,0,.16,1.05,.16,tru,.018,'b');ink(p,s*1.12,2.16,0,.21,.06,.21,'e6d6b4',.014,'b');ink(p,s*1.12,2.30,0,.10,.10,.10,'c96f5e',.012)
  q=p@M(s*.95,0,0,ry=rung*s*.05)
  for k in range(5):ink(q,-s*(.09+.19*k),1.0,0,.072,.82+.05*(k%2),.028,mau[k%2],.012,'b')
  for y in (.45,1.52):ink(q,-s*.47,y,.045,.46,.055,.022,'6b3a26',.010,'b')
 from .dien import o_khoa
 return o_khoa(p@M(.02,1.02,.115),1-khoa,1.35)
def con_chuot(p,t,so=0.,mu=True):
 """Chuột dài khoảng 1 m, phóng to cho cảnh cận. so: 0 thèm thuồng tới 1 hoảng hồn. mu: đội mũ kẻ trộm."""
 l,h='9a93a8','e7a7ad';hit=.02*sin(t*22)*(1-so);ink(p,0,.36,-.12,.27,.30,.40,l,.020);ink(p,0,.30,.10,.19,.20,.20,'cfc9d6',.0)
 for s in (-1,1):ink(p,s*.16,.05,.14,.075,.045,.13,h,.012);ink(p,s*.17,.05,-.28,.08,.045,.15,h,.012);rod(p,(s*.17,.36,.12),(s*(.11+.14*so),.36+.24*so,.34-.10*so),.032,l);ball(p,s*(.11+.14*so),.36+.24*so,.36-.10*so,.050,.048,.048,h,.4)
 q=p@M(0,.70+.03*so,.12,rx=.10*(1-so)-.10*so);ink(q,0,0,0,.25,.235,.25,l,.020);ink(q,0,-.055,.22,.13,.10,.14,'cfc9d6',.014);ink(q,0,-.02+hit,.36,.045,.038,.035,'d8707a',.010)
 for s in (-1,1):
  ink(q,s*.235,.20,-.05,.155,.165,.045,l,.018,rz=-s*.3);ball(q,s*.238,.20,.0,.105,.112,.020,h,0,rz=-s*.3);e=.062+.022*so;ball(q,s*.095,.070,.205,e+.010,e*1.15+.010,.030,'1c1420',-1);ball(q,s*.095,.070,.215,e,e*1.15,.030,'fff9ed',-1);ball(q,s*(.095-.018*(1-so)),.070-.020*(1-so),.243,.030-.012*so,.036-.014*so,.012,'1c1420',-1)
  for k in (-1,0,1):rod(q,(s*.09,-.05+.02*k,.27),(s*.34,-.04+.07*k+hit,.22),.006,'3a3340',-1)
 if so<.5:ball(q,0,-.135,.29,.045,.012,.020,'1c1420',-1);ball(q,.030,-.175-.03*((t*1.2)%1),.29,.014,.026,.012,'8fd4ef',-1)
 else:ball(q,0,-.135,.295,.040,.050,.022,'1c1420',-1)
 for k in range(12):a,b=k/12,(k+1)/12;g=lambda u:(.30*sin(3.2*u+.6*sin(t*4))*u*1.4,.16+.30*u*u,-.46-.55*u);rod(p,g(a),g(b),.030*(1-.6*a),h)
 if mu:u=q@M(0,.215,-.01,rz=.12);ink(u,0,.0,0,.30,.022,.28,'3a3340',.014,'c');ink(u,0,.075,0,.17,.085,.165,'3a3340',.014);ink(u,0,.030,0,.175,.026,.170,'8a3a2c',.0,'c')
def bay_chuot(p,sap=0.):
 """Bẫy chuột gỗ với miếng phô mai. sap: 0 giương, 1 đã sập."""
 ink(p,0,.05,0,.42,.05,.68,'c99a5c',.018,'b')
 for s in (-1,1):ink(p,s*.30,.115,0,.055,.040,.055,'8d97a6',.010,'c',rx=pi/2,ry=pi/2)
 g=pi*(1-sap)
 for a,b in (((-.30,0,0),(-.30,0,.52)),((-.30,0,.52),(.30,0,.52)),((.30,0,.52),(.30,0,0))):q=p@M(0,.13,0,rx=-g);rod(q,a,b,.024,'aab3c0',.5)
 rod(p,(0,.12,-.60),(0,.13,.10),.012,'8d97a6',.5)
 c=p@M(0,.10,.30);ink(c,0,.13,0,.17,.13,.12,'f2c23e',.016,'b',ry=.3)
 for x,y in ((-.07,.16),(.05,.09),(.08,.20)):ball(c@M(ry=.3),x,y,.120,.028,.028,.008,'c98f1e',-1)
def thoi_tiet(kieu,manh=1.,seed=4):
 """Một dòng cho thời tiết: mua, tuyet, gio (lá và vệt gió), suong. Gọi trong hàm vẽ. Tiếng nền tương ứng: T.nen('mua'...), T.nen('gio'...)."""
 r=random.Random(seed);t=finish.time;n=lambda k:int(k*manh)
 if kieu=='mua':
  for k in range(n(150)):
   x,z,v,w=r.uniform(-4.5,4.5),r.uniform(-5,5),r.uniform(11,15),r.random();y=6.5*(1-((t*v/6.5+w)%1));rod(I,(x+.10*y,y,z),(x+.10*y+.035,y+.38,z),.0075,'cfe0f2',-1)
  for k in range(n(34)):
   x,z,w=r.uniform(-3.6,3.6),r.uniform(-3,4.6),r.random();u=(t*2.6+w)%1;j=int(t*2.6+w);x+=.7*sin(j*7.1+k);z+=.6*cos(j*5.3+k)
   for a in range(5):b=a*2*pi/5;ball(I,x+.16*u*cos(b),.02+.14*u*(1-u)*4*.5,z+.12*u*sin(b),.012,.016,.012,'d6e6f6',-1)
 elif kieu=='tuyet':
  for k in range(n(300)):
   x,z,v,w,c=r.uniform(-4.5,4.5),r.uniform(-5,5),r.uniform(.8,1.5),r.random(),r.uniform(.026,.055);y=6*(1-((t*v/6+w)%1));ball(I,x+.25*sin(t*1.4+k),y,z,c,c,c,'ffffff',-1)
 elif kieu=='gio':
  for k in range(n(26)):
   z,v,w=r.uniform(-3.5,3.8),r.uniform(3.5,6),r.random();u=(t*v/11+w)%1;x=-5.5+11*u;y=.35+r.uniform(0,2.6)+.30*sin(t*5+k);ink(I,x,y,z,.075,.012,.045,r.choice(['c98a35','a9632c','8f9a3c','d8b04a']),.006,rx=t*7+k,rz=t*5+k*2)
  for k in range(n(9)):
   z,y,w=r.uniform(-3,2.5),r.uniform(.6,3.4),r.random();u=(t*.9+w)%1
   for j in range(7):a=u-.035*j;ball(I,-5.5+11*a,y+.16*sin(a*9+k),z,.20,.010*(1-j/8),.010,'f4f8ff',-1,rz=.12*cos(a*9+k))
 elif kieu=='suong':
  for k in range(n(60)):
   x,z,w=r.uniform(-5,5),r.uniform(-6,2.5),r.uniform(0,6.28);puff(x+.5*sin(t*.35+w),.35+.35*(k%4),z,1.5,.55,.8,'cfd6e2',.22)
 else:raise ValueError(f'thời tiết {kieu} không có')
