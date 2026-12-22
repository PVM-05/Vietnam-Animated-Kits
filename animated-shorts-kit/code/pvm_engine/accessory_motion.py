"""Ground impact driving a detachable accessory in world space."""
import json
import math


def touchdown(samples, ground, fps):
    """First descending contact with a known support plane."""
    for (a,z0),(b,z1) in zip(samples,samples[1:]):
        if z0>ground+.003 and z1<=ground+.003:
            return b,(z0-z1)*fps/(b-a)
    return None


def arcs(speed,distance,fps,gravity=9.81):
    """Convert the incident speed and range to two damped flights."""
    v=min(3.12,.47*speed/(1+.25*distance))
    if v<.55:return []
    out=[]
    for restitution in (1.,.35):
        frames=max(2,round(2*v*restitution*fps/gravity))
        out.append((frames,gravity*(frames/fps)**2/8))
    return out


def bake(scene,source,hat,start,end,ground,hit=None):
    from mathutils import Quaternion,Vector
    fps=scene.render.fps/scene.render.fps_base
    def sample(f):
        scene.frame_set(f)
        return source.matrix_world.translation.z
    simulated=hit is not None
    if not simulated:hit=touchdown([(f,sample(f)) for f in range(start,end+1)],ground,fps)
    if not hit:return None
    impact,speed=hit
    scene.frame_set(impact)
    away=hat.matrix_world.translation-source.matrix_world.translation
    away.z=0
    distance=away.length
    away=away.normalized() if distance>.001 else Vector((1,0,0))
    flights=arcs(speed,distance,fps)
    if not flights:return None
    finish=impact+sum(n for n,_ in flights)
    if simulated and finish+7>end:return None
    # Snapshot the unmodified seats before inserting any keys.
    seats={}
    for f in range(impact,finish+8):
        scene.frame_set(f)
        parent=hat.parent.matrix_world @ hat.matrix_parent_inverse
        seats[f]=(parent.inverted(),hat.matrix_world.copy())
    def key(f,target):
        local=seats[f][0] @ target
        hat.location,rot,hat.scale=local.decompose()
        hat.rotation_euler=rot.to_euler(hat.rotation_mode)
        for path in ('location','rotation_euler','scale'):
            hat.keyframe_insert(path,frame=f)
    first=impact
    for i,(length,height) in enumerate(flights):
        launch=seats[first][1]
        landing=seats[first+length][1]
        for k in range(length+1):
            t=k/length
            phase=4*t*(1-t)
            target=launch.lerp(landing,t)
            target.translation.z+=height*phase
            target.translation+=away*(height*.24*phase)
            # Windward brim lifts first, then tips back as the cap falls.
            axis=Vector((-away.y,away.x,0))
            tilt=(.24 if not i else -.07)*math.sin(2*math.pi*t)*phase
            spin=Quaternion(axis,tilt) @ Quaternion((0,0,1),.18*phase/(i+1))
            rotated=spin.to_matrix().to_4x4() @ target
            rotated.translation=target.translation
            key(first+k,rotated)
        first+=length
    for j in range(1,8):
        m=seats[first+j][1]
        tilt=.052*math.exp(-.45*j)*math.sin(1.49*j) if j<7 else 0.
        key(first+j,m @ Quaternion((0,1,0),tilt).to_matrix().to_4x4())
    return dict(impact=impact,speed=speed,distance=distance,flights=flights,
                first_landing=impact+flights[0][0],settled=first+7)


TREE_HIT=dict(source='V9_FakeTree',helmet='Brodie3D',head='V9_BritishHero_Head3D',
              start=58,end=80,ground=-.05)


def validate(event,first,last):
    if (not isinstance(event,dict) or set(event)!=set(TREE_HIT)
            or not all(isinstance(event[k],str) and event[k].strip() for k in ('source','helmet','head'))
            or len({event[k] for k in ('source','helmet','head')})!=3
            or type(event['ground']) not in (float,int) or not math.isfinite(event['ground'])
            or not (type(event['start'])==type(event['end'])==int and first<=event['start']<event['end']<=last)):
        raise ValueError('Invalid helmet_impact. Expected source, helmet, head, start, end, ground')


def apply_impact(sc,folder,event):
    from .prop_clearance import check_clearance
    helmet=sc.objects[event['helmet']]
    head=sc.objects[event['head']]
    previous=sc.frame_current,sc.frame_subframe
    try:
        if helmet.parent is None or helmet.parent==head.parent:
            raise ValueError('A separate accessory pivot is required')
        result=bake(sc,sc.objects[event['source']],helmet.parent,event['start'],event['end'],event['ground'])
        if not result:
            (folder/'helmet.json').write_text(json.dumps(dict(triggered=False,event=event)))
            return
        result['clearance']=check_clearance(sc,helmet.parent,[head],result['impact'],result['settled'])
        f=round((result['impact']+result['first_landing'])/2)
        sc.frame_set(f)
        result['apex_frame']=f
        result['visible_gap_m']=min((helmet.matrix_world @ v.co).z for v in helmet.data.vertices)-max(
            (head.matrix_world @ v.co).z for v in head.data.vertices)
        (folder/'helmet.json').write_text(json.dumps(result,indent=2))
        print('PVM_HELMET',result,flush=True)
        if result['clearance']['intersections']:
            raise ValueError('Helmet/head intersection; inspect helmet.json')
    finally:
        sc.frame_set(previous[0],subframe=previous[1])
