"""Model detail in local space, attached to the existing parent transforms."""
from studio import *
def torus(p,radius,thickness,color,segments=16):
 for k in range(segments):
  a=k*pi*2/segments;b=(k+1)*pi*2/segments
  rod(p,(radius*cos(a),radius*sin(a),0),(radius*cos(b),radius*sin(b),0),thickness,color,0)
def wheel(p,j,spokes=10):
 q=p@M(j*.407,0,0,ry=j*pi/2)
 cyl(q,0,0,.006,.292,.008,.292,'455339',.5,rx=pi/2)
 torus(q@M(z=.011),.339,.016,'807c67',24)
 torus(q@M(z=.018),.167,.012,'8b995a')
 for l in range(spokes):
  a=l*2*pi/spokes
  x=.247*cos(a);y=.247*sin(a)
  cyl(q,x,y,.015,.041,.011,.041,'28312e',0,rx=pi/2)
  cyl(q,.121*cos(a),.121*sin(a),.036,.021,.014,.021,'807c67',.48,rx=pi/2)
 cyl(q,0,0,.026,.095,.035,.095,'556237',.87,rx=pi/2)
 cyl(q,0,0,.065,.059,.014,.059,'80804a',.55,rx=pi/2)
def tread(p,j,k):
 box(p,0,0,0,.366,.033,.106,'434646',.55)
 for s in [-1,1]:
  box(p,s*.155,-.033,0,.158,.014,.025,'807c67',.51,ry=s*.183)
  box(p,s*.292,-.032,.044,.03,.016,.051,'5b5c50',.35)
  cyl(p,s*.327,.003,.104,.033,.062,.033,'4d483f',.31,rz=pi/2)
  cyl(p,s*.387,.003,.104,.021,.011,.021,'a89976',.16,rz=pi/2)
 box(p,.0,-.033,.064,.084,.008,.024,'353032',.21)
 if k%3!=1:
  for b in range(3):
   x=sin(84*k+7*b)*.303
   low(p,x,-.037,.047*cos(k+b),.04+.017*sin(k*5),.013,.029,'725138' if k%2 else '86664b',0)
def hull(p):
 # Cast turret mantlet, deck hatches, stowage and guard rails.
 cyl(p,0,1.427,-.193,1.092,.128,1.092,'41462c',.9)
 ball(p,0,1.709,1.046,.405,.296,.294,'49563a',1.2)
 for z in (1.28,1.49,1.68,3.85,4.073):
  cyl(p,0,1.719,z,.142 if z>1.5 else .176,.032,.142 if z>1.5 else .176,'455339',.63,rx=pi/2)
 for k in range(9):
  a=k*2*pi/9
  cyl(p,.246*cos(a),1.715+.195*sin(a),1.284,.022,.037,.022,'807c67',0,rx=pi/2)
 for j in [-1,1]:
  rod(p,(1.642*j,1.067,-2.21),(1.642*j,1.067,1.871),.027,'8b995a')
  for k in range(10):
   cyl(p,1.662*j,1.022,-2.05+k*.418,.018,.02,.018,'807c67',0,rz=pi/2)
  for k in [-1,1]:
   rod(p,(.758*j,1.725,.49*k-.17),(.94*j,1.993,.48*k-.17),.02,'455339')
  rod(p,(.94*j,1.993,-.65),(.94*j,1.993,.31),.021,'807c67')
  for k in range(11):
   low(p,j*(.485+.22*sin(k*3)),1.305,1.815-.034*k,.02,.022,.024,'8b995a',0)
  cyl(p,1.22*j,1.325,-1.806,.182,.334,.182,'45463a',.81,rx=pi/2)
  for h in [-1,1]:cyl(p,1.22*j,1.325,-1.806+.203*h,.201,.032,.201,'5b4931',.7,rx=pi/2)
 # Periscope and radio whip.
 box(p,.361,2.064,-.208,.127,.074,.108,'455339')
 box(p,.361,2.076,-.089,.098,.032,.018,'344e62')
 rod(p,(.71,1.84,-.806),(.835,3.332,-1.069),.011,'27292b',0)
 cyl(p,-.419,2.141,-.319,.373,.053,.375,'4e5934',1)
# C-118 study, local nose -X, port cabin door +Z. Dimensions in scene units.
def shell(name,rings,first=0,last=64):
 verts=[]
 def point(i,j):
  x,y,r,w=rings[i];a=j*pi/32
  x0,y0,r0,w0=rings[max(0,i-1)];x1,y1,r1,w1=rings[min(i+1,len(rings)-1)]
  A,B=cos(a),sin(a)
  n=norm(V([((y0-y1)*A+(r0-r1)*A*A+(w0-w1)*B*B)/(x1-x0),A,B]))
  return [x,y+r*A,w*B,*n]
 for i in range(len(rings)-1):
  for j in range(first,last):
   verts.extend(point(i+u,j+v) for u,v in [(0,0),(0,1),(1,1),(0,0),(1,1),(1,0)])
 mesh(name,verts)
rings=[(-10.6,-.09,.01,.01),(-10.46,-.09,.24,.34),(-10.12,-.08,.43,.61),(-9.28,-.017,.70,.946),(-8.62,.054,1.,1.08),(-7.63,0,1.15,1.15),(4.69,0,1.15,1.15),(6.64,-.015,1.04,1.04),(8.47,.03,.773,.74),(10.12,.07,.374,.36),(10.79,.094,.024,.02)]
shell('radome',rings[:3])
shell('crown',rings[2:],-13,13)
shell('belt',rings[2:],13,14)
shell('belt2',rings[2:],-14,-13)
shell('alloy',rings[2:],14,50)
shell('foil',[(0,0,1,.11),(1.8,.04,.87,.096),(9,.22,.4,.055),(10,.25,.29,.037),(10.27,.25,.04,.01)])
shell('fin',[(0,0,1,.095),(1,.16,.59,.075),(2.47,.29,.46,.06),(2.61,.29,.36,.035),(2.66,.29,.04,.01)])
def mang_cong(p,x,w,y0,y1,d,col,o=0,bo=.16,n=22,R=1.15):
 """Tấm phủ ôm theo thân tròn máy bay, bốn góc bo. d là độ nhô khỏi thân."""
 h=(y1-y0)/n
 for k in range(n):
  y=y0+(k+.5)*h;e=max(0,bo-min(y-y0,y1-y));ww=w-(bo-sqrt(max(0,bo*bo-e*e)))
  a=math.asin(max(-.99,min(.99,y/R)));box(p@M(x,(R+d)*sin(a),(R+d)*cos(a),rx=-a),0,0,0,ww,h*.5/max(.3,cos(a))+.004,.006,col,o)
def cua_mo(p):
 """Cửa hành khách đang mở: ô cửa bo góc khoét trên thân, khoang trong có đèn, cánh cửa gập sát thân về phía mũi."""
 x=4.02
 mang_cong(p,x,.56,-.86,.98,.006,'aab4bd',.4,.20);mang_cong(p,x,.52,-.82,.94,.014,'5b6470',.3,.18)
 mang_cong(p,x,.47,-.79,.90,.022,'2a2130',0,.15)
 # Khoang trong: vách ấm, lối đi, rèm hai bên, đèn trần.
 mang_cong(p,x+.02,.34,-.74,.80,.028,'6e4630',0,.12);mang_cong(p,x+.04,.20,-.70,.66,.034,'9a6a42',0,.10)
 for s in (-1,1):
  for k in range(3):mang_cong(p,x+s*(.40-.055*k),.026,-.30+.05*k,.82,.040,('7c2f34','92393c','7c2f34')[k],0,.02,14)
 a=math.asin(.74/1.15);ball(p,x+.04,1.20*sin(a),1.20*cos(a),.085,.028,.030,'ffe2a4',-1)
 # Ngưỡng cửa và gờ mưa.
 a=math.asin(-.82/1.15);box(p,x,-.835,1.17*cos(a)+.05,.52,.020,.085,'c9a24b',.3)
 a=math.asin(.99/1.15);box(p@M(x,1.19*sin(a),1.19*cos(a),rx=-a),0,0,0,.60,.016,.030,'8a949e',.3)
 # Cánh cửa mở, bản lề, tay nắm, ô kính.
 c=x-1.16;mang_cong(p,c,.50,-.80,.92,.085,'6b7480',.3,.18);mang_cong(p,c,.475,-.775,.895,.100,'e6e4da',.5,.17)
 mang_cong(p,c,.476,-.13,.13,.106,'20334a',0,.01,5)
 a=math.asin(.42/1.15);q=p@M(c,1.265*sin(a),1.265*cos(a),rx=-a);ball(q,0,0,0,.135,.150,.014,'aab4bd',.4);ball(q,0,0,.010,.100,.115,.012,'35445c',.4)
 a=math.asin(-.30/1.15);q=p@M(c+.26,1.27*sin(a),1.27*cos(a),rx=-a);cyl(q,0,0,.006,.075,.010,.075,'aab4bd',.4,rx=pi/2);box(q,0,0,.030,.075,.016,.014,'b23a34',.3)
 for y in (-.50,.55):
  a=math.asin(y/1.15);u=(1.19*sin(a),1.19*cos(a));rod(p,(c+.44,*u),(x-.50,*u),.026,'8a949e',.3)
def airframe(p,t,boarding=False,gear=1):
 for key,c in [('radome','222536'),('crown','f5f4e9'),('belt','20334a'),('belt2','20334a'),('alloy','b9c7d4')]:put(key,p,c,0)
 put('fin',p@M(8.58,.21,0,rz=pi/2,s=(1.14,-1.82,-1)),'e5e6df',.55)
 ball(p,9.12,3.22,0,.094,.052,.072,'d62828',-1)
 rod(p,(-4,1.12,0),(-4.22,1.48,0),.023,iron)
 rod(p,(-4.22,1.48,0),(8.66,3.06,0),.009,iron,0)
 if boarding:
  cua_mo(p)
 for j in (-1,1):
  ball(p,-.19,-.53,12.07*j,.11,.064,.083,'ff4426' if j==1 else '55ffbb',-1)
  put('foil',p@M(-.78,-.53,0,rx=-j*pi/2,rz=-pi/2,s=(1.18,2.39,1.94)),'afbdc9',.54)
  put('foil',p@M(8.87,.017,0,rx=-j*pi/2,rz=-pi/2,s=(.409,1.21,.85)),'bec8cf',.4)
  for k in range(3):
   box(p,-9.21+.427*k,.547,j*(.657+.137*k),.229,.162,.075,'233248',.45,ry=-j*(.55-.179*k),rx=-j*.46)
  for k in range(21):
   x=-7.41+.626*k
   if abs(x-4.02)<.65:continue
   ball(p,x,.013,j*1.147,.181,.179,.024,'e2e0d6',0)
   box(p,x,.013,j*1.161,.129,.126,.015,'35445c',.4)
   for y in (-.44,.48):low(p,x,y,j*sqrt(1.15**2-y*y),.015,.016,.018,'727970',0)
  insignia=p@M(6.02,.014,1.098*j,ry=.048*j)
  for w,h,c,z in [(.73,.143,'1f2a3c',0),(.69,.092,'f8f7eb',.019),(.69,.027,red,.031)]:
   box(insignia,0,0,j*z,w,h,.012,c,0)
  cyl(insignia,0,0,j*.044,.413,.014,.413,'202c41',0,rx=pi/2)
  shape('star',insignia,0,0,j*.067,.361,.012,.361,'f9f8e9',0,rx=-pi/2)
  for k in range(2):
   z=j*(3.34+3.97*k);x=-2.75+.78*k
   q=p@M(x,-.469,z)
   ball(q,.63,0,0,1.94,.607,.61,'a0afbe',.5)
   for dx,r,w,c in [(-.496,.632,.734,'c1cad0'),(-1.17,.646,.14,'dee0db'),(-1.32,.542,.023,'222536'),(-1.39,.245,.13,'767e84')]:
    cyl(q,dx,0,0,r,w,r,c,.3,rz=pi/2)
   for b in range(3):
    a=2*pi*b/3+.49*k+.31*j+(0 if boarding else t*35)
    blade=q@M(-1.63,0,0,rx=a)
    ball(blade,0,.87,0,.046,.82,.112,'282831',.28)
    ball(blade,0,1.60,0,.041,.104,.055,'f6bc58',0)
   ball(q,-1.68,0,0,.332,.216,.216,'b9b7be')
 for x,z,r in [(-8,0,.354),(.08,3.34,.464),(.08,-3.34,.464)]:
  if gear<.04:continue
  q=p@M(x,-.74,z,rz=(1-gear)*1.45)
  rod(q,(0,0,0),(0,-1.96+r,0),.077,iron)
  rod(q,(.72,0,0),(0,-1.46+r,0),.051,'9c9689')
  for j in [-1,1]:
   cyl(q,0,-1.96+r,j*.131,r,.115,r,'262631',rx=pi/2)
   cyl(q,0,-1.96+r,j*.249,r*.572,.016,r*.572,'b9b7be',0,rx=pi/2)
   cyl(q,0,-1.96+r,j*.272,r*.28,.017,r*.28,'454752',0,rx=pi/2)
 for w,h,z,c in [] if boarding else [(.594,.924,1.15,'e0e4de'),(.55,.89,1.177,'d8a566' if boarding else '1e2030')]:
  box(p,4.02,.074,z,w,h,.016,c,-1 if c=='d8a566' else .4)
 for j in () if boarding else (-1,1):rod(p,(4.02+j*.514,-.712,1.207),(4.02+j*.514,.865,1.207),.022,'958678')

@lru_cache(None)
def stencil(n):
 f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',58)
 img=Image.new('L',(100,52));ImageDraw.Draw(img).text((50,26),str(n),font=f,anchor='mm',fill=255)
 for j in (-1,1):
  verts=[]
  def point(x,y):
   z=-.28-j*(x-50)*.008
   dy=.127+(26-y)*.007
   dx=j*1.206*sqrt(1-(dy/.642)**2-((z+.167)/1.455)**2)
   return [dx,1.503+dy,z, j,.26,0]
  for y,row in enumerate(np.array(img)>122):
   for a,b in np.where(np.diff(np.r_[False,row,False]))[0].reshape(-1,2):
    for left in range(a,b,4):
     right=min(left+4,b)
     verts.extend(point(x,v) for x,v in [(left,y),(right,y),(right,y+1),(left,y),(right,y+1),(left,y+1)])
  mesh('paint%d_%d'%(n,j),verts[::-1])
def insignia(p,n):
 stencil(n)
 for j in (-1,1):
  put('paint%d_%d'%(n,j),p,'f8edd0',-1)
  q=p@M(1.07*j,1.628,.322,ry=1.28*j)@M(rx=-.384)
  cyl(q,0,0,.013,.186,.013,.186,'ecb64d',0,rx=pi/2)
  cyl(q,0,0,.03,.171,.009,.171,'c12d26',0,rx=pi/2)
  if n==843:
   for k in range(16):
    r=(k+.5)/16
    box(q,0,-r*.17,.041,.171*sqrt(1-r*r),.0056,.002,'247ecd',0)
  shape('star',q,0,0,.049,.159,.009,.159,'ffdc37',-1,rx=-pi/2)

def t54_843(p):
 # Rounded front guards, canvas collar and high cupola from the 843 exhibit.
 paint='414d35'
 ball(p,0,1.503,-.167,1.199,.642,1.455,paint,1.6)
 for j in (-1,1):
  x=j*1.206
  box(p,x,1.038,-.206,.459,.049,2.031,paint)
  for i in range(8):
   a=i*.169
   box(p,x,.704+.37*cos(a),1.818+.45*sin(a),.454,.035,.058,'465736',.45,rx=a)
   for side in [-1,1]:box(p,x+side*.272,.747+.37*cos(a),1.818+.45*sin(a),.013,.014,.056,'647443',0,rx=a)
  for k in range(3):
   box(p,x,1.199,k*.916-.77,.343,.124,.41,paint)
   box(p,x,1.329,k*.916-.77,.351,.019,.415,'56623e')
  for k in range(3):
   z=k*.916-.77
   for side in [-1,1]:
    box(p,x+j*.353,1.22,z+.244*side,.023,.115,.031,'28312e',0)
    box(p,x+j*.379,1.247,z+.244*side,.013,.039,.044,'b99f66',0)
   rod(p,(x-.124,1.39,z),(x+.124,1.39,z),.017,iron)
   for end in [-1,1]:rod(p,(x+.124*end,1.347,z),(x+.124*end,1.39,z),.014,iron)
 put('canvas843',p,'836749',.51)
 cyl(p,.416,2.078,-.32,.354,.106,.355,'45463a')
 # Raised mount behind the roof hatch.
 rod(p,(.414,2.14,-.32),(.414,2.53,-.32),.053,iron)
 box(p,.414,2.51,-.252,.071,.079,.262,'28312e')
 rod(p,(.414,2.538,-.025),(.414,2.768,.716),.031,'29332a')
 box(p,.557,2.491,-.181,.085,.106,.118,'455339')
 for k in range(6):
  x=(k-2.5)*.11
  box(p,x,.874,2.136,.049,.123,.041,'383a35',.3,rx=-.63)
  for h in (-1,1):box(p,x,.874+h*.055,2.183-h*.04,.042,.014,.015,'777461',.2)
 nose_detail(p,True)
def t59_390(p):
 # Lower cast cheek, plain ribbed guards, asymmetric deck stowage and tow rope.
 ball(p,0,1.503,-.167,1.199,.642,1.455,'697441',1)
 ball(p,0,1.432,-.2,1.249,.247,1.47,'56623e',.44)
 for j in (-1,1):
  x=j*1.21
  box(p,x,1.039,-.157,.451,.054,2.096,'727949')
  box(p,x,.925,2.083,.451,.04,.219,'727949',.55,rx=.617)
  for k in range(4):box(p,x-.319+k*.213,.963,2.11,.012,.016,.205,'8b995a',.21,rx=.617)
  for k in range(2):
   z=-.74+1.233*k
   if j<0:
    cyl(p,x,1.239,z,.198,.543,.198,'56623e',.58,rx=pi/2)
    for a in [-1,1]:cyl(p,x,1.239,z+.329*a,.204,.024,.204,'3c4434',.23,rx=pi/2)
   else:
    box(p,x,1.2,z,.358,.139,.561,'647443')
    for a in [-1,1]:box(p,x,1.33,z+.339*a,.365,.025,.022,'29332a')
  if j>0:
   for k in range(2):
    for dz in [-.32,.32]:
     box(p,x+.368,1.217,-.74+1.233*k+dz,.021,.081,.028,'28312e')
  else:
   for k in range(2):
    z=-.74+1.233*k
    cyl(p,x-.073,1.45,z,.05,.022,.05,'393e32')
    for l in [-1,1]:rod(p,(x-.201,1.166,z+.33*l),(x-.202,1.309,z+.33*l),.019,'b99f66')
 nose_detail(p,False)
 for k in range(26):
  def point(i):
   u=i/26
   return (-1.43+1.998*u,1.081-.297*sin(pi*u),2.027+.212*sin(pi*u))
  rod(p,point(k),point(k+1),.025,'514937',.1)
  ball(p,*point(k),.019,.031,.028,'958167',0,rz=.6)
 cyl(p,.457,2.082,-.34,.362,.043,.352,'647443')
 cyl(p,.515,2.339,-.635,.326,.042,.329,'56623e',.95,rx=1.15)
 rod(p,(.234,2.131,-.583),(.614,2.131,-.583),.042,iron)
 for j in range(6):
  box(p,.315+j*.097,1.539,.993,.016,.029,.194,'8b995a',.15)

def canvas_cover():
 verts=[]
 def vertex(k,l):
  a=k*pi/18;u=l/7
  r=(.348-.19*u+.019*sin(7*a+2*u)+.017*cos(6*pi*u+a))
  return [r*cos(a),1.716+.78*r*sin(a),1.025+.525*u,cos(a),sin(a),.26]
 for k in range(36):
  for i in range(7):
   for h,j in [(0,0),(1,0),(1,1),(0,0),(1,1),(0,1)]:verts.append(vertex(k+h,i+j))
 mesh('canvas843',verts)
canvas_cover()

def nose_detail(p,old):
 # Sloping upper plate, stitched edges, twin lamp guard and tow fittings.
 paint='454f35' if old else '697441'
 box(p,0,.955,2.023,1.025,.062,.481,paint,.53,rx=.735)
 box(p,0,.589,2.209,1.012,.065,.198,'414d35',.45,rx=-.427)
 for side in [-1,1]:
  rod(p,(side*.991,.688,2.4),(side*.991,1.326,1.708),.014,'899353',0)
  q=p@M(side*.615,.82,2.307,rx=.47)
  box(q,0,0,0,.118,.104,.044,'455339')
  torus(q@M(z=.07),.074,.021,'736b53')
  for dx in [-1,1]:cyl(q,dx*.078,.064,.047,.019,.016,.019,'ac9c77',0,rx=pi/2)
  for k in range(9):low(p,side*(.138+.094*k),.709,2.445,.018,.013,.012,'948561',0)
 base=p@M(-.613,1.395,1.796)
 for j in (-1,1):
  cyl(base,.122*j,0,0,.109,.102,.109,'394050',.5,rx=pi/2)
  cyl(base,.122*j,0,.105,.092,.012,.092,'e7cfaf' if j==-1 else '29332a',.2,rx=pi/2)
  torus(base@M(.122*j,0,.125),.097,.012,'807c67')
  for x in [-.246,.246]:
   rod(base,(x,-.144,j*.152),(x,.127,j*.152),.014,'29332a')
  rod(base,(-.246,.127,j*.152),(.246,.127,j*.152),.013,'28312e')
  rod(base,(.245*j,.127,-.151),(.245*j,.127,.151),.013,'28312e')
 for k in range(12):
  z=-2.11+.071*k
  box(p,0,1.295,z,.71,.024,.022,'29332a',.2)
 for j in [-1,1]:
  rod(p,(j*.661,1.335,-2.12),(j*.661,1.335,-1.32),.024,paint)
