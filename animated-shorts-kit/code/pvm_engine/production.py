"""Reusable defaults for new flow projects, independent of archive shot IDs."""
import math
from .accessory_motion import arcs


def configure(doc):
    if doc.get('studio_profile','v18') not in ('v18','v25'):
        raise ValueError('studio_profile must be v18 or v25')
    if doc.get('studio_profile')!='v25':return
    if any('antigravity' not in s for s in doc['scenes']):
        doc.setdefault('director',True)
    if any('antigravity' in s for s in doc['scenes']):
        doc.setdefault('study_polish',True)
        doc.setdefault('study_daylight',True)
        doc.setdefault('study_golden',doc['study_daylight'] and doc['study_polish'])


def detachable(a):
    default={'worker':'hard_hat','traveler':'cap_striped'}
    return (a['role'] in default and a.get('hat',default[a['role']]) in
            ('hard_hat','brodie','cap_striped','pith_vn') and a.get('hat_bounce',True))


def schedule(scene,checks,fps,length):
    scene['studio_profile']='v25'
    scene.setdefault('warm_day',scene['light']=='day_crisp' and scene['world']!='workshop')
    switches=[scene['warm_day']]+[a.get('hat_bounce',True) for a in scene['cast'].values()]
    if any(type(x)!=bool for x in switches):raise ValueError('Expected boolean warm_day / hat_bounce')
    events=scene['accessory_cues']=[]
    for beat in scene['beats']:
        if 'zoom' in beat and not beat.get('camera') and scene.get('director'):
            beat['zoom']=soft_zoom(beat['zoom'],fps)
        if not beat.get('contacts'):continue
        hit=max(beat['contacts'],key=lambda x:x['speed'])
        f=beat['first']+hit['frame']
        checks.add(f)
        for key in beat.get('react',[]):
            if not detachable(scene['cast'][key]) or hit['speed']<3:continue
            events.append(dict(actor=key,prop=hit['prop'],frame=f,speed=hit['speed']))
            # Preview the recoil and the likely return, refined in Blender.
            flight=arcs(hit['speed'],1,fps)[0][0]
            checks.update(min(length-1,f+x) for x in (flight//2,flight))


def secondary(sc,scene,chars,props):
    from .accessory_motion import bake
    previous=sc.frame_current
    results=[]
    busy={}
    try:
        for cue in scene['accessory_cues']:
            k,f=cue['actor'],cue['frame']
            hat=chars[k].get('helmet')
            source=props[cue['prop']]
            sc.frame_set(f)
            record=dict(cue)
            results.append(record)
            if hat is None or hat.parent is None:
                record['skip']='missing pivot'
                continue
            distance=(hat.matrix_world.translation-source.matrix_world.translation).xy.length
            if distance>3 or busy.get(k,-1)>=f:
                record['skip']='distant or still settling'
                continue
            result=bake(sc,source,hat,f,scene['frames']-1,0,hit=(f,cue['speed']))
            if result:
                busy[k]=result['settled']
                record.update(result)
            else:record['skip']='insufficient time to settle'
    finally:sc.frame_set(previous)
    return results


def nearby(scene,chars,props,f,ranges):
    # Conservative broad phase, with one extra frame either side for subframes.
    for key,obj in props.items():
        for actor,ch in chars.items():
            delta=obj.matrix_world.translation-ch['head_mesh'].matrix_world.translation
            if delta.length < 2*scene['props'][key]['radius']+.85*scene['cast'][actor]['scale']:
                ranges.setdefault((key,actor),[max(0,f-1),f])[1]=f+1


def clearance(sc,chars,props,ranges):
    from .prop_clearance import check_clearance
    out=[]
    for (key,k),(start,end) in ranges.items():
        hat=chars[k].get('helmet')
        obstacles=[chars[k]['head_mesh']]
        if hat is not None:
            obstacles.extend(o for o in [hat,*hat.children_recursive] if o.type=='MESH')
        result=check_clearance(sc,props[key],obstacles,start,min(end,sc.frame_end))
        out.append(dict(prop=key,actor=k,**result))
    return out


def soft_zoom(values,fps):
    """Zero-lag smoothing in log magnification with fixed framing at both ends."""
    z=[math.log(x) for x in values]
    for _ in range(max(1,round(6*(fps/30)**2))):
        z=[z[0]]+[(a+2*b+c)/4 for a,b,c in zip(z,z[1:],z[2:])]+[z[-1]]
    return [math.exp(v) for v in z]
