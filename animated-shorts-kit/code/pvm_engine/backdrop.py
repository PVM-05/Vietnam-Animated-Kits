"""Scene-local background cues. Planning is usable outside Blender."""
import math
from .direction import need,ease

def schedule(scene,fps,checks):
    cfg=scene['backdrop']
    need(scene.get('director') and scene['world']=='forest','Backdrop needs a directed forest')
    need(isinstance(cfg,dict) and cfg.get('kind') in ('village','railway'),'Unknown backdrop')
    if cfg['kind']=='village':
        need(set(cfg)=={'kind'},'Village has no train cues')
        scene['beats'][0]['environment']=dict(kind='village',layers=['terraces','houses','power line'])
        return
    need(set(cfg)<={'kind','beat','actor','at','speed'},'Unknown railway field')
    i=cfg.get('beat',0)
    need(type(i)==int and 0<=i<len(scene['beats']),'Invalid railway beat')
    b=scene['beats'][i]
    at=cfg.get('at',.55)
    speed=cfg.setdefault('speed',3.65)
    need(type(speed) in (int,float) and 1<=speed<=7 and type(at) in (int,float) and .25<=at<=.8,'Railway timing or speed out of range')
    peak=b['first']+round((b['frames']-1)*at)
    warn=max(0,peak-round((4.25/speed+.31)*fps))
    glance=min(b['last'],peak+round(.10*fps))
    if 'actor' in cfg:
        k=cfg['actor']
        act=b['actions'].get(k)
        need(act and act.get('pose')=='walk' and act.get('look',k) in (k,'all'),'Reaction requires a free walking actor')
        act.setdefault('glance',dict(at=(glance-b['first'])/(b['frames']-1),degrees=-35))
        glance=b['first']+round(act['glance']['at']*(b['frames']-1))
    b['environment']=cfg['timing']=dict(kind='railway',warning=warn,passing=peak,
        glance=glance if 'actor' in cfg else None,clear=peak+round(3.96*fps/speed))
    clear=cfg['timing']['clear']
    checks.update([warn,min(peak,warn+round(.25*fps)),peak,glance,min(b['last'],peak+round(.58*fps))])
    if clear<=scene['beats'][-1]['last']:checks.add(clear)

def build(scene,sc,fps,layers):
    from .flow_sets import part,material
    from .art_direction import grain
    from .reference_cast import paint
    import bpy
    from mathutils import Vector
    from math import sin,cos,pi
    fg,mg,bg=layers
    cfg=scene['backdrop']
    last=sc.frame_end
    cache={}
    def group(label,p,parent=None):
        o=bpy.data.objects.new(label,None)
        bpy.context.collection.objects.link(o)
        o.parent=parent
        o.location=p
        return o
    def make(name,xyz,size,mat,shape='box',parent=None):
        key=(size,mat.name,shape)
        if key not in cache:
            o=part(name,xyz,size,mat,shape,parent)
            cache[key]=o
        else:
            o=cache[key].copy()
            o.parent=parent
            o.name=name
            o.location=xyz
            o.rotation_euler=(0,0,0)
            o.scale=(1,1,1)
            o.animation_data_clear()
            bpy.context.collection.objects.link(o)
        return o
    def bar(a,b,r,m,parent=None):
        a,b=Vector(a),Vector(b)
        o=make('Strut',(a+b)/2,(r,r,(a-b).length/2),m,'cyl',parent)
        o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler()
        return o
    def key(o,path,value,f):
        setattr(o,path,value)
        o.keyframe_insert(path,frame=f)
    wood=grain('Weathered sleepers',(.079,.032,.012),(.41,.18,.056),(.45,6,5))
    iron=material('Graphite',(.042,.059,.076),.34)
    brass=material('Ochre trim',(.89,.46,.075),.33)
    cream=material('Old ivory',(.93,.74,.43))
    red=material('Vermilion',(.69,.039,.013))
    warm=paint('Warm glass',(2.3,1.22,.29))
    # Roof silhouettes, hillside terraces and a sagging utility line.
    for row,col in enumerate([(.246,.375,.125),(.388,.46,.16),(.468,.52,.22)]):
        o=make('Terrace',(0,9.6+row, .13+row*.13),(12,.8,.18),paint('Paddy',col))
        o.rotation_euler.z=(-1)**row*.042
        bg.append(o)
    from .village import architecture
    architecture(scene,make,group,bar,wood,iron,bg)
    for x in (-6,-2,2,6):
        bar((x,9,0),(x,9,2.8),.041,wood)
        bar((x-.23,9,2.7),(x+.23,9,2.7),.032,iron)
        if x<6:
            def wire(t):return (x+4*t,9,2.69-.28*sin(t*pi))
            for j in range(12):bar(wire(j/12),wire((j+1)/12),.009,iron)
    if cfg['kind']=='village':
        from .village import workplace
        for name,a in scene['cast'].items():
            if a.get('chore'):workplace(name,a,make,group,bar,wood,iron,brass,sc,fps,mg)
        return {}
    # Timber trestle with braced bents, ties, rails and bolted joints.
    y=6.85
    z=1.16
    for x in range(-8,10,2):
        for dy in (-.27,.27):
            for sign in (-1,1):
                bar((x+sign*.76,y+dy,0),(x+sign*.62,y+dy,z-.19),.082,wood)
                bar((x+sign*.73,y+dy-.07,.12),(x-sign*.64,y+dy-.07,z-.24),.043,wood)
        for sign in (-1,1):
            make('Pin',(x+sign*.619,y-.44,z-.27),(.04,)*3,brass,'rock')
    for dy in (-.25,.25):
        mg.append(make('Girder',(0,y+dy,z-.19),(12,.14,.124),wood))
        make('Steel rail',(0,y+dy,z-.018),(12,.025,.018),iron)
    for j in range(-36,37):
        make('Sleeper',(j*.22,y,z-.057),(.072,.48,.027),wood)
    cue=cfg['timing']
    peak=cue['passing']
    speed=cfg['speed']
    def nose(f):return -.71-speed*(f-peak)/fps
    train=group('Valley local',(nose(0),y,z))
    def coach(name,p,d,m,shape='box'):
        return make(name,p,d,m,shape,train)
    body=coach('Boiler',(.57,0,.535),(.27,.27,.57),red,'cyl')
    body.rotation_euler.y=pi/2
    for x in (.012,.25,.88):
        o=coach('Boiler band',(x,0,.535),(.282,.282,.03),brass if x else iron,'cyl')
        o.rotation_euler.y=pi/2
    coach('Smokestack',(.22,0,.91),(.102,.102,.193),iron,'cyl')
    coach('Flared chimney',(.22,0,1.098),(.144,.144,.045),iron,'cyl')
    coach('Headlamp',(-.067,-.03,.65),(.086,)*3,warm,'sphere')
    coach('Cab',(1.27,0,.606),(.356,.33,.362),red)
    coach('Cab roof',(1.27,0,1.006),(.446,.419,.055),iron)
    coach('Cab glass',(1.26,-.342,.757),(.187,.017,.133),warm)
    coach('Front beam',(.78,0,.246),(.897,.351,.07),iron)
    coach('Running board',(.78,-.356,.344),(.884,.024,.035),brass)
    wheels=[]
    coach('Coupler',(1.765,0,.27),(.21,.064,.057),iron)
    for j in range(2):
        x=.82+2*j
        if j:
            coach('Carriage',(x,0,.55),(.937,.344,.321),red)
            coach('Roof',(x,0,.922),(.97,.392,.064),iron)
            coach('Ivory stripe',(x,-.35,.437),(.93,.015,.023),cream)
            for k in range(5):
                coach('Compartment',(x+(k-2)*.35,-.35,.666),(.133,.021,.129),warm if k%2 else cream)
        for dx in (-.57,0,.57):
            wheel=group('Axle',(x+dx,-.343,.19),train)
            make('Tyre',(0,0,0),(.19,.19,.052),iron,'cyl',wheel).rotation_euler.x=pi/2
            for k in range(3):
                make('Spoke',(0,-.056,0),(.143,.019,.015),red,parent=wheel).rotation_euler.y=k*pi/3
            make('Hub',(0,-.079,0),(.047,)*3,brass,'sphere',wheel)
            wheels.append(wheel)
    for f in range(last+1):
        key(train,'location',(nose(f),y,z),f)
        for wheel in wheels:key(wheel,'rotation_euler',(0,-speed*f/(fps*.19),0),f)
    # Steam detaches in world space, expanding downwind.
    steam=paint('Steam',(.874,.853,.75))
    for f in range(-fps,last, max(1,round(fps*.068))):
        o=make('Exhaust',(0,0,0),(.275,.185,.206),steam,'sphere')
        for k in range(13):
            t=k/12
            a=(.53+1.22*t+.11*sin(f*2))*ease(min(1,(1-t)*3))*ease(min(1,t*8))
            key(o,'scale',(a,a,a),f+round(t*fps))
            key(o,'location',(nose(f)+.22+.62*t,y+.074*sin(f),z+1.08+1.35*t+.11*sin(f)*t),f+round(t*fps))
    # Trackside semaphore with a pivot, enamel face and counterweight.
    x=1.54
    post=make('Signal post',(x,3.88,.83),(.042,.047,.83),cream)
    mg.append(post)
    for k in range(4):make('Hazard band',(x,3.88,.22+.29*k),(.046,.051,.067),iron)
    arm=group('Semaphore',(x,3.8,1.51))
    make('Signal blade',(-.21,0,0),(.331,.033,.072),red,parent=arm)
    make('Reflection',(-.382,-.037,0),(.048,.009,.069),cream,parent=arm)
    make('Pivot',(0,-.054,0),(.064,)*3,iron,'sphere',arm)
    for f in range(last+1):
        phase=ease((f-cue['warning'])/(.24*fps))-ease((f-cue['clear'])/(.31*fps))
        key(arm,'rotation_euler',(0,-1.07*(1-phase),0),f)
    margin=min(round(.085*fps),peak,last-peak)
    return {'locomotive':(body,train,peak-margin,peak+margin)}

