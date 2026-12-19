"""Two-character tracking shot. Render selected frames first, then pass -- full."""
import sys, math, random
from pathlib import Path
import bpy
from mathutils import Vector
code=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(code))
from pvm_engine import light_cel, reference_cast as cast, cast_rig, camera_spline, scratch_world
out=code/'out'/'pier_walk'
out.mkdir(exist_ok=True,parents=True)
N=120
sc=light_cel.setup_v12_cycles_rtx(None,w=540,h=960,samples=5)
sc.frame_start,sc.frame_end=0,N-1
sc.render.image_settings.compression=12
light=light_cel.setup_v12_lighting("golden_sunset",with_cloud_gobo=False)
rng=random.Random(11)
def mat(name,color,rough=.65):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(*color,1)
    bs.inputs['Roughness'].default_value=rough
    return m

def part(loc,scale,m,shape='box',bevel=0):
    if shape=='box':
        bpy.ops.mesh.primitive_cube_add(size=2,location=loc)
    elif shape=='cylinder':
        bpy.ops.mesh.primitive_cylinder_add(vertices=16,location=loc)
    else:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,location=loc)
    o=bpy.context.object
    o.scale=scale
    o.data.materials.append(m)
    if bevel:
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        b=o.modifiers.new('Soft edge','BEVEL')
        b.width=bevel
        b.segments=2
    return o

wood=[scratch_world.make_wood_mat('Plank'+str(i),(.14+i*.022,.06,.03),(.39+i*.03,.21,.12)) for i in range(3)]
for m in wood:
    for n in m.node_tree.nodes:
        if n.type=='TEX_WAVE':
            n.bands_direction='Y'
            n.inputs['Scale'].default_value=1.7
            n.inputs['Distortion'].default_value=2.
        if n.type=='MAPPING':
            n.inputs['Scale'].default_value=(.24,1.4,2.)
        if n.type=='BUMP':
            n.inputs['Strength'].default_value=.09
iron=mat('Oxide',(.023,.047,.056),.32)
gold=mat('Brass',(.78,.39,.089),.29)
bulb=cast.paint("Ivory light",(3.8,1.9,.55))
for i in range(-34,40):
    part((0,.32*i,-.05),(2.05,.158,.05),rng.choice(wood),bevel=.007)
for side in (-1,1):
    x=side*1.94
    start=0 if side<0 else -2
    for i in range(start,7):
        y=i*1.92
        part((x,y,.05),(.082,.082,.86),wood[1],'cylinder')
        for z in (.68,.88):
            part((x,y,z),(.09,.09,.035),gold if z>.8 else iron,'cylinder')
        if i%3==1:
            part((x,y,1.52),(.032,.032,.60),iron,'cylinder')
            part((x,y,2.19),(.112,.112,.16),bulb,'cylinder')
            for z in (2.03,2.35):
                part((x,y,z),(.16,.16,.029),iron,'cylinder')
            for dx in (-.086,.086):
                for dy in (-.086,.086):
                    part((x+dx,y+dy,2.19),(.012,.012,.16),iron)
            part((x,y,2.42),(.065,.065,.068),gold,'ball')
    for z in (.38,.75):
        part((x,(6+start)*.96,z),(.025,(6-start)*.96,.022),iron)
sea=mat('Bay',(.04,.26,.35),.24)
nt=sea.node_tree
noise=nt.nodes.new("ShaderNodeTexNoise")
noise.inputs["Scale"].default_value=3
nt.links.new(nt.nodes.new("ShaderNodeTexCoord").outputs["Object"],noise.inputs[0])
bump=nt.nodes.new("ShaderNodeBump")
bump.inputs["Strength"].default_value=.27
bump.inputs["Distance"].default_value=.06
nt.links.new(noise.outputs[0],bump.inputs["Height"])
nt.links.new(bump.outputs[0],nt.nodes.get("Principled BSDF").inputs["Normal"])
part((0,0,-.68),(110,110,.04),sea)
for row,col in enumerate([(.27,.27,.39),(.49,.39,.47)]):
    haze=cast.paint('Karst',col)
    for i in range(-12,13):
        a=i*.108
        r=23+row*16+rng.random()*3
        part((math.sin(a)*r,math.cos(a)*r,-1),(rng.uniform(2,5),3,rng.uniform(2,5)+row*3),haze,'ball')

def ease(f,a,b):
    t=max(0,min(1,(f-a)/(b-a)))
    return t*t*(3-2*t)
def path(f):
    angle=math.radians(-43+48*ease(f,0,58)+30*ease(f,59,119))
    push=ease(f,68,119)
    d=5.9-.64*push
    y=-.96*.84*f/26
    return Vector((d*math.sin(angle),y-d*math.cos(angle),1.15+.47*push)),Vector((0,y,1.02+.16*push))
cam=camera_spline.FlyingCameraSpline(f_start=0,f_end=N-1)
cam.eval_at=lambda f:(*path(f),38.5,0)
cam.bake(sc)
for tag,sign,phase in [('boss',-1,0),('doctor',1,.31)]:
    ch=cast.build(tag,tag,light_state=light)
    boss=sign<0
    events=[(0,'deadpan'),(38,'skeptical'),(81,'smug')] if boss else [(0,'neutral'),(50,'one_brow_up'),(88,'soft_smile')]
    cast_rig.schedule_face_transitions(ch,events,0,N-1,auto_blink_interval=0,blink_frames=(24,25) if boss else (13,14,76,77))
    def glance(f):
        a=32 if boss else 46
        g=ease(f,a,a+12)-ease(f,80,99)
        return -sign*.46*g,sign*.12*g
    cast.walking_take(ch,0,N-1,(sign*.525,0,0),lambda f:path(f)[0],glance,phase=phase)
    previous={}
    for f in range(N):
        sc.frame_set(f)
        for side,off in [('l',0),('r',.5)]:
            pos=ch['v12']['shoe_'+side].matrix_world.translation.copy()
            if f and ((f/26+phase+off)%1)>.5+1/26:
                assert (pos-previous[side]).length < .0001,(tag,f,side)
            previous[side]=pos
print("Stance verified",flush=True)
full='full' in sys.argv
for f in range(N) if full else (0,24,59,90,119):
    dest=out/f'p{f:03}.png'
    if full and "resume" in sys.argv and dest.exists(): continue
    sc.frame_set(f)
    sc.render.filepath=str(dest)
    bpy.ops.render.render(write_still=True)
