"""Animated field unit and final tableau for the 510681 film. Local forward = -Y."""
import numpy as np
from math import pi,sin,cos,atan2
from .tabletop import Batch,T,S,R,unit,ease,gun_pose
X=(1,0,0)
Y=(0,1,0)
def V(*x):return np.array(x,float)
def mix(a,b,u):return a+(b-a)*u
def ramp(t,a,b):return ease((t-a)/(b-a))
def point(m,x,y,z):return (m@[x,y,z,1])[:3]

UNIFORMS='''uniform vec4 acting;
bool oval(vec2 q, vec2 size){return length(q/size)<1.;}
bool star(vec2 q){
 float a=atan(q.x,q.y);
 return length(q)*cos(abs(mod(a+.628319,1.256637)-.628319)-1.256637)<.309017;
}
'''
PAINT="""
if(object==2){
 vec3 ink=vec3(.092,.069,.125);
 vec3 nn=normalize(N);
 rgb=c*(.69+.39*smoothstep(-.24,.14,key))+.07*edge;
 if(c.r<.17)rgb=c;
 if(abs(dot(nn,V))<.18)rgb=ink;
 if(c.r>.93 && c.g>.83){
   float side=dot(nn,normalize(vec3(.79,-.3,.55)));
   rgb=mix(vec3(.72,.64,.72),vec3(1.,.943,.873),smoothstep(-.85,.16,side));
   rgb+=.064*edge;
   if(abs(dot(nn,V))<.22)rgb=ink;
 }
}
if(object==3){
 vec3 ink=vec3(.084,.047,.11);
 vec2 q=loc.xz;
 vec3 nn=normalize(vec3(q.x/.39,loc.y/.30,q.y/.31));
 float side=dot(nn,normalize(vec3(.85,-.32,.48)));
 rgb=mix(vec3(.71,.61,.7),vec3(1.,.949,.893),smoothstep(-.85,-.08,side));
 float contour=abs(dot(normalize(N),V));
 if(contour<.17+.14*(1.-smoothstep(-.28,.2,q.x)))rgb=ink;
 if(loc.y<-.09){
   float sg=sign(q.x); vec2 a=vec2(abs(q.x)-.121,q.y-.017-.009*sg);
   float blink=acting.y,stress=acting.x;
   float arch=.088+.038*max(0.,-stress)+a.x*stress*.44-.85*a.x*a.x;
   if(oval(vec2(a.x,a.y-arch),vec2(.097,.018+.005*abs(stress))))rgb=ink;
   float lid=.012+.035*max(-stress,0.);
   if(abs(a.x)<.081 && abs(a.y-lid+.025*blink-.12*stress*a.x)<.011)rgb=ink;
   vec2 at=vec2(a.x-acting.z*sg*.031,a.y+.015);
   if(oval(at,vec2(.034,.048*(1.-blink)+.001)) && a.y<lid)rgb=ink;
   if(blink<.4 && oval(at+vec2(.008,-.012),vec2(.007)))rgb=vec3(1.);
   float mouth=.009+.054*acting.w;
   vec2 lip=vec2(q.x-.006,q.y+.125+.85*q.x*q.x);
   if(oval(lip,vec2(.084+.016*acting.w,mouth)))rgb=ink;
   if(acting.w>.28 && oval(lip+vec2(0,mouth*.54),vec2(.048,mouth*.23)))rgb=vec3(.72,.29,.29);
   if(acting.w>.48 && oval(lip-vec2(0,mouth*.62),vec2(.066,mouth*.2)))rgb=vec3(.99,.94,.87);
   if(oval(q+vec2(.01,.062),vec2(.017,.005)))rgb=vec3(.71,.49,.45);
 }
}
if(object==4){rgb=vec3(.083,.069,.081);}
if(object==5){
 rgb=vec3(.83,.077,.091)*(.86+.14*sin(loc.x*10.-clock*6.));
 if(star((loc.xz-vec2(.94,2.83))/.414))rgb=vec3(1.,.827,.185);
}
if(object==6)rgb=vec3(.21,.145,.15);
if(object>=2)rgb=mix(rgb,vec3(.32,.43,.53),smoothstep(5.,17.,D)*.82);
"""
def uniforms():
    parts={}
    def new(key):
        parts[key]=Batch()
        return parts[key]
    ink='1b1422';green='7e844c';deep='454c2d';skin='ffead6'
    for k in ('head','other'):
        b=new(k)
        # Uneven temples, broad cheeks, flat chin and a slight leftward tilt.
        prev=None
        for z,r in [(-.304,.01),(-.296,.137),(-.252,.219),(-.172,.305),(-.076,.364),(.029,.387),(.112,.383),(.195,.35),(.261,.277),(.306,.16),(.322,.003)]:
            ring=[V(r*cos(a)+.043*z-.017, r*.80*sin(a),z-.013*cos(a)) for a in np.linspace(0,2*pi,49)]
            if prev:
                b.mesh(np.array([[p,q,r1,p,r1,t] for p,q,r1,t in zip(prev,prev[1:],ring[1:],ring)]).reshape(-1,3),skin)
            prev=ring
    b=new('hair')
    b.rock((-.018,.069,.138),(.403,.297,.237),ink,3)
    for i in (-1,1):
        b.rock((.346*i-.012,-.018,.154),(.064,.15,.128),ink,2)
        b.rock((.359*i-.012,0,-.03),(.048,.07,.077),skin,2)
    for j in range(8):
        b.rock((-.26+j*.045,-.093,.222+.047*sin(.37*j)),(.133,.162,.092),ink,2)
    b.rock((.225,-.067,.223),(.133,.18,.078),'251e27',2)
    for j in range(4):
        b.rod((.064,-.235,.285+j*.012),(-.18,-.24,.266+j*.016),.005,'514048',6)
    b=new('hat')
    b.rock((-.01,.027,.186),(.418,.358,.217),green,3)
    b.rock((-.013,-.007,.147),(.46,.41,.043),ink,2)
    b.rock((-.013,-.007,.16),(.462,.41,.041),green,3)
    for j in range(12):
        a=j*pi/6
        b.rock((.32*cos(a),.279*sin(a),.264),(.078,.065,.062),['576135','80934a','404e34'][j%3],1)
    b.rock((0,-.345,.219),(.059,.015,.056),'aa3421',2)
    b.rock((0,-.359,.219),(.026,.008,.026),'ffcd53')
    for k,c in [('chief','929257'),('coat','677e4b')]:
        b=new(k)
        b.rock((0,0,0),(.244,.18,.326),deep,3)
        b.rock((0,-.006,.009),(.246,.19,.328),c,3)
        b.rock((0,0,-.158),(.227,.175,.064),'513928',2)
        b.box((0,-.185,-.149),(.078,.025,.06),'bf995a')
        b.rod((0,-.193,-.106),(0,-.193,.146),.006,deep)
        for i in range(3):b.rock((0,-.199,.11-.073*i),(.011,.008,.011),'d7b770')
        for d in (-1,1):
            b.box((d*.113,-.169,.059),(.104,.026,.119),deep)
            b.box((d*.113,-.183,.042),(.091,.014,.084),c)
            b.box((d*.113,-.193,.109),(.112,.018,.036),'a0a066')
            b.rod((d*.142,-.147,.222),(d*.029,-.187,.145),.028,'bbc187',6)
        b.rod((-.164,-.178,.209),(.15,-.18,-.145),.021,'513626',8)
        b.rock((0,.157,.018),(.21,.111,.219),deep,2)
    for k,c in [('sleeve',green),('pant','555932'),('dark',ink),('skin',skin),('band','a1a269')]:
        b=new(k);b.rod((0,0,0),(0,0,1),1,c,12)
    for k,c in [('elbow',green),('knee','555932'),('hand',skin),('boot',ink),('dust','947558')]:
        b=new(k);b.rock((0,0,0),(1,1,1),c,2)
    b=new('shade');b.disc((0,0,0),1,.001,ink)
    return parts


Z=V(0,0,1)
def actor(stage,f,eye,idx,hip,feet,hands,yaw,bend=0,tilt=0,stress=.32,talk=0,glance=0,blink=0,scale=1):
    def draw(name,m,code=2):
        stage.prog['object'].value=code
        stage.draw('cast_'+name,m)
    def limb(name,a,b,r):
        v=b-a;d=np.linalg.norm(v)
        if d<1e-5:return
        vz=v/d
        vx=unit(np.cross(vz,X if abs(vz[0])<.9 else Y))
        M=T(*a);M[:3,:3]=np.column_stack([vx*r,np.cross(vz,vx)*r,v])
        draw(name,M)
    def ell(name,p,x,y,z):
        draw(name,T(*p)@S(x,y,z))
    u=scale
    hero=idx==0
    stride=np.clip((feet[1][2]-feet[0][2])*6,-1,1)
    tilt+=.033*sin(.104*f+idx*1.86)+.055*stride
    root=T(*hip)@R(yaw+.056*sin(f*.137+idx)+.077*stride)
    forward=V(sin(yaw),-cos(yaw),0)
    body=root@R(bend,X)@R(tilt,Y)@S(u,u,u)
    pulse=.009*sin(f*.149+idx*2.4)
    mid=body@T(0,0,.239+pulse)
    draw('chief' if hero else 'coat',mid)
    neck=point(body,0,0,.632+pulse)
    delta=eye-neck
    target=atan2(delta[0],-delta[1])
    bias=1.44*sin(yaw-target)
    angle=target+max(-.77,min(.77,bias*.34))+glance*.15+.024*sin(.108*f+idx)
    nod=math_clip(atan2(delta[2],np.hypot(*delta[:2])),-.34,.55)-.16*bend+.032*cos(f*.12+idx)
    face=T(*neck)@R(angle)@R(-nod,X)@R(tilt*.52+.042*sin(f*.09+idx),Y)@S(u,u,u)
    blink=max(blink,max(0,1-abs((f+17*idx+39)%91-45)/2.6))
    stage.prog['acting'].value=tuple(map(float,(stress,blink,glance,talk)))
    from moderngl import CULL_FACE
    stage.ctx.enable(CULL_FACE)
    stage.ctx.cull_face='front'
    draw('head',face@T(-.009,.003,-.008)@S(1.048,1.042,1.049),4)
    stage.ctx.disable(CULL_FACE)
    draw('head' if hero else 'other',face,3)
    draw('hair' if hero else 'hat',face)
    for i,d in enumerate((-1,1)):
        toe=np.array(feet[i]);ankle=toe+Z*.064*u
        thigh=point(body,d*.105,0,0)
        def joint(a,b,pole,L):
            axis=unit(b-a)
            direction=unit(pole-axis*np.dot(axis,pole))
            return (a+b)/2+direction*max(.001,L**2-.25*np.dot(b-a,b-a))**.5
        knee=joint(thigh,ankle,forward+V(d*.154,0,0),.396*u)
        limb('pant',thigh,knee,.079*u)
        limb('pant',knee,ankle,.062*u)
        ell('knee',knee,.078*u,.078*u,.082*u)
        limb('band',mix(knee,ankle,.76),mix(knee,ankle,.91),.066*u)
        draw('boot',T(*ankle)@R(yaw)@T(0,-.047,0)@S(.085*u,.157*u,.066*u))
        if toe[2]<.1:draw('shade',T(*toe[:2],.012)@S(.147,.157,.01),6)
        arm=point(mid,d*.2,0,.134)
        hand=np.array(hands[i])
        elbow=joint(arm,hand,-forward*.38+V(d*.52,0,-.65),.318*u)
        limb('sleeve',arm,elbow,.069*u)
        ell('elbow',elbow,.066*u,.065*u,.066*u)
        limb('sleeve',elbow,mix(elbow,hand,.8),.056*u)
        limb('band',mix(elbow,hand,.72),mix(elbow,hand,.86),.063*u)
        limb('skin',mix(elbow,hand,.86),hand,.043*u)
        ell('hand',hand,.071*u,.071*u,.078*u)
    draw('shade',T(hip[0],hip[1],.009)@S(.346,.211,.1),6)

def math_clip(x,a,b):return max(a,min(x,b))

def planted(track,t,side,period,height):
    """Lock in world space for support, then swing to the next contact."""
    phase=t/period+(.5 if side>0 else 0)
    u=phase%1
    start=t-u*period
    a,b=track(start+.29*period),track(start+1.29*period)
    w=ramp(u,.57,1.)
    pt=mix(a,b,w)
    pt[2]+=height*min(1.,np.linalg.norm(b-a)*4)*sin(pi*w)
    return pt

def trail_xy(t):
    x,y,a=gun_pose(t,True)
    step=ramp(t,1056,1144)
    drive=ramp(t,1185,1250)
    bar=-.68+1.36*step
    return (x+bar*cos(a)+3.02*sin(a)+mix(-.26,.38,step)+.14*drive,
            y+bar*sin(a)-3.02*cos(a)-.18-.54*sin(pi*step)-.15*drive)

def cast(stage,s,eye,gun,f):
    if s['set']!='pass':return
    k=s['id']
    t=(1130+f*.86) if k=='hook' else f
    gx,gy=gun[:2,3]
    if k=='last':
        breath=sin(f*.129)
        fade=ramp(f,1558,1582)
        for i,d in enumerate((-1,1)):
            p=V(-.25+d*.73,-3.04,.56+.029*sin(f*.12+i))
            hands=[V(-.25+d*.21,-3.28,.64),V(-.25+d*.27,-3.45,.86)]
            actor(stage,f,eye,i+1,p,[p+V(dx,-.21,-p[2]) for dx in (-.2,.2)],
                  hands[::d],-d*.78,.29,d*-.14,-.86,0,-d*.8,scale=.91)
        hip=V(-.25,-3.49,.283+.012*breath)
        hand=V(.15,-3.72,.34)+V(.03,.05,.34)*ramp(f,1440,1483)*(1-ramp(f,1546,1588))
        actor(stage,f,eye,0,hip,[V(-.53,-4.04,.015),V(.14,-4.18,.02)],
              [V(-.57,-3.65,.21),hand],.21,-.19+.12*fade,-.14-.175*fade,-.86,
              (.55+.31*sin(f*.69))*ramp(f,1474,1490)*(1-ramp(f,1539,1554)),.67-.62*fade,fade)
        return
    # Tension line crew. Each stance alternates at a different phase of the haul.
    if k in ('steel','winch','snap','night'):
        for j in range(4):
            d=1 if j%2 else -1
            cycle=.153*f+j*1.3
            fy=gy+1.75+(j//2)*1.01+.09*d
            taut=ramp(t,925,956)
            px=d*(.60+.37*taut)
            py=fy+.26*taut+.062*sin(cycle)
            p=V(px,py,.685+.038*cos(2*cycle)-.083*taut)
            def stance(q):
                br=ramp(q,925+2*j,950+2*j)
                return V(d*(.75+.37*br)+side*.104,gun_pose(q,True)[1]+1.75+(j//2)*1.01+.09*d+.26*br+side*.241,0)
            feet=[planted(stance,t+2*j,side,23,.09) for side in (-1,1)]
            hands=[V(.03*d+taut*d*.53,fy+.16*side,.56+.041*sin(cycle)+taut*(.29+.245*side)) for side in (-1,1)]
            actor(stage,f,eye,j+1,p,feet,hands,-d*1.31,.54-.78*taut,d*.04,.46-taut*.98,.09,d*.44,scale=.89)
    # Two men on the chassis. They run clear as the carriage veers left.
    for i,d in enumerate((-1,1)):
        if k=='hook' and d>0:continue
        runaway=ramp(t,957,1052)
        back=ramp(t,1280+18*i,1395+9*i)
        phase=.2*t+2*i
        py=gy-.63+d*.28+runaway*.42-back*2.42
        px=d*(1.46+.38*runaway-.93*back)
        p=V(px,py,.72+.037*sin(phase*2)-.103*back)
        def step_to(q):
            away=ramp(q,957,1052)
            ret=ramp(q,1280+18*i,1395+9*i)
            return V(d*(1.46+.38*away-.93*ret)+side*.126,
                     gun_pose(q,True)[1]-.63+d*.28+away*.42-ret*2.42+.13*side,0)
        feet=[planted(step_to,t+i*2,side,24,.114) for side in (-1,1)]
        arms=[mix(point(gun,d*.92,-.65+side*.23,.855),
                  p+V(.26*side,-.18+.17*side*cos(phase),.3+.21*sin(phase*side)),runaway) for side in (-1,1)]
        actor(stage,f,eye,i+2,p,feet,arms,-.93*d,.46-.35*runaway+.25*back,.062*cos(phase),.5-.87*runaway,.23*runaway,-.72*d,scale=.9)

    # Move around the ends of the two trails, brace on the projecting root,
    # then advance with the bar. No character under the wheels.
    step=ramp(t,1056,1144)
    lever=ramp(t,1144,1185)
    drive=ramp(t,1185,1250)
    follow=ramp(t,1211,1264)
    sink=ramp(t,1253,1368)
    switch=sin(pi*step)
    trail=point(gun,-.68+1.36*step,-3.02,.34)
    x=trail[0]+mix(-.26,.38,step)+.14*drive
    y=trail[1]-.18-.54*switch-.15*drive
    headup=ramp(t,936,983)*(1-ramp(t,1058,1100))
    h=.655+.013*sin(t*.13)+.025*switch*sin(t*.66)-.08*lever-.28*sink+.098*headup
    hip=V(x,y,h)
    def support(q):
        xx,yy=trail_xy(q)
        return V(xx+.15*side,yy+.17*side,0)
    left,right=[planted(support,t,side,19,.128) for side in (-1,1)]
    hip[2]-=.044*sin(pi*lever)+.04*sin(pi*drive)
    hip[0]+=.037*sin(t*.33)*switch
    root=V(1.255,-1.465,.208)
    right=mix(right,root,lever*(1-follow))
    right[2]+=.155*sin(pi*lever)+.133*sin(pi*follow)
    hands=[]
    for d in (-1,1):
        grip=point(gun,-.68+1.36*step,-3.02+d*.142,.405)
        free=hip+V(.32*d,-.13,.18+.196*d*sin(t*.25))
        hand=mix(grip,free,ramp(t,1055,1078)*(1-ramp(t,1111,1144)))
        if d<0:hand=mix(hand,hip+V(-.43,-.15,.56),headup)
        hands.append(mix(hand,hip+V(d*.28,-.18,-.17),sink))
    actor(stage,f,eye,0,hip,[left,right],hands,
          1.23-2.51*step-.32*drive,.41-.36*headup+.18*lever-.24*sink,-.07-.22*drive,
          .7-.95*ramp(t,924,942)*(1-ramp(t,954,978))-.83*sink,
          (.72+.26*sin(t*.62))*ramp(t,994,1010)*(1-ramp(t,1061,1079)),
          .76-1.58*ramp(t,1014,1154),ramp(t,1287,1338)*.8)


def victory():
    b=Batch()
    b.box((0,0,-.29),(110,90,.46),'bf9859')
    rng=np.random.default_rng(54)
    for i in range(92):
        x,y=rng.uniform(-31,31),rng.uniform(8,36)
        b.rock((x,y,-2),(6,5,rng.uniform(3,8)),('647f67','526b57','879461')[i%3],2)
    b.rock((0,0,-.12),(3.9,2.76,1.64),'707361',2)
    for i in range(21):
        x=(i-10)*.32
        z=1.47*max(.1,1-(x/3.91)**2)**.5
        b.rod((x,-.92,z-.09),(x,.95,z-.09),.16,'666450',10)
    b.box((0,-2.2,.39),(1.52,.69,1.12),'5a4930')
    b.box((0,-2.56,.38),(1.15,.067,.91),'222127')
    for d in (-1,1):
        for i in range(7):
            for j in range(3):b.rock((d*(.99+.54*i),-2.1+.061*i,j*.247+.039),(.41,.32,.185),'8c7950',2)
    b.rod((-.93,-.58,1.1),(-.93,-.58,3.49),.033,'433020')
    return b

def victory_flag():
    b=Batch()
    for i in range(40):
        x=i*.047
        b.box((x+.0235,0,2.83),(.048,.018,1.24),'dc2329')
    return b

def music(mix,rate):
    # Original pentatonic score. A low string pulse gives way to a single plucked line.
    def note(t,pitch,length,level,pan=0,pluck=False):
        t=t if t<11 else 11+(t-11)*(48/53.7)
        lo=round(t*rate);hi=min(len(mix),lo+round(length*rate))
        if hi<=lo:return
        x=np.arange(hi-lo)/rate
        phi=2*pi*440*2**((pitch-69)/12)*x+.047*np.sin(x*31)
        body=np.sin(phi)+.29*np.sin(2*phi)+.10*np.sin(3*phi)
        if pluck:
            amp=np.minimum(1,x*145)*np.exp(-x*1.32)
            body+=.18*np.sin(4.003*phi)*np.exp(-x*5)
        else:
            amp=np.minimum(1,x*3)*np.exp(-x*.24)
            body+=.27*np.sin(phi*1.003)
        amp*=np.clip((length-x)/.37,0,1)
        mix[lo:hi]+=(body*amp*level)[:,None]*np.array([1-pan,1+pan])
    for t,key in [(0,38),(2.5,33),(5,38),(8,36),(11,38),(14,41),(17,36),(20,38),
                  (23,33),(26,38),(29,33),(31,38),(33,36),(35,33),(37,38),(39,33),(41,38),
                  (44,41),(46,38),(52.8,38),(55,41),(58,36),(61,38)]:
        note(t,key,3.54,.041,-.18)
        note(t,key+7,3.2,.021,.19)
    for t,k in [(0,62),(1.42,57),(4.8,62),(6,65),(7,67),(8.1,69),(10,67),(11.2,62),
                (14,57),(16,60),(17,62),(20,57),(23,53),(25.3,57),(26.6,62),(28,65),(29,62),
                (43,62),(44.4,57),(46.1,53),(51.55,57),(53,62),(54,65),(54.8,67),(55.7,69),
                (57,72),(58.5,69),(60,67),(61,65),(62.1,62)]:
        note(t,k,2.45,.047,.12,True)
    for t in np.r_[np.arange(10.9,24,.79),np.arange(30.86,41.5,.46)]:
        i=round((t if t<11 else 11+(t-11)*48/53.7)*rate);x=np.arange(int(rate*.37))/rate
        mix[i:i+len(x)]+=(.085*np.sin(2*pi*(49*x-8*np.exp(-18*x)))*np.exp(-x*10))[:,None]

