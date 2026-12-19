"""Shared timing for actors, prop keyframes and grip checks."""
from math import sin,cos,radians,pi
from .direction import need,ease

def world(a,v):
    x,y,z=v
    h=radians(a.get('yaw',0))
    return [b+a['scale']*d for b,d in zip(a['at'],(x*cos(h)-y*sin(h),x*sin(h)+y*cos(h),z))]

def mix(a,b,w):
    return tuple(x+(y-x)*w for x,y in zip(a,b))

def plan(scene,fps,checks):
    ids=scene.get('pass_fruit')
    if ids is None:return
    cast=scene['cast']
    need(isinstance(ids,list) and len(ids)==2 and all(isinstance(k,str) and k in cast for k in ids),'Specify seller and sweeper')
    seller,worker=[cast[k] for k in ids]
    need(seller.get('chore')=='sort' and worker.get('chore')=='sweep','Expected sort then sweep')
    start=seller.get('start_at',0)
    need(worker.get('start_at',0)<=start+.3,'Sweeper starts too late')
    release=round((start+1.29)*fps)
    catch=release+round(.56*fps)
    need(catch+round(.55*fps)<scene['beats'][-1]['last'],'Allow time to catch and settle')
    a=world(seller,throw_hand(1.29))
    b=world(worker,catch_hand(0))
    import math
    need(.42<=math.dist(a,b)<=2.8,'Reposition the pair for a short toss')
    shared=dict(release=release/fps,catch=catch/fps,from_point=a,to_point=b)
    seller['exchange']=dict(shared,sender=True,receiver={k:worker[k] for k in ('at','scale','yaw') if k in worker})
    worker['exchange']=dict(shared,sender=False)
    scene['beats'][0]['environment']['pass_fruit']=dict(pair=ids,release=release,catch=catch)
    checks.update([release,(release+catch)//2,catch,catch+round(.4*fps)])

def throw_hand(t):
    from .village import sorting
    if t<.6:return sorting(t)[1]
    a=mix(sorting(.6)[1],(.135,-.395,.92),ease((t-.6)/.4))
    b=mix(a,(-.244,-.405,1.275),ease((t-1)/.29))
    return mix(b,(.31,-.235,.804),ease((t-1.29)/.64))

def catch_hand(dt):
    load=sin(pi*min(1,max(0,dt/.26)))**2
    return mix((.365,-.37,1.16-.167*load),(.23,-.32,.945),ease((dt-.22)/.53))

def clock(a,t):
    u=max(0,t-a.get('start_at',0))
    if a.get('exchange'):
        if a['chore']=='sweep':
            return min(.86,u)+.08*sin(3.42*u)*ease(u/.94)
        return u
    return u+.034*sin(4.7*u)+.043*sin(2.17*u)

def fruit_world(a,t):
    d=a['exchange']
    elapsed=t-d['release']
    duration=d['catch']-d['release']
    if elapsed<=0:
        u=max(0,elapsed+1.29)
        return world(a,(.31,-.417,.858) if u<.42 else throw_hand(u))
    if elapsed>=duration:return world(d['receiver'],catch_hand(elapsed-duration))
    x,y,z=mix(d['from_point'],d['to_point'],elapsed/duration)
    return (x,y,z+4.905*elapsed*(duration-elapsed))

def interact(p,a,t):
    from mathutils import Vector
    d=a['exchange']
    dt=t-d['release']
    after=t-d['catch']
    see=ease((dt+.91)/.44)-ease((after-.48)/.63)
    sign=-1 if d['sender'] else 1
    x,y,z=p['head_rot']
    p['head_rot']=mix((x,y,z),(-.085*sin(pi*min(1,max(0,dt/(d['catch']-d['release']))))+.08*sin(8*after)*ease(after/.2),
                     sign*.074,sign*.48),see)
    if d['sender']:
        p['hand_r_world']=Vector(world(a,throw_hand(max(0,dt+1.29))))
        p['hip_rot']=(.052+.156*ease((dt+.5)/.18)*(1-ease((dt+.29)/.29)),.051*see,-.22*see)
    else:
        w=ease((dt+.28)/.61)
        p['hand_r_world']=Vector(mix(p['hand_r_world'],world(a,catch_hand(after)),w))
        p['hip_rot']=(.12-.09*see,-.072*see,.195*see)
        p['hip_offset']=(.06*see,0,-.062*sin(pi*min(1,max(0,after/.29)))**2)

