"""Generic V18 scene runner inside Blender. Input is data only."""
import math, sys, json
from pathlib import Path
import bpy
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pvm_engine import (flow_sets,cast_rig as rig,reference_cast,reference_fx as fx,
                        camera_spline,light_cel,scratch_world,gates_check as qa)
from pvm_engine.direction import ease
from pvm_engine import performance
from pvm_engine import art_direction
from pvm_engine.story_director import GAITS

def finish_person(ch,spec):
    role=spec['role']
    skew,width={"worker":(-.017,1.065),"doctor":(.011,.968),
                "boss":(-.021,1.04),"traveler":(-.009,.942)}[role]
    head=ch["head_mesh"]
    for v in head.data.vertices:
        jaw=max(0,min(1,(.09-v.co.z)/.35))
        v.co.x=v.co.x*(1+(width-1)*jaw)+skew*jaw*jaw
    head.data.update()
    art_direction.tailor(ch,role)
    ch['fit_sole']=True
    for side in ("l","r"):
        for limb in ("leg_","arm_"):
            curve=ch["v9"].get(limb+side,{}).get("obj")
            if curve and curve.type=="CURVE":
                curve.data.bevel_depth=min(.0185,curve.data.bevel_depth)
                curve.data.resolution_u=18
                curve.data.bevel_resolution=4
                for spline in curve.data.splines:
                    for j,pt in enumerate(spline.points):
                        t=j/max(1,len(spline.points)-1)
                        pt.radius=1.04-.15*t+.05*math.sin(math.pi*t)
        if role in ("worker","traveler"):
            foot=ch["v12"]["shoe_"+side]
            foot.scale=(.96,1.15,.54)
            for v in foot.data.vertices:
                v.co.z+=.012*max(0,-v.co.y/.15)**2
    face=ch["v12"]["face_rig"]
    face["root"].rotation_euler.y+=skew
    return [(eye,eye.location.copy()) for eye in
            [face["eye_shapes_side"][s]["pill"].parent for s in ("L","R")]]

def jump(u):
    t=max(0,min(1,(u-.19)/.65))
    return 4*t*(1-t)

from pvm_engine.schema import save_json

def actor(k,a,light,folder,tailored=False):
    role=a['role']
    if role in ('doctor','boss'):
        return reference_cast.build(role,k,a['at'],light,a['scale'])
    worker=role=='worker'
    tex=scratch_world.generate_wrapped_clothing_png(a.get('uniform','hivis_worker' if worker else 'plaid_vest_tie'),folder/(k+'.png'),tailored=tailored)
    ch=rig.build_v12_char(k,a['at'],uni_png_path=tex,helmet_style=a.get('hat','hard_hat' if worker else 'cap_striped'),
                          reference_style=True,use_360_uv=True,scale=a['scale'],light_state=light,unique_head_mat=True)
    reference_cast.sculpt_portrait(ch["head_mesh"])
    if ch.get("helmet") and a.get("hat","hard_hat" if worker else "cap_striped") in ("cap_striped","hard_hat"):
        ch["v9"]["helmet_base_loc"].z += .084 if worker else .047
        ch["v9"]["helmet_base_rot"].x -= .105
    return ch

def tracks(scene,fps):
    paths={k:[] for k in {**scene['cast'],**scene['props']}}
    poses={k:[] for k in scene['cast']}
    for b in scene['beats']:
        n=b['frames']
        for k,spec in scene['props'].items():
            origin=paths[k][-1] if paths[k] else Vector(spec['at'])
            move=b['move'].get(k,{})
            dest=Vector(move.get('to',origin))
            for i in range(n):
                t=i/(n-1)
                p=Vector(move['samples'][i]) if 'samples' in move else origin.lerp(dest,ease(t))
                p.z+=4*t*(1-t)*move.get('arc',0)
                paths[k].append(p)
        for k,a in scene['cast'].items():
            act=b['actions'].get(k,{})
            origin=paths[k][-1] if paths[k] else Vector(a['at'])
            yaw=math.radians(act.get('yaw',a.get('yaw',0)))
            stride=act.get('stride',.20)
            cycles=max(.5,round(n/(fps*act.get('period',.88))*2)/2) if act.get('pose') in ('walk','run') else 0
            for i in range(n):
                u=i/(n-1)
                # Constant speed in the middle, smooth start and stop.
                t=(u*u/.3 if u<.15 else 1-.15-(1-u)**2/.3 if u>.85 else u-.075)/.85
                if act.get('pose')=='run':
                    t=ease(max(0,(u-.09)/.91))
                dx,dy,theta=performance.travel(yaw,math.radians(act.get('turn_deg',0)),4*stride*a['scale']*cycles,t)
                paths[k].append(origin+Vector((dx,dy,0)))
                if act.get('pose')=='jump':
                    paths[k][-1].z+=jump(u)*act.get("height",.43)
                poses[k].append((act,theta,cycles*t,u))
            if act.get('hold') and scene.get("director"):
                item=act['hold']
                start=paths[item][-n]
                for i in range(n):
                    yaw=poses[k][-n+i][1]
                    goal=paths[k][-n+i]+Vector((.39*math.sin(yaw),-.39*math.cos(yaw),.86))*a["scale"]
                    paths[item][-n+i]=start.lerp(goal,ease(i/max(1,n*.38)))
    total=scene['frames']+scene['pad']
    for p in list(paths.values())+list(poses.values()):
        p.extend([p[-1]]*scene['pad'])
    anchors={k:[v+Vector((0,0,1.55*scene['cast'][k]['scale'] if k in poses else 0)) for v in path] for k,path in paths.items()}
    main=[v for k,v in anchors.items() if not scene['cast'].get(k,{}).get('background')] or list(anchors.values())
    anchors['all']=[sum((v[f] for v in main),Vector())/len(main) for f in range(total)]
    return paths,poses,anchors

def pose_at(act,yaw,t,u,f,fps):
    kind=act.get('pose','idle')
    cycle=math.tau*t
    if kind in ("walk","run"):
        p=rig.pose_walk_reference(cycle,act.get('stride',.2),act.get('lift',.145))
    elif kind=='kneel':p=rig.pose_kneel_work(work_bob=.016*math.sin(2*math.pi*u))
    elif kind=='bend':p=rig.pose_crouch_pick(.18+.07*math.sin(math.pi*u))
    elif kind=='brace':p=rig.pose_brace_push(.4+.5*math.sin(math.pi*u))
    elif kind=='carry':p=rig.pose_carry_two_hand(.023*math.sin(2*math.pi*u))
    elif kind=='sit':p=rig.pose_sit_vehicle(wheel_bob=.012*math.sin(2*math.pi*u))
    else:
        p=rig.pose_stand_idle(f*3.8/fps)
        if kind=='jump':
            squash=math.sin(math.pi*min(1,u/.19))**2 if u<.19 else math.sin(math.pi*max(0,(u-.84)/.16))**2
            p["hip_offset"]=(0,0,-.143*squash)
            p["hip_rot"]=(.23*squash,0,0)
            for s,d in (("l",-1),("r",1)):
                p["hand_"+s+"_local"]=(d*(.25+.24*jump(u)),-.1,.72+.59*jump(u))
        if kind=='recoil':
            kick=math.sin(math.pi*u)**2
            p.update(hip_offset=(0,.08*kick,-.13*kick),hip_rot=(-.26*kick,0,0))
            for side,s in [('l',-1),('r',1)]:
                p['hand_'+side+'_local']=(s*(.32+.19*kick),-.15,.76+.61*kick)
    p['root_rot_z']=yaw
    return p

def blend(prev,cur,t):
    result=dict(cur)
    for key in prev.keys() & cur.keys():
        x,y=prev[key],cur[key]
        if isinstance(x,(tuple,Vector)) and isinstance(y,(tuple,Vector)):
            result[key]=Vector(x).lerp(Vector(y),t)
        elif isinstance(x,(int,float)) and isinstance(y,(int,float)):
            result[key]=x+(y-x)*t
    return result

def animate(scene,chars,props,fps):
    paths,poses,anchors=tracks(scene,fps)
    last=len(anchors['all'])-1
    for k,o in props.items():
        initial=o.rotation_euler.copy()
        r=scene['props'][k]['radius']
        for f,pos in enumerate(paths[k]):
            o.location=pos
            if scene['props'][k].get('roll'):
                o.rotation_euler.y=initial.y+(pos.x-paths[k][0].x)/r
                o.keyframe_insert('rotation_euler',frame=f)
            o.keyframe_insert('location',frame=f)
    for k,ch in chars.items():
        directed=scene.get("director")
        eyes=finish_person(ch,scene["cast"][k]) if directed else []
        flex=art_direction.walk_flex(ch) if directed and any(
            b['actions'].get(k,{}).get('pose') in ('walk','run') for b in scene['beats']) else None
        role=scene["cast"][k]["role"]
        _,_,period,sway,lag=GAITS[role]
        events=[]
        for b in scene['beats']:
            emo=b['actions'].get(k,{}).get('emotion',events[-1][1] if events else 'neutral')
            if not events and b['actions'].get(k,{}).get('delay'):events.append((0,'neutral'))
            if not events or events[-1][1]!=emo: events.append((b['first']+(b['actions'].get(k,{}).get('delay',0) if events else 0),emo))
            cue=b.get('environment',{})
            if cue.get('glance') is not None and scene.get('backdrop',{}).get('actor')==k:
                start=cue['glance']-round(.32*fps)
                restore=cue['glance']+round(.41*fps)
                if start>events[-1][0]+11 and restore+11<b['last'] and restore-start>11:
                    events.extend([(start,'surprised'),(restore,emo)])
        social=scene["cast"][k].get("exchange")
        if social and len(events)==1:
            cue=round(social['release']*fps)
            caught=round(social['catch']*fps)
            events.extend([(cue-10 if social['sender'] else cue-4,'one_brow_up' if social['sender'] else 'surprised'),
                           (caught+4,'soft_smile')])
        rig.schedule_face_transitions(ch,events,0,last,auto_blink_interval=max(35,round(fps*2.8)))
        # Stable per-actor rhythm, even when two extras share the same rig.
        offset=sum((i+1)*ord(c) for i,c in enumerate(k))*2.39996
        prev=None
        for b in scene['beats']:
            old=prev
            for f in range(b['first'],b['last']+1+(scene['pad'] if b is scene['beats'][-1] else 0)):
                act,yaw,t,u=poses[k][f]
                age=f-b["first"]-act.get("delay",0)
                if act.get("delay"):u=max(0,min(1,age/max(1,b["frames"]-act["delay"]-1)))
                p=pose_at(act,yaw,t,u,f,fps)
                if flex:
                    phase=math.tau*t
                    # Release the fabric just before a change of pose.
                    strength=min(1,max(0,min(f-b['first'],b['last']-f)/(fps*.14)))
                    if act.get('pose') not in ('walk','run'):strength=0
                    for key,value in zip(flex,(math.sin(phase-.42),math.cos(phase-.28),
                                                math.cos(2*phase-.62))):
                        key.value=value*ease(strength)
                        key.keyframe_insert('value',frame=f)
                if directed:
                    phase=math.tau*t
                    if act.get("pose") in ("walk","run"):
                        # Feet retain the analytically planted phase. Arms lag
                        # the pelvis and arc forward with a soft elbow bend.
                        swing=math.cos(phase-lag-.09)
                        rock=math.sin(phase-.19)
                        rise=math.sin(phase-.29)**2
                        for s,sign in (("l",-1),("r",1)):
                            reach=sign*swing
                            p["hand_"+s+"_local"]=(sign*(.297+.024*rise)-.035*rock,
                                (1.19*act["stride"])*reach-.038,.662+.116*reach**2-.037*reach+.02*sign*math.sin(phase-.65))
                            p["elbow_pole_"+s]=Vector((sign*.78,.54+.23*reach,-.24))
                            p["knee_pole_"+s]=Vector((sign*.18,-1,.11))
                            p["shoe_pitch_"+s]*=.78
                        p["hip_offset"]=(1.28*sway*rock,.013*math.sin(2*phase-.34),.048*(rise-.5))
                        p["hip_rot"]=(.077+.034*math.cos(2*phase-.52),-.069*rock,-.131*math.cos(phase-.24))
                        squash=1-.034*math.cos(2*phase-.52)
                        p["hip_scale"]=(squash**-.5,squash**-.5,squash)
                        p["head_rot"]=(-.038-.021*math.cos(2*phase-.97),
                             .069*rock-.036*math.sin(phase-.72),.093*math.cos(phase-.62))
                        p["head_scale"]=(squash**.45,squash**.45,squash**-.9)
                        if act["pose"]=="run":
                            p["hip_rot"]=(.19,*p["hip_rot"][1:])
                            p["hip_offset"]=(p["hip_offset"][0],0,p["hip_offset"][2]-.09*math.sin(math.pi*min(1,u/.12)))
                    if act.get("pose")=="recoil":
                        load=math.sin(math.pi*min(1,u/.19))**2
                        p["hip_offset"]=(0,p["hip_offset"][1],p["hip_offset"][2]-.084*load)
                    if b.get("impact") or act.get("pose") in ("jump","recoil"):
                        hit=.84 if act.get("pose")=="jump" else b.get("hit",.5)
                        z=1-.083*math.exp(-((u-hit)/.061)**2)+.036*math.exp(-((u-hit-.092)/.07)**2)
                        p["head_scale"]=(z**-.5,z**-.5,z)
                    breath=4.2*f/(period*fps)+lag+offset
                    bob=.009*math.sin(breath)
                    if act.get('pose','idle')=='idle' and not social and not scene['cast'][k].get('chore'):
                        h=p.get('hip_rot',(0,0,0))
                        p['hip_rot']=(h[0]+.012*math.sin(breath-.45),h[1]+.019*math.sin(.51*breath),h[2])
                    if act.get("pose") in ("walk","run"):
                        bob+=.013*math.sin(2*phase-1.08)
                    p["head_offset"]=(0,0,bob)
                if directed and act.get("pose")=="walk" and act.get("glance"):
                    glance=act["glance"]
                    angle=math.radians(glance["degrees"])
                    pivot=glance["at"]
                    envelope=lambda v:math.exp(-((v-pivot)/.17)**2)
                    h=p["head_rot"]
                    p["head_rot"]=(h[0]-.066*envelope(u),h[1],h[2]+angle*envelope(u))
                    tilt=p["hip_rot"]
                    p["hip_rot"]=(*tilt[:2],tilt[2]+.21*angle*envelope(u-.064))
                turn=down=0
                look=act.get('look',b['focus'])
                if look not in (k,'all'):
                    delta=anchors[look][f]-anchors[k][f]
                    az=math.atan2(delta.x,-delta.y)-yaw
                    turn=math.atan2(math.sin(az),math.cos(az))
                    down=math.atan2(-delta.z,max(.01,math.hypot(delta.x,delta.y)))
                    # Gaze is in world space. Cancel the parent's lean and bias the
                    # chin up when a visor would hide the eyes at a high camera angle.
                    lean,bank,twist=p.get('hip_rot',(0,0,0))
                    visored=scene["cast"][k]["role"] in ("worker","traveler")
                    cap=.085 if visored else .31
                    p['head_rot']=(max(-.28,min(cap,down))-lean,
                                   .045*math.sin(f*4/fps)-.6*bank,
                                   .39*math.tanh(turn)-twist)
                if directed:
                    if act.get("pose")=="walk" and act.get("glance") and look in (k,"all"):
                        turn=2.3*angle*envelope(u+.061)
                        down=-.48*envelope(u+.061)
                    if social:
                        time=f/fps-social['release']
                        turn=(-1 if social['sender'] else 1)*1.36*ease((time+.98)/.48)*(1-ease((time-1)/.7))
                        down=-.6*math.sin(math.pi*ease((time+.09)/.56))
                    e=b.get('event')
                    if e and k in (e['actor'],e['receiver']):
                        # Eyes lead the ball, shoulders absorb its weight after contact.
                        local=f-b['first']
                        end=min(b['last'],f+round(.095*fps))
                        delta=anchors[e['prop']][end]-anchors[k][f]
                        turn=math.atan2(delta.x,-delta.y)-yaw
                        turn=math.atan2(math.sin(turn),math.cos(turn))
                        down=math.atan2(-delta.z,max(.01,math.hypot(delta.x,delta.y)))
                        give=k==e['actor']
                        dt=(local-e['release' if give else 'catch'])/fps
                        bend=.095*math.exp(-((dt+(.16 if give else -.08))/.105)**2)
                        bend-=.041*math.exp(-((dt-(.04 if give else .23))/.11)**2)
                        hip=p.get('hip_rot',(0,0,0))
                        p['hip_rot']=(hip[0]+bend,hip[1],hip[2]+.11*math.tanh(turn))
                        p['head_rot']=(p['head_rot'][0]-.52*bend,*p['head_rot'][1:])
                    for eye,base in eyes:
                        eye.location=base+Vector((.017*math.tanh(turn),0,-.012*math.sin(down)))
                        eye.keyframe_insert("location",frame=f)
                if old is not None:
                    if directed:
                        head=p.get("head_rot",(0,0,0))
                        p=blend(old,p,ease((age-3)/max(3,round(.24*fps))))
                        p["head_rot"]=Vector(old.get("head_rot",(0,0,0))).lerp(Vector(head),ease((age-1)/max(3,.2*fps)))
                    else:p=blend(old,p,ease((f-b['first']+1)/max(3,round(.23*fps))))
                if act.get('hold'):
                    key=act['hold']
                    for side,sgn in [('l',-1),('r',1)]:
                        p['hand_'+side+'_world']=paths[key][f]+Vector((math.cos(yaw),math.sin(yaw),0))*(sgn*scene['props'][key]['radius'])
                if 'event' in b:
                    from pvm_engine.studio import perform_transfer
                    perform_transfer(p,b,k,f,fps,paths,yaw,scene)
                if directed and scene['cast'][k].get('chore'):
                    from pvm_engine.village import perform
                    perform(p,scene['cast'][k],f/fps)
                if directed and act.get("pose") in ("walk","run"):
                    cycles=max(.5,round(b['frames']/(fps*act.get('period',.88))*2)/2)
                    heading=math.radians(act.get('yaw',scene['cast'][k].get('yaw',0)))
                    for side,sign in [('l',-1),('r',1)]:
                        point,twist=performance.foot_path(t,sign,act.get('stride',.20),act.get('lift',.145),
                                heading,math.radians(act.get('turn_deg',0)),cycles)
                        p['foot_'+side+'_local']=point
                        p['sole_turn_'+side]=twist
                    if scene.get('studio_profile')=='v25':
                        from pvm_engine.production import detachable
                        if detachable(scene['cast'][k]):
                            phase=math.tau*t*cycles
                            weight=math.sin(math.pi*t)**2
                            p['helmet_rot']=Vector(p.get('helmet_rot',(0,0,0)))+weight*Vector((
                                .027*math.sin(2*phase-.63),.042*math.sin(phase-.41),0))
                rig.set_v12_pose(ch,f,root_loc=paths[k][f],expected_ground_z=paths[k][f].z,**p)
                prev=p
    return anchors

def direct(sc,scene,fps,anchors):
    end=scene['frames']+scene['pad']-1
    fly=camera_spline.FlyingCameraSpline(f_start=0,f_end=end,fps=fps)
    fly.soft_impact=scene.get('studio_profile')=='v25' and not scene.get('override') and not any(b.get('camera') for b in scene['beats'])
    beats=scene['beats']
    for b in beats:
        fly.add_beat(b['first'],**b['lens'])
        if b.get('group_lens'):fly.keys[-2]['drift_ease']=.64
        if b.get('impact'):fly.add_impact_kick(b['first']+round((b['frames']-1)*b.get('hit',.5)))
        for effect in b.get('fx',[]):
            key=effect['at']
            first=b['first']+round(effect.get('at_pct',.5)*(b['frames']-1))
            loc=anchors[key][first]
            kind=effect['kind']
            src=lambda f:anchors[key][min(f,end)]
            if 'contact' in effect:src=lambda f:Vector(effect['contact'])
            if kind=='rain':fx.rain(loc,b['first'],b['last'])
            elif kind=='water':fx.water(loc,b['first'],b['last'])
            elif kind=='pour':fx.pour(src,lambda f:anchors[effect['to']][f],first,b['last'])
            else:fx.burst(kind,src,first)
    if scene.get("override"):
        fly.keys.clear()
        for k in scene["override"]:
            fly.add_key(k['t'],k['pos'],k['target'],k['fov'],k.get('roll',0))
            fly.keys[-1]['segment']=k.get('segment')
    else:
        base=fly.eval_at
        def follow(f):
            pos,tgt,lens,roll=base(f)
            offset=Vector()
            lead=Vector()
            for j,b in enumerate(beats):
                if 'zoom' in b and b['first']<=f<=b['last']:
                    lens=math.degrees(2*math.atan(math.tan(math.radians(lens/2))/b['zoom'][f-b['first']]))
                if not b['follow']:continue
                incoming=ease((f-b['first']+b['whip'])/b['whip']) if j else 1
                out=ease((b['last']+1-f)/beats[j+1]['whip']) if j+1<len(beats) else 1
                path=anchors[b['focus']]
                shift=path[f]-path[0]
                if b["focus"]=="all":shift.z=0
                weight=incoming*out
                offset+=shift*weight
                if scene.get("director") and not b.get("camera") and b["focus"]!="all":
                    future=path[min(end,f+round(.17*fps))]-path[f]
                    if future.length>.16:future=future.normalized()*.16
                    lead+=future*(.74*weight)
            if scene.get("director"):
                for i,b in enumerate(beats):
                    if b.get("camera") or b.get("group_lens") or scene.get("match"):continue
                    stop=beats[i+1]["first"]-beats[i+1]["whip"] if i+1<len(beats) else end
                    if b["first"]<=f<=stop:
                        u=(f-b["first"])/max(1,stop-b["first"])
                        sweep=math.sin(math.pi*u)**2
                        axis=pos-tgt
                        # Bow away from the anchor instead of crossing the chord.
                        if b["shot"]=="track":
                            # Continuous truck with a shallow counter-arc.
                            # Aim a little ahead while keeping the horizon level.
                            heading=Vector((-axis.y,axis.x,0)).normalized()
                            act=b['actions'].get(b['focus'],{})
                            glance=act.get('glance')
                            # Accelerate into a glance, then settle with look room.
                            if glance and act.get('pose')=='walk':
                                peak=glance['at']*(b['frames']-1)/max(1,stop-b['first'])
                                sign=math.copysign(1,glance['degrees'])
                                attention=math.exp(-((u-peak-.035)/.229)**2)*ease(min(1,sweep*1.75))
                                pos+=heading*(.105*math.sin(math.tau*u)*sweep-.112*sign*attention)
                                pos-=axis*(.049*attention)
                                tgt+=heading*(.081*sign*attention)
                                tgt.z+=.048*attention
                                pos.z-=.122*sweep
                            else:
                                pos+=heading*.16*math.sin(2*math.pi*u)*sweep
                            tgt.z-=.047*sweep
                        amount={"insert":.016,"reaction":.024,"track":.034,"wide":.04}.get(b["shot"],.025)
                        pos=pos+axis*amount*sweep
                        pos.z+=.051*sweep
            return pos+offset,tgt+offset+lead,lens,roll
        fly.eval_at=follow
        if scene.get("director") and len(beats)>1:
            # Round corners in camera space. Hold the point of interest on the
            # original tracking curve during the whip, including moving props.
            samples=[follow(i) for i in range(end+1)]
            pos=[r[0] for r in samples]
            # Iterated binomial smoothing, adaptive to the local angular change.
            # Leave authored cameras untouched. The independent G9 test still runs.
            if not any(b.get("camera") for b in beats):
                for iteration in range(max(30,round(220*(fps/30)**2))):
                    if iteration%4==0:
                        velocity=[p-q for q,p in zip(pos,pos[1:])]
                        if all(min(v.length,w.length)<.006 or v.dot(w)>=.87*v.length*w.length
                               for v,w in zip(velocity,velocity[1:])):break
                    pos=[pos[0]]+[pos[i]*.5+.25*(pos[i-1]+pos[i+1]) for i in range(1,end)]+[pos[-1]]
            fly.eval_at=lambda f:(pos[f],*samples[f][1:])
    for d in scene.get('dressing',[]):
        if 'fire' in d and not scene.get('override'):fly.add_impact_kick(d['fire'])
    cam=fly.bake(sc)
    if scene.get('rack_focus'):
        cam.data.dof.use_dof=True
        cam.data.dof.aperture_fstop=scene['rack_focus']
        for x in fly.baked_samples:
            cam.data.dof.focus_distance=(x['pos']-x['tgt']).length
            cam.data.dof.keyframe_insert('focus_distance',frame=x['f'])
    save_json(Path(sc["flow_folder"])/"camera.json",
        [dict(frame=x["f"],pos=list(x["pos"]),target=list(x["tgt"]),fov=x["fov"],roll=x["roll"])
         for x in fly.baked_samples])
    return fly,cam

def run(doc,scene,folder,mode):
    fps=doc['fps']
    w,h=doc['resolution']
    if mode!='final' and not (mode=='visual' and doc.get('native_visual')):
        scale=min(1,480/max(w,h))
        w,h=[2*round(v*scale/2) for v in (w,h)]
    sc=light_cel.setup_v12_cycles_rtx(None,w=w,h=h,samples=doc.get('samples',24) if mode=='final' else 4)
    sc.render.fps=fps
    sc.frame_start=0
    sc.frame_end=scene['frames']+scene['pad']-1
    from pvm_engine import production
    modern=scene.get('studio_profile')=='v25'
    light=light_cel.setup_v12_lighting(scene['light'],warm_day=modern and scene['warm_day'] and scene['light']=='day_crisp' and scene['world']!='workshop',with_cloud_gobo=bool(scene.get("director") and scene["world"]=="forest"))
    layers,props=flow_sets.build(scene)
    landmarks={}
    if scene.get('backdrop'):
        from pvm_engine.backdrop import build
        landmarks=build(scene,sc,fps,layers)
    if scene.get("director"):flow_sets.living_set(scene,sc,fps)
    if scene.get('director'):art_direction.dress(scene,sc,props)
    if scene.get("dressing"):
        from pvm_engine.antigravity import dress
        dress(scene)
    chars={k:actor(k,a,light,folder,scene.get('director',False)) for k,a in scene['cast'].items()}
    anchors=animate(scene,chars,props,fps)
    ranges={}
    if modern:save_json(folder/'accessories.json',production.secondary(sc,scene,chars,props))
    sc["flow_folder"]=str(folder)
    fly,cam=direct(sc,scene,fps,anchors)
    checks=scene['checks']
    keys={k:performance.cheek_keys(ch) for k,ch in chars.items()} if scene.get('director') else {}
    held_feet={}
    diagnostics=dict(samples=0,max_px=0,heads=[])
    from bpy_extras.object_utils import world_to_camera_view

    def belongs(obj, root):
        while obj is not None:
            if getattr(obj, 'original', obj) == root:
                return True
            obj = obj.parent
        return False

    def blocker(origin, point, root):
        delta=point-origin
        if delta.length < .01:
            return 'camera at subject'
        direction=delta.normalized()
        graph=bpy.context.evaluated_depsgraph_get()
        # Continue through non-rendered helpers: a hidden mesh must not mask a real occluder.
        for _ in range(32):
            remaining=(point-origin).dot(direction)
            if remaining <= .001:
                return None
            hit,location,_,_,obj,_=sc.ray_cast(graph,origin,direction,distance=remaining)
            if not hit or belongs(obj,root):
                return None
            if getattr(obj,'visible_camera',True) and not obj.hide_render:
                return obj.name
            origin=location+direction*.002
        return 'occlusion ray exceeded helper search budget'

    def visor_obstruction(ch):
        hat=ch.get('helmet')
        if not hat:
            return False
        pivots=ch['v12']['face_rig']['eye_shapes_side']
        for side in ('L','R'):
            eye=pivots[side]['pill'].parent.matrix_world.translation
            for obj in hat.children_recursive:
                if obj.type!='MESH' or obj.hide_render:
                    continue
                inv=obj.matrix_world.inverted_safe()
                origin=inv@cam.matrix_world.translation
                ray=inv@eye-origin
                if obj.ray_cast(origin,ray.normalized(),distance=ray.length)[0]:
                    return True
        return False

    metrics=[]
    body_stats=[]
    camera_issues=[]
    ground_issues=[]
    grips=[]
    from pvm_engine.contact_scan import Scan
    scan=Scan(scene,sc.objects)
    has_flight=any('samples' in m for b in scene['beats'] for m in b['move'].values())
    must_ground=[k for k,v in scene['props'].items() if v.get('grounded')]
    all_targets=[k for k in chars if not scene["cast"][k].get("background") or k in scene.get("pass_fruit",[])]+list(props)
    for f in range(sc.frame_end+1):
        sc.frame_set(f)
        bpy.context.view_layer.update()
        if modern:production.nearby(scene,chars,props,f,ranges)
        if scene.get("director"):
            performance.observe(sc,cam,chars,keys,f,world_to_camera_view,held_feet,diagnostics)
            for actor_id,ch in chars.items():
                def projected(o):
                    pts=[world_to_camera_view(sc,cam,o.matrix_world@Vector(v)) for v in o.bound_box]
                    return [p.y for p in pts if p.z>0]
                head=projected(ch["head_mesh"])
                feet=projected(ch["v12"]["shoe_l"])+projected(ch["v12"]["shoe_r"])
                if head and feet and max(head)>min(feet):
                    height=max(head)-min(feet)
                    body_stats.append(dict(frame=f,actor=actor_id,head_fraction=max(head)-min(head),
                        actor_fraction=height,head_to_actor=(max(head)-min(head))/height,
                        vertical_crop=min(feet)<0 or max(head)>1))
        main=min(f,scene['frames']-1)
        beat=next(b for b in scene['beats'] if b['first']<=main<=b['last'])
        scan.frame(f,beat,chars,props)
        focus=beat['focus']
        for nxt in scene['beats'][1:]:
            if nxt['first']-nxt['whip']/2<=main<nxt['first']:
                focus=nxt['focus']
        for label,(obj,root,first,last) in landmarks.items():
            if first<=f<=last:
                point=obj.matrix_world.translation
                uv=world_to_camera_view(sc,cam,point)
                obstruction=blocker(cam.matrix_world.translation,point,root)
                outside=uv.z<=0 or not (.025<uv.x<.975 and .025<uv.y<.975)
                metrics.append(dict(frame=f,key=label,xy=[round(uv.x,3),round(1-uv.y,3)],
                    blocked=bool(obstruction),outside=outside))
                if f==(first+last)//2 and (outside or obstruction):
                    camera_issues.append(f"{label}@{f}: "+("outside" if outside else "behind "+obstruction))
        if 'event' in beat:
            e=beat['event']
            local=main-beat['first']
            holder=e['actor'] if local<=e['release'] else e['receiver'] if local>=e['catch'] else None
            if holder:
                item=props[e['prop']].matrix_world.translation
                radius=scene['props'][e['prop']]['radius']
                for side in ('l','r'):
                    hand=chars[holder]['v9']['arm_'+side]['hand'].matrix_world.translation
                    error=abs((hand-item).length-radius)
                    grips.append(error)
                    if error>.002:ground_issues.append(f'{holder}@{f} {side} grip error {error:.4f}m')
        for key,m in beat['move'].items():
            if 'samples' not in m:continue
            sample=m['samples'][min(beat['frames']-1,f-beat['first'])]
            actual=props[key].matrix_world.translation
            gap=actual.z-scene['props'][key]['radius']-m.get('floor',0)
            if gap<-.001 or (actual-Vector(sample)).length>.002:
                ground_issues.append(f'{key}@{f} trajectory mismatch, gap {gap:.4f}m')
        for key in must_ground:
            gap=props[key].matrix_world.translation.z-scene['props'][key]['radius']
            if abs(gap)>.03:
                ground_issues.append(f"{key}@{f} ground offset {gap:.3f}m")
        targets=beat.get('group_lens',all_targets)
        for key in targets if focus=='all' else [focus]:
            obj=chars[key]['head_mesh'] if key in chars else props[key]
            root=chars[key]['root'] if key in chars else obj
            point=obj.matrix_world.translation
            uv=world_to_camera_view(sc,cam,point)
            block=blocker(cam.matrix_world.translation,point,root)
            if key in chars and beat["shot"] in ("face","reaction","track","wide") and visor_obstruction(chars[key]):
                block="hat over eyes"
            outside=uv.z<=0 or not (.02<uv.x<.98 and .02<uv.y<.98)
            if f in checks or block or outside:
                metrics.append(dict(frame=f,key=key,xy=[round(uv.x,3),round(1-uv.y,3)],
                                    blocked=bool(block),outside=outside))
            if block or outside:
                camera_issues.append(f"{key}@{f}: "+("outside" if outside else "behind "+block))
    diagnostics['camera']=performance.camera_metrics(json.loads((folder/'camera.json').read_text()),fps)
    diagnostics['feet_state']=('REVIEW' if diagnostics['max_px']>2 else 'PASS') if diagnostics['samples'] else 'NO_SAMPLE'
    save_json(folder/'performance.json',diagnostics)
    if modern:
        scans=production.clearance(sc,chars,props,ranges)
        save_json(folder/'prop-clearance.json',scans)
        for r in scans:
            if r['intersections']:
                ground_issues.append(f"{r['prop']} vs {r['actor']} at {r['intersections'][0]} (prop-clearance.json)")
    contact=scan.finish()
    save_json(folder/'contacts.json',contact)
    if not contact['ok']:ground_issues.append('Blocking contact error, see contacts.json')
    if any('event' in b for b in scene['beats']) and not grips:
        ground_issues.append('Empty grip scan')
    sc.frame_set(checks[len(checks)//2])
    report=qa.run_all_scene_gates(sc,cam,fly,list(chars.values()),*layers,check_frames=checks,
              is_outdoor=scene['world']!='workshop',label=scene['id'],camera_issues=camera_issues,
              ground_issues=ground_issues if ground_issues or must_ground or has_flight else "NOT_APPLICABLE")
    report.update(contact_frames=scan.count,grip_samples=len(grips),max_grip_error_mm=1000*max(grips,default=0),samples=metrics, camera_frames=sc.frame_end+1)
    save_json(folder/'gates.json',report)
    if modern and mode!='proof' and not report['ok']:
        raise ValueError(f"Scene QA failed: {folder}/gates.json")
    if scene.get("director"):save_json(folder/"silhouettes.json",body_stats)
    for f in checks if mode=='proof' else range(sc.frame_end+1):
        dest=folder/f"{f:06}.png"
        if dest.is_file() and dest.stat().st_size>1000:
            with dest.open('rb') as inp:
                inp.seek(-12,2)
                if inp.read(8)==bytes.fromhex("0000000049454e44"):
                    continue
        sc.frame_set(f)
        if scene.get("director"):
            sc.render.use_motion_blur=any(b["first"]-b["whip"]<f<b["first"] for b in scene["beats"])
            if sc.render.use_motion_blur:sc.render.motion_blur_shutter=.095
        sc.render.filepath=str(folder/'temp.png')
        bpy.ops.render.render(write_still=True)
        (folder/'temp.png').replace(dest)

if __name__=='__main__':
    path,mode=sys.argv[sys.argv.index('--')+1:]
    plan=Path(path).resolve()
    doc=json.loads(plan.read_text(encoding='utf8'))
    for scene in doc['scenes']:
        folder=plan.parent/mode/scene['id']
        folder.mkdir(parents=True,exist_ok=True)
        if 'antigravity' in scene:
            from pvm_engine.antigravity import render_take
            render_take(scene,folder,mode)
        else:
            run(doc,scene,folder,mode)
