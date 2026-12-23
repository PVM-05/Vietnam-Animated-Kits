from sets import *
breaks=[0,72,144,168,216,264,288,360,408,480,528,600,672,720,792,840,912,960,1032,1080,1128,1200,1248,1296,1320,1336,1352,1368,1488,1560,1632,1704,1776,1848,1920,2016,2088,2124,2160]
ids='11 12 13 14 15 16 21 22 23 24 25 26 31 32 33 34 35 41 42 43 44 45 51 52 531 532 533 54 55 56 61 62 63 64 71 72 73 74'.split()
# Camera layer measured against the reference: symmetric glides, slow creep between.
# id: (orbit deg from,to, distance from,to, lift from,to, start, end of the glide)
RIG={
 '11':(0,0,1.0,.97,0,0,.0,1.),'12':(-9,5,1.05,.97,.0,.0,0.,.9),'13':(-5,3,1.10,.93,0,0,0.,1.),
 '14':(-7,8,1.08,.92,0,.05,.05,.85),'16':(-9,5,1.10,.86,.12,-.05,0.,.9),
 '21':(3,-3,1.10,.84,.25,-.05,0.,1.),'22':(-9,7,1.12,.88,0,.05,0.,.8),'23':(-3,4,1.08,.86,.1,-.1,0.,1.),
 '24':(-9,2,1.0,.95,-.02,.14,.0,.9),'25':(-8,8,1.08,.86,.2,-.2,0.,1.),'26':(-3,3,.86,1.12,-.1,.15,.1,.95),
 '31':(-2,3,1.05,.9,.3,-.2,0.,1.),'32':(-4,6,1.03,.86,.15,-.1,0.,1.),'33':(-3,8,1.06,.84,0,.1,0.,.9),
 '34':(0,0,1,1,0,0,0,1),'35':(0,0,1,1,0,0,0,1),
 '41':(-4,4,.92,1.08,.5,0.,0.,1.),'42':(-5,5,1.04,.95,0,.12,0.,1.),'43':(-3,4,1.05,.93,.25,-.05,0.,1.),
 '44':(0,0,1.10,.90,.15,-.1,0.,1.),'45':(-3,2,1.12,1.0,.45,0.,0.,1.),
 '51':(-2,2,1.04,.9,.1,0,0.,1.),'52':(-10,7,1.10,.88,.2,-.05,0.,1.),
 '531':(-8,5,1.10,.92,0,0,0.,1.),'532':(-6,7,1.08,.94,0,.12,0.,1.),'533':(-6,5,1.10,.84,.05,0,0.,1.),
 '54':(-2,3,1.02,.93,0,.15,.1,1.),'55':(0,0,1,1,0,0,0,1),'56':(0,0,1.0,.95,0,0,0,1),
 '61':(0,-3,1.0,1.08,0,.1,0.,1.),'62':(0,0,1.0,.96,0,0,0.,1.),'63':(-6,8,1.10,.87,.2,-.1,0.,.9),'64':(-5,6,1.08,.92,0,0,0.,1.),
 '71':(0,0,1,1,0,0,0,1),'74':(-5,5,1.22,.80,.5,-.05,0.,1.)}
def glide(x):
 x=sat(x);return x*x*x*(x*(6*x-15)+10)
def carry(id,u):
 if id not in RIG:return
 a0,a1,d0,d1,h0,h1,s,e=RIG[id]
 # Two parts creep, three parts glide: never parked, no hard start.
 w=.4*u+.6*glide((u-s)/(e-s))
 at=V(finish.target,dtype=float);d=V(finish.eye,dtype=float)-at
 a=mix(a0,a1,w)*pi/180;d=V([d[0]*cos(a)+d[2]*sin(a),d[1],-d[0]*sin(a)+d[2]*cos(a)])*mix(d0,d1,w)
 d[1]+=mix(h0,h1,w)
 cam(at+d,at,studio_fov[0],studio_fov[1])
def moment(f,shot=None):
 if shot:
  # Outgoing layer of a dissolve keeps running past its last frame.
  i=ids.index(shot);return shot,f-breaks[i],(f-breaks[i])/(breaks[i+1]-breaks[i]-1)
 i=int(np.searchsorted(breaks,f,side='right'))-1
 return ids[i],f-breaks[i],(f-breaks[i])/(breaks[i+1]-breaks[i]-1)
def draw(f,shot=None):
 id,k,u=moment(f,shot)
 begin_scene(id)
 finish.time=f/24
 t=f/24;v=t;g=u
 ph=v*11
 cam((0,1.3,4.3),(0,1.13,0))
 sky='4fa3d9'
 if id[0]=='1':
  if id in ("15","16"):map_room(t)
  else:office()
  cy=0 if id!='14' else -1.31
  if id!='14':phone(M(-1.81,.86,1.046,s=.799),.07*u if id=='11' else 0)
  if id=='11':
   cam((-2.39+1.59*ease(u),1.76+.19*u,4.31-.61*ease(u)),(-.93+.67*ease(u),1.26+.36*ease(u),-.12),36)
   alert=ease((u-.236)*9)
   human(M(ry=-.19-.13*pulse((u-.32)*1.68)),phase=t*7,turn=-.417*pulse((u-.268)*1.48),blink=pulse((u-.41)*10),slide=.32*alert,panic=.24*alert,reach=.47*pulse((u-.341)*1.66))
  elif id=='12':
   cam((.14,1.85,3.34-1.47*ease(u)),(0,1.72+.061*u,0),34)
   human(M(ry=-.19*(1-ease(g*2.75))),panic=.24+.108*u,slide=.32+.21*ease(u),sweat=pulse((u-.39)*1.83)*1.18,phase=ph)
   if g>.87:
    for j in range(7):
     a=2*pi*j/7;ball(I,.233+cos(a)*(g-.87),1.89+sin(a)*(g-.87),.392,.017,.026,.019,'83dfff')
  elif id=='13':
   cam((0,1.815,1.906-.123*ease(3*u)),(0,1.788,0),34)
   human(I,panic=.348+.652*ease(4*u),slide=.53+.48*ease((u-.082)*3.3),phase=ph)
  elif id=='14':
   cam((-1.64+.026*sin(93*t),1.338,2.45),(-1.614,1.251,.35),41)
   human(M(-1.24,0,-.36,rz=.25*pulse((g-.18)*1.6)),panic=1,slide=.79,phase=ph)
   phone(M(-1.81,.85,.33),u)
  elif id=='15':
   cam((-2.3*(1-ease(k/8)),2.39,2.05),(0,2.39,-2.64),36)
  else:
   cam((.15,1.48,4.4),(0,1.11,0))
   a=ease(g*1.71)
   human(M(s=(1,1-.199*pulse((g-.47)*2),1)),panic=.84,slide=.83,reach=.51)
   case(M(1.45-.91*a,1.86-1.14*a+.49*sin(pi*a),.32,rz=pi*2*a,s=.69))
 elif id[0]=='2':
  z=-(u*4 if id in ('21','23') else 0)
  corridor(t,z)
  if id in ['21','23']:
   run=id=='23';w=ph*(1.76 if run else .64)
   cam((-.36,z*0+1.18,z+4.3),(.12,1.28,z),52,.262 if run else 0)
   for j,role in enumerate(['chief','guard','fan']):
    x=[.05,-.88,1.02][j]
    human(M(x,0,z+j*.81,ry=pi+.07*sin(w),s=(.88 if run else .93)),role,w+j,1 if run else .58,slide=ease(g*3) if run and j==1 else 0,bag=j==0)
   if run:
    for j in range(13):
     y=(t*6+j*.93)%2;shape('puff',I,.52*sin(j),.05+.09*y,z+.5+y,.17*y,.09*y,.14*y,'c08a78',.20*(1-y/2)**.6)
  if id=='22':
   cam((.15,1.72,3.05-.338*ease(u*2)),(0,1.69,0))
   box(I,.53,1.7,-.33,.508,.634,.069,gold);box(I,.53,1.7,-.249,.453,.575,.023,'683d41')
   face(M(.53,1.71,-.22,s=.865),'official',phase=5*g-2)
   human(M(-.39,0,0),panic=.5,slide=.81*pulse(g),turn=.36)
  if id=='24':
   cam((2.5-.35*ease(g),.48,3.81),(-.35+1.0*ease(g*1.1),1.181-.35*ease((g-.5)*2),0),44)
   a=ease((g-.32)/.67)
   box(I,-.12,.081+pulse(g)*.12,.31,.38,.036,.61,'ad273c',rz=.51*pulse(g))
   human(M(-.67+1.12*g,.54*pulse((g-.12)*1.16)+.196*a,.08,ry=.69,rz=-1.37*a,s=(1-.2*a,1+.134*a,1)),phase=ph if k<11 else 3,walk=1,panic=1,slide=1.02,bag=True)
  if id=='25':
   cam((.42*sin(u*10),3.97,4.92),(0,1.28,.36),43)
   human(M(.34,-.072,-.6,rx=.53,s=.83),phase=ph,panic=1,slide=1.02,reach=.75*sin(17*g))
   case(M(-.204,.382,.61,rx=-.19),-1.56*ease(g*7))
   for j in range(5):
    a=sat(g/(.59+j*.093))
    if a<1:junk(M(-.236+(j-2)*.61*sin(a*pi),.61+(1.81+.29*cos(3*j))*sin(a*pi),.81+.45*sin(j),rz=6*a+j),j)
  if id=='26':
   cam((0,1.898,6.69),(0,1.917,0))
   box(I,0,2.81,-1.52,6,3,.1,'a56b64')
   sc=.82+1.15*ease(g*1.6)
   q=M(-.358,0,-1.36,s=sc)
   ball(q,0,1.92,0,.53,.494,.019,'352343',-1)
   box(q,0,.75,0,.38,.79,.022,'352343',-1)
   for i in [-1,1]:
    cone(q,i*.37,2.317,0,.157,.316,.026,'352343',-1,rz=-.43*i)
    rod(q,(i*.26,1.076,0),(i*.736,1.87,0),.092,'352343')
   human(M(-.376,0,.363,s=(1,.71+.29*ease(g*3),1)),bag=True,panic=.74,slide=1.02)
   human(M(1.01,0,0),'fan',slide=ease((g-.38)*5))
 elif id[0]=='3':
  sky='101a32';runway(t)
  if id in ('31','32','33'):
   airframe(M(0,2.7,0),t,True);stairs()
   if id=='31':
    cam((-8+4*ease(u),5.74,25),(0,2.46,0),32)
    human(M(9.68-1.84*u,0,2.13,ry=-1.11,rz=.113,s=.735),coat='dfd3b9',phase=u*pi*5,walk=.67,bag=True,sneak=1,turn=.41+.56*pulse(u*1.5))
   else:
    a=(ease(u/.426)-ease((u-.568)/.389)) if id=='32' else ease((u-.34)*2.2)
    n=a*10;step=int(n);d=n-step
    y=.188*n+.026*sin(d*pi)**2
    x=7.835-.345*n+.14-.475*ease((a-.92)/.08)
    wave=pulse((u-.346)*3.78)**1.5 if id=='32' else ease((u-.66)*5)
    cam((7.36-.38*pulse(u),3.07,9.62),(6.19-1.23*a,1.42+1.09*a,1.85),32)
    def riser(i):return (.188*max(0,min(10,i))-y)/.724
    human(M(x,y,1.969,ry=-pi/2,s=(.725,.724,.72)),coat='dfd3b9',body_turn=1.44*wave,phase=n*pi+wave*3,walk=.51*(1-wave),sneak=1,turn=.61-.48*wave,bag=True,panic=.62*(1-a),wave=wave,steps=(n,.345/.72,riser,.405),landing=.44*pulse((u-.469)*6.1)+.27*pulse((u-.907)*11))
    if id=='33':
     for j in range(2):human(M(8.98+.46*j-.79*ease(u*3),0,2.35-j*.755,ry=-1.13,s=.8),['guard','fan'][j],phase=ph,reach=1.3)
  if id in ('34','35'):
   a=u if id=='34' else 1+u
   x=-22*a*a;y=2.7+7*max(0,a-.22)**1.32
   q=M(x,y,0,rz=-.124*ease((a-.22)*2))
   airframe(q,t,False,1-ease((a-.63)*2))
   hook=(q@M(4.531,-.36,1.21))[:3,3]
   pose=q@M(4.025,-.913,1.383,rz=-1.281+.12*sin(ph),s=.61)
   human(pose,coat='dfd3b9',panic=1,bag=True,slide=1.36 if a>.46 else .23,walk=.76,phase=ph,anchor=hook)
   if .46<a<.8:
    for i in [-1,1]:ball(q,5.09+(a-.46)*10+.074*i,-.37+(a-.46)*4,1.71,.082,.049,.015,black)
   for j in range(35):
    low(I,-135+8*j,-2,-54-8*sin(j),14,5+3*sin(j*7),13,'896b68',0)
    low(I,42,-2,-96+6*j,15,4+2*sin(j*8),14,'856265',0)
   for j in range(28):
    for h in (-1,1):
     box(I,-96+j*5,.014,h*3,.68,.012,.074,'e1c391',0)
     ball(I,-96+j*5,.064,h*7,.077,.065,.076,'ffd882',-1)
   box(I,-14,-.23,0,146,.088,128,'735969')
   for j in range(39):
    low(I,66,-.5,-114+6*j,14,4+2*sin(j*13),12,'976958',0)
    low(I,92,0,-115+6*j,26,7+3*sin(j*9),15,'84615f',0)
    box(I,12+j*1.68,.044,-5,.46,.01,.07,'e1c391')
   for j in range(6):skyline(M(29+j*3,0,-46+j*17,ry=-pi/2,s=.58),seed=155+j)
   arc=ease((a-.17)/.87)
   cam((x+7-41*arc,y+2.72-.94*arc+max(0,a-1)*4,23-19*arc+max(0,a-1)*26),(x,y,0),34+10*arc)
 else:return history(f,id,u,k,g,t,v)
 carry(id,u)
 return render(sky)

def history(f,id,u,k,g,t,v):
 sky='62b3df'
 if id[0]=='4':
  if id!='45':city(t,False)
  else:
   box(I,0,-.102,0,45,.1,45,'968779')
   for j in range(14):
    for s in [-1,1]:
     x=s*8.1-2;z=-j*1.946
     if j%2==0:tree(M(x,0,z,s=.91),j+52*s,j>4)
   for j in range(16):box(I,-2.22,.014,-j*1.6,.063,.014,.34,'ded5ad')
  if id=='41':
   z=-8+u*7;tank(M(z=z),t,843,z)
   cam((.64,1.29,9+u),(0,1.47,z),24)
  elif id=='42':
   road_dust(-2.12,1+u,t);road_dust(1.41,-2+u,t)
   tank(M(-2.12,0,1+u),t,390,1+u);tank(M(1.41,0,-2+u),t,843,u)
   cam((.03,.494+.021*sin(k*2),5),(-.74,.885,.91),49)
  elif id=='43':
   early_street(t,u)
   tank(M(-1.09,0,3*u),t,843,3*u)
   tank(M(-.344,0,-9.65+2.78*u),t,390,2.78*u)
   cam((.417+.74*u,1.78,7.75),(1.11,1.76+.18*u,-.72+1.35*u),46)
   p=M(1.31,0,-1+u*3)
   ball(p,0,.481,0,.179,.211,.428,'b86738')
   ball(p,0,.716,.32,.18,.205,.223,'c57743')
   for i in [-1,1]:
    ball(p,.157*i,.72,.314,.069,.16,.129,'683027')
    ball(p,.069*i,.761,.505,.022,.032,.026,black)
    for j in [-1,1]:rod(p,(i*.106,.436,j*.27),(i*.109,.067,.27*j+.15*i*sin(v*20)),.045,'7a4328')
   ball(p,0,.73,.546,.042,.032,.049,black);ball(p,0,.635,.539,.034,.066,.029,'fb6961')
  elif id=='44':
   tank(I,t,390)
   a=2.094*u-1.047;cam((4.813*sin(a),2.221,4.813*cos(a)),(0,2.398,-.159),34)
  else:
   palace(M(0,0,-27,ry=0,s=1.06));gate(M(0,0,-15,ry=pi),-1)
   gate(M(-6.4,0,-15,ry=pi),-1)
   tank(M(-4.72,0,0,ry=pi),t,843);tank(M(.25,0,1-3*u,ry=pi),t,390,3*u)
   cam((-3.78,3.55,3.25-u),(-1.482,1.84,-9),32)
 elif id[0]=='5':
  if id=='52':
   interior(t);cam((0,1.616,3.96),(0,1.245,0),34)
   human(I,'clerk',reach=.24)
   for j in range(10):
    a=ease((u-j*.04)*1.5)
    box(M(-.166+.55*a*sin(j),1.14-a+.073*sin(11*u+j),.476+.336*a*cos(j),rx=a*1.46,rz=a*sin(j+u)),0,0,0,.166,.223,.007,white)
  elif id=='531':
   city(t);tank(I,t,390)
   cam((.596,1.58,2.955-.18*u),(.551,1.57,1.369),27)
  elif id=='532':
   city(t);road_dust(0,u*.78,t)
   tank(M(z=u*.78),t,390,u*.78)
   cam((3.314,.245,3.283),(1.27,.464,1.93),30)
  elif id in ('533','51'):
   box(I,0,-.08,0,80,.08,80,'b19d7c');palace(M(0,0,-13));gate(I,-1)
   if id=='533':cam((.089,1.436,2.25-u*.23),(0,1.12,0),35)
   else:cam((0,1.71,13-u*4),(0,1.71,0),22)
  else:
   box(I,0,-.09,0,80,.09,80,'ae9674')
   age=(f-1416)/120 if id=='54' else .6+(f-1488)/24
   z=-2.435+age*(4.76 if age<0 else 2.377)
   x,z390,heading,travel=drive390(f)
   tank(M(x,0,z390,ry=heading),t,390,travel)
   stop=min(0,(f-1382)*.047)
   stuck=M(6.441,0,-2.479+stop+.074*pulse((f-1382)/8))
   tank(stuck,t,843,stop,depart=f>=1512)
   if f>=1512:dismount843(stuck,t,f)
   if f>=1560:wheel_marks(travel)
   gate(I,age);gate(M(6.465,0,0),(f-1382)/80,True)
   dust(age)
   if f<1608:road_dust(x,z390,t,heading)
   if id in ('54','55'):
    gate_street()
    flock(1.2+max(0,age*2.2),3.62,-4)

   for j in [-1,1]:
    for h in range(28):
     x=j*(3.59+h*.3)+(6.291 if j==1 else 0)
     box(I,x,1,0,.036,1.046,.064,iron)
     if h%9==0:cyl(I,x,1.11,-.037,.248,1.12,.247,'e7c18a')
   if id=='54':
    for j in range(20):
     x=-9.86+j*1.032
     if j%4==0:tree(M(x,0,-12,s=.81+.27*cos(j)),j+5,False)
    swing=1-ease(u/.402)
    cam((-.4+.47*u+4.19*swing,1.447+.62*swing,7.131-.79*u+2.07*swing),(4.41*swing,1.413,0),40)
   elif id=='55':

    across_gate()
    if f<1512:cam((4.54,.754,z+4.34),(0,1.319,z+.33),41)
    else:
     q=ease((f-1523)/36)
     climb=pulse((f-1512)/32)
     cam((.36-.52*q,2.21-.72*q,-2.16-1.88*q),(5.77-1.28*q,2.14-1.10*q+.864*climb+.49*pulse((f-1535)/20)**2,-2.72),45.5)
   else:
    palace_yard()
    reveal=ease((u-.08)/.91)
    cam((2.36-1.56*reveal,2.22+8.52*reveal,-6.89-4.52*reveal),(2.76-3.86*reveal,1.14+1.08*reveal,1.33+15.38*reveal),34)
    flock(u*4,6,15)
 elif id in ('61','62'):
  if id=='61':
   front_steps()
   box(I,0,-.105,0,34,.10,29,'968779')
   # Stone approach centered in the portico; identical risers to the palace mesh.
   for j in (0,-1,1):
    r=sat(u*1.03-.132*abs(j)-.04*(j>0))
    z=6.01-1.83*r
    y=sum((.092 if step==0 else .08)*ease((5.309-z-.24*step)/.16) for step in range(6))
    m=M(j*.727,y,z,ry=pi+.12*j,s=.398)
    def level(i):
     zfoot=6.01-.24*(i+.405)
     h=0 if zfoot>5.226 else .092+.08*min(5,int((5.226-zfoot)/.24))
     return (h-y)/.398
    steps=((6.01-z)/.24,.24/.398,level)
    if j==0:commander843(m,t,.398,.84,tilt=.24,steps=steps)
    else:human(m,'army',walk=.75,steps=steps)
   cam((1.29+2.11*ease(min(1,u*1.32)),.87+.53*u,3.662+.048*u),(.054,.64+.47*u,5.93-1.73*u),44-8*ease(u))
  else:
   grand_hall()
   step=u*12
   z=2.91-.398*step
   y=step*.154
   scale=.77
   steps=(step,.398/scale,lambda i:(.154*max(0,min(12,i+1))+.021-y)/scale)
   commander843(M(2.86,y,z,ry=pi,s=scale),t,scale,.88,tilt=.23,steps=steps)
   cam((-.79+2.61*ease(u),2.33+1.54*u,11.16-5.69*u),(.31+2.36*ease(u),1.71+.92*u,-.17-.82*u),39)
 elif id in ('63','64'):
  box(I,0,-.13,0,9,.13,4,'d0c6af')
  box(I,0,1.43,-3.69,7.66,1.44,.17,'35445c')
  box(I,0,3.08,-2.75,8.04,.138,1.49,'f4ecde')
  for j in range(-8,9):
   box(I,j*.916,1.48,-3.38,.052,1.48,.113,'eadfc2')
   box(I,j*.916,.39,1.64,.022,.41,.028,'45463a')
   if abs(j)>2:
    cyl(I,j*.916,.267,-1.31,.31,.272,.31,'a37051')
    for k in range(9):low(I,j*.916+.21*sin(k*7),.76+.12*sin(k),-1.31+.23*cos(k*7),.102,.454,.113,'528141',0,rz=.54*sin(k))
  box(I,0,.812,1.64,8.01,.027,.024,'45463a')
  box(I,0,.138,1.71,8.01,.138,.14,'f4ecde')
  y=2.52+(4.175*ease(u) if id=='64' else 0)
  rod(I,(0,0,0),(0,7.751,0),.053,'4a5557')
  a=ease(u*1.6) if id=='63' else 1
  tie=ease((u-.59)*3) if id=='63' else 1
  commander843(M(-2.32+1.83*a,0,-.226,ry=.86-.53*a),t,1,1-a,turn=-.22,tilt=-.19,transfer=tie,pole=(0,y,0))
  flock(t-72,3.051,-2)
  if id=='63':cam((1.976-1.78*u,1.36,7.7),(-.279,1.574,0),32)
  else:cam((-1.94,.55+2*u,6.263),(1,y,0),28)
 elif id=='71':
  sky='ffbf76'
  if k<32:
   yard_after(t,k/31)
  else:
   v=(k-32)/63
   city(t,True)
   avenue_end()
   tank(M(0,0,-4.4+.28*v),t,390,.28*v)
   for j in (-1,1):
    human(M(j*1.377,1.332 if j>0 else 1.43,-5.4+.28*v,ry=-.74*j,s=.599),'army',phase=t*4+j,turn=.23*sin(t*3+j))
   cam((2.94-4.39*ease(v),2.06+6.48*ease(v),7.53-3.74*v),(.29,1.27,-2.88-2.26*v),44)
 elif id=='74':
  sky='f8be79';ball(I,0,-7.771,-1,13,7.8,7,'578054')
  human(M(-.374,0,0),panic=.981,slide=.75)
  case(M(.551,.35,0),-1.72*ease(g*3.49))
  junk(M(.537,.452+.616*ease((g-.27)*4),.15,rz=.26),0)
  cam((0,1.379,9),(0,1.327,0),38)
 carry(id,u)
 return render(sky)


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
  c=rng.choice(['789347','97af4b','516e39','85a43c'])
  for j in (-1,1):low(I,x+.021*j,.044,z,.014,.042,.012,c,0,rz=.52*j)
 skyline(M(35,-2.3,10,ry=-pi/2),seed=78)
 for side in (-1,1):
  for j in range(7):
   tree(M(side*(12.51+.47*sin(j)),0,2.5+j*3.7,s=1.16),311+side*j,True)
  for j in range(8):
   box(I,side*10.91,.046,4.85+j*1.79,.051,.055,.875,'b2a386',0)
  for k in range(14):
   low(I,side*(4.48+k*.431),.21,17.83,.354,.22,.28,'528141',0)
def drive390(f):
 # Entrance framed in metres of the scene, not a surveyed historical location.
 age=(f-1416)/120 if f<1488 else .6+(f-1488)/24
 travel=-2.435+age*(4.76 if age<0 else 2.377)
 if f>1587:
  a=sat((f-1587)/44)
  travel=-2.435+(.6+99/24+44/24*(a-a*a*a+.5*a**4))*2.377
 if travel<3.42:return 0,travel,0,travel
 angle=(travel-3.42)/5.67
 return 5.67*(cos(angle)-1),3.42+5.67*sin(angle),-angle,travel

def wheel_marks(travel):
 for j in (-1,1):
  r=5.67+j*1.195
  for k in range(45):
   a=(k+.5)*.208/r
   if a*5.67>travel-3.42:break
   x=r*cos(a)-5.67;z=3.42+r*sin(a)
   paint='716148' if z<4.56 else '526335'
   box(I,x,.016,z,.336,.002,.082,paint,0,ry=-a)
   for edge in [-1,1]:
    low(I,x+edge*.31*cos(a),.021,z+edge*.31*sin(a),.043,.016,.065,'817047',0,ry=k*.72)


@fixed_set
def across_gate():
    skyline(M(-19,-1,0,ry=pi/2))
    for j in range(-3,4):
     tree(M(17,0,j*3.61,s=1.24),j+39,True)
    skyline(M(24,-1,0,ry=-pi/2))
    for j in range(13):tree(M(-10-j%2*2,0,-15+j*2.9),j+131,True)
    for side in [-1,1]:
     for j in range(6):
      tree(M(side*(6.9+1.22*j),0,-8.42+sin(j)),j+11,True)

@fixed_set
def avenue_end():palace(M(z=-24))
@fixed_set
def courtyard_ground():
 box(I,0,-.09,0,69,.09,65,'6a8745')
 palace(M(0,0,-27,s=1.52))
 for j in (-1,1):
  for k in range(5):tree(M(12.5*j,0,-13+4*k,s=1.33),j*11+k,True)
def yard_after(t,u):
 begin_scene("56")
 courtyard_ground()
 flag(M(0,9.51,-27),t,.993)
 tank(M(1.06,0,-.32+.525*u,ry=.42),t,390,.525*u)
 # Rear silhouette is an unidentified following vehicle. 843 stays at the gate.
 tank(M(-4.97,0,-5+.57*u,ry=.29),t,None,.57*u)
 cam((-5.1+1.21*u,1.63,13.57),(-.44,2.11,-2.21),31)
