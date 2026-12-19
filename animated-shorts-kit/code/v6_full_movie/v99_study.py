"""V9.9 standalone character and depth study. No modifications to upstream files."""
import bpy
import math
import random
import sys
from pathlib import Path
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v98_quality as look
import act1_v9_full as source
import v9_anim_rig as rig
import v9_env_lookdev as world

OUT = HERE.parent / 'out' / 'v99'
START, END = 176, 299


def beat(f, start, peak, release, end):
    return look.ease((f-start)/(peak-start)) - look.ease((f-release)/(end-release))


def perform(original, ch, f, **kw):
    # Resting feet remain anchored in root space. Resolve elbows after the acting pass.
    left = 'GermanLeft' in ch['root'].name
    x,y,z = kw['hip_offset']
    rx,ry,rz = kw['head_rot']
    if left:
        ask = beat(f,177,185,186,194)
        second = beat(f,191,199,201,211)
        listen = beat(f,206,214,225,234)
        hx,hy,hz = kw['hand_l_local']
        kw['hand_l_local'] = (hx-.084*ask+.044*second,hy-.06*second,hz+.116*second-.05*ask)
        kw['hip_offset'] = (.046*second-.03*listen,y,z+.027*ask-.036*listen)
        kw['head_rot'] = (rx+.085*beat(f,201,206,207,213),ry+.125*listen-.08*ask,rz+.12*second)
    else:
        anticipate = beat(f,203,210,211,216)
        accent = beat(f,212,217,218,224)
        recoil = beat(f,222,226,228,234)
        settle = beat(f,229,233,234,240)
        hx,hy,hz = kw['hand_r_local']
        kw['hand_r_local'] = (hx+.075*accent+.045*recoil,hy-.06*accent,hz-.07*anticipate+.09*accent+.042*recoil)
        kw['hip_offset'] = (-.036*anticipate+.05*recoil,y,z-.05*anticipate+.035*accent-.027*settle)
        kw['head_rot'] = (rx+.085*anticipate-.095*recoil,ry-.10*accent+.135*recoil-.065*settle,rz)
        sx,sy,sz = kw['hip_scale']
        stretch = -.065*anticipate+.035*accent-.04*settle
        kw['hip_scale'] = (sx/(1+stretch),sy,sz*(1+stretch))
        kw['helmet_rot'] = (.045*beat(f,227,229,230,235),-.065*settle,0)
    original(ch,f,**kw)


def build(hold_reaction=False):
    actors = {}
    pose = rig.set_v9_pose
    def direct(ch,frame,**kw):
        actors[ch['root'].name] = ch
        if hold_reaction:
            kw['root_rot_z']=.32 if 'GermanLeft' in ch['root'].name else .18
        perform(pose,ch,frame,**kw)
    schedule = rig.schedule_faces_with_blinks
    def time_faces(ch,base_schedule,**opts):
        if hold_reaction and 'GermanRight' in ch['root'].name:
            base_schedule=[(230 if f==229 else f,face) for f,face in base_schedule]
        return schedule(ch,base_schedule,**opts)
    rig.schedule_faces_with_blinks = time_faces
    rig.set_v9_pose = direct
    try:
        scene = source.build_act1_part2_trench(w=1080,h=1920,samples=48,motion_blur=True)
    finally:
        rig.set_v9_pose = pose
        rig.schedule_faces_with_blinks = schedule
    assert len(actors)==2 and any('GermanLeft' in n for n in actors), list(actors)
    for actor in actors.values():
        samples=actor['v9']['audit_samples']
        assert len(samples)==124
        for s in samples:
            for key in ('fl_z','fr_z'):
                if abs(s[key]-s['exp_gz'])>.03:
                    raise ValueError((s['f'],key,s[key]))
    return scene


def mesh(name,verts,faces,material):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.update()
    obj=bpy.data.objects.new(name,data)
    bpy.context.scene.collection.objects.link(obj)
    data.materials.append(material)
    return obj


def haze_mat(name,col):
    # Distant objects have a raised blue shadow floor, baked into their material.
    mat=bpy.data.materials.new(name)
    mat.use_nodes=True
    p=mat.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*[c*.36 for c in col],1)
    p.inputs['Roughness'].default_value=.97
    p.inputs['Emission Color'].default_value=(*col,1)
    p.inputs['Emission Strength'].default_value=.74
    return mat


def landscape(scene):
    rng=random.Random(701)
    # Atmospheric perspective on real ridges. Keep the valley clear behind the tree.
    for k,(dist,height,col) in enumerate([(155,18,(.49,.60,.78)),(110,10,(.33,.45,.54)),(73,6,(.245,.325,.27))]):
        def hill(x):
            return height*(.82+.14*math.sin(x*.113+k)+.067*math.cos(x*.224-1)+.03*math.sin(.53*x+k)+.011*math.sin(1.92*x))
        v=[]; faces=[]
        for i in range(241):
            x=(i-90)*.90
            y=dist+3*math.sin(x*.12)
            z=hill(x)
            v.extend([(x,y-15,-1),(x,y,z),(x,y+9,z-4)])
            if i:
                q=i*3
                for j in (q,q+1):
                    faces.append((j-3,j,j+1,j-2))
        ridge=mesh('Horizon'+str(k),v,faces,haze_mat('Ridge'+str(k),col))
        for face in ridge.data.polygons: face.use_smooth=True
        if k==2:
            treemat=haze_mat('Cypress',(.10,.19,.18))
            v=[]; faces=[]
            for cx in (-14,-6,1,4,21,25,32,39,42,54,61):
                for _ in range(rng.randint(3,8)):
                    x=cx+rng.uniform(-2,2)
                    y=dist+3*math.sin(x*.12)
                    z=hill(x)-.7
                    r=rng.uniform(.33,.78)
                    h=rng.uniform(1.45,4.3)
                    b=len(v)
                    for level,radius in ((0,.55),(.38,1),(.72,.76),(1,.04)):
                        for i in range(7):
                            a=math.tau*i/7
                            v.append((x+radius*r*math.cos(a)+level*.14,y+radius*r*math.sin(a),z+h*level))
                    for i in range(21):
                        j=i+1 if i%7!=6 else i-6
                        faces.append((b+i,b+j,b+j+7,b+i+7))
            mesh('Cypress groves',v,faces,treemat)
    world.make_v9_european_horizon_village('V99Farm',loc=(22,54,1.85),scale=.78,include_church=False)
    # Tighter light/shade separation in moving sky, no frame-random textures.
    for n in scene.world.node_tree.nodes:
        if n.type=='MAPPING' and abs(n.inputs['Scale'].default_value[0]-.58)<.01:
            n.inputs['Scale'].default_value=(.79,.69,1)
            for f,x in [(176,-.78),(299,-.72)]:
                n.inputs['Location'].default_value=(x,.88,0)
                n.inputs['Location'].keyframe_insert('default_value',frame=f)
        if n.type=='MAP_RANGE' and abs(n.inputs['From Min'].default_value-.42)<.005:
            n.inputs['From Min'].default_value=.469
            n.inputs['From Max'].default_value=.514
    # Warm luminous dust across the middle ground without a visible cutoff.
    haze=bpy.data.objects['V9_S2GoldenHaze']
    haze.scale=(17,4.6,2.25)
    haze.location=(2.8,5.4,2.4)


def grass():
    # Sparse, low angled blades clustered in little islands on the damp ground.
    rng=random.Random(97)
    for k,col in enumerate([(.135,.092,.042),(.265,.185,.071),(.39,.29,.128)]):
        verts=[]; faces=[]
        for cx,cy in [(4.9,24.2),(6.8,24.35),(7.1,24.8),(2.7,20),(9.2,21),
                      (10.9,22.9),(-.4,20.9),(3.3,17.7),(8.8,18.8),(1.6,19.9)]:
            for _ in range(24):
                x,y=cx+rng.uniform(-.56,.56),cy+rng.uniform(-.26,.26)
                z=1.63
                lean=rng.uniform(-.16,.24)
                height=rng.uniform(.22,.56)
                j=len(verts)
                verts.extend([(x-.025,y,z),(x+.025,y,z),(x+lean,y+.03,z+height)])
                faces.append((j,j+1,j+2))
        mesh('Dry grass',verts,faces,haze_mat('Straw',col))


def reveal(scene):
    from bpy_extras.object_utils import world_to_camera_view
    lens = scene.camera.data
    # Preserve the optical centre of the tree while the focal length changes.
    frames=[]
    for f in range(241,300):
        scene.frame_set(f)
        t=look.ease((f-241)/49)
        ratio=1+.69*t
        frames.append((f,lens.lens*ratio,lens.shift_x*ratio,lens.shift_y*ratio+.012*t))
    for f,mm,x,y in frames:
        lens.lens, lens.shift_x, lens.shift_y=mm,x,y
        for key in ('lens','shift_x','shift_y'):
            lens.keyframe_insert(data_path=key,frame=f)
    for f in range(256,300):
        scene.frame_set(f)
        pos=world_to_camera_view(scene,scene.camera,Vector((5.95,24.5,4.475)))
        if abs(pos.x-.5)>.035 or not .4<pos.y<.68:
            raise ValueError((f,tuple(pos)))


def swifts():
    # Three small articulated silhouettes in world space. Their flight paths
    # cross the open sky above the reveal at different heights and speeds.
    ink=haze_mat('Swift ink',(.036,.045,.085))
    ink.use_backface_culling=False
    for i,(delay,alt,rate) in enumerate([(0,0,4.4),(4,.9,4.9),(7,-.55,4.0)]):
        bird=bpy.data.objects.new('Swift %d'%i,None)
        bpy.context.collection.objects.link(bird)
        body=mesh('Body',[(.37,0,0),(.1,0,.105),(-.21,0,.045),(-.44,0,.09),
                          (-.31,0,0),(-.4,0,-.08),(.09,0,-.085)],[(0,1,2,3,4,5,6)],ink)
        body.parent=bird
        wings=[]
        for side in (-1,1):
            wing=mesh('Swept wing',[(.12,0,0),(.27,.36*side,.08),(-.19,.93*side,.01),
                      (-.08,.4*side,-.015),(-.16,0,0)],[(0,1,2,3,4)],ink)
            wing.parent=bird
            wings.append((wing,side))
        for f in range(START,END+1):
            dt=(f-251-delay)/30
            bird.location=(-3.8+16.8*dt,32+i*1.6+2.1*dt,10.3+alt+.65*math.sin(dt*3.1+i)+dt*.72)
            bird.rotation_euler=(.22*math.sin(dt*3.6),-.06*math.cos(dt*3.1+i),.4+i*.14)
            bird.keyframe_insert('location',frame=f)
            bird.keyframe_insert('rotation_euler',frame=f)
            flap=.23+.91*math.sin(dt*math.tau*rate+i)*(.98-.76*beat(f,270+i,274+i,279+i,282+i))
            for wing,side in wings:
                wing.rotation_euler.x=side*flap
                wing.keyframe_insert('rotation_euler',frame=f)


def main():
    mode,*numbers=sys.argv[sys.argv.index('--')+1:]
    config={'check':(540,20),'motion':(1080,32),'hero':(1080,48)}
    width,samples=config[mode]
    frames=list(map(int,numbers)) or range(START,END+1)
    assert all(START<=f<=END for f in frames)
    dest=OUT/mode
    dest.mkdir(exist_ok=True,parents=True)
    scene=build()
    look.quality(scene,width,samples)
    look.enhance(scene)
    landscape(scene)
    grass()
    reveal(scene)
    swifts()
    scene.render.use_persistent_data=True
    for f in frames:
        scene.frame_set(f)
        scene.render.filepath=str(dest/f'f{f:04}.png')
        bpy.ops.render.render(write_still=True)
        print('V99_OK',f,flush=True)

if __name__=='__main__':
    main()
