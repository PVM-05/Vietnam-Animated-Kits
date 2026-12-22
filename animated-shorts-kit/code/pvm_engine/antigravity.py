"""V15 adapter. Keep the V9 builders and V10 look in their original package."""
from pathlib import Path
import json, math, sys
from v6_full_movie.v10_plan import BY_NAME, lens_factor

ROOT=Path(__file__).resolve().parents[1]/'v6_full_movie'
GRADE=Path(__file__).with_name('v15_grade.json')

def prepare_archives(doc):
    if any('antigravity' in s for s in doc['scenes']):
        if any('antigravity' not in s for s in doc['scenes']) and doc['resolution'][1]<480:
            raise ValueError('Mixed preview requires at least 270x480')
    for i,s in enumerate(doc['scenes']):
        if 'antigravity' not in s: continue
        if type(doc.get('study_daylight',False)) is not bool:raise ValueError('study_daylight requires a boolean')
        if type(doc.get('study_golden',False)) is not bool or (doc.get('study_golden') and not doc.get('study_daylight')):
            raise ValueError('study_golden requires a boolean and study_daylight enabled')
        width=doc.get('study_width',270)
        if type(doc.get('study_polish',False)) is not bool:raise ValueError('study_polish requires a boolean')
        if width not in (270,540,720,1080) or (width!=270 and not all('antigravity' in take for take in doc['scenes'])):
            raise ValueError('High resolution requires a uniform archive timeline')
        p=BY_NAME.get(s['antigravity'])
        if not p or doc['fps']!=30 or doc['resolution'][0]*16!=doc['resolution'][1]*9:
            raise ValueError('Expected catalog ID, 9:16 and 30 fps')
        if 'exchange' in s and (p.name!='1b' or type(s['exchange']) is not bool):
            raise ValueError('Exchange acting is available on take 1b only')
        if 'helmet_impact' in s:
            from .accessory_motion import validate
            validate(s['helmet_impact'],p.start,p.end)
        if set(s)-{'id','antigravity','in_frame','out_frame','transition','exchange','helmet_impact'} or (i and doc['scenes'][i-1].get('match')):
            raise ValueError('Archive takes own their camera, actors and lighting')
        a=s.setdefault('in_frame',p.start)
        z=s.setdefault('out_frame',p.end)
        if not(type(a)==type(z)==int and p.start<=a<=z<=p.end):
            raise ValueError('Invalid source range for '+p.name)
        n=z-a+1
        s.update(study_width=width,study_golden=doc.get("study_golden",False),study_daylight=doc.get("study_daylight",False),study_polish=doc.get('study_polish',False),world='antigravity',director=False,frames=n,
            checks=sorted({f-a for f in (a,(a+z)//2,z,p.hero,p.accent) if a<=f<=z}),
            beats=[dict(first=0,last=n-1,frames=n,line='',actions={},lens=dict(profile=p.name),
                        direction=dict(source=[a,z],style=p.style,accent=p.accent))])
        doc.setdefault('audio',{}).setdefault('grade','off')

def build_scene(scene,folder,mode):
    import bpy
    sys.path.insert(0,str(ROOT))
    import v10_blender as v
    p=BY_NAME[scene['antigravity']]
    v.OUTPUT=folder/'raw'
    v.OUTPUT.mkdir(exist_ok=True)
    if p.name=='1b':
        import v98_quality as look
        decorate=look.surface
        def preserve_texture(mat,wood=False):
            bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
            if not bs.inputs['Base Color'].is_linked:decorate(mat,wood)
        look.surface=preserve_texture
    from contextlib import nullcontext
    from . import study_polish as polish
    enhanced=scene.get('study_polish',False)
    with polish.acting(scene.get('study_golden') and p.name=='1a') if enhanced else nullcontext():
        sc=build_take(scene,v,p)
    if enhanced:print('PVM_POLISH',p.name,polish.portrait(sc),polish.surface(sc),flush=True)
    if p.name=='1a':
        from .prop_clearance import axe_check
        axe_check(sc,folder)
    if p.name=='1a' or 'helmet_impact' in scene:
        from .accessory_motion import apply_impact,TREE_HIT
        apply_impact(sc,folder,scene.get('helmet_impact',TREE_HIT))
    if p.name=='1b':look.surface=decorate
    return sc

def build_take(scene,v,p):
    if scene.get('exchange'):
        import v99_study as acting
        original=acting.perform
        def exchange(pose,ch,f,**kw):
            # A secondary nod after the partner's gesture, with a delayed return.
            def reply(actor,frame,**args):
                left='GermanLeft' in actor['root'].name
                listen=acting.beat(frame,210,218,224,235) if left else acting.beat(frame,191,200,205,213)
                glance=acting.beat(frame,228,235,241,254) if left else acting.beat(frame,232,239,242,255)
                pitch,roll,yaw=args['head_rot']
                args['head_rot']=(pitch+.065*listen-.038*glance,
                                  roll+(.064 if left else -.057)*listen,
                                  yaw+(.16 if left else -.17)*listen+.20*glance)
                pose(actor,frame,**args)
            original(reply,ch,f,**kw)
        acting.perform=exchange
        try:sc=v.scene_builder(p.name)
        finally:acting.perform=original
    else:sc=v.scene_builder(p.name)
    return sc

def render_take(scene,folder,mode):
    import bpy
    from . import study_polish as polish
    sc=build_scene(scene,folder,mode)
    import v10_blender as v
    p=BY_NAME[scene['antigravity']]
    sc.frame_start,sc.frame_end=p.start,p.end
    width=scene.get('study_width',270)
    v.quality(sc,width,10 if scene.get("study_daylight") else 4)
    r=sc.render
    r.resolution_x,r.resolution_y,r.resolution_percentage=width,width*16//9,100
    r.fps,r.fps_base=30,1
    r.use_persistent_data=width>270
    if width>270:
        sc.cycles.denoiser='OPTIX'
        r.image_settings.compression=12
    r.use_motion_blur=True
    r.motion_blur_shutter=.105 if scene.get('study_golden') and p.name=='1a' else (.135 if p.style=='moon' else .175)
    r.image_settings.file_format='PNG'
    v.relight(sc,p)
    v.soften_atmosphere(sc,p)
    v.animate_lens(sc,p)
    if width>270:
        stabilize_lens(sc,p)
    if scene.get("study_polish"):polish.camera(sc,p)
    if scene.get("study_daylight"):
        from . import study_daylight
        print("DAYLIGHT",p.name,study_daylight.light(sc,p,scene.get("study_golden",False)),flush=True)
    if not any(o.type=='MESH' and not o.hide_render for o in sc.objects):
        raise ValueError('Empty take')
    samples=[]
    for i in range(scene['frames']+scene['pad']):
        f=min(scene['in_frame']+i,scene['out_frame'])
        sc.frame_set(f)
        cam=sc.camera
        matrix=[x for row in cam.matrix_world for x in row]
        if not all(map(math.isfinite,matrix)) or not 4<cam.data.lens<300:
            raise ValueError(f'Invalid camera at {f}')
        samples.append(dict(frame=i,source=f,matrix=matrix,mm=cam.data.lens))
        if "solar_direction" in sc:
            from mathutils import Vector
            from bpy_extras.object_utils import world_to_camera_view
            point=cam.matrix_world.translation+Vector(sc['solar_direction'])*500
            x,y,z=world_to_camera_view(sc,cam,point)
            if z>0:samples[-1]['sun']=[x,1-y]
        if mode=='proof' and i not in scene['checks']:continue
        if width>270 and (v.OUTPUT/f'{i:06}.png').is_file():continue
        if i>=scene['frames']:
            import shutil
            shutil.copyfile(v.OUTPUT/f"{scene['frames']-1:06}.png",v.OUTPUT/f'{i:06}.png')
            continue
        r.filepath=str(v.OUTPUT/'temp.png')
        bpy.ops.render.render(write_still=True,scene=sc.name)
        (v.OUTPUT/'temp.png').replace(v.OUTPUT/f'{i:06}.png')
    (folder/'camera.json').write_text(json.dumps(samples))

def grade_take(scene,folder,mode):
    sys.path.insert(0,str(ROOT))
    from v10_grade import grade,profile_at,cv,np
    width=scene.get('study_width',270)
    blocks=json.loads(GRADE.read_text())[scene['antigravity']]
    count=scene['frames']+scene['pad']
    camera=json.loads((folder/'camera.json').read_text())
    for i in scene['checks'] if mode=='proof' else range(count):
        f=min(scene['in_frame']+i,scene['out_frame'])
        name=f'{i:06}.png'
        img=cv.imdecode(np.fromfile(folder/'raw'/name,dtype=np.uint8),cv.IMREAD_COLOR)
        if img is None or img.shape[:2]!=(width*16//9,width):raise ValueError('Invalid archive PNG '+name)
        result=grade(img,profile_at(blocks,f))
        if scene.get("study_daylight"):
            from .study_daylight import optics
            result=optics(result,camera[i].get('sun'))
        if scene.get("study_golden") and BY_NAME[scene["antigravity"]].style=="clay":
            from .study_golden import grade_sun
            result=grade_sun(result)
        cv.imencode('.png',result)[1].tofile(folder/name)
    gates={k:[] for k in ['source_range','visible_mesh','camera_transform','graded_png']}
    rec=dict(label=scene['id'],profile='archive-study',camera_frames=len(camera),
             status={k:'PASS' for k in gates},gates=gates,passed=len(gates),total=len(gates),ok=True)
    (folder/'gates.json').write_text(json.dumps(rec))


# Explicit registry prevents episode data from selecting arbitrary Python functions.
DRESS={
    "sandbag":("v10_real3d_kit","make_v10_hero_fg_sandbag"),
    "periscope":("v10_real3d_kit","make_v10_hero_trench_periscope"),
    "trench":("v10_real3d_kit","make_v10_curved_ww1_trench"),
    "wall":("v9_env_lookdev","make_v9_wattle_wall"),
    "haze":("v9_env_lookdev","add_v9_golden_parapet_haze"),
    "smoke":("v9_env_lookdev","make_v9_diagonal_smoke_plume"),
    "barricade":("v8_density_dressing","make_chevaux_de_frise"),
    "ruins":("v8_density_dressing","make_ruined_gothic_cathedral"),
    "cannon":("v8_smart_director","make_articulated_v82_cannon")
}

def dress(scene):
    import importlib
    sys.path.insert(0,str(ROOT))
    for i,d in enumerate(scene["dressing"]):
        mod,fn=DRESS[d["kind"]]
        library=importlib.import_module(mod)
        obj=getattr(library,fn)(name=f"AG_{i}",loc=tuple(d["at"]))
        if "fire" in d:
            library.animate_cannon_shot(obj,d["fire"],seed=i+1)


def stabilize_lens(sc,p):
    # Filter log magnification within a take. Preserve hard shot changes.
    from math import log,exp
    lens=sc.camera.data
    frames=range(p.start,p.end+1)
    # Optical corrections measured at matching storyboard poses.
    # (source frame, relative lens, vertical shift in sensor heights)
    keys={
      '1a':[(0,1.07,-.05),(32,1.07,-.05),(51,.91,-.043),(73,.91,-.043),(98,1,-.048),(111,1.08,-.03),(137,1.01,.066),(175,1.04,.068)],
      '1b':[(176,1.13,-.01),(224,1.22,-.045),(258,1.10,-.018),(299,1,0)],
      '2a':[(300,1.08,-.012),(350,1.10,-.03),(373,1.08,-.02)],
      '2b':[(374,.98,-.027),(414,.96,-.026),(446,.96,-.016),(471,1.07,-.036),(499,1.07,-.036)],
      '3':[(500,1,0),(535,1.13,-.045),(608,1,0),(648,1,0)],
      '4a':[(695,1,0),(732,1.05,-.047),(748,1.02,-.025)],
      '4c':[(816,1,0),(869,.9,0),(915,.98,-.016),(940,1.23,-.01),(954,1.28,-.01)],
      '5a':[(955,1,0),(1012,.93,.034),(1039,.97,.018)],
      '5b':[(1040,1.15,.01),(1058,1.16,.014),(1114,1,0)],
      '5c':[(1115,1,0),(1170,1.13,-.026),(1224,1.05,0)],
      '5f':[(1313,1,0),(1326,1.08,-.055),(1420,1.14,-.04),(1494,1,0)],
      '6a':[(1495,1,0),(1535,.95,-.026),(1695,1.02,.018),(1739,1,0)],
      '6b':[(1740,1,0),(1790,1.17,.029),(1820,1.13,0),(1858,1,0)],
      '6c':[(1859,1,0),(1963,.94,-.022),(1992,.93,.022),(1999,.93,.022)]
    }.get(p.name,[])
    def correction(f):
        if not keys:return 1.,0.
        if f<=keys[0][0]:return keys[0][1:]
        for a,b in zip(keys,keys[1:]):
            if f<=b[0]:
                t=(f-a[0])/(b[0]-a[0])
                return tuple(x+(y-x)*t*t*(3-2*t) for x,y in zip(a[1:],b[1:]))
        return keys[-1][1:]
    if p.name=='1a':
        refine_opening(sc)
    if p.name=='6a':
        cam=sc.camera
        # Dolly back in depth, keeping the viewing slot at the optical centre.
        poses=[]
        for frame in range(1495,1517):
            sc.frame_set(frame)
            poses.append(cam.location.copy())
        for frame,loc in enumerate(poses,1495):
            t=(frame-1495)/21
            ease=t*t*(3-2*t)
            cam.location=loc.lerp(type(loc)((-.019,-.63,2.096)),1.-ease)
            cam.keyframe_insert('location',frame=frame)
    if p.name=='2b':
        # Lead the dolly with the gunner, then reveal the small cannon.
        for frame,shift in [(374,-.12),(406,-.16),(414,-.178),(426,-.14),(446,-.035),(468,.067),(499,.067)]:
            lens.shift_x=shift
            lens.keyframe_insert('shift_x',frame=frame)
    values=[]
    shifts=[]
    for frame in frames:
        sc.frame_set(frame)
        scale,offset=correction(frame)
        values.append(log(lens.lens*scale))
        shifts.append(lens.shift_y+offset)
    for i,frame in enumerate(frames):
        window=[(v,exp(-.5*((j-i)/3.2)**2)) for j,v in enumerate(values)
                if abs(j-i)<=9 and abs(v-values[i])<.24]
        average=sum(v*w for v,w in window)/sum(w for v,w in window)
        blend=min(1.,i/7,(len(values)-1-i)/7)
        lens.lens=exp(values[i]+blend*(average-values[i]))
        lens.keyframe_insert('lens',frame=frame)
        lens.shift_y=shifts[i]
        lens.keyframe_insert('shift_y',frame=frame)


def refine_opening(sc):
    # Broader, softer cloud layers in the sky and in reflected rays.
    for node in sc.world.node_tree.nodes:
        if node.type=='MAPPING' and abs(node.inputs['Scale'].default_value[1]-1.6)<.01:
            node.inputs['Scale'].default_value=(.74,.95,1.)
        if node.type=='MAP_RANGE' and abs(node.inputs['From Min'].default_value-.474)<.002:
            node.inputs['From Min'].default_value=.414
            node.inputs['From Max'].default_value=.533
        if node.type=='VALTORGB' and len(node.color_ramp.elements)==3:
            stops=node.color_ramp.elements
            if stops[2].color[2]>.7:
                stops[2].color=(.135,.26,.57,1.)
                stops[1].color=(.32,.43,.68,1.)
    # The planted axe needs a hold before the crane pulls away.
    cam=sc.camera
    poses=[]
    for f in range(176):
        sc.frame_set(f)
        poses.append((cam.location.copy(),cam.rotation_euler.copy(),cam.data.lens))
    for f,(xyz,rot,lens) in enumerate(poses):
        if 106<f<132:
            u=(f-106)/26
            j=106+26*u*u*(2-u)
            i=int(j)
            xyz=poses[i][0].lerp(poses[i+1][0],j-i)
            rot=tuple(a+(b-a)*(j-i) for a,b in zip(poses[i][1],poses[i+1][1]))
            lens=poses[i][2]+(poses[i+1][2]-poses[i][2])*(j-i)
            cam.location=xyz
            cam.rotation_euler=rot
            cam.keyframe_insert('location',frame=f)
            cam.keyframe_insert('rotation_euler',frame=f)
            cam.data.lens=lens
            cam.data.keyframe_insert('lens',frame=f)
        w=max(0.,min(1.,(f-78)/18,(127-f)/17))
        cam.data.shift_x=.063*w*w*(3-2*w)
        cam.data.keyframe_insert('shift_x',frame=f)
