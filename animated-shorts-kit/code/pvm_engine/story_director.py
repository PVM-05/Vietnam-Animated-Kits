"""Vietnamese beat parser and shot planner. Explicit shot instructions take precedence."""
import math
import re

# stride, lift, period, lateral sway, delay of arm motion (radians)
GAITS={"boss":(.17,.102,1.02,.017,.29),"worker":(.21,.135,.90,.024,.22),
       "doctor":(.155,.11,.80,.014,.33),"traveler":(.20,.157,.82,.028,.19)}
NAMES={"boss":"ông chủ","worker":"người thợ","doctor":"bác sĩ","traveler":"du khách",
       "ball":"quả bóng","lantern":"đèn","barrel":"thùng phuy","crate":"thùng gỗ","wheel":"bánh xe"}
# rule order resolves multiple verbs in a single line
RULES=[
 ("reaction",r"giật mình|hoảng|sững|sợ hãi|hốt hoảng","recoil","surprised"),
 ("reveal",r"hóa ra|thì ra|lộ ra|xuất hiện|toàn cảnh","idle","one_brow_up"),
 ("impact",r"va vào|đập|rơi|vỡ|đâm vào","brace","stunned"),
 ("jump",r"nhảy|bật lên","jump","determined"),
 ("run",r"chạy|lao tới","run","determined"),
 ("carry",r"ôm|bưng|mang theo|nhấc","carry","strain_grit"),
 ("walk",r"đi tới|bước|tiến lại|đi bộ","walk","neutral"),
 ("inspect",r"cúi|soi|nhìn kỹ|kiểm tra","bend","skeptical"),
 ("detail",r"lăn|trượt|chiếc|cơ chế|quay tròn","idle","one_brow_up"),
 ("search",r"nhìn|tìm|ngó","idle","worried")]
SHOTS=dict(reaction="reaction",reveal="reveal",impact="insert",jump="wide",run="track",
           carry="track",walk="track",inspect="insert",detail="insert",search="face",establish="wide")

def mentions(line,items):
    found=[]
    for key,v in items.items():
        words=[key.replace('_',' '),v.get("name",""),NAMES.get(v.get("role",v.get("kind")),""),*v.get("aliases",[])]
        for w in words:
            if w and (hit:=re.search(r"(?<!\w)"+re.escape(w.lower())+r"(?!\w)",line)):
                found.append((hit.start(),-len(w),key))
    return list(dict.fromkeys(x[-1] for x in sorted(found)))

def plan_story(doc):
    fps=doc["fps"]
    audio=doc.setdefault("audio",{})
    audio.setdefault("grade","illustrated")
    for scene in doc["scenes"]:
        if not scene.get("director",doc.get("director",False)):continue
        scene["director"]=True
        cast=scene.get("cast",{})
        for key,person in cast.items():
            if person["role"] not in GAITS:raise ValueError("Unknown actor role "+key)
        props=scene.get("props",{})
        if "beats" not in scene:
            lines=scene.get("narration",[])
            if isinstance(lines,str):lines=re.split(r"(?<=[.!?…])\s+",lines.strip())
            scene["beats"]=[{"line":x} for x in lines if x.strip()]
        last_actor=next((k for k,v in cast.items() if not v.get("background")),None)
        last_item=next(iter(props),None) if len(props)==1 else None
        for i,b in enumerate(scene["beats"]):
            line=b.get("line","").lower().replace("[[","").replace("]]","")
            who=mentions(line,cast)
            what=mentions(line,props)
            previous=scene["beats"][i-1].get("transfer") if i else None
            # A catch establishes the next subject unless the script directs us elsewhere.
            if previous and not who and "subject" not in b:
                b["subject"]=previous["to"]
                if not what:b.setdefault("object",previous["prop"])
            actor=b.get("subject",next(iter(who),last_actor))
            item=b.get("object",next(iter(what),last_item))
            if actor and actor not in cast:raise ValueError("Unknown story subject "+actor)
            if item and item not in props:raise ValueError("Unknown story object "+item)
            last_actor,last_item=b.get("transfer",{}).get("to",actor),item
            intent,pose,emotion=next(((k,p,e) for k,pat,p,e in RULES if re.search(r"\b(?:"+pat+r")\b",line)),
                                    ("establish","idle","neutral"))
            focus=item if item and intent in ("inspect","detail","impact") else (
                "all" if intent in ("establish","reveal","jump") else actor or item or "all")
            b.setdefault("seconds",round(max(1.35,len(line.split())/3.45+.36),2))
            b.setdefault("focus",focus)
            if focus=="all" and not b.get("camera") and b["focus"]=="all":
                b.setdefault("follow",True)
            b.setdefault("shot",SHOTS[intent] if focus!="all" or intent=="reveal" else "wide")
            actions=b.setdefault("actions",{})
            if actor:
                act=actions.setdefault(actor,{})
                act.setdefault("pose",pose)
                act.setdefault("emotion",emotion)
                act.setdefault("look",item or actor)
                if intent=="carry" and item and item not in b.get("move",{}) and act["pose"]=="carry":
                    act.setdefault("hold",item)
                if intent=="reaction":
                    for j,other in enumerate(k for k in cast if k!=actor):
                        actions.setdefault(other,dict(pose="recoil",look=actor,emotion="shock",
                                                delay=round(fps*(.15+.09*j))))
            if intent=="reaction" and "tiếng nổ" in line:
                b.setdefault("sounds",[]).append(dict(sfx="synth:crack",at=b.get("hit",.5),db=-15))
            for k,person in cast.items():
                act=actions.setdefault(k,{})
                if person.get("chore"):
                    act.setdefault("pose","idle")
                    act.setdefault("look",k)
                elif person.get("background") and k not in who and k!=actor:
                    act.setdefault("pose","bend" if i%2==0 else "brace")
                    act.setdefault("look",person.get("task",item or k))
                stride,lift,period,_,_=GAITS[person["role"]]
                if act.get("pose") in ("walk","run"):
                    run=act["pose"]=="run"
                    act.setdefault("period",period*(.7 if run else 1))
                    act.setdefault("stride",stride*(1.22 if run else 1))
                    act.setdefault("lift",lift*(1.24 if run else 1))
                    n=round(float(b["seconds"])*fps)
                    steps=max(1,round(n*2/(fps*act["period"])))
                    for step in range(1,steps+1):
                        b.setdefault("sounds",[]).append(dict(sfx="synth:step",at=.15+.7*step/steps,db=-24))
            if intent=="impact":
                if "fx" not in b:b["_auto_fx"]=True
                b.setdefault("impact",True)
                b.setdefault("fx",[dict(kind="splash" if "nước" in line else "dust",at=b["focus"],at_pct=b.get("hit",.5))])
            if intent=="jump":b.setdefault("sounds",[]).append(dict(sfx="synth:thud",at=.84,db=-21))
            if "mưa" in line and "fx" not in b:
                b["fx"]=[dict(kind="rain",at="all")]
                b.setdefault("sounds",[]).append(dict(sfx="synth:rain",db=-28))
            b["direction"]=dict(intent=intent,actor=actor,object=item,focus=b["focus"],
                shot=b["shot"],explicit_camera=bool(b.get("camera")),mentioned=who+what,
                review=(not who and not b.get("subject") and len(cast)>1) or (not what and not b.get("object") and len(props)>1))
            if i and "whip" not in b:
                b["whip"]=min(round(fps*(.34 if intent in ("reaction","impact") else .36)),
                              round(float(scene["beats"][i-1]["seconds"])*fps)-2)

def direct_lens(b,points,lens,aspect,cast):
    if b.get("camera") or "direction" not in b:return lens
    focus=b["focus"]
    shot=b["shot"]
    target=lens["target"][:]
    if focus in cast and shot in ("face","reaction"):
        target[2]-=.08
    if focus=="all":
        target[2]=.77
    if focus not in cast and focus!="all":
        target[2]=max(.16,target[2]-.075)
    delta=[a-c for a,c in zip(lens["pos"],lens["target"])]
    side=1 if target[0]<=points["all"][0] else -1
    if shot=="track" and focus in cast:
        action=b["actions"].get(focus,{})
        yaw=math.radians(action.get("yaw",cast[focus].get("yaw",0)))
        side=1 if yaw>=0 else -1
        radius=math.hypot(delta[0],delta[1])
        angle=yaw*.45-side*math.radians(17)
        delta[0],delta[1]=radius*math.sin(angle),-radius*math.cos(angle)
        target[2]=cast[focus]["at"][2]+.92*cast[focus]["scale"]
    # Arc around the anchor while adjusting size. Retreat on a reveal.
    turn={"reaction":14,"insert":17,"face":16,"track":32,"reveal":22,"wide":19}.get(shot,9)
    start,finish={"reaction":(1.16,.84),"insert":(1.29,1.025),"face":(1.24,.99),
                  "reveal":(.91,1.23),"wide":(1.12,.98),"track":(1.17,.855)}.get(shot,(1,.95))
    if shot=='track' and focus in cast and action.get('glance'):
        # Limit angular speed for short beats, and leave room for the gaze cue.
        turn=min(32,max(12,8.1*float(b["seconds"])))
        start,finish=1.135,.945
    if focus=="all":
        depth=max(p[1] for p in points.values())-min(p[1] for p in points.values())
        start+=.09*depth
        finish+=.09*depth
    def orbit(t,scale):
        a=math.radians(turn*side*t)
        x,y,z=delta
        return [target[0]+(x*math.cos(a)-y*math.sin(a))*scale,
                target[1]+(x*math.sin(a)+y*math.cos(a))*scale,target[2]+z*scale]
    lens.update(pos=orbit(-.5,start),drift_pos=orbit(.5,finish),target=target,drift_target=target[:])
    return lens

def match_cuts(doc):
    for left,right in zip(doc["scenes"],doc["scenes"][1:]):
        if not left.get("match"):continue
        a,b=left["beats"][-1],right["beats"][0]
        if a["focus"]=="all" or b["focus"]=="all" or not a["follow"] or not b["follow"]:
            raise ValueError("Match requires a tracked subject on both sides")
        if b.get("camera"):raise ValueError("Match conflicts with explicit incoming camera")
        old,new=a["lens"],b["lens"]
        def size(scene,beat):
            k=beat["focus"]
            if k in scene["props"]:return scene["props"][k]["radius"]
            return .33*scene["cast"][k]["scale"]
        scale=size(right,b)/size(left,a)
        new["pos"]=[p+(x-y)*scale for p,x,y in zip(new["target"],old["drift_pos"],old["drift_target"])]
        new["fov_deg"]=old["fov_deg"]

