"""World-space contact events and camera envelopes shared by directed shots."""
import math
from .antigravity import BY_NAME, lens_factor
from .direction import need,vector,ease

def flight(start,radius,cfg,n,fps):
    """Metres, seconds. Resolve time of impact within each sample interval."""
    x,y,z=vector(start)
    vx,vy,vz=vector(cfg['velocity'])
    need(all(type(cfg[k]) in (int,float) for k in ('floor','bounce','friction') if k in cfg),'Contact parameters must be numeric')
    need(max(abs(vx),abs(vy),abs(vz))<=1000,'Velocity outside supported range')
    floor=float(cfg.get('floor',0))+radius
    e=float(cfg.get('bounce',.52))
    drag=float(cfg.get('friction',2.8))
    need(0<=e<=1 and 0<=drag<=100 and z>=floor and math.isfinite(floor),'Invalid contact parameters')
    path=[[x,y,z]]
    hits=[]
    g=9.81
    for i in range(1,n):
        dt=1/fps
        while dt>1e-9:
            if z==floor and vz==0:
                scale=math.exp(-drag*dt)
                step=(1-scale)/drag if drag else dt
                x+=vx*step
                y+=vy*step
                vx*=scale
                vy*=scale
                break
            t=(vz+math.sqrt(vz*vz+2*g*(z-floor)))/g
            h=min(dt,t)
            x+=vx*h
            y+=vy*h
            z=max(floor,z+vz*h-.5*g*h*h)
            vz-=g*h
            dt-=h
            if h==t:
                z=floor
                if -vz>.35:
                    hits.append(dict(frame=i,at=[x,y,floor-radius],speed=-vz))
                vz=-e*vz if -e*vz>.18 else 0
        path.append([x,y,z])
    return path,hits

def simulate(b,positions,props,cast,n,fps):
    events=[]
    for key,m in b.get('move',{}).items():
        need(key in props and 'samples' not in m,'Unknown prop or reserved samples')
        if 'velocity' in m:
            need(not props[key].get('grounded'),'Flight cannot be grounded')
            need(not {'to','arc'}.intersection(m),'Velocity conflicts with keyed path')
            path,hits=flight(positions[key],props[key]['radius'],m,n,fps)
            m.update(samples=path,to=path[-1])
            events.extend(dict(prop=key,**hit) for hit in hits)
        positions[key]=vector(m['to'])
    if not events:
        need(not b.get('react'),'No contact to react to')
        return
    b['contacts']=sorted(events,key=lambda x:x['frame'])
    primary=max(events,key=lambda x:x['speed'])
    f=primary['frame']
    b.update(impact=True,hit=f/(n-1))
    if b.pop('_auto_fx',False):b.pop('fx',None)
    b.setdefault('fx',[dict(kind='dust',at=primary['prop'],at_pct=b['hit'],contact=primary['at'])])
    for j,key in enumerate(b.get('react',[])):
        delay=f+round(fps*(.07+.09*j))
        need(key in cast and delay<n-1,'Unknown reactor or insufficient reaction time')
        b['actions'][key]=dict(pose='recoil',emotion='surprised',look=primary['prop'],delay=delay)
    if 'direction' in b:b['direction']['contact']=primary

def envelope(b,n,fps):
    intent=b.get('direction',{}).get('intent')
    key=b.get('camera_profile')
    if b.get('camera'):
        need(not key,'Choose explicit camera or profile')
        return
    if key is None:
        key='5b' if b.get('contacts') else dict(impact='5b',reaction='5c',inspect='4c',
            reveal='6a',detail='4b',walk='2a',run='1a',jump='5a',search='3').get(intent)
    if key is None:return
    need(key in BY_NAME,'Unknown camera profile')
    p=BY_NAME[key]
    accent=round((n-1)*b.get('hit',(p.accent-p.start)/(p.end-p.start)))
    ramp=max(1,min(round(.22*fps),n//3))
    # Feather both ends to avoid a focal-length jump at a whip or cut.
    b['zoom']=[1+(lens_factor(p,p.accent+(i-accent)*30/fps)/p.framing-1)*
               ease(min(i,n-1-i)/ramp) for i in range(n)]
    b['camera_profile']=key
    b['accent']=accent

