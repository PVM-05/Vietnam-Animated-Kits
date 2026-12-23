from studio import *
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
def face(q,role,panic=0,slide=0,sweat=0,blink=0,phase=0,variant=0,look=0,emotion=0):
 soldier=role in ('army','crew')
 main=role=='chief'
 # Plain ivory head from every side. Role reads from the hat and accessories.
 q=q@M(rz=-.087+.024*(variant%6))
 head(q,.368,.35,.288)
 r=q@M(z=.30)
 for j in [-1,1]:
  x=.115*j
  ball(r,x,.067+.016*j+.039*emotion,.003,.097,.021,.011,black,-1,rz=j*(-.12 if role in ('civil','hat') else .36 if soldier else .22-.7*panic))
  if panic>.35:
   ball(r,x,-.004,0,.055+.026*panic,.065+.032*panic,.012,black,-1)
   ball(r,x,-.004,.006,.048+.026*panic,.057+.032*panic,.012,white,-1)
  if blink<.6 and not (emotion>.57 and variant%4==1 and not soldier):ball(r,x+.009*sin(phase)+.037*look,-.014,.021,.023,(.038-.014*panic)*(1-.7*blink),.012,'200f1d',-1)
  if panic<.36 or blink>.6:ball(r,x,.009,.021,.072,.012,.01,'200f1d',-1)
 if main or soldier:
  u=r@M(.004,-.125-.041*panic,.006,rz=.095)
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
   ball(glasses,j*.116,0,0,.105,.058,.017,'1b1627',-1,rz=.11*j)
   ball(glasses,j*.116-.023,.023,.017,.041,.006,.005,'696677',-1,rz=.41)
  box(glasses,0,.01,-.003,.041,.009,.006,black,-1)
 if sweat>0:ball(r,.274,.105-.19*sweat,.011,.031*sweat,.064*sweat,.024,'69cfee')
 hat=q@M(y=.227,rz=.07+.052*sin(phase-.5))
 if role=='army':
  # Shallow helmet resting on the crown, wide brim, one star.
  ink(hat,0,.022,0,.476,.03,.45,'6b7443',.02,'c')
  ink(hat,0,.058,0,.345,.178,.335,'6b7443',.02)
  cyl(hat,0,.063,0,.352,.017,.342,'8a7a4a')
  ball(hat,0,.127,.318,.05,.05,.014,red)
  shape('star',hat,0,.127,.337,.042,.006,.042,gold,-1,rx=-pi/2)
 elif role=='crew':
  # Padded tanker cap, ear cups at the sides and a clear ivory face and nape.
  ink(hat,0,.052,-.012,.352,.18,.318,'6f7d68',.02)
  for j in (-1,0,1):ink(hat,j*.155,.142,-.01,.044,.112,.255,'839079',.009)
  for j in (-1,1):ink(hat,j*.332,-.085,-.01,.06,.205,.155,'6f7d68',.014)
 elif role=='hat':
  ink(hat,0,.128,0,.52,.155,.5,'eac062',.018,'cone')
 elif role=='civil':
  kind=variant%6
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
 elif main:
  # Neat grey hair, combed across the top.
  ink(hat,-.03,.066,-.02,.298,.086,.24,'5b5258',.018)
  ink(hat,-.085,.05,.14,.205,.054,.1,'6d636a',.012,rz=.12)
 elif role in ('official','clerk'):
  ink(hat,-.02,.064,-.02,.262,.066,.215,'8b8286',.016)
 else:
  # Bodyguards: bare head, dark glasses and an earpiece.
  for j in (-1,1):ball(r,j*.116,-.002,.03,.1,.056,.016,'1b1627',-1,rz=.05*j)
  box(r,0,.012,.027,.041,.009,.006,black,-1)
  ball(q,.352,-.03,.02,.03,.042,.03,'3a3a46',1)
def garment_mesh():
 # Closed, softly tapered cloth shell. The front stays broad for graphic details.
 rings=[(-.047,.003,.002),(-.045,.124,.095),(-.031,.181,.134),(.002,.211,.151),
        (.065,.222,.158),(.145,.219,.159),(.255,.211,.151),(.37,.218,.154),
        (.471,.235,.155),(.528,.234,.148),(.574,.213,.135),(.611,.166,.113),
        (.644,.096,.079),(.657,.003,.002)]
 def point(i,j):
  y,w,d=rings[i];a=j*pi/16
  return V([w*sin(a),y,d*cos(a)*(1+.33*sin(a)**2)])
 def vertex(i,j):
  tangent=point(i,j+1)-point(i,j-1)
  up=point(min(i+1,len(rings)-1),j)-point(max(0,i-1),j)
  return (*point(i,j),*norm(np.cross(tangent,up)))
 v=[]
 for i in range(len(rings)-1):
  for j in range(32):
   a,b,c,d=vertex(i,j),vertex(i,j+1),vertex(i+1,j+1),vertex(i+1,j)
   v.extend((a,b,c,a,c,d))
 mesh('garment',v)
garment_mesh()

def human(m,role='chief',phase=0,walk=0,panic=0,slide=0,reach=0,blink=0,bag=False,sweat=0,turn=0,coat=None,variant=0,wave=0,grip=False,anchor=None,sneak=0,commander=False,steps=None,landing=0,rider=False,look=0,emotion=0,return_hand=False,air=0,driver=False,body_turn=0):
 if not blink and panic<.35:
  # Four-frame blink, half, shut, shut, half. Offset per figure.
  seed=variant*7+len(role)*5+int(bool(commander))*3+int(driver)*11
  x=int(finish.time*24+seed*13)%(34+seed*5%19)
  if x<4:blink=(.5,1,1,.5)[x]
 main=role=='chief';guard=role in ('guard','fan');sold=role in ('army','crew')
 col=coat or ('90939d' if main else '5d6180' if guard else '947734' if role=='army' else '68764a' if sold else '5a6572')
 leg=.92+(.1 if guard else -.09 if main else 0)
 bob=.055*sin(phase)**2*walk
 if steps is not None:
  phase=pi*steps[0]
  bob=walk*(-.063*cos(2*phase-1.74)+.004)
 bob-=.192*landing+.072*air
 if rider:leg=1.002
 p=m@M(0,leg+bob,0,ry=body_turn+.106*walk*sin(phase-.39),rz=-.054*walk*sin(phase-.19),rx=.135*walk+.19*landing if steps is not None or landing else 0)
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
   roll=.52*sin(sweep*pi*2)*walk
  elif landing:foot=V([.222*i,.05,i*.15])
  if air:foot+=V([-.055*i,.255+.111*i,-.156+.243*i])*air
  if rider:foot=V([i*.16,.455+.144*i*sin(phase),.137+.144*i*cos(phase)])
  hip=V([.12*i,leg+.075+bob,0])
  axis=foot-hip
  knee=(hip+foot)*.5+norm(V([0.,axis[2],-axis[1]]))*sqrt(max(.002,.52**2-np.dot(axis,axis)/4))
  limb(m,hip,knee,foot,.025)
  ball(m,foot[0]+.014*i,foot[1]+.01,foot[2]+.047,.061,.046,.136,black,-1,ry=i*.12,rx=roll)
 # Pivot at hips. Compress the coat as the feet take weight.
 bend=.038*walk*sin(phase-.32)+.024*panic
 p=p@M(rx=bend,rz=-.031*walk*sin(phase-.55),s=(1+.04*landing,1-.055*landing,1))
 inked('garment',p,col,.021)
 if sold:
  for i in [-1,1]:
   box(p,i*.126,.443,.151,.059,.064,.01,col)
   box(p,i*.126,.482,.169,.062,.016,.008,'b29950')
   box(p,i*.164,.317,.182,.023,.301,.016,'49321e',1,rz=-i*.12)
  cyl(p,0,.14,0,.228,.041,.169,'563721')
  for j in [-2,-1,0,1,2]:
   box(p,j*.086,.132,.184,.036,.057,.02,'c39a44' if j else gold)
   box(p,j*.086,.166,.209,.034,.009,.005,'523218',0)
  for j in range(3):ball(p,0,.265+j*.093,.15,.016,.016,.007,gold)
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
  box(p,0,.481,.145,.095,.149,.014,white)
  for j in [-1,1]:box(p,.10*j,.43,.165,.054,.186,.013,col,1,rz=-j*.3)
  box(p,0,.448,.18,.029,.156,.015,'282238' if main else '843733')
  if main:
   for j in range(4):box(p,0,.363+j*.052,.197,.027,.005,.003,'cdc4bb',0,rz=.39)
  for j in range(2):ball(p,0,.091+j*.107,.151,.015,.014,.009,black)
  box(p,.133,.149,.157,.059,.011,.012,'2f2942')
 if main and coat=='dfd3b9':
  # Short light jacket with a gathered hem and central fastening.
  cyl(p,0,.092,.008,.226,.041,.159,'ad9e85',.58)
  for side in (-1,1):
   ball(p,.093*side,.358,.125,.112,.258,.053,'d5c8af',.32,rz=.043*side)
   box(p,.128*side,.263,.181,.059,.011,.008,'967961',.2,rz=.21*side)
   box(p,.083*side,.553,.16,.086,.036,.019,'efe4ce',.47,rz=.54*side)
  box(p,0,.36,.176,.008,.218,.009,'684c3b',0)
 if commander:
  rod(p,(-.173,.529,.192),(.223,.094,.198),.038,'b2915f')
  box(p,-.19,.542,-.011,.073,.04,.159,'b49a58')
  box(p,.237,.1,-.117,.11,.152,.13,'845638')
  box(p,.237,.149,-.245,.115,.046,.019,'bd9260')
 if role=='army':
  box(p,0,.324,-.211,.219,.236,.096,'55603c')
  box(p,0,.443,-.316,.232,.091,.023,'697249')
  for j in (-1,1):
   box(p,j*.131,.285,-.348,.024,.211,.019,'453c2e')
   box(p,j*.131,.346,-.374,.039,.036,.011,'ab9563')
  cyl(p,0,.611,-.206,.081,.289,.081,'827d52',1,rz=pi/2)
 armed=sold and not (commander or driver or grip)
 if armed:
  # Rigid display prop. Both wrists inherit the same animated carry pose.
  carry=M(.008,.39+(.102 if role=='crew' else 0)+.033*sin(phase-.4)*walk,.336,rz=(-.31 if role=='crew' else -.59)-.058*walk*sin(phase-.64),ry=.08*sin(.44*phase),s=1.12)
  ak_prop(p@carry)
 for i in [-1,1]:
  lift=reach if i==1 else (.46 if guard else 0)
  hand=(i*(.337+.19*lift),-.053+.5*lift+.147*sin(phase)*walk*i,.122+.305*lift)
  elbow=(i*(.337+.058*lift),.224+.15*lift,-.026+.218*sin(phase)*walk*i)
  if rider:
   hand=(i*.242,1.149-leg,.522);elbow=(i*.293,.211,.19)
  if i==-1 and anchor is not None:
   hand=(np.linalg.inv(p)@V([*anchor,1]))[:3]
   elbow=.5*(hand+V([-.203,.504,0]))+V([-.06,-.12,.047])
  if i==-1 and wave:
   elbow=mix(V(elbow),V([-.526,.578,.097]),wave)
   hand=mix(V(hand),V([-.69+.138*sin(phase*1.5),1.15,.29]),wave)
  if steps is not None and (not grip or i<0):
   swing=-i*cos(phase-.72)*walk
   elbow=(i*.321,.274,-.254*swing)
   target=V([i*.345,.197+.243*swing,.226+.335*swing+.074*sin(phase-.41)*i])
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
  if armed:
   hand=(carry@V([.173 if i==1 else -.249,-.049,.012,1]))[:3]
   elbow=V([.363*i,.206+.066*sin(phase-.57)*walk*i,.167+walk*.039*cos(phase)])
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
 q=p@M(0,.979-.064*sneak,.036,ry=turn,rx=-.085*walk-.12*landing,rz=.052*sneak*sin(phase-.28))
 face(q,role,panic,slide,sweat,blink,phase,variant,look,emotion)
 return (p@M(*hand))[:3,3] if grip or return_hand else q

def case(p,a=0):
 box(p,0,0,0,.48,.34,.15,'804126',3)
 q=p@M(0,-.32,.15,rx=a)
 box(q,0,.32,0,.48,.32,.048,'ad6036',2)
 for i in [-1,1]:
  box(q,i*.307,.32,.05,.03,.32,.012,'57342a')
  box(q,i*.307,.55,.071,.048,.054,.01,gold)
  rod(p,(i*.14,.34,0),(i*.14,.45,0),.028,black)
 rod(p,(-.14,.45,0),(.14,.45,0),.029,black)
def junk(p,i):
 if i==0:
  ball(p,0,0,0,.28,.113,.141,'663327',3);box(p,0,-.084,0,.273,.026,.136,black);ball(p,-.133,.067,0,.135,.123,.133,'603421')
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



def ak_prop(q):
 # Graphic silhouette at short-film scale, dark steel, walnut and canvas sling.
 steel='262631';wood='935233'
 box(q,.391,-.039,0,.144,.064,.036,wood,.92,rz=-.124)
 box(q,.536,-.056,0,.014,.077,.039,steel,.48)
 box(q,.068,0,0,.196,.059,.042,steel,.71)
 box(q,.144,-.096,0,.029,.084,.031,wood,.6,rz=.233)
 box(q,-.212,.004,0,.11,.052,.041,'ad6036',.83)
 rod(q,(-.617,.019,0),(-.312,.019,0),.022,steel,.46)
 rod(q,(-.446,.062,0),(-.113,.062,0),.016,'384044',.32)
 box(q,-.557,.055,0,.016,.047,.019,steel,.5)
 box(q,-.599,.019,0,.052,.027,.027,'323039',.4)
 for j in range(5):
  u=j/4
  box(q,-.041-.085*u*u,-.068-.167*u,0,.056,.028,.035,'302d2e',.43,rz=-u*.68)
 for j in range(9):
  def loop(k):return (-.364+.089*k,-.029-.269*sin(k*pi/9),-.062)
  rod(q,loop(j),loop(j+1),.011,'645639',0)
