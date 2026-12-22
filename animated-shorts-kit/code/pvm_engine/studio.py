"""V16: reusable episode assets, event timing and staging, independent of Blender."""
import math
from copy import deepcopy
from .direction import ident,need,ease,vector

def expand(doc):
    library=doc.pop('library',{})
    need(isinstance(library,dict) and set(library)<={'sets','cast','props'},'Expected sets, cast, props library')
    for section,entries in library.items():
        need(isinstance(entries,dict),'Invalid library section')
        for key,spec in entries.items():
            ident(key)
            need(isinstance(spec,dict) and 'use' not in spec,'Use flat library templates')
            if section=='sets':
                need(set(spec)<={'world','light','seed','rack_focus','backdrop','dressing','framing'},'Invalid set defaults')
    def resolve(group,item):
        need(isinstance(item,dict),'Expected an object')
        if 'use' not in item:return item
        name=item.pop('use')
        need(isinstance(name,str) and name in library.get(group,{}),f'Unknown {group} template {name}')
        return {**deepcopy(library[group][name]),**item}
    for i,entry in enumerate(doc['scenes']):
        s=doc['scenes'][i]=resolve('sets',entry)
        if 'antigravity' in s:continue
        for group in ('cast','props'):
            for key,v in s.get(group,{}).items():s[group][key]=resolve(group,v)
        for actor,role in doc.get('cast_swap',{}).items():
            if actor in s.get('cast',{}):
                s['cast'][actor]['role']=role
        need(s.get('framing','default') in ('default','group'),'Invalid framing')
        for b in s.get('beats',[]):
            need(not set(b).intersection({'event','group_lens','contacts'}),'Reserved engine fields')
            if 'transfer' not in b:continue
            p=b['transfer']
            need(isinstance(p,dict) and {'from','to','prop'}<=p.keys() and
                 set(p)<={'from','to','prop','release','flight'},'Invalid transfer fields')
            need(all(isinstance(v,str) for v in [p['from'],p['to'],p['prop']]),'Expected transfer IDs')
            need(s.get('director',doc.get('director')) and p['from']!=p['to'],'Transfer requires two directed actors')
            b.setdefault('seconds',1.8)
            b.setdefault('shot','wide')
            b.setdefault('focus','all')
            b.setdefault('object',p['prop'])
            b.setdefault('subject',p['from'])
            for key in (p['from'],p['to']):
                act=b.setdefault('actions',{}).setdefault(key,{})
                act.setdefault('pose','idle')
                act.setdefault('look',p['prop'])
    need(all(any(actor in s.get('cast',{}) for s in doc['scenes']) for actor in doc.get('cast_swap',{})),'Unknown replacement actor')
    if 'color' in doc:
        grade=doc.pop('color')
        audio=doc.setdefault('audio',{})
        need(grade==audio.get('grade',grade),'Conflicting color and audio.grade')
        audio['grade']=grade
    if 'grade' in doc.get('audio',{}):
        from .audio_engine import grade_filters
        grade_filters(doc['audio']['grade'])

def transfer(b,cast,props,positions,n,fps):
    p=b['transfer']
    src,dst,key=p['from'],p['to'],p['prop']
    need(src in cast and dst in cast and key in props,'Unknown transfer participant')
    prop=props[key]
    need(not prop.get('grounded') and not prop.get('roll') and prop['radius']<=.23,'Use a small unpinned prop')
    need(key not in b.get('move',{}) and not b.get('impact') and not b.get('react'),'Transfer conflicts with motion or impact')
    for who in (src,dst):
        a=b['actions'][who]
        need(not cast[who].get('chore') and a['pose']=='idle' and not a.get('hold') and not a.get('delay'),
             'Transfer requires stationary actors with free hands')
    release=p.get('release',.36)
    flight=p.get('flight',.54)
    need(type(release) in (int,float) and 0<release<1 and type(flight) in (int,float) and .28<=flight<=.92,
         'Release is a fraction, flight is 0.28–0.92 seconds')
    first=round(release*(n-1))
    catch=first+round(flight*fps)
    need(first>=round(.29*fps) and n-1-catch>=round(.23*fps),'Allow time for lift and catch')
    def socket(who,height):
        a=cast[who]
        x,y,z=positions[who]
        yaw=math.radians(b['actions'][who].get('yaw',a.get('yaw',0)))
        scale=a['scale']
        reach=.39*scale+(.108*scale if height>1 else 0)
        return [x+reach*math.sin(yaw),y-reach*math.cos(yaw),z+scale*height]
    start=positions[key]
    a,c,end=socket(src,1.09),socket(dst,1.03),socket(dst,.86)
    need(math.dist(start,socket(src,.86))<=.48*cast[src]['scale'],'Place prop within reach or lift it in a previous beat')
    need(.52<=math.dist(a,c)<=3.2,'Move actors within passing range')
    def mix(x,y,w):return [u+(v-u)*w for u,v in zip(x,y)]
    path=[]
    for f in range(n):
        if f<first:
            u=f/first
            xyz=mix(start,a,ease((u-.27)/.73))
            xyz[2]-=.044*math.sin(math.pi*min(1,u/.52))**2
        elif f<=catch:
            u=(f-first)/(catch-first)
            xyz=mix(a,c,u)
            xyz[2]+=4.905*u*(1-u)*((catch-first)/fps)**2
        else:
            u=min(1,(f-catch)/(.36*fps))
            xyz=mix(c,end,ease(u))
            xyz[2]-=.048*math.sin(math.pi*u)**2
        path.append(xyz)
    need(min(x[2] for x in path)>=prop['radius'],'Transfer intersects ground')
    positions[key]=path[-1]
    b.setdefault('move',{})[key]=dict(samples=path,to=path[-1])
    b['event']=dict(kind='transfer',actor=src,receiver=dst,prop=key,release=first,catch=catch)
    b['direction'].update(intent='transfer',actor=src,object=key,review=False)

def group_lens(b,scene,positions,final,aspect):
    # Use world-space bounds, including the peak of a thrown object.
    ids=[k for k,a in scene['cast'].items() if not a.get('background')]+list(scene['props'])
    if b.get('event'):
        ids=list(dict.fromkeys([*ids,b['event']['actor'],b['event']['receiver']]))
    if not ids:return
    bounds=[]
    for k in ids:
        x,y,z=positions[k]
        if k in scene['cast']:
            r=scene['cast'][k]['scale']
            action=b['actions'].get(k,{})
            lift=action.get('height',.43) if action.get('pose')=='jump' else 0
            for x,y,z in (positions[k],final[k]):
                bounds.extend([(x-.43*r,y,z),(x+.43*r,y,z+1.97*r+lift)])
        else:
            r=scene['props'][k]['radius']
            motion=b.get('move',{}).get(k,{})
            for u,v,w in [positions[k],final[k],*motion.get('samples',[])]:
                bounds.extend([(u-r,v,w-r),(u+r,v,w+r+motion.get('arc',0))])
    lo=[min(v) for v in zip(*bounds)]
    hi=[max(v) for v in zip(*bounds)]
    center=[(x+y)*.5 for x,y in zip(lo,hi)]
    lens=b['lens']
    fit=max(1.4,hi[2]-lo[2],(hi[0]-lo[0])/aspect)
    distance=fit*.56/math.tan(math.radians(lens['fov_deg']/2))+(hi[1]-lo[1])*.5
    def pose(t):
        return [center[0]+t*.048*distance,center[1]-distance*(1.06-.042*t),center[2]+.046*distance]
    lens.update(pos=pose(-1),drift_pos=pose(1),target=center,drift_target=center[:])
    b.update(group_lens=ids,follow=False)

def rundown(plan):
    events=[]
    for s in plan['scenes']:
        for b in s.get('beats',[]):
            start=s['start']+b['first']
            def add(frame,kind,**props):events.append(dict(frame=start+frame,scene=s['id'],kind=kind,**props))
            add(0,'shot',focus=b.get('focus'),shot=b.get('shot','archive'))
            if 'event' in b:
                e=b['event']
                for k,who in [('release','actor'),('catch','receiver')]:add(e[k],k,actor=e[who],prop=e['prop'])
            for hit in b.get('contacts',[]):add(hit['frame'],'contact',prop=hit['prop'],point=hit['at'])
            for name,act in b.get('actions',{}).items():
                if act.get('delay'):add(act['delay'],'reaction',actor=name)
            for effect in b.get('fx',[]):add(round((b['frames']-1)*effect.get('at_pct',.5)),'effect',effect=effect['kind'])
    return sorted(events,key=lambda e:e['frame'])


def carry_forward(b,owners):
    for item,owner in list(owners.items()):
        transfer=b.get('transfer',{})
        if transfer.get('prop')==item:
            need(transfer['from']==owner,'Sender must be current holder')
            del owners[item]
        elif item in b.get('move',{}):
            del owners[item]
        else:
            act=b['actions'].setdefault(owner,{})
            need(act.setdefault('hold',item)==item,'Hands already occupied')

def perform_transfer(p,b,k,f,fps,paths,yaw,scene):
    from mathutils import Vector
    e=b['event']
    if k not in (e['actor'],e['receiver']):return
    give=k==e['actor']
    edge=b['first']+e['release' if give else 'catch']
    dt=(f-edge)/fps
    weight=1-ease(dt/.27) if give else ease((dt+.33)/.33)
    if not weight:return
    prop=e['prop']
    pos=paths[prop][min(f,edge) if give else max(f,edge)]
    c,s=math.cos(yaw),math.sin(yaw)
    for side,sign in [('l',-1),('r',1)]:
        neutral=paths[k][f]+Vector((sign*.29*c+.12*s,sign*.29*s-.12*c,.74))*scene['cast'][k]['scale']
        lock=pos+Vector((c,s,0))*(sign*scene['props'][prop]['radius'])
        p['hand_'+side+'_world']=neutral.lerp(lock,weight)
