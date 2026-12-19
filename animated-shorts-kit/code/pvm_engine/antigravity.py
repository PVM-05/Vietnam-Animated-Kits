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
        p=BY_NAME.get(s['antigravity'])
        if not p or doc['fps']!=30 or doc['resolution'][0]*16!=doc['resolution'][1]*9:
            raise ValueError('Expected catalog ID, 9:16 and 30 fps')
        if 'exchange' in s and (p.name!='1b' or type(s['exchange']) is not bool):
            raise ValueError('Exchange acting is available on take 1b only')
        if set(s)-{'id','antigravity','in_frame','out_frame','transition','exchange'} or (i and doc['scenes'][i-1].get('match')):
            raise ValueError('Archive takes own their camera, actors and lighting')
        a=s.setdefault('in_frame',p.start)
        z=s.setdefault('out_frame',p.end)
        if not(type(a)==type(z)==int and p.start<=a<=z<=p.end):
            raise ValueError('Invalid source range for '+p.name)
        n=z-a+1
        s.update(world='antigravity',director=False,frames=n,
            checks=sorted({f-a for f in (a,(a+z)//2,z,p.hero,p.accent) if a<=f<=z}),
            beats=[dict(first=0,last=n-1,frames=n,line='',actions={},lens=dict(profile=p.name),
                        direction=dict(source=[a,z],style=p.style,accent=p.accent))])
        doc.setdefault('audio',{}).setdefault('grade','off')

def render_take(scene,folder,mode):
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
    if p.name=='1b':look.surface=decorate
    sc.frame_start,sc.frame_end=p.start,p.end
    v.quality(sc,270,4)
    r=sc.render
    r.resolution_x,r.resolution_y,r.resolution_percentage=270,480,100
    r.fps,r.fps_base=30,1
    r.use_persistent_data=False
    r.use_motion_blur=True
    r.motion_blur_shutter=.135 if p.style=='moon' else .175
    r.image_settings.file_format='PNG'
    v.relight(sc,p)
    v.soften_atmosphere(sc,p)
    v.animate_lens(sc,p)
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
        if mode=='proof' and i not in scene['checks']:continue
        r.filepath=str(v.OUTPUT/'temp.png')
        bpy.ops.render.render(write_still=True,scene=sc.name)
        (v.OUTPUT/'temp.png').replace(v.OUTPUT/f'{i:06}.png')
    (folder/'camera.json').write_text(json.dumps(samples))

def grade_take(scene,folder,mode):
    sys.path.insert(0,str(ROOT))
    from v10_grade import grade,profile_at,cv,np
    blocks=json.loads(GRADE.read_text())[scene['antigravity']]
    count=scene['frames']+scene['pad']
    for i in scene['checks'] if mode=='proof' else range(count):
        f=min(scene['in_frame']+i,scene['out_frame'])
        name=f'{i:06}.png'
        img=cv.imdecode(np.fromfile(folder/'raw'/name,dtype=np.uint8),cv.IMREAD_COLOR)
        if img is None or img.shape[:2]!=(480,270):raise ValueError('Invalid archive PNG '+name)
        cv.imencode('.png',grade(img,profile_at(blocks,f)))[1].tofile(folder/name)
    gates={k:[] for k in ['source_range','visible_mesh','camera_transform','graded_png']}
    rec=dict(label=scene['id'],profile='archive-study',camera_frames=len(json.loads((folder/'camera.json').read_text())),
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
