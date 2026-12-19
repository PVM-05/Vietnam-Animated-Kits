"""Village facades and prop-driven secondary acting. Times in seconds."""
from math import sin,cos,pi,radians
from .direction import ease,need
from .social import clock,interact,fruit_world

def plan_daily_life(scene,fps,checks):
    jobs={}
    for name,a in scene['cast'].items():
        if 'chore' not in a:continue
        job=a['chore']
        need(scene.get('backdrop',{}).get('kind')=='village' and a.get('background')
             and job in ('sweep','sort'),'Chores require a village background actor')
        need(type(a.get('start_at',0)) in (float,int) and 0<=a.get('start_at',0)<=(scene['beats'][-1]['last']/fps),'Invalid work start')
        for b in scene['beats']:
            act=b['actions'][name]
            need(act['pose']=='idle' and not act.get('hold') and not 'yaw' in act and act.get('look')==name,
                 'A working extra needs stationary feet and free hands')
        jobs[name]=dict(chore=job,start=a.get('start_at',0))
        times=(.13,.68,1.52,2.33) if job=='sweep' else (.42,.94,1.4,2.46)
        checks.update(round((t+a.get('start_at',0))*fps) for t in times if round((t+a.get('start_at',0))*fps)<=scene['beats'][-1]['last'])
    if jobs:scene['beats'][0]['environment']['residents']=jobs

def lots(seed):
    import random
    rng=random.Random(seed)
    styles=['loft','porch','shop','gable','balcony','awning','porch','gable']
    for i,x in enumerate([-6.4,-4.65,-2.71,-.74,1.47,3.54,5.52,7.56]):
        yield styles[i],x,8.34+rng.uniform(-.23,.34),rng.uniform(-.16,.16),rng.uniform(.72,.89)

def architecture(scene,make,group,bar,wood,iron,bg):
    from .flow_sets import material
    from .reference_cast import paint
    from .art_direction import grain
    from mathutils import Vector
    import random
    rng=random.Random(scene.get('seed',17)+551)
    walls=[grain("Faded lime",tuple(ch*.61 for ch in c),c,(1.1,1.2,.72)) for c in
             ((.85,.48,.157),(.35,.694,.615),(.97,.766,.46),(.79,.39,.174))]
    clay=grain("Broken brick",(.23,.051,.011),(.61,.172,.061),(.83,.67,2.9))
    stain=grain("Damp plinth",(.048,.068,.027),(.217,.183,.108),(2,1,.51))
    roofs=[material('Ridge tiles',c) for c in ((.378,.074,.032),(.075,.154,.172),(.566,.146,.047))]
    teal=material('Teal shutter',(.036,.246,.217))
    shade=paint('Recess',(.038,.06,.061))
    lit=paint('Kitchen light',(.95,.587,.19))
    stripe=material('Canvas red',(.73,.092,.034))
    cotton=material('Canvas ivory',(.96,.752,.418))
    for j,(style,x,y,yaw,w) in enumerate(lots(scene.get('seed',17))):
        root=group('House '+style,(x,y,0))
        root.rotation_euler.z=yaw
        h=dict(loft=2.14,balcony=2.45,porch=1.36,shop=1.65,gable=1.96,awning=1.52)[style]
        wall=walls[(j+1)%4]
        roof=roofs[(j+2)%3]
        def box(label,p,size,m):
            return make(label,p,size,m,parent=root)
        bg.append(box('Lime plaster',(0,0,h/2),(w,.57,h/2),wall))
        box('Foundation',(0,0,.093),(w+.043,.609,.093),iron)
        box('Lintel',(0,-.596,h-.04),(w+.04,.043,.055),wood)
        # Closed gable infill and alternating roof orientation.
        side_gable=style in ('gable','loft')
        span=w if side_gable else .57
        pitch=.59 if side_gable else .398
        for k in range(6):
            width=span*(1-(k+.45)/6)
            box('Gable plaster',(0,0,h+pitch*(k+.5)/6),
                (width,.564,pitch/12) if side_gable else (w,width,pitch/12),wall)
        for sign in (-1,1):
            d=(span+.16)/2
            run=(d*d+(.5*pitch*(1+.16/span))**2)**.5
            slab=box('Tile slope',(sign*d,0,h+pitch*(1-d/span)) if side_gable else (0,sign*d,h+pitch*(1-d/span)),
                     (run,.74,.052) if side_gable else (w+.13,run,.052),roof)
            from math import atan
            slab.rotation_euler[1 if side_gable else 0]=sign*(1 if side_gable else -1)*atan(pitch/span)
            box('Corner post',(sign*(w-.053),-.591,h*.5),(.037,.038,h*.5),wood)
        if side_gable:
            bar((0,-.78,h+pitch+.05),(0,.78,h+pitch+.05),.066,roof,root)
            for sign in (-1,1):
                bar((0,-.747,h+pitch),(sign*(w+.16),-.747,h-.11),.046,wood,root)
            box('Gable vent',(0,-.591,h+.184),(.144,.025,.093),shade)
        else:
            bar((-w-.18,0,h+pitch+.06),(w+.18,0,h+pitch+.06),.068,roof,root)
            for k in range(11):
                u=(k/5-1)*(w+.09)
                bar((u,0,h+pitch+.047),(u,-.726,h-.058),.018,roof,root)
        door=.28 if j%2 else -.31
        edge=-1 if door>0 else 1
        for q in range(11):
            u=(q/5-1)*(w-.078)
            if abs(u-door)<.275:continue
            wet=rng.uniform(.024,.116)
            box('Moss line',(u,-.578,.177+wet*.6),(.077,.012,wet),stain)
        for row in range(2+j%2):
            for col in range(3-row):
                u=edge*(w-.138-.153*col-.043*row)
                box('Exposed brick',(u,-.597,.29+.087*row),(.071,.011,.036),clay)
        old=Vector((edge*(w-.134),-.591,h-.092))
        for q in range(5):
            new=old+Vector((-edge*rng.uniform(-.029,.099),0,-rng.uniform(.041,.091)))
            bar(old,new,.008,stain,root)
            old=new
        for q in range(4):
            box('Worn step',(door+rng.uniform(-.23,.23),-.889,.14),(.064,.013,.003),clay)
        box('Door jamb',(door,-.598,.55),(.259,.043,.55),wood)
        box('Door',(door,-.652,.527),(.204,.023,.527),teal if j%3 else shade)
        box('Threshold',(door,-.77,.068),(.325,.22,.068),wood)
        def window(u,z):
            box('Window surround',(u,-.608,z),(.203,.038,.268),wood)
            box('Glazing',(u,-.65,z),(.17,.012,.227),lit if (j%3 or z>1.3) else shade)
            box('Mullion',(u,-.672,z),(.019,.016,.24),wood)
            box('Transom',(u,-.672,z+.057),(.19,.016,.018),wood)
            box('Sill',(u,-.681,z-.259),(.238,.071,.026),wood)
        window(-door,.791)
        if style in ('shop','balcony','porch'):
            for side in (-1,1):
                u=side*(w-.125)
                bar((u,-.719,h-.05),(u,-.719,h-.285),.012,wood,root)
                make('Paper lantern',(u,-.719,h-.329),(.094,.096,.137),stripe,'sphere',root)
                for dz in (-.124,.124):
                    box('Lantern cap',(u,-.719,h-.329+dz),(.056,.057,.018),wood)
        if style in ('loft','balcony'):
            for sign in (-1,1):window(sign*.331,h-.47)
            box('Gallery',(0,-.775,h-.799),(w+.027,.256,.056),wood)
            box('Balustrade',(0,-1,h-.443),(w,.034,.029),teal)
            for i in range(9):
                box('Baluster',(w*(i/4-1),-1,h-.61),(.018,.018,.18),wood)
        elif style in ('shop','awning','porch'):
            for i in range(9):
                m=roof if style=='porch' else (stripe if i%2 else cotton)
                box('Awning panel',((i-4)*2*w/9,-.883,1.22),(w/9,.34,.034),m).rotation_euler.x=.24
                box('Valance',((i-4)*2*w/9,-1.21,1.095),(w/9,.026,.064),m)
            for sign in (-1,1):bar((sign*w,-1.14,0),(sign*w,-1.14,1.18),.029,wood,root)

def broom(t):
    # Brush moves across the ground, then lifts on the return stroke.
    u=(t/1.36)%1
    swing=ease(u/.61)-ease((u-.61)/.39)
    lift=sin(pi*max(0,(u-.61)/.39))**2
    return -.46+.84*swing,-.43+.059*lift,.093*lift

def sorting(t):
    # A separate orange is transferred each cycle, then stays in the basket.
    reach=ease(t/.42)
    travel=ease((t-.42)/.98)
    lift=sin(pi*travel)
    release=ease((t-1.4)/.44)
    fruit=(.31-.595*travel,-.417,.858+.305*lift)
    home=(.313,-.123,.754)
    grip=tuple(x+(a-x)*(1-reach+release) for x,a in zip(fruit,home))
    return fruit,grip

def perform(p,a,t):
    from mathutils import Vector
    seconds=t
    t=clock(a,t)
    yaw=radians(a.get('yaw',0))
    def world(v):
        x,y,z=v
        return Vector(a['at'])+a['scale']*Vector((x*cos(yaw)-y*sin(yaw),x*sin(yaw)+y*cos(yaw),z))
    if a['chore']=='sweep':
        x,y,z=broom(t)
        def shaft(q):return (x*(1-q)+.142*q,y+.145*q,z+1.34*q)
        p.update(hand_l_world=world(shaft(.54)),hand_r_world=world(shaft(.805)),
                 hip_offset=(x*.138,0,-.039+.018*sin(4.62*t)),
                 hip_rot=(.178,-.064*x,.217*x),head_rot=(.092,.024,.42*broom(t+.095)[0]))
    else:
        u=t%2.04 if t<8.16 else 1.9
        _,hand=sorting(u)
        follow=sorting((t+.12)%2.04)[1][0]
        p.update(hand_r_world=world(hand),hand_l_local=(-.36,-.275,.85+.035*sin(t*3.1)),
                 hip_offset=(hand[0]*.094,0,.011*cos(6*t)),
                 hip_rot=(.127-.056*cos(3*t),.037*sin(3*t),.225*hand[0]),
                 head_rot=(.142+.05*cos(5*t),.026,.69*follow))


    if a.get('exchange'):interact(p,a,seconds)

def workplace(name,a,make,group,bar,wood,iron,brass,sc,fps,mg):
    from mathutils import Vector
    from .flow_sets import material
    root=group(name+' work area',a['at'])
    root.rotation_euler.z=radians(a.get('yaw',0))
    root.scale=(a['scale'],)*3
    straw=material('Straw',(.95,.588,.167))
    green=material('Herbs',(.142,.411,.074))
    orange=material('Citrus',(.995,.237,.013))
    def put(label,p,d,m,shape='box',parent=root):
        return make(label,p,d,m,shape,parent)
    def sample(f):return clock(a,f/fps)
    if a['chore']=='sweep':
        brush=group('Broom', (0,0,0),root)
        for j in range(15):
            x=(j-7)*.024
            bar((x,.012*sin(j),.012),(.19*x,0,.295),.017,straw if j%3 else wood,brush)
        for z in (.205,.233,.257):
            put('Binding',(0,0,z),(.094,.048,.015),iron,'cyl',brush)
        shaft=put('Bamboo handle',(0,0,0),(.028,.028,.6),straw,'cyl')
        mg.append(shaft)
        for f in range(sc.frame_end+1):
            t=sample(f)
            foot=Vector(broom(t))
            tip=Vector((.142,foot.y+.145,foot.z+1.34))
            axis=tip-foot
            brush.location=foot
            brush.keyframe_insert("location",frame=f)
            shaft.location=foot+axis*.59
            shaft.rotation_euler=axis.to_track_quat("Z","Y").to_euler()
            shaft.scale.z=axis.length*.41/.6
            for key in ('location','rotation_euler','scale'):shaft.keyframe_insert(key,frame=f)
        for j in range(12):
            leaf=put('Dry leaf',(0,0,0),(.056,.029,.011),green if j%3 else straw,'rock')
            leaf.rotation_euler.z=j*2.4
            for f in range(sc.frame_end+1):
                t=sample(f)
                u=ease((t-.12-.039*j)/.31)
                leaf.location=(-.41+.055*j+(.86-.05*j)*u,-.452+.088*sin(j*3.4)-.094*u,.012+.055*sin(pi*u))
                leaf.keyframe_insert('location',frame=f)
        return
    for j in range(4):
        mg.append(put('Counter plank',(0,-.218-j*.138,.624),(.584,.067,.035),wood))
    for x in (-.479,.479):
        for y in (-.24,-.61):
            put('Trestle',(x,y,.298),(.042,.042,.302),wood)
        put('Peg',(x,-.668,.54),(.024,)*3,brass,'sphere')
    put('Apron',(0,-.616,.548),(.57,.042,.064),wood)
    for x in (-.285,.31):
        put('Basket base',(x,-.417,.682),(.25,.231,.024),straw,'cyl')
        for j in range(5):
            r=.229+.011*j
            put('Wicker',(x,-.417,.703+j*.027),(r,r,.061),straw if j%2 else wood,'ring')
        for j in range(12):
            theta=pi*j/6
            bar((x+.196*cos(theta),-.417+.196*sin(theta),.68),
                (x+.25*cos(theta),-.417+.25*sin(theta),.819),.009,straw,root)
        for j in range(5):
            u=x+.138*sin(j*1.257)
            v=-.417+.138*cos(j*1.257)
            put('Fruit',(u,v,.788),(.071,)*3,orange if j%3 else green,'sphere')
    for j in range(1 if a.get('exchange') else min(4,1+int(sample(sc.frame_end)/2.04))):
        fruit=group('Orange',(.31,-.417,.858),root)
        put('Orange skin',(0,0,0),(.087,)*3,orange,'sphere',fruit)
        put('Stem',(0,0,.093),(.012,.012,.024),wood,'cyl',fruit)
        put('Leaf',(.036,0,.1),(.048,.019,.009),green,'rock',fruit)
        for f in range(sc.frame_end+1):
            t=sample(f)-j*2.04
            x,y,z=sorting(t)[0]
            # Keep later fruit off the hand path before pickup and after release.
            delta=(j%2)*.119
            x+=delta*(1-ease(t/.42)+ease((t-1.4)/.25))
            y-=(j//2)*.13*(1-ease(t/.42)+ease((t-1.4)/.25))
            if a.get('exchange'):
                from mathutils import Matrix
                loc=Vector(fruit_world(a,f/fps))-Vector(a['at'])
                fruit.location=(Matrix.Rotation(-radians(a.get('yaw',0)),3,'Z')@loc)/a['scale']
                d=a['exchange']
                fruit.rotation_euler.y=-6.28*ease((f/fps-d['release'])/(d['catch']-d['release']))
                fruit.keyframe_insert('rotation_euler',frame=f)
            else:fruit.location=(x,y,z)
            fruit.keyframe_insert('location',frame=f)
