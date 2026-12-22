"""V18 episode compiler. Time is in integer frames, ranges include both endpoints."""
import math
import ast
from functools import lru_cache
from pathlib import Path

@lru_cache(maxsize=1)
def emotions():
    # Read keys without importing Blender's bpy in the planning process.
    tree=ast.parse(Path(__file__).with_name("cast_rig.py").read_text(encoding="utf-8-sig"))
    table=next(n.value for n in tree.body if isinstance(n,ast.AnnAssign)
               and getattr(n.target,"id",None)=="EMOTION_PRESETS")
    return {ast.literal_eval(k) for k in table.keys}

import re
from copy import deepcopy

SETS = ("harbor", "workshop", "forest")
LIGHTS = ("golden_sunset","day_crisp","dawn_mist","night_moon_clean","night_lantern_drama","interior_warm")
POSES = ("run","jump","idle","walk","kneel","bend","brace","carry","sit","recoil")
# vertical span (m), elevation, azimuth. Lens distance also accounts for aspect ratio.
LENSES = {"wide":(4.7,12,-15), "track":(3.5,5,16), "face":(1.95,2,0),
          "insert":(1.6,17,-12), "low":(2.7,-6,22),"overhead":(4.8,64,0),
          "reaction":(2.2,6,-15),"reveal":(5.3,17,19)}
DEFAULTS = {"walk":("track","neutral"),"kneel":("low","determined"),
            "recoil":("reaction","surprised"),"brace":("low","determined"),
            "bend":("insert","skeptical"),"carry":("track","determined")}
def need(ok,msg):
    if not ok:
        raise ValueError(msg)

def ident(s):
    need(isinstance(s,str) and re.fullmatch('[A-Za-z0-9][A-Za-z0-9_-]{0,75}',s),f"Invalid ID {s!r}")
    return s

def vector(v):
    need(isinstance(v,(list,tuple)) and len(v)==3 and all(math.isfinite(float(x)) for x in v),f"Expected XYZ, got {v}")
    return list(map(float,v))

def ease(u):
    u=max(0,min(u,1))
    return u**3*(10+u*(-15+6*u))

def caption_groups(line, explicit):
    if explicit:
        groups = [s.strip() for s in explicit.split('|') if s.strip()]
        normalize = lambda value: re.findall(r"[^\W_]+", value.casefold())
        need(groups and normalize(' '.join(groups)) == normalize(line),
             "Explicit caption must preserve the narrated words in order")
        return groups
    words=re.findall(r'\[\[.*?\]\][.,!?…]*|\S+',line)
    return [' '.join(words[i:i+2]) for i in range(0,len(words),2)]

def camera(beat,points,aspect):
    kind=beat["shot"]
    span,elev,angle=LENSES[kind]
    focus=beat["focus"]
    center=list(points[focus])
    if focus=="all":
        center[2]=1.
        span=max(span,(max(p[0] for p in points.values())-min(p[0] for p in points.values())+1.55)/aspect)
    elif beat["actor_focus"] and kind not in ("face","reaction"):
        center[2]-=.52
    cfg=beat.get("camera",{})
    target=vector(cfg.get("target",center))
    fov=float(cfg.get("fov",39))
    need(12<=fov<=100,"FOV must be 12..100 degrees")
    angle=math.radians(cfg.get("azimuth",angle))
    elev=math.radians(cfg.get("elevation",elev))
    need(float(cfg.get("span",span))>0,"Invalid camera span")
    depth=float(cfg.get("span",span))/(2*math.tan(math.radians(fov)/2))
    d=[depth*math.sin(angle)*math.cos(elev),-depth*math.cos(angle)*math.cos(elev),depth*math.sin(elev)]
    pos=vector(cfg.get("pos",[a+b for a,b in zip(target,d)]))
    push=float(cfg.get("push",.06))
    end=vector(cfg.get("end_pos",[a+push*(b-a) for a,b in zip(pos,target)]))
    finish=vector(cfg.get("end_target",target))
    need(min(math.dist(pos,target),math.dist(end,finish))>.15,'Camera intersects its target')
    return dict(pos=pos,target=target,drift_pos=end,drift_target=finish,fov_deg=fov,
                roll_deg=float(cfg.get("roll",0)),whip_frames=beat["whip"])

def compile_episode(source):
    doc=deepcopy(source)
    fps=doc.setdefault("fps",30)
    size=doc.setdefault("resolution",[1080,1920])
    need(isinstance(fps,int) and 12<=fps<=60,"Invalid frame rate")
    need(len(size)==2 and all(isinstance(x,int) and x>=128 and x%2==0 for x in size),"Invalid resolution")
    need(doc.get("scenes") and doc.get("title"),"Missing title or scenes")
    if doc.get('renderer')=='tabletop':
        from .exhibit import compile_exhibit
        return compile_exhibit(doc)
    from . import studio,contact_scan
    from . import production
    production.configure(doc)
    studio.expand(doc)
    from .antigravity import prepare_archives
    prepare_archives(doc)
    for archive in doc["scenes"]:
        if "antigravity" in archive:contact_scan.validate(archive)
    from .story_director import plan_story,direct_lens,match_cuts
    if doc.get("director") or any(s.get("director") for s in doc["scenes"]):
        plan_story(doc)
    aspect=size[0]/size[1]
    joins=doc["scenes"][:-1]
    budget=doc.setdefault("max_cuts",2)
    need(type(budget) is int and 0<=budget<=2,"Allowed hard cuts: 0..2")
    if len(joins)>=5:
        remaining=min(budget,math.ceil(len(joins)/10))-sum(s.get("transition")=="cut" for s in joins)
        candidates=[i for i,s in enumerate(joins) if "transition" not in s]
        for j in range(max(0,remaining)):
            if not candidates:break
            ideal=len(joins)*(1-(j+1)/(remaining+2))
            chosen=min(candidates,key=lambda i:(not joins[i]["beats"][-1].get("impact"),abs(i-ideal)))
            joins[chosen]["transition"]="cut"
            candidates.remove(chosen)
    seen=set()
    cursor=cuts=0
    caps,cues,warnings=[],[],[]
    for si,scene in enumerate(doc["scenes"]):
        sid=ident(scene["id"])
        need(sid not in seen,"Duplicate scene "+sid)
        seen.add(sid)
        need(("antigravity" in scene or scene["world"] in SETS) and scene.get("beats"),sid+": invalid world or empty beats")
        need(scene.setdefault("light","day_crisp") in LIGHTS,"Unknown lighting")
        tr=scene.setdefault("transition","dissolve") if si<len(doc["scenes"])-1 else 'end'
        need(tr in ('cut','dissolve') or (tr=='end' and si==len(doc['scenes'])-1),"Invalid transition")
        cuts+=tr=='cut'
        scene.update(start=cursor,transition=tr,pad=round(7*fps/30) if tr=='dissolve' else 0)
        if "antigravity" in scene:
            cursor+=scene["frames"]
            continue
        cast=scene.setdefault("cast",{})
        props=scene.setdefault("props",{})
        need(not (cast.keys() & props.keys()) and 'all' not in {**cast,**props},sid+": IDs collide")
        need(cast or props,"Empty stage")
        points={}
        for key,a in cast.items():
            ident(key)
            need("exchange" not in a,"Reserved actor data")
            need(a["role"] in ("boss","doctor","worker","traveler"),"Unknown actor role")
            a["at"]=vector(a["at"])
            need(.4<=a.setdefault("scale",.96)<=1.6,"Invalid actor scale")
            points[key]=a["at"][:]
            points[key][2]+=1.55*a["scale"]
        for key,p in props.items():
            ident(key)
            need(p["kind"] in ("ball","lantern","crate","barrel","wheel","asset","letter"),"Unknown prop")
            if p["kind"]=="asset":need(p.get("asset_id"),"Missing catalog asset")
            p["at"]=vector(p["at"])
            need(.02<p.setdefault("radius",.2)<5,"Invalid prop size")
            points[key]=p["at"][:]
        primary={k:v for k,v in points.items() if not cast.get(k,{}).get("background")}
        if "pass_fruit" in scene and not primary:primary=dict(points)
        need(primary,"No primary subject")
        points["all"]=[sum(p[i] for p in primary.values())/len(primary) for i in range(3)]
        from .staging import simulate,envelope
        positions={k:v["at"] for k,v in {**cast,**props}.items()}
        owners={}
        length=0
        checks=set()
        for i,b in enumerate(scene["beats"]):
            n=round(float(b["seconds"])*fps)
            need(n>=max(12,round(fps*.45)),f"{sid} beat {i}: too short")
            focus=b.setdefault("focus","all")
            need(focus in points,f"Unknown focus {focus}")
            actions=b.setdefault("actions",{})
            if b.get("react"):need(scene.get("director"),"Contact reactions need director")
            initial=dict(positions)
            studio.carry_forward(b,owners)
            simulate(b,positions,props,cast,n,fps)
            if 'transfer' in b:
                studio.transfer(b,cast,props,positions,n,fps)
                event=b['event']
                owners[event['prop']]=event['receiver']
                checks.update(length+v for v in (event['release'],event['catch'],(event['release']+event['catch'])//2))
            b.pop('_auto_fx',None)
            need(actions.keys()<=cast.keys(),f"{sid} unknown actor")
            for actor,action in actions.items():
                pose=action.setdefault("pose","idle")
                need(pose in POSES,"Unknown pose "+pose)
                need(action.get("look",focus) in points,"Unknown gaze target")
                need(action.get("hold") in (None,*props),"Unknown hand prop")
                need(action.get("period",.88)>.28 and action.get("stride",.2)>0,"Invalid walk")
                action.setdefault("emotion",DEFAULTS.get(pose,("wide","neutral"))[1])
                need(action["emotion"] in emotions(),f"{sid}: unknown emotion {action['emotion']}")
            held=[act["hold"] for act in actions.values() if act.get("hold")]
            need(len(set(held))==len(held),"Multiple actors holding one prop")
            for actor,spec in cast.items():
                act=actions.get(actor,{})
                yaw=math.radians(act.get('yaw',spec.get('yaw',0)))
                x,y,z=positions[actor]
                if act.get('pose') in ('walk','run'):
                    cycles=max(.5,round(n/(fps*act.get('period',.88))*2)/2)
                    d=4*act.get('stride',.20)*spec['scale']*cycles
                    from .performance import travel
                    turn=act.get("turn_deg",0)
                    need(abs(turn)<=120 and abs(turn)<=60*cycles,"Turn too sharp for the stride count")
                    dx,dy,yaw=travel(yaw,math.radians(turn),d,1)
                    x+=dx
                    y+=dy
                    positions[actor]=[x,y,z]
                if act.get('hold') and scene.get('director'):
                    r=spec['scale']
                    positions[act['hold']]=[x+.39*r*math.sin(yaw),y-.39*r*math.cos(yaw),z+.86*r]
            moves=b.setdefault('move',{})
            need(not set(held).intersection(moves),"Cannot move a held prop independently")
            need(moves.keys()<=props.keys(),"Unknown animated prop")
            for key,m in moves.items():
                m['to']=vector(m['to'])
                need(0<=m.get('arc',0)<=20,'Invalid arc')
            b.setdefault("shot",DEFAULTS.get(actions.get(focus,{}).get('pose'),('wide','neutral'))[0])
            need(b["shot"] in LENSES,"Invalid shot")
            whip=0 if i==0 else int(b.get("whip",round(.267*fps)))
            need(not i or 1<=whip<scene['beats'][i-1]['frames']-1,"Transition exceeds beat")
            b.update(first=length,frames=n,last=length+n-1,whip=whip,actor_focus=focus in cast)
            b['lens']=direct_lens(b,points,camera(b,{**primary,"all":points["all"]} if focus=="all" else points,aspect),aspect,cast)
            need(0<=b.get("hit",.5)<=1,"Invalid impact time")
            for act in actions.values():
                need(type(act.get("delay",0)) is int and 0<=act.get("delay",0)<n-1,"Invalid reaction delay")
                need(0<act.get("height",.43)<=2,"Invalid jump height")
                if "glance" in act:
                    glance=act["glance"]
                    need(scene.get("director") and act.get("pose")=="walk" and isinstance(glance,dict)
                         and 0<=glance.get("at",-1)<=1 and abs(glance.get("degrees",90))<=36,
                         "Glance requires directed walk, at 0..1 and degrees -36..36")
            if b.get("direction",{}).get("review"):warnings.append(f"{sid}/{i}: confirm inferred subject or prop")
            b['follow']=b.get('follow',focus!='all' and 'target' not in b.get('camera',{}))
            if focus=='all' and (scene.get('framing')=='group' or 'event' in b) and not (b.get('camera') or scene.get('match') or scene.get('override')):
                studio.group_lens(b,scene,initial,positions,aspect)
            checks.update([length,length+n//2,length+n-1])
            envelope(b,n,fps)
            if 'accent' in b:checks.add(length+b['accent'])
            if whip:checks.update([length-whip,length-whip//2])
            start=cursor+length
            for fx in b.get('fx',[]):
                need(fx['kind'] in ('dust','splash','smoke','spark','rain','water','pour'),"Invalid FX")
                need(fx['at'] in points and (fx['kind']!='pour' or fx.get('to') in points),"FX anchor missing")
                need(0<=fx.get('at_pct',.5)<=1,"Invalid FX timing")
                checks.add(length+round((n-1)*fx.get('at_pct',.5)))
            sounds=list(b.get('sounds',[]))
            if b.get("impact"):
                sounds.append({"sfx":"synth:thud","at":b.get("hit",.5)})
            if whip and b["shot"]!=scene["beats"][i-1]["shot"]:
                cues.append(dict(frame=start-whip,sfx='synth:swish',volume_db=-23))
            for s in sounds:
                need(0<=s.get("at",0)<=1 and s["sfx"],"Invalid audio cue")
                cues.append(dict(frame=start+round(s.get("at",0)*(n-1)),sfx=s["sfx"],volume_db=s.get("db",-14)))
            b["line"]=b.get("line","").strip()
            groups=caption_groups(b["line"],b.get("caption"))
            need(len(groups) <= n, f"{sid}/{i}: more captions than frames")
            if len(groups)*.16*fps>n:warnings.append(f"{sid}/{i}: captions too fast")
            weights=[len(g.split()) for g in groups]
            first=start
            for j,g in enumerate(groups):
                boundary=start+round(n*sum(weights[:j+1])/sum(weights))
                end=max(first+1,min(boundary,start+n-(len(groups)-j-1)))
                caps.append(dict(text=g,start=first/fps,end=end/fps))
                first=end
            length+=n
        if "backdrop" in scene:
            from .backdrop import schedule
            schedule(scene,fps,checks)
        from .village import plan_daily_life
        plan_daily_life(scene,fps,checks)
        if "pass_fruit" in scene:
            from .social import plan
            plan(scene,fps,checks)
        if "rack_focus" in scene:need(1<=scene["rack_focus"]<=32,"Expected aperture f/1..32")
        from .antigravity import DRESS
        for d in scene.get("dressing",[]):
            need(d["kind"] in DRESS,"Invalid dressing")
            d["at"]=vector(d["at"])
            if "fire" in d:
                f=d["fire"]
                need(d["kind"]=="cannon" and fps==30 and type(f)==int and 0<=f<length,"Invalid recoil event")
                checks.update([f,min(length-1,f+2)])
        if doc.get('studio_profile')=='v25':
            production.schedule(scene,checks,fps,length)
        scene.update(frames=length,checks=sorted(checks))
        contact_scan.validate(scene)
        cursor+=length
    need(cuts<=doc.get("max_cuts",2),"Hard-cut budget exceeded")
    doc.update(frames=cursor,caps=caps,cues=cues,warnings=warnings,version=18)
    match_cuts(doc)
    return doc
