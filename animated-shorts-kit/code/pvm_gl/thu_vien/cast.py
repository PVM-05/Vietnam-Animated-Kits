from studio import *
DAU_CHAN=[];DI_TRUOT=[];DAU_NGUOI=[];SO_NGUOI=[0]      # sổ ghi chân trụ của khung đang dựng
def limb_mesh():
 verts=[]
 knots=[0,.332,.4,.46,.5,.54,.6,.668,1]
 for a,b in zip(knots,knots[1:]):
  for j in range(9):
   for t,k in [(a,j),(a,j+1),(b,j+1),(a,j),(b,j+1),(b,j)]:
    v=k*2*pi/9
    verts.append((t,cos(v),sin(v),0,1,0))
 mesh('limb',verts)
limb_mesh()
def limb(m,start,joint,end,r):
 pts=V([start,joint,end])@m[:3,:3].T+m[:3,3]
 a,b,c=pts
 batches['limb'].append([*a,0,*b,0,*c,0,0,0,0,r*np.linalg.norm(m[:3,0]),*rgb(black),-1,11])

def inked(k,m,c,w=.02,mat=None):
 # Outline measured on the figure, so near and far characters keep one style.
 batches[k].append([*m.T.flat,*rgb(c),5+w*np.linalg.norm(m[:3,0]),surface.get(c,0) if mat is None else mat])
def ink(p,x,y,z,a,b,c,col,w=.018,k='e',**kw):
 q=p@M(x,y,z,**kw);w=w*np.linalg.norm(q[:3,0])
 q[:3,:3]=q[:3,:3]*V([a,b,c])
 batches[k].append([*q.T.flat,*rgb(col),5+w,surface.get(col,0)])
def head(q,a,b,c):
 w=.026*np.linalg.norm(q[:3,0]);m=q@M(0,0,.01)
 m[:3,:3]=m[:3,:3]*V([a,b,c])
 batches['e'].append([*m.T.flat,*rgb('fff9ed'),5+w,17])
def torus(*a):
 from equipment import torus as g
 g(*a)
def face(q,role,panic=0,slide=0,sweat=0,blink=0,phase=0,variant=0,look=0,emotion=0,talk=0,mu=None,cx=None):
 soldier=role in ('army','crew')
 main=role=='chief';DAU_NGUOI.append((SO_NGUOI[0],q.copy()))
 # Plain ivory head from every side. Role reads from the hat and accessories.
 q=q@M(rz=-.087+.024*(variant%6))
 head(q,.368,.35,.288)
 r=q@M(z=.30)
 def skin(x,y):
  # Ink features sit on the round head, so a profile never shows them floating.
  k=sqrt(max(.08,1-(x/.368)**2-(y/.35)**2));n=norm(V([x/.135,y/.1225,k/.288]))
  return q@M(x,y,.012+.288*k,ry=math.atan2(n[0],n[2]))@M(rx=-math.asin(n[1]))
 def ball(p,x,y,z,*a,**k):
  if p is r and abs(x)<.25:shape('e',skin(x,y),0,0,z,*a,**k)
  else:shape('e',p,x,y,z,*a,**k)
 if cx is None and not main:cx=tam_trang(role,variant,emotion,panic)
 for j in ([] if cx and not main else [-1,1]):
  x=.115*j
  ball(r,x,.067+.016*j+.039*emotion+.012*(soldier and variant%3==1),.003,.092,.021 if not soldier else .024,.011,black,-1,rz=j*(-.12 if role in ('civil','hat') else (.34,.10,.22,-.10)[variant%4]*(1-emotion) if soldier else .22-.7*panic))
  if panic>.35:
   ball(r,x,-.004,0,.055+.026*panic,.065+.032*panic,.012,black,-1)
   ball(r,x,-.004,.006,.048+.026*panic,.057+.032*panic,.012,white,-1)
  if blink<.6 and not (emotion>.57 and variant%4==1 and not soldier):ball(r,x+.009*sin(phase)+.037*look,-.014,.021,.023,(.038-.014*panic)*(1-.7*blink),.012,'200f1d',-1)
  if panic<.36 or blink>.6:ball(r,x,.009,.021,.072,.012,.01,'200f1d',-1)
 if cx and not main:bieu_cam(ball,skin,box,r,cx,blink,look,phase,variant,role)
 elif main and cx=='huyt' and panic<.2:
  # Whistling as if nothing happened.
  ball(r,.012,-.128,.007,.030+.006*sin(phase*3),.030,.009,black,-1);ball(r,.012,-.128,.013,.014,.014,.006,'c4544e',-1)
 elif main and talk>.12:
  # Speaking mouth: dark opening, upper teeth, tongue.
  u=skin(.004,-.128)@M(0,0,.006,rz=.05);w=.082-.018*talk;h=.02+.046*talk
  ball(u,0,0,0,w,h,.010,black,-1)
  ball(u,0,-.42*h,.006,w*.6,h*.42,.008,'c4544e',-1)
  box(u,0,h*.5,.012,w*.66,h*.2,.004,'fff8df',-1)
 elif soldier and (emotion>.3 or variant%4==3):
  # Open grin or shout.
  k=max(.35,emotion);u=skin(.004,-.125)@M(0,0,.006)
  ball(u,0,0,0,.082,.026+.034*k,.010,black,-1)
  box(u,0,.012+.012*k,.010,.056,.009+.006*k,.005,'fff8df',-1)
  ball(u,0,-.022-.012*k,.006,.044,.012+.01*k,.008,'c4544e',-1)
 elif soldier and variant%4 in (1,2):
  for j in (-1,1):ball(r,.03*j,-.118,.007,.04,.0095,.007,black,-1,rz=(.12 if variant%4==1 else -.2)*j)
 elif main and emotion>.3 and panic<.2:
  # Smug half smile: flat on one side, curled up on the other.
  for x,y,w,a in ((-.050,-.142,.036,-.10),(-.004,-.139,.034,.14),(.040,-.127,.032,.42),(.070,-.106,.022,.85)):ball(r,x,y,.007,w,.0115,.008,black,-1,rz=a)
 elif main or soldier:
  u=skin(.004,-.125-.041*panic)@M(0,0,.006,rz=.095)
  w=.075+.024*panic;h=.025+.018*panic
  box(u,0,0,0,w,h,.008,black,-1)
  box(u,0,0,.01,w-.01,h-.01,.006,'fff8df',-1)
  if panic>.22 or emotion>.52 or role=='army':
   for i in (-1,0,1):box(u,i*w/2,0,.019,.004,h,.004,black,-1)
   box(u,0,0,.019,w,.004,.003,black,-1)
 else:
  if emotion>.24 and variant%4 in (0,1):
   for j in (-1,1):ball(r,.042*j,-.109,.009,.054,.013,.008,black,-1,rz=j*(.29+.21*emotion))
  elif emotion>.24:
   ball(r,0,-.12,.008,.041+.039*emotion,.014+.041*emotion,.008,black,-1)
   ball(r,0,-.141,.017,.037*emotion,.014*emotion,.005,'cc5850',-1)
  else:
   for j in (-1,1):ball(r,.035*j,-.112,.007,.043,.009,.007,black,-1,rz=.33*j if role in ('civil','hat') else 0)
 if main and slide<1.19:
  slip=ease((slide-.52)/.49)
  glasses=r@M(-.023*slide-.092*slip,.012-.086*slide-.552*slip,.048+.082*slip,rz=.061*slide+.55*slip)
  for j in [-1,1]:
   ball(glasses,j*.116,-.003,0,.107,.066,.017,'1b1627',-1,rz=.11*j)
   ball(glasses,j*.116-.023,.023,.017,.041,.006,.005,'696677',-1,rz=.41)
  box(glasses,0,.01,-.003,.041,.009,.006,black,-1)
 if sweat>0:ball(r,.274,.105-.19*sweat,.011,.031*sweat,.064*sweat,.024,'69cfee')
 hat=q@M(y=.227,rz=.07+.052*sin(phase-.5))
 if MU_LECH[0] is not None:hat=hat@MU_LECH[0]
 if role=='army':dau_hieu(ball,r,q,hat,variant)
 elif role=='crew':
  for x,y,a in ((-.205,-.055,.5),(-.175,-.082,.4)):ball(r,x,y,.003,.034,.010,.004,'8f8a84',-1,rz=a)
 if role=='army' and MU[variant%12] in (1,2,4):mu_linh(hat,q,variant)
 elif role=='army':
  # Pith helmet: domed crown, sloping brim, cloth band, vent button, star badge.
  h=hat@M(0,.018,0,rz=.03*(variant%3-1))
  inked('pith',h,['6c7450','646e48','777b58'][variant%3],.02,19)
  cyl(h,0,.026,0,.338,.016,.322,'4a5233',0)
  ink(h,0,.25,0,.036,.018,.036,'4a5233',.008)
  ink(h,0,.112,.296,.052,.052,.014,'c8322b',.008,rx=-.34)
  shape('star',h@M(0,.115,.315,rx=pi/2-.34),0,0,0,.040,.005,.040,gold,-1)
  if MU[variant%12]==3:
   for k in range(9):
    a=k*.7+.35;ink(h,.30*sin(a),.10+.05*(k%3),.28*cos(a),.10,.028,.055,('58844c','87a949','457433')[k%3],.008,ry=a,rz=.5+.3*(k%2))
 elif role=='crew':
  # Padded tanker cap, ear cups at the sides and a clear ivory face and nape.
  ink(hat,0,.052,-.012,.352,.18,.318,'6f7d68',.02)
  for j in (-1,0,1):ink(hat,j*.155,.142,-.01,.044,.112,.255,'839079',.009)
  # Goggles pushed up on the padded cap.
  for j in (-1,1):
   ink(hat,j*.105,.098,.292,.092,.062,.03,'2b2c38',.009,rx=-.3)
   ball(hat,j*.105,.103,.318,.068,.042,.014,'9db8bd',0,rx=-.3)
  for j in (-1,1):ink(hat,j*.332,-.085,-.01,.06,.205,.155,'6f7d68',.014)
 elif role=='hat':
  ink(hat,0,.128,0,.52,.155,.5,'eac062',.018,'cone')
 elif role=='civil':
  kind=(0,1,2,3,13,15,16,18,19,12,10,4)[variant%12] if mu is None else mu
  hair=['6b4a3c','584442','7a5a44','4d4148','806048'][variant%5]
  if kind==0:                                    # side parting
   ink(hat,-.05,.066,.0,.27,.078,.225,hair,.016,rz=.12)
  elif kind==1:                                  # small bun
   ink(hat,0,.07,-.02,.262,.072,.215,hair,.016)
   ink(hat,.02,.16,-.1,.098,.082,.09,hair,.016)
  elif kind==2:                                  # cloth cap
   cap=['b9785a','7f97a6','a9a06a'][variant%3]
   ink(hat,0,.058,-.015,.315,.108,.29,cap,.018)
   ink(hat,0,.022,.27,.2,.022,.13,cap,.016)
  elif kind==3:                                  # head scarf with a knot
   cap=['c96f5e','6e94ad','d6b35c'][(variant//6)%3]
   ink(hat,0,.044,-.02,.326,.12,.29,cap,.018)
   ink(hat,.2,-.02,-.23,.07,.055,.06,cap,.014)
  elif kind==4:                                  # three loose strands
   for j in (-1,0,1):rod(hat,(.05*j,.09,.0),(.1*j+.03,.21-.03*abs(j),.02),.014,black)
  elif kind==6:                                  # thin, blond, swept to one side
   ink(hat,-.02,.072,-.02,.262,.066,.215,'d8b066',.016,rz=.05)
   ink(hat,-.13,.085,.10,.13,.045,.09,'e6c583',.012,rz=.35)
  elif kind==7:                                  # bald with round glasses
   for j in (-1,1):torus(r@M(j*.116,0,.035,rz=.05*j),.082,.011,'2b2433',18)
   rod(r,(-.034,.008,.035),(.034,.008,.035),.008,'2b2433')
   for j in (-1,1):ink(q,j*.335,.02,-.06,.045,.085,.10,'8b8286',.010)
  elif kind==8:                                  # fedora with a dark band
   h=hat@M(0,.045,-.01,rz=-.05);cyl(h,0,0,0,.45,.016,.42,black,-1);ink(h,0,.014,0,.43,.014,.40,'7a6a5a',.010,'c')
   ink(h,0,.13,0,.255,.125,.235,'7a6a5a',.018);cyl(h,0,.055,0,.262,.030,.242,'2b2433',0)
  elif kind==9:                                  # short dark crop and a moustache
   ink(hat,0,.066,-.03,.268,.062,.215,'3a3540',.016)
   for j in (-1,1):ball(r,.045*j,-.075,.012,.055,.017,.010,'3a3540',-1,rz=-.28*j)
  elif kind==10:                                 # tall grey hair, thin glasses
   ink(hat,.02,.088,-.02,.25,.085,.21,'b9b3b0',.016,rz=-.10)
   for j in (-1,1):torus(r@M(j*.116,0,.035),.078,.008,'4a4550',18)
   rod(r,(-.038,.008,.035),(.038,.008,.035),.006,'4a4550')
  elif kind==11:                                 # grey crew cut
   ink(hat,0,.072,-.02,.255,.055,.21,'8b8286',.016)
   for k in range(7):ball(hat,-.18+.06*k,.115-.004*(k-3)**2,.07,.022,.022,.03,'a39a9c',0)
  elif kind==12:                                 # tall quiff and sideburns
   ink(hat,0,.060,-.04,.262,.070,.215,'2f2a36',.016)
   for x,y,z,a,b in ((-.10,.125,.10,.115,.062),(.03,.145,.11,.120,.070),(.14,.115,.08,.090,.052)):ink(hat,x,y,z,a,b,.10,'2f2a36',.012,rz=.25)
  elif kind==13:                                 # curls on the crown
   for k in range(15):
    a=k*2.4;d=.068*sqrt(k);ink(hat,d*sin(a),.105-.55*d*d,d*cos(a)*.85-.01,.074,.066,.070,hair,.011)
  elif kind==14:                                 # flat top
   ink(hat,0,.050,-.02,.268,.062,.215,'5b4d52',.014);ink(hat,0,.100,-.02,.188,.040,.140,'3a3038',.014,'b')
  elif kind==15:                                 # bob fringe with a headband
   ink(hat,0,.060,-.02,.285,.085,.235,'3a3038',.016)
   for j in range(5):ink(hat,-.15+.075*j,.012+.012*(j%2),.205,.045,.045,.05,'3a3038',.008)
   for k in range(11):
    a=-1.35+.27*k;ink(hat,.292*sin(a),.03+.115*cos(a),.04,.036,.022,.030,'c8574c',.006,rz=-a)
  elif kind==16:                                 # beret
   cap=['8a3f45','3f5570','5c5a3c'][variant%3];ink(hat,.06,.085,-.03,.335,.070,.29,cap,.018,rz=-.16);cyl(hat,0,.030,-.01,.285,.022,.25,'2b2433',0);ink(hat,.07,.165,-.03,.018,.030,.018,cap,.006)
  elif kind==17:                                 # oiled side part, thin moustache
   ink(hat,.05,.064,-.02,.25,.072,.215,'262231',.016,rz=-.12);ink(hat,-.15,.052,.02,.115,.052,.17,'262231',.012,rz=.22)
   rod(hat,(-.085,.128,.12),(-.080,.130,-.14),.006,'6b6478',0)
   for j in (-1,1):ball(r,.036*j,-.082,.012,.040,.007,.008,'262231',-1,rz=-.22*j)
  elif kind==18:                                 # receding, tufts at the sides, thick moustache
   for j in (-1,1):
    for k in range(3):ink(q,j*(.315+.012*k),.115-.042*k,-.05-.03*k,.040,.032,.042,'8b8286',.008)
    ball(r,.042*j,-.078,.014,.058,.023,.012,'8b8286',-1,rz=-.24*j)
   for k in (-1,0,1):rod(hat,(-.10,.075+.012*k,.05*k),(.12,.098,.05*k+.02),.010,'8b8286')
  elif kind==19:                                 # ponytail and a flower
   ink(hat,0,.062,-.03,.272,.078,.220,'4a3a34',.016);ink(hat,.10,.10,-.255,.075,.075,.070,'4a3a34',.012);ink(hat,.17,-.03,-.33,.055,.125,.055,'4a3a34',.012,rz=.35)
   for k in range(5):ball(hat,-.19+.034*cos(k*1.257),.085+.034*sin(k*1.257),.175,.024,.024,.016,'f4b6c0',-1)
   ball(hat,-.19,.085,.190,.016,.016,.012,'f3c93f',-1)
 elif main:
  # Black hair combed straight back, with comb lines.
  ink(hat,0,.052,-.040,.262,.080,.222,'322c3a',.016)
  for k in (-2,0,2):
   u=k*.070;top=.052+.080*sqrt(max(0,1-(u/.262)**2))
   for z0,z1,d in ((.15,.06,-.030),(.06,-.06,-.004),(-.06,-.17,-.022)):
    rod(hat,(u*1.02,top+(d if z0>.1 else -.004)-.004,z0),(u,top+(-.004 if z0>.1 else d),z1),.006,'5a5168',0)
 elif role in ('official','clerk'):
  ink(hat,-.02,.064,-.02,.262,.066,.215,'8b8286',.016)
 else:
  # Bodyguards: bare head, dark glasses and an earpiece.
  for j in (-1,1):ball(r,j*.116,-.002,.03,.1,.056,.016,'1b1627',-1,rz=.05*j)
  box(r,0,.012,.027,.041,.009,.006,black,-1)
  ball(q,.352,-.03,.02,.03,.042,.03,'3a3a46',1)
# Nét mặt theo tâm trạng: mỗi mục là (lông mày trong, ngoài), kiểu mắt, kiểu miệng.
CX=dict(ngat=((.128,.112),'hip','hahe'),liec=((.052,.086),'lim','lech'),binh=((.078,.082),'thuong','nhe'),cuoi=((.104,.092),'hip','to'),reo=((.116,.096),'thuong','ha'),ngac=((.134,.126),'tron','o'),
 quyet=((.050,.094),'thuong','mim'),gat=((.040,.098),'nheo','rang'),nghi=(None,'nghi','lech'),lo=((.118,.072),'thuong','song'),met=((.088,.066),'lim','ngan'),
 cam=((.122,.080),'long','nhe'),khoc=((.134,.074),'long','nhe'),huyt=((.104,.092),'thuong','chu'),het=((.040,.104),'tron','ha'),hoang=((.138,.090),'tron','song'),
 dac_y=((.060,.118),'lim','khoe'),nhay=((.090,.104),'nhay','khoe'),nhan=((.034,.100),'nham','rang'),choang=((.128,.070),'xoay','song'),thet=((.150,.120),'tron','thet'),
 buon=((.126,.070),'lim','meu'),nham=((.036,.112),'nheo','ranh'),ngu=((.078,.074),'ngu','chu'),nhe_nhom=((.104,.090),'ngu','nhe'),nghi_ngo=(None,'lim','ngan'))
def tam_trang(role,v,e,panic):
 """Tâm trạng mặc định. Đám đông đổi nét mặt theo thời gian, lệch nhau từng người."""
 if panic>.35:return 'hoang'
 k=v*5+int((finish.time*24+v*17)//46)
 ds=('reo','cuoi','cam','reo','ngac','cuoi','binh') if e>.6 else ('quyet','gat','binh','quyet','reo','cuoi') if e>.25 else ('quyet','binh','met','nghi','quyet','lo') if role in ('army','crew') else ('binh','nghi','ngac','lo','huyt','cuoi')
 return ds[k%len(ds)]
def bieu_cam(ball,skin,box,r,cx,blink,look,phase,v,role):
 may,mat_,mieng=CX[cx];den='200f1d';nu=role=='army' and MU[v%12]==4
 def net(ps,w=.0105,c=den,z=.016):
  if len(ps)>2:
   # Uốn mượt qua các điểm (Catmull-Rom) để nét không gợn khi cận mặt.
   P=[V(p) for p in [ps[0],*ps,ps[-1]]];ps=[ps[0]]+[tuple(.5*(2*b+(d-a_)*u+(2*a_-5*b+4*d-e)*u*u+(3*b-a_-3*d+e)*u**3)) for a_,b,d,e in zip(P,P[1:],P[2:],P[3:]) for u in (.25,.5,.75,1.)]
  for (a,b),(c_,d) in zip(ps,ps[1:]):ball(r,(a+c_)/2,(b+d)/2,z,sqrt((a-c_)**2+(b-d)**2)*.5+w*.75,w,.009,c,-1,rz=math.atan2(d-b,c_-a))
 for j in (-1,1):
  x=.115*j;a,b=may if may else ((.044,.060) if j<0 else (.128,.112))
  net([(x-.066*j,a),(x,(a+b)/2+.012),(x+.066*j,b)],.0155 if not nu else .010)
  kieu=mat_ if mat_!='nghi' else ('nheo' if j<0 else 'thuong')
  if blink>.6 and kieu!='hip':net([(x-.052,-.012),(x+.052,-.012)],.011)
  elif kieu=='hip':net([(x-.050,-.030),(x-.026,-.004),(x,.005),(x+.026,-.004),(x+.050,-.030)],.0125)
  elif kieu=='ngu':net([(x-.050,-.004),(x-.026,-.020),(x,-.025),(x+.026,-.020),(x+.050,-.004)],.0115)
  elif kieu=='nham':net([(x+.046*j,.020),(x-.040*j,-.008)],.0125);net([(x-.040*j,-.008),(x+.046*j,-.034)],.0125)
  elif kieu=='nhay':
   if j>0:net([(x-.050,-.014),(x,-.002),(x+.050,-.014)],.013)
   else:ball(r,x+.037*look,-.014,.021,.025,.040,.012,den,-1)
  elif kieu=='xoay':
   ball(r,x,-.008,.004,.070,.078,.010,black,-1);ball(r,x,-.008,.010,.061,.069,.010,white,-1);t0=finish.time*7*j
   net([(x+(.008+.0056*k)*cos(t0+k*.85),-.008+(.008+.0062*k)*sin(t0+k*.85)) for k in range(9)],.0062,z=.022)
  elif kieu=='nheo':net([(x-.050*j,-.026),(x+.050*j,-.002)],.012);ball(r,x+.030*look,-.022,.021,.022,.017,.010,den,-1)
  elif kieu=='lim':net([(x-.052,.004),(x+.052,.0)],.013);ball(r,x+.034*look,-.016,.017,.024,.020,.010,den,-1)
  elif kieu=='tron':
   ball(r,x,-.008,.004,.070,.078,.010,black,-1);ball(r,x,-.008,.010,.061,.069,.010,white,-1);ball(r,x+.030*look,-.010,.020,.020,.024,.010,den,-1)
  elif kieu=='long':
   ball(r,x+.030*look,-.014,.018,.034,.044*(1-.6*blink),.012,den,-1);ball(r,x+.030*look-.011,.004,.030,.011,.013,.006,white,-1);ball(r,x+.030*look+.012,-.030,.030,.006,.007,.005,white,-1)
   if cx=='khoc':
    for k in range(3):
     a=(finish.time*.55+k/3+.17*j)%1;ball(r,x+.030*j+.012*a*j,-.055-.20*a,.012,.013,.022,.009,'69cfee',-1)
   elif j>0:ball(r,x+.040,-.075-.012*sin(phase),.012,.015,.026,.010,'69cfee',-1)
  else:ball(r,x+.037*look,-.014,.021,.025,.040*(1-.7*blink),.012,den,-1)
  if nu and kieu!='hip':
   for k in (0,1):net([(x+.034*j,.016-.012*k),(x+(.062+.004*k)*j,.034-.020*k)],.006)
 y=-.128
 if mieng=='nhe':net([(-.052,y+.010),(-.018,y-.006),(.022,y-.004),(.056,y+.016)])
 elif mieng=='mim':net([(-.050,y-.006),(0,y+.004),(.050,y-.008)],.012)
 elif mieng=='ngan':net([(-.030,y-.006),(.030,y-.002)])
 elif mieng=='lech':net([(-.045,y-.012),(.010,y-.006),(.056,y+.014)])
 elif mieng=='song':net([(-.066,y-.008),(-.034,y+.008),(0,y-.010),(.034,y+.008),(.066,y-.010)])
 elif mieng=='chu':ball(r,.012,y,.007,.027,.027,.009,black,-1);ball(r,.012,y,.013,.012,.012,.006,'c4544e',-1)
 elif mieng=='o':ball(r,0,y-.012,.007,.038,.050,.010,black,-1);ball(r,0,y-.034,.013,.024,.018,.006,'c4544e',-1)
 elif mieng=='to':
  net([(-.090,y+.022),(-.062,y-.010),(-.024,y-.026),(.024,y-.026),(.062,y-.010),(.090,y+.022)],.0125);net([(-.100,y+.030),(-.082,y+.014)],.009);net([(.100,y+.030),(.082,y+.014)],.009)
 elif mieng=='rang':
  u=skin(.002,y)@M(0,0,.006,rz=.03);box(u,0,0,0,.078,.031,.008,black,-1);box(u,0,0,.010,.070,.023,.006,'fff8df',-1)
  for i in (-1,0,1):box(u,i*.036,0,.019,.003,.023,.004,black,-1)
  box(u,0,0,.019,.070,.003,.003,black,-1)
 elif mieng=='hahe':                              # há to cười: miệng chữ D, răng trên, lưỡi, khóe nhếch
  k=1+.16*sin(phase*2);W_,H_=.105,.078*k;u=skin(0,y-.018)@M(0,0,.004)
  for j in range(20):
   a=j/19;ww=W_*sqrt(max(.02,1-a**2.2));box(u,0,.020-a*H_*1.45,.002+.0002*j,ww,H_*.046+.003,.007,black,-1)
  box(u,0,.010,.013,W_*.84,.0125,.004,'fff8df',-1);ball(r,0,y-.018-.066*k,.017,W_*.52,.026*k,.006,'c4544e',-1)
  net([(-W_-.012,y+.022),(-W_+.012,y-.002)],.010);net([(W_+.012,y+.022),(W_-.012,y-.002)],.010)
  for j in (-1,1):ball(r,j*(.196+.010*sin(phase*2+j)),-.030-.010*sin(phase),.010,.015,.024,.008,'69cfee',-1,rz=j*.5)
 elif mieng=='khoe':net([(-.040,y-.010),(.004,y-.014),(.046,y+.006),(.074,y+.038)],.0125);net([(.064,y+.044),(.086,y+.032)],.008)
 elif mieng=='meu':net([(-.054,y-.028),(-.024,y-.006),(.020,y-.006),(.052,y-.030)],.0125)
 elif mieng=='ranh':                              # cười nham hiểm: hàm răng hình lưỡi liềm lệch một bên
  cung=[(-.080+.170*k/24,y-.026+.062*(2*k/24-.85)**2+.012*k/24,.031*sin(pi*(.04+.92*k/24))) for k in range(25)]
  for x,c,h in cung:box(r,x,c,.030,.0045,h,.006,'fff8df',-1)
  net([(x,c+h) for x,c,h in cung[::4]],.0075,z=.034);net([(x,c-h) for x,c,h in cung[::4]],.0075,z=.034)
  for x,c,h in cung[4:22:4]:box(r,x,c,.038,.0028,h,.003,black,-1)
 elif mieng=='thet':                              # hét há to: miệng dài, răng trên, lưỡi rung
  h=.092+.007*sin(phase*4);u=skin(0,y-.030)@M(0,0,.006);ball(r,0,y-.030,.006,.086,h,.010,black,-1);ball(r,0,y-.034,.012,.072,h-.014,.006,'5c1c26',-1);box(u,0,h*.66,.016,.050,.011,.005,'fff8df',-1);ball(r,0,y-.030-h*.52,.019,.050,h*.34,.007,'e0626c',-1)
 elif mieng=='ha':
  h=.050+.008*sin(phase*2+v);ball(r,0,y-.012,.006,.076,h,.010,black,-1);u=skin(0,y-.012)@M(0,0,.006)
  box(u,0,h*.52,.012,.052,.010,.005,'fff8df',-1);ball(r,0,y-.012-h*.48,.014,.042,h*.36,.008,'c4544e',-1)
def dau_hieu(ball,r,q,hat,v):
 """Một dấu riêng cho mỗi người lính, nằm trên đầu trắng, không che đầu."""
 k=v%12;toc='3a3038'
 if k==0:                                         # tóc mái lòi dưới vành mũ, tàn nhang
  for j in range(3):ball(r,-.10+.052*j,.176-.008*j,.010,.034,.022,.012,toc,-1,rz=.6)
  for j in (-1,1):
   for i in range(3):ball(r,j*(.165+.024*i),-.070-.016*(i%2),.004,.0065,.0065,.004,'c98d6a',-1)
 elif k==1:                                       # râu quai nón lún phún
  for i in range(17):
   a=-1.15+.144*i;ball(r,.255*sin(a),-.045-.175*cos(a)-.012*(i%2),.003,.0065,.0065,.004,'6d6670',-1)
 elif k in (2,8):                                 # băng trán vải: trắng hoặc khăn rằn
  for i in range(26):
   a=i*2*pi/26;ink(q,.330*sin(a),.150,.262*cos(a)+.01,.046,.032,.022,'f3eee0' if k==2 else ('f4ecd8','3a3540')[i%2],.005,ry=a)
  for j in (0,1):ink(q,.12+.05*j,.07-.05*j,-.29-.02*j,.030,.075,.012,'f3eee0' if k==2 else '3a3540',.006,rz=.4)
 elif k==3:                                       # kính tròn gọng mảnh
  for j in (-1,1):torus(r@M(j*.116,-.008,.040,rz=.05*j),.084,.009,'4a4038',18)
  rod(r,(-.034,.0,.042),(.034,.0,.042),.007,'4a4038')
 elif k==5:                                       # ria mép
  for j in (-1,1):ball(r,.042*j,-.080,.014,.052,.015,.010,toc,-1,rz=-.30*j)
 elif k==6:                                       # băng dán má
  for a in (.5,-1.07):ball(r,-.205,-.075,.006,.040,.012,.006,'e2b48c',-1,rz=a)
 elif k==7:                                       # ngậm cọng cỏ
  rod(r,(.050,-.128,.050),(.185,-.092,.120),.006,'7f9a4a',0);ink(r,.200,-.088,.128,.026,.010,.010,'a9b85c',.004,rz=.3)
 elif k==9:                                       # bút chì gài tai
  rod(q,(.335,.075,.12),(.355,.105,-.14),.013,'d9a23c',0);rod(q,(.332,.071,.15),(.335,.075,.12),.008,'2b2433',0)
 elif k==10:                                      # lớn tuổi: ria bạc, nếp nhăn
  for j in (-1,1):
   ball(r,.046*j,-.080,.014,.058,.019,.011,'a8a2a0',-1,rz=-.22*j);ball(r,.205*j,-.028,.004,.022,.0045,.004,'a09890',-1,rz=.4*j);ball(r,.208*j,-.046,.004,.020,.0045,.004,'a09890',-1,rz=.1*j)
 elif k==11:                                      # nốt ruồi, tóc mai
  ball(r,.072,-.080,.006,.010,.010,.006,'4a3038',-1)
  for j in (-1,1):ink(q,j*.340,.055,.03,.018,.060,.030,toc,.006)
def mu_linh(hat,q,v):
 k=MU[v%12];mau=('6f7a4c','7b7a52','5b6a48')[v%3]
 if k in (1,4):
  # Mũ tai bèo: chóp mềm, vành vải lượn sóng.
  h=hat@M(0,.018,0,rz=.05*(v%3-1))
  for j in range(22):
   a=j*2*pi/22;d=.030*sin(3*a+v)
   ink(h,.375*sin(a),-.018+d,.355*cos(a),.082,.016,.105,mau,.012,ry=a,rx=.24)
  ink(h,0,.085,0,.305,.128,.285,mau,.018);cyl(h,0,.030,0,.318,.022,.298,'48523a',0)
 else:
  ink(hat,-.02,.062,-.02,.272,.070,.225,('3a3038','4a3a34','2f2a36')[v%3],.016,rz=.08)
  for j in range(4):ink(hat,-.15+.09*j,.070-.012*j,.165,.055,.035,.06,('3a3038','4a3a34','2f2a36')[v%3],.008,rz=.4)
 if k==4:
  for s in (-1,1):
   for j in range(5):ink(q,s*(.335+.010*j),-.09-.068*j,-.03+.02*j,.048-.004*j,.042,.048-.004*j,'3a3038',.010)
   ink(q,s*.385,-.42,.05,.036,.022,.036,'c8322b',.008)
def them_do(p,v):
 if KHAN[v%12]:
  # Khăn rằn quấn cổ, một vạt thả trước ngực.
  for j in range(20):
   a=j*pi/10;ink(p,.150*sin(a),.612+.012*cos(2*a),.125*cos(a)+.01,.040,.040,.034,('f4ecd8','3a3540')[j%2],.007,ry=a)
  for j in range(5):
   for i in range(3):box(p,.055+.030*i,.545-.050*j,.186+.003*j,.015,.025,.006,('f4ecd8','3a3540')[(i+j)%2],0)
 d=DO[v%12]
 if d==3:
  # Máy vô tuyến đeo lưng, cần ăng ten.
  ink(p,0,.34,-.255,.165,.215,.085,'59664a',.014,'b');box(p,0,.50,-.345,.11,.030,.008,'2b2c36',0)
  for j in range(3):cyl(p,-.08+.08*j,.42,-.345,.022,.010,.022,'c9c2a4',0,rx=pi/2)
  rod(p,(.12,.55,-.25),(.20,1.75,-.34),.010,'2b2c36');rod(p,(-.13,.52,-.24),(-.30,.40,.02),.012,'2b2c36')
 if d==4:
  rod(p,(.18,.56,.13),(-.21,.10,.17),.018,'d8cfae')
  ink(p,-.255,.06,.03,.060,.095,.105,'efe6cf',.012,'b')
  for a_,b_ in ((.018,.055),(.055,.018)):box(p,-.318,.06,.03,.004,a_,b_,'c8322b',-1)
def garment_mesh():
 # Closed, softly tapered cloth shell. The front stays broad for graphic details.
 rings=[(-.047,.003,.002),(-.045,.124,.095),(-.031,.181,.134),(.002,.211,.151),
        (.065,.222,.158),(.145,.219,.159),(.255,.211,.151),(.37,.218,.154),
        (.471,.235,.155),(.528,.234,.148),(.574,.213,.135),(.611,.166,.113),
        (.644,.096,.079),(.657,.003,.002)]
 shell('garment',rings,.33)
def shell(name,rings,wide=0):
 # Closed lathe, rings listed from the underside to the top.
 def point(i,j):
  y,w,d=rings[i];a=j*pi/16
  return V([w*sin(a),y,d*cos(a)*(1+wide*sin(a)**2)])
 def vertex(i,j):
  tangent=point(i,j+1)-point(i,j-1)
  up=point(min(i+1,len(rings)-1),j)-point(max(0,i-1),j)
  return (*point(i,j),*norm(np.cross(tangent,up)))
 v=[]
 for i in range(len(rings)-1):
  for j in range(32):
   a,b,c,d=vertex(i,j),vertex(i,j+1),vertex(i+1,j+1),vertex(i+1,j)
   v.extend((a,b,c,a,c,d))
 mesh(name,v)
garment_mesh()
shell('belt',[(.098,.2,.14),(.099,.231,.170),(.128,.232,.171),(.157,.231,.169),(.158,.2,.14)],.33)
shell('pith',[(y,w,w*.95) for y,w in [(-.012,.004),(-.014,.30),(-.052,.39),(-.105,.495),(-.112,.512),(-.098,.518),(-.052,.43),(-.008,.352),(.028,.332),(.09,.316),(.155,.27),(.21,.19),(.238,.1),(.247,.003)]])

# Mỗi biến thể lính là một người khác: mũ, tóc, khăn, đồ mang, dáng người.
MU=(0,1,3,2,4,0,1,4,2,3,0,1)            # 0 mũ cối, 1 tai bèo, 2 đầu trần, 3 mũ cối cài lá, 4 tai bèo và tóc tết
KHAN=(0,1,0,0,1,0,0,0,1,0,0,1)          # khăn rằn
DO=(0,1,0,2,1,3,0,1,4,0,4,2)            # 0 ba lô, 1 ruột tượng, 2 đi nhẹ, 3 máy vô tuyến, 4 túi cứu thương
AO=('6b7746','56694c','7e7a50','66764e','4e6452','7a7f58','5e6d42','87815e','60704f','6f7349','50614a','75784d')
VOC=((1,1),(.90,1.07),(1.15,.93),(1.0,1.03),(.88,.95),(1.10,1.05),(.94,.96),(.86,1.0),(1.18,1.0),(1.0,.92),(.92,1.09),(1.06,.97))
TAY_VOI=[];MU_LECH=[None]
def khuyu(tay,i,dai=.74):
 """Khuỷu cong xuống và ra ngoài sao cho cánh tay dài gần như không đổi, thay vì kéo dãn như sợi dây."""
 vai=V([i*.203,.504,0]);d=V(tay)-vai;n=np.linalg.norm(d);u=d/max(n,1e-5);h=V([i*.55,-1.,-.25]);h=norm(h-u*(h@u))
 return vai+d*.5+h*min(.30,sqrt(max(0,(dai/2)**2-(n/2)**2))+.05)
NGUOI=[]                                # [(số người, {loại khối: (đầu, cuối)})] để đo xuyên vật
def _ghi(fn):
 from functools import wraps
 @wraps(fn)
 def go(*x,**k):
  a={n:len(v) for n,v in batches.items()};r=fn(*x,**k);NGUOI.append((SO_NGUOI[0],{n:(a.get(n,0),len(v)) for n,v in batches.items() if len(v)>a.get(n,0)},bool(k.get('rider')or k.get('driver'))));return r
 return go
@_ghi
def human(m,role='chief',phase=0,walk=0,panic=0,slide=0,reach=0,blink=0,bag=False,sweat=0,turn=0,coat=None,variant=0,wave=0,grip=False,anchor=None,sneak=0,commander=False,steps=None,landing=0,rider=False,look=0,emotion=0,return_hand=False,air=0,driver=False,body_turn=0,carry=None,ready=None,stand=0,talk=0,rush=0,anchor2=None,mu=None,cx=None,voc=None,nga=(0,0),dau=(0,0),tay1=None,tay2=None,mu_m=None):
 # nga, dau: (gập trước sau, nghiêng) của thân và đầu. tay1, tay2: vị trí bàn tay tính theo thân. mu_m: ma trận dời mũ.
 if voc is None:voc=VOC[variant%12] if role=='army' else (1,1)
 SO_NGUOI[0]+=1
 if walk>.3 and steps is None and not rider:DI_TRUOT.append(SO_NGUOI[0])
 if not blink and panic<.35:
  # Four-frame blink, half, shut, shut, half. Offset per figure.
  seed=variant*7+len(role)*5+int(bool(commander))*3+int(driver)*11
  x=int(finish.time*24+seed*13)%(34+seed*5%19)
  if x<4:blink=(.5,1,1,.5)[x]
 main=role=='chief';guard=role in ('guard','fan');sold=role in ('army','crew')
 col=coat or ('90939d' if main else '5d6180' if guard else AO[variant%12] if role=='army' else '55684f' if sold else '5a6572')
 leg=.92+(.1 if guard else -.09 if main else 0)
 bob=.055*sin(phase)**2*walk
 if steps is not None:
  phase=pi*steps[0]
  bob=walk*(-(.063+.030*rush)*cos(2*phase-1.74)+.004-.045*rush)
 bob-=.192*landing+.072*air
 if rider:leg=1.002
 p=m@M(0,leg+bob,0,ry=body_turn+.106*walk*sin(phase-.39),rz=-.054*walk*sin(phase-.19),rx=(.135+.15*rush)*walk+.19*landing if steps is not None or landing else 0)
 for i in [-1,1]:
  a=i*sin(phase)*walk;b=.26*walk*max(0,i*cos(phase))
  b+=.094*sneak*max(0,i*cos(phase))
  foot=V([i*(.292+.115*walk),.047+b,a*.515])
  roll=0
  if steps is not None:
   progress,stride,level=steps[:3]
   # Each foot remains on its tread until toe-off. Swing to the next contact.
   prev=int(np.floor((progress-(i>0))/2))*2+int(i>0)
   u=progress-prev
   sweep=sat((u-.81)/1.19)
   z=(prev+2*ease(sweep)-progress+(steps[3] if len(steps)>3 else .405))*stride
   lift=.326*sin(pi*sweep)**1.5*(1+.32*cos(pi*sweep))
   y=mix(level(prev),level(prev+2),ease(min(1,1.65*sweep)))+lift
   foot=mix(V([.222*i,.05,i*.15]),V([.174*i,.049+y,z]),ease(progress/.69)) if landing else V([.174*i,.049+y,z])
   if len(steps)>4 and steps[4]:                # đi đường cong: uốn điểm đặt chân theo cung, chân trụ không trượt
    kk=steps[4];ph=kk*foot[2];foot=V([foot[0]*cos(ph)+(1-cos(ph))/kk,foot[1],sin(ph)/kk-foot[0]*sin(ph)])
   roll=.52*sin(sweep*pi*2)*walk
  elif landing:foot=V([.222*i,.05,i*.15])
  if stand:foot=mix(foot,V([.19*i,.05,-.10*i]),stand);roll*=1-stand
  if steps is not None and walk>.2 and not landing and not air and stand<.02 and sweep==0:DAU_CHAN.append((SO_NGUOI[0],i,prev,tuple((m@V([*foot,1]))[:3])))      # chân trụ, để kiểm tra trượt
  if air:foot+=V([-.055*i,.255+.111*i,-.156+.243*i])*air
  if rider:foot=V([i*.16,.455+.144*i*sin(phase),.137+.144*i*cos(phase)])
  if rider=='ngoi':foot=V([i*.17,leg+bob-.50,.62])
  hip=V([.12*i,leg+.075+bob,0])
  axis=foot-hip
  knee=(hip+foot)*.5+norm(V([0.,axis[2],-axis[1]]))*sqrt(max(.002,.52**2-np.dot(axis,axis)/4))
  if rider=='ngoi':hip=V([.12*i,leg+bob+.125,.10]);knee=V([i*.175,leg+bob+.140,.58])      # đùi nằm trên nệm, cẳng chân thả trước ghế
  limb(m,hip,knee,foot,.025)
  ball(m,foot[0]+.014*i,foot[1]+.01,foot[2]+.047,.061,.046,.136,black,-1,ry=i*.12,rx=roll)
 # Pivot at hips. Compress the coat as the feet take weight.
 bend=.038*walk*sin(phase-.32)+.024*panic
 p=p@M(rx=bend,rz=-.031*walk*sin(phase-.55),s=(1+.04*landing,1-.055*landing,1))
 p=p@M(rx=nga[0],rz=nga[1])
 p=p@M(s=(voc[0],voc[1],voc[0]))
 inked('garment',p,col,.021,18 if sold else 21 if main and coat=='dfd3b9' else 20 if role not in ('civil','hat') else None)
 if sold:
  for i in (-1,1):ink(p,i*.074,.598,.118,.074,.026,.018,col,.009,'b',rz=-.52*i,rx=-.45)
  if role=='army':
   for i in (-1,1):ink(p,i*.088,.588,.146,.02,.013,.006,'c8322b',.005,'b',rz=-.52*i,rx=-.45)
  inked('belt',p,'5a3a22',.006,0)
  ink(p,0,.128,.186,.042,.034,.010,'c9a24b',.008,'b')
  if role=='army' and not commander:
   # Canvas chest rig, three magazine pouches, straps over the shoulders.
   for i in (-1,1):
    box(p,i*.15,.41,.166,.017,.135,.012,'8a7a48',1,rz=.16*i,rx=-.06)
   for j in (-1,0,1):
    q=p@M(j*.112,.238,.184-.016*abs(j),ry=.24*j)
    ink(q,0,0,0,.048,.074,.026,'a08e55',.010,'b')
    ink(q,0,.05,.010,.05,.026,.022,'b3a064',.007,'b')
    ball(q,0,.032,.036,.009,.009,.006,'5a3a22',0)
  ink(p,.222,.06,-.05,.05,.075,.062,'66733f',.012)           # canteen
  box(p,.222,.15,-.05,.018,.02,.022,'3a3d4a')
 elif role in ('civil','hat') and variant%7!=0:
  # Period open collars, short sleeves and plain button-front shirts.
  for side in [-1,1]:
   ball(p,.234*side,.472,.018,.073,.14,.138,col,.5,rz=.29*side)
   if variant%3:box(p,.073*side,.561,.17,.082,.038,.013,col,.42,rz=.59*side)
  if variant%3:
   for k in range(4):ball(p,0,.15+.094*k,.151,.013,.014,.01,'f6ddaf',0)
   if variant%2:box(p,.126,.388,.157,.064,.056,.014,col,.44)
  else:
   ball(p,0,.01,0,.218,.096,.153,col,.6)
   for k in range(3):ball(p,.113,.341+.055*k,.158,.012,.012,.01,'e8c982',0)
 elif not (main and coat=="dfd3b9"):
  for j in (-1,1):ink(p,j*.052,.612,.096,.052,.03,.016,'fff6e2',.008,'b',rz=-.6*j,rx=-.5)
  tie='8f2f3a' if main else '39405c'
  ink(p,0,.562,.156,.028,.024,.014,tie,.008,'b')
  ink(p,0,.452,.166,.030,.088,.010,tie,.008,'b')
  if main:ink(p,.128,.452,.166,.030,.014,.008,'fff6e2',.005,'b',rz=.12)
  if main:
   for j in range(3):box(p,0,.395+j*.05,.178,.029,.005,.003,'e3c9a4',0,rz=.39)
  for j in range(2):ball(p,.012,.105+j*.105,.158,.014,.014,.008,black)
 if main and coat=='dfd3b9':
  # Short light jacket with a gathered hem and central fastening.
  cyl(p,0,.092,.008,.226,.041,.159,'ad9e85',.58)
  for side in (-1,1):
   ink(p,.078*side,.588,.122,.082,.032,.018,'efe4ce',.009,'b',rz=-.5*side,rx=-.45)
  box(p,0,.36,.176,.008,.218,.009,'684c3b',0)
 if commander:
  rod(p,(-.173,.529,.192),(.223,.094,.198),.038,'b2915f')
  box(p,-.19,.542,-.011,.073,.04,.159,'b49a58')
  box(p,.237,.1,-.117,.11,.152,.13,'845638')
  box(p,.237,.149,-.245,.115,.046,.019,'bd9260')
 kit={0:0,1:1}.get(DO[variant%12],2)
 if role=='army':them_do(p,variant)
 if role=='army' and kit==0:
  # Rounded field pack with flap, two pockets and a rolled groundsheet.
  k=p@M(0,.13,-.265)
  k[:3,:3]=k[:3,:3]*V([.98,.66,.72])
  inked('garment',k,'5f6b3f',.019,22)
  for j in (-1,1):
   ink(p,j*.098,.235,-.385,.068,.072,.03,'717c4c',.010,'b')
   ink(p,j*.098,.292,-.392,.072,.02,.032,'7d8856',.008,'b')
   box(p,j*.098,.395,-.368,.014,.10,.02,'4a3a26')
   box(p,j*.098,.345,-.39,.021,.017,.012,'c0a052')
  ink(p,0,.595,-.235,.078,.255,.078,'8b8a5c',.014,'c',rz=pi/2)
  for j in (-1,1):cyl(p,j*.13,.595,-.235,.083,.012,.083,'4a3a26',0,rz=pi/2)
 if role=='army' and kit==1:
  # Rice roll worn across the body.
  for j in range(44):
   a=j*pi/22
   ink(p,.236*sin(a),.335+.20*sin(a),.205*cos(a)-.004,.052,.052,.052,'9a9464',.010)
  for a in (.5,1.6,2.7,3.7,4.7,5.8):ink(p,.238*sin(a),.335+.20*sin(a),.207*cos(a)-.004,.056,.024,.056,'5d5636',.006,rz=.7*cos(a))
 if False:
  box(p,0,.324,-.211,.219,.236,.096,'55603c')
  box(p,0,.443,-.316,.232,.091,.023,'697249')
  for j in (-1,1):
   box(p,j*.131,.285,-.348,.024,.211,.019,'453c2e')
   box(p,j*.131,.346,-.374,.039,.036,.011,'ab9563')
  cyl(p,0,.611,-.206,.081,.289,.081,'827d52',1,rz=pi/2)
 armed=sold and not (commander or driver or grip or carry=='none')
 if armed:
  # The rifle hangs from the hands, muzzle to the figure's left or ahead.
  mode=carry or (('trail','trail','port')[variant%3] if steps is not None and walk>.3 else 'port')
  swing_r=cos(phase-.72)*walk
  port=M(.03,.245+.026*sin(2*phase-.9)*walk,.315,rz=.50+.05*sin(phase-.7)*walk+.02*sin(finish.time*1.7+variant),ry=.10)@M(ry=pi,s=.80)
  trail=M(-.375,.055+.028*cos(2*phase-1.9)*walk+.05*swing_r,.05+.15*swing_r,rx=.10+.15*cos(phase-1.35)*walk)@M(ry=pi/2,s=.80)
  sling=M(.0,.33,-.225,rz=-.95)@M(ry=0,s=.80)
  a=ready if ready is not None else float(mode=='port')
  gun=sling if mode=='slung' else trail if a<=0 else port if a>=1 else blend(trail,port,a)
  ak_prop(p@gun,mode)
 for i in [-1,1]:
  lift=reach if i==1 else (.46 if guard else 0)
  hand=(i*(.337+.19*lift),-.053+.5*lift+.147*sin(phase)*walk*i,.122+.305*lift)
  elbow=(i*(.337+.058*lift),.224+.15*lift,-.026+.218*sin(phase)*walk*i)
  if rider:
   hand=(i*.242,1.149-leg,.522);elbow=(i*.293,.211,.19)
  if i==-1 and anchor is not None:
   hand=(np.linalg.inv(p)@V([*anchor,1]))[:3]
   elbow=khuyu(hand,-1)
  if i==1 and anchor2 is not None:
   hand=(np.linalg.inv(p)@V([*anchor2,1]))[:3]
   elbow=khuyu(hand,1)
  if (tay1 if i<0 else tay2) is not None:hand=V(tay1 if i<0 else tay2,float);elbow=khuyu(hand,i)
  if i<0 and (anchor is not None or tay1 is not None) or i>0 and (anchor2 is not None or tay2 is not None):TAY_VOI.append((SO_NGUOI[0],i,float(np.linalg.norm(V(hand)-V([i*.203,.504,0])))))
  if i==-1 and wave:
   elbow=mix(V(elbow),V([-.526,.578,.097]),wave)
   hand=mix(V(hand),V([-.69+.138*sin(phase*1.5),1.15,.29]),wave)
  if steps is not None and (not grip or i<0):
   swing=-i*cos(phase-.72)*walk
   elbow=(i*.321,.274,-.254*swing)
   target=V([i*.345,.197+.243*swing,.226+.335*swing+.074*sin(phase-.41)*i])
   if armed:target=V([.325,.25+.15*swing,.15+.2*swing])
   hand=mix(V(hand),target,ease(steps[0]/.69) if landing else 1)
  if steps is not None and wave and i==-1:
   elbow=mix(V(elbow),V([-.526,.578,.097]),wave)
   hand=mix(V(hand),V([-.68+.125*sin(phase*1.5),1.14,.29]),wave)
  if bag and i==1 and steps is not None:
   # Keep case outboard of the knee, tucked inside the stair rail.
   hand=(.37,.184+.056*walk*sin(phase-.55),.021+.078*walk*cos(phase))
   elbow=(.302,.307,-.147)
  if i==1 and grip:
   elbow=(.364,.247,.149);hand=(.397,.452,.374)
  if air and i<0:
   elbow=mix(V(elbow),V([-.48,.41,-.12]),air)
   hand=mix(V(hand),V([-.781,.32,.14]),air)
  if armed and mode!='slung':
   grips=(gun@V([.150,-.085,0,1]))[:3];fore=(gun@V([-.215,-.036,0,1]))[:3];hold=(gun@V([-.09,.012,0,1]))[:3]
   if i<0:
    hand=mix(hold,grips,ease(a));elbow=mix(V([-.36,.30,-.13+.10*swing_r]),V([-.385,.245,.02]),ease(a))
   else:hand=mix(V(hand),fore,ease(a));elbow=mix(V(elbow),V([.40,.265,.10]),ease(a))
  limb(p,(i*.203,.504,0),elbow,hand,.023)
  ball(p,*hand,.048,.052,.048,black,-1)
  if bag and i==1:
   sway=.139*sin(phase-.71)*walk-.15*sneak*landing
   scale=.635 if steps is not None else .71
   # The handle pivot follows the wrist, narrow edge beside the leg.
   case(p@M(*hand,ry=pi/2,rz=sway,s=scale)@M(0,-.45,0))
  if i==-1 and role=='guard':umbrella(p@M(*hand),1-2*slide)
  if i==-1 and role=='fan':fan(p@M(*hand,rz=.56),slide)
  if i==-1 and role=='official':box(p@M(*hand),.201,-.05,.13,.24,.33,.036,'ae6a38',2,rz=.17)
 q=p@M(0,.979-.064*sneak,.036,ry=turn,rx=-(.085+.13*rush)*walk-.12*landing,rz=.052*sneak*sin(phase-.28))
 q=q@M(s=(1/voc[0],1/voc[1],1/voc[0]))
 q=q@M(0,-.30,0,rx=dau[0],rz=dau[1])@M(0,.30,0);MU_LECH[0]=mu_m
 face(q,role,panic,slide,sweat,blink,phase,variant,look,emotion,talk,mu,cx)
 return (p@M(*hand))[:3,3] if grip or return_hand else q

def brass(p,x,y,z,r=.012):
 ball(p,x,y,z,r,r,r*.7,'d9b45a',0)
def case(p,a=0):
 # Leather case: stitched panels, straps, brass corners and locks.
 ink(p,0,0,0,.48,.34,.15,'7f4025',.012,'b')
 box(p,0,-.0,.0,.484,.008,.154,'57342a',0)
 q=p@M(0,-.32,.15,rx=a)
 ink(q,0,.32,0,.48,.32,.048,'ac5f35',.012,'b')
 for i in [-1,1]:
  for y in (.012,.628):
   for z in (-.022,.030):ball(q,i*.466,y,z,.040,.038,.026,'d1ab54',.5)
   ball(p,i*.466,y-.32,-.145,.040,.038,.026,'d1ab54',.5)
  box(q,i*.307,.32,.05,.034,.32,.010,'57342a',.5)
  for y in (.06,.18,.42,.50):brass(q,i*.307,y,.062)
  ink(q,i*.307,.55,.066,.052,.056,.010,'d1ab54',.006,'b')
  box(q,i*.307,.565,.080,.024,.030,.008,'f0d488',0)
  ball(q,i*.307,.53,.080,.010,.010,.006,'3a2a1d',0)
  cyl(p,i*.14,.345,0,.036,.012,.036,'d1ab54')
  rod(p,(i*.14,.34,0),(i*.14,.45,0),.024,'2f1f1a')
 rod(p,(-.14,.45,0),(.14,.45,0),.033,'4b2c20')
 for j in range(5):cyl(p,-.10+.05*j,.45,0,.035,.004,.035,'2f1f1a',0,rz=pi/2)
def junk(p,i):
 if i==0:
  # Oxford shoe, toe towards +x.
  ink(p,.02,-.098,0,.285,.018,.112,'2a1a18',.010,'b')
  ink(p,-.19,-.125,0,.075,.030,.100,'2a1a18',.010,'b')
  ink(p,.115,-.040,0,.180,.062,.108,'7f4025',.012)
  ink(p,-.120,.0,0,.155,.110,.104,'7f4025',.012)
  ball(p,.205,-.036,0,.088,.056,.096,'6b3a26',.5)
  ball(p,-.135,.082,0,.105,.030,.068,'1d1216',0)
  ink(p,.0,.050,0,.090,.040,.060,'6b3a26',.006,rz=-.55)
  for j in range(4):
   x=-.035+.037*j;y=.092-.027*j
   rod(p,(x-.012,y,-.048),(x+.012,y+.006,.048),.007,'e8d9b8',0)
   for k in (-1,1):ball(p,x,y-.004,.052*k,.009,.007,.007,'d1ab54',0)
 if i==1:
  cyl(p,0,0,0,.13,.22,.13,'ca5223',2)
  for j in [-1,1]:cyl(p,0,j*.21,0,.133,.019,.133,white)
  ball(p,0,0,.12,.091,.091,.023,gold)
 if i==2:
  ball(p,0,0,0,.24,.15,.15,gold,2);ball(p,.13,.17,0,.145,.14,.14,gold,2)
  ball(p,.26,.14,0,.107,.043,.106,'f05d24');ball(p,.17,.2,.133,.027,.029,.025,black)
 if i==3:
  for k in range(3):
   q=p@M(.112*k,.03*k,.026*k,rz=.35*(k-1))
   box(q,0,0,0,.169,.242,.008,'fff6dc',.4)
   box(q,-.045,.159,.012,.094,.022,.004,'35567a',0)
   for row in range(5):box(q,-.019,.071-.042*row,.013,.106-.02*(row%2),.004,.003,'748697',0)
   ball(q,.084,-.148,.013,.039,.039,.004,'b64e42',0)
 if i==4:
  cyl(p,0,0,0,.092,.2,.092,white);ball(p,.065,-.17,0,.156,.104,.112,white);cyl(p,0,.15,0,.094,.044,.094,red)
def umbrella(p,x):
 rod(p,(0,0,0),(0,1.72,0),.022,black)
 cone(p,0,1.35,0,.86,max(.02,abs(x)*.28),.86,'513d72',2,rx=pi if x<0 else 0)
 for j in range(8):
  a=j*pi/4;rod(p,(0,1.35+x*.29,0),(.86*cos(a),1.35-x*.28,.86*sin(a)),.014,black)
def fan(p,t):
 for i in range(11):box(p@M(rz=(i-5)*t*.23),0,.31,0,.077,.30,.013,'f8ce86' if i%2 else 'a84b41')
def dove(p,t):
 low(p,0,0,0,.19,.09,.1,'fffdfa')
 low(p,.135,.068,0,.093,.091,.092,white)
 for i in (-1,1):low(p@M(rx=sin(t)*i),0,0,i*.211,.13,.032,.269,white)
def pigeon(p,t):
 ball(p,0,0,0,.44,.577,.33,'8297b6',3);ball(p,0,.447,0,.429,.448,.411,'a9bace',3)
 for i in [-1,1]:
  ball(p,i*.195,.506,.382,.182,.175,.031,black,2)
  ball(p,i*.195,.506,.401,.154,.147,.025,white);ball(p,i*.177,.508,.43,.045,.075,.012,black)
  ball(p,i*.445,.042+.213*t,0,.167,.347,.223,'607197',2,rz=i*(.36+1.13*t))
 box(p,0,-.12,.33,.055,.186,.02,red)
 cone(p,0,.335,.477,.114,.156,.084,gold,2,rx=pi/2)



def blend(a,b,t):
 # Rigid blend of two carry poses, re-squared so the rifle never shears.
 t=ease(t);m=a*(1-t)+b*t;k=np.linalg.norm(a[:3,0])
 x=norm(m[:3,0]);y=norm(m[:3,1]-x*np.dot(x,m[:3,1]))
 m[:3,:3]=np.stack([x,y,np.cross(x,y)],1)*k
 return m
def ak_prop(q,mode='port'):
 # Muzzle at -x, stock at +x. Drawn chunky, with figure-scaled ink.
 steel='3a3c48';dark='2b2c36';wood='99512a';lit='b0673a'
 w=.012
 def bar(x,y,l,h,d,c,rz=0,ow=w):ink(q,x,y,0,l,h,d,c,ow,'b',rz=rz)
 bar(.40,-.052,.150,.050,.030,wood,-.13);bar(.545,-.075,.012,.064,.032,dark,-.13)   # stock
 bar(.09,.0,.185,.048,.034,steel);bar(.06,.047,.150,.016,.027,'4a4d5b')              # receiver, cover
 bar(.165,-.098,.026,.070,.024,wood,.26)                                             # grip
 ball(q,.10,-.066,0,.040,.026,.008,dark,0)
 bar(-.205,-.012,.108,.034,.034,wood);bar(-.205,.040,.092,.020,.026,lit)             # handguards
 ink(q,-.46,.004,0,.017,.150,.017,steel,w,'c',rz=pi/2)                               # barrel
 ink(q,-.36,.042,0,.014,.050,.014,steel,w,'c',rz=pi/2)
 bar(-.555,.040,.011,.040,.012,dark);bar(-.635,.004,.034,.022,.022,dark)             # sight, muzzle
 for j in range(4):
  u=j/3
  bar(-.022-.075*u*u,-.078-.135*u,.043,.034,.024,'454755',-.55*u,.010)
 if mode=='slung':return
 def loop(k):return (-.30+.076*k,-.045-.17*sin(k*pi/9),-.045)
 for j in range(9):rod(q,loop(j),loop(j+1),.012,'8a7a48',0)
