"""Two-character tracking shot. Render selected frames first, then pass -- full."""
import sys, math, random
from pathlib import Path
import bpy
from mathutils import Vector
code=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(code))
from pvm_engine import light_cel, reference_cast as cast, cast_rig, camera_spline, scratch_world
out=code/'out'/'crab_ride'
out.mkdir(exist_ok=True,parents=True)
N=180
sc=light_cel.setup_v12_cycles_rtx(None,w=540,h=960,samples=5)
sc.frame_start,sc.frame_end=0,N-1
sc.render.image_settings.compression=12
light=light_cel.setup_v12_lighting("day_crisp",with_cloud_gobo=False)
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

wood=[scratch_world.make_wood_mat('Plank'+str(i),(.20+i*.018,.106,.063),(.34+i*.03,.18,.093)) for i in range(3)]
for m in wood:
    for n in m.node_tree.nodes:
        if n.type=='TEX_WAVE':
            n.bands_direction='Y'
            n.inputs['Scale'].default_value=1.2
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
    start=1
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
for row,col in enumerate([(.23,.39,.48),(.46,.57,.63)]):
    haze=cast.paint('Karst',col)
    for i in range(-12,13):
        a=i*.108
        r=23+row*16+rng.random()*3
        part((math.sin(a)*r,math.cos(a)*r,-1),(rng.uniform(2,5),3,rng.uniform(1,3)+row*2),haze,'ball')

def ease(f,a,b):
    t=max(0,min(1,(f-a)/(b-a)))
    return t*t*(3-2*t)

# Fish market at the quay
red=mat("Painted red",(.63,.048,.026))
blue=mat("Patina",(.018,.21,.235))
white=mat("Canvas",(.94,.80,.53))
rope=mat("Hemp",(.54,.31,.12))
def rod(a,b,r,m):
    a,b=Vector(a),Vector(b)
    o=part((a+b)*.5,(r,r,(b-a).length/2),m,'cylinder')
    o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler()
    return o
def ring(p,r,t,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=36,minor_segments=7,location=p)
    o=bpy.context.object
    o.data.materials.append(m)
    return o
def cloth(points,m):
    mesh=bpy.data.meshes.new("Sail")
    mesh.from_pydata(points,[],[list(range(len(points)))])
    ob=bpy.data.objects.new("Fabric",mesh)
    bpy.context.collection.objects.link(ob)
    mesh.materials.append(m)
    return ob
for i in range(-18,29):
    for x in (-1.72,1.72):
        part((x,.32*i,.001),(.022,.022,.004),iron,'cylinder')
for side in (-1,1):
    x=side*1.74
    for y in (3.5,6.6):
        rod((x,y,0),(x,y,3.13),.051,wood[0])
        for z in (2.71,2.77,2.83):
            ring((x,y,z),.055,.019,rope)
    for y in (2.45,3.38,4.31):
        for k in range(2 if y==3.38 else 1):
            z=k*.57
            for dx in (-.33,.33):
                for dy in (-.35,.35):
                    part((x+dx,y+dy,z+.27),(.04,.04,.27),wood[1])
            for h in range(4):
                for sign in (-1,1):
                    part((x,y+sign*.375,z+.075+h*.13),(.38,.027,.057),wood[2],bevel=.007)
                    part((x+sign*.36,y,z+.075+h*.13),(.027,.37,.057),wood[0],bevel=.007)
            for j in range(4):
                part((x-.28+.18*j,y,z+.51),(.078,.375,.028),wood[0])
    for i in range(3):
        ring((x,1.35,.028+.049*i),.24-.012*i,.025,rope)
    for j in range(12):
        y=3.25+.3*j
        cloth([(x-side*.6,y,2.74),(x-side*.6,y+.3,2.74),(x+side*.72,y+.3,3.06),(x+side*.72,y,3.06)],white if j%2 else red)
        cloth([(x-side*.6,y,2.74),(x-side*.6,y+.3,2.74),(x-side*.6,y+.3,2.56),(x-side*.6,y,2.56)],white if j%2 else red)
for y in (3.5,6.6):
    for i in range(16):
        def flag(t):return (-1.74+3.48*t,y,3.12-.34*math.sin(math.pi*t))
        a,b=flag(i/16),flag((i+1)/16)
        rod(a,b,.009,iron)
        cloth([a,b,((a[0]+b[0])/2,y+.055,a[2]-.27)],(red,white,blue,gold)[i%4])
for i in range(6):
    x=(-1)**i*(4.4+i*1.54)
    y=3+i*1.45
    part((x,y,-.47),(1.8,.54,.44),blue if i%2 else red,'ball')
    part((x,y,-.27),(1.62,.5,.095),white,'ball')
    rod((x,y,-.3),(x,y,2.91),.036,wood[0])
    cloth([(x-.06,y,2.74),(x-1.28,y,.14),(x-.06,y,.14)],white)
    cloth([(x+.055,y,2.4),(x+1.08,y,.19),(x+.055,y,.19)],red if i%2 else blue)
    for d in (-1,1):
        rod((x,y,2.88),(x+1.54*d,y,-.18),.009,iron)
# Hand-woven trap lying on its side
for i in range(23):
    o=ring((.88+.026*i,-.62,.32),.292-.029*i/23,.018,rope if i%6 else wood[0])
    o.rotation_euler.y=math.pi/2
for i in range(12):
    a=i*math.tau/12
    rod((.88,-.62+.297*math.sin(a),.32+.297*math.cos(a)),(1.47,-.62+.27*math.sin(a),.32+.27*math.cos(a)),.013,wood[1])
for i in range(6):
    ring((1.55,.42,.026+.049*i),.29,.025,rope)
for x,y in ((1.25,-.08),(1.52,-.28),(-1.62,.52)):
    part((x,y,.132),(.14,.14,.14),red,'ball')
    ring((x,y,.132),.131,.022,white)
    part((x,y,.272),(.045,.045,.04),iron,'cylinder')


def empty(name,parent=None,loc=(0,0,0)):
    o=bpy.data.objects.new(name,None)
    bpy.context.collection.objects.link(o)
    o.parent=parent
    o.location=loc
    return o
crab=empty("Stowaway")
shell=mat("Vermilion",(.91,.055,.012),.3)
orange=mat("Amber",(.99,.22,.035))
black=cast.paint("Crab ink",(.012,.005,.012))
ivory=cast.paint("Glint",(1,.98,.94))
def orb(parent,p,r,m,outline=.004):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=22,ring_count=12,location=p)
    o=bpy.context.object
    o.parent=parent
    for v in o.data.vertices:
        for j in range(3):v.co[j]*=r[j]
    for poly in o.data.polygons:poly.use_smooth=True
    o.data.materials.append(m)
    if outline:cast_rig.v6.add_solidify_ink(o,thickness=outline)
    return o
orb(crab,(0,0,.115),(.182,.132,.098),shell)
orb(crab,(0,-.06,.088),(.145,.081,.055),orange,.002)
legs=[]
claws=[]
for s in (-1,1):
    rod((.077*s,-.05,.17),(.091*s,-.08,.24),.016,shell).parent=crab
    orb(crab,(s*.091,-.08,.243),(.04,.04,.044),ivory)
    orb(crab,(s*.091,-.116,.24),(.021,.011,.026),black,0)
    orb(crab,(s*.091-.007,-.127,.251),(.006,)*3,ivory,0)
    for j in range(3):
        leg=empty('Leg',crab,(.12*s,.074*j-.062,.086))
        k=(s*(.093-.012*j),.026*(j-1),.012)
        rod((0,0,0),k,.016,shell).parent=leg
        rod(k,(s*.14,.068*(j-1),-.082),.012,orange).parent=leg
        legs.append((leg,s,j))
    rod((s*.13,-.063,.12),(s*.226,-.106,.183),.021,shell).parent=crab
    claw=empty("Pincer",crab,(s*.226,-.106,.183))
    orb(claw,(0,0,.008),(.054,.041,.053),shell)
    for d in (-1,1):
        finger=orb(claw,(d*.032,0,.052),(.022,.027,.054),shell)
        finger.rotation_euler.y=d*.39
    claws.append((claw,s))
cast_rig._make_curve_bar("Smile",[(-.039,-.136,.12),(0,-.144,.104),(.039,-.136,.12)],.005,black,crab)

def drift(f,a,b):
    t=max(0,min(1,(f-a)/(b-a)))
    return .85*t+.15*t*t*(3-2*t)
def path(f):
    # Reveal the oncoming pair, dip to the near miss, follow the leap, then pull back.
    u=drift(f,0,35)
    v=drift(f,36,82)
    w=drift(f,90,107)
    jump=ease(f,106,130)
    flight=max(0,min(1,(f-109)/19))
    follow=.21+1.51*flight+3.18*flight*(1-flight)
    follow-=.045*ease(f,128,140)
    reveal=ease(f,142,166)
    y=2.75-.032*f
    shots=[
      ((.14-.32*u,-2.72-.26*u,.61+.13*u),(.56-.30*u,-.68,.15),40,-3+3*u),
      ((-1.6+1.94*v,y-5.8,1.58+.63*v),(0,y-.29,1.02-.19*v),40,0),
      ((-.14-.33*w,-2.61,.49+.09*w),(-.40,-.58,.19),41,2),
      ((-.47+.17*jump,-2.93-.12*jump,.57+1.51*jump),(-.46,-.54+.37*jump,follow),41-4*jump,2-4*jump),
      ((1.16,-5.02-max(0,f-146)*.031,1.5),(0,-.19-max(0,f-146)*.031,1.16),43,0)]
    def mix(a,b,t):
        return tuple(Vector(x).lerp(Vector(y),t) if i<2 else x+(y-x)*t for i,(x,y) in enumerate(zip(a,b)))
    shot=mix(shots[0],shots[1],ease(f,25,39))
    shot=mix(shot,shots[2],ease(f,74,88))
    shot=mix(shot,shots[3],ease(f,100,109))
    pos,tgt,lens,roll=mix(shot,shots[4],reveal)
    room=ease(f,25,35)-ease(f,39,54)
    tgt.x+=.105*room
    return pos,tgt,lens+3.5*room,roll
cam=camera_spline.FlyingCameraSpline(f_start=0,f_end=N-1)
cam.eval_at=path
cam.add_impact_kick(128,.012,.016,.46,6)
cam.bake(sc)
def clock(f):
    if f<75:return f
    if f<91:return 75+(f-75)-(f-75)**2/32
    if f<142:return 83
    if f<158:return 83+(f-142)**2/32
    return 91+f-158
for tag,s in [('boss',-1),('doctor',1)]:
    c=cast.build(tag,tag,light_state=light)
    if s<0:
        boss=c
        for obj in c['head'].children:
            if "Whisker" in obj.name:
                for f,dz in [(0,0),(88,0),(96,.012),(120,.012),(126,.019),(149,.019),(161,0)]:
                    obj.location.z=-.010+dz
                    obj.keyframe_insert('location',frame=f)
    events=([(0,'deadpan'),(53,'one_brow_up'),(88,'worried'),(119,'pain_squeezed'),(131,'surprised'),(154,'grumpy')]
        if s<0 else [(0,'neutral'),(61,'skeptical'),(112,'one_brow_up'),(142,'happy')])
    cast_rig.schedule_face_transitions(c,events,0,N-1,auto_blink_interval=0,blink_frames=(45,46) if s<0 else (72,73))
    for f in range(N):
        t=clock(f)
        a=math.tau*(t/26+(.31 if s>0 else 0))
        p=cast_rig.pose_walk_reference(a,.218,.151)
        stop=ease(f,74,91)-ease(f,142,158)
        look=ease(f,42,73)-ease(f,106,126)
        hit=math.exp(-((f-130)/3.7)**2)
        surprise=ease(f,110,122)-ease(f,139,159)
        loc=(s*.51,2.75-4*.218*.96*t/26+(.16 if s==1 else 0),0)
        pitch,roll,yaw=p['head_rot']
        p['head_rot']=(pitch-.026+(.66*(1-ease(f,85,95))-.34)*look+.23*surprise,roll+s*.11*look-.10*surprise,
                       -s*(.19*look+(.51 if s>0 else .08)*ease(f,106,140))-.05*math.sin(a-.4))
        dx,dy,dz=p["hip_offset"]
        p['hip_offset']=(dx,dy,dz-.098*hit-.035*look+.007*math.sin(f*.24)*stop)
        for side,sign in [('l',-1),('r',1)]:
            x,y,z=p[f'foot_{side}_local']
            p[f'foot_{side}_local']=(x,y,.015+(z-.015)*(1-stop))
            p['shoe_pitch_'+side]*=1-stop
            x,y,z=p[f'hand_{side}_local']
            p[f'hand_{side}_local']=(x+sign*.227*surprise,y-.14*surprise,z+.43*surprise)
        cast_rig.set_v12_pose(c,f,root_loc=loc,**p,expected_ground_z=0.)


for f in range(N):
    sc.frame_set(f)
    m=boss['head'].matrix_world
    pos=m@Vector((0,0,.25))
    if f<109:
        move=ease(f,0,77)
        crab.location=(.56-.96*move,-.68,.009+.009*abs(math.sin(f*.59)))
    elif f<128:
        t=(f-109)/19
        v=Vector((-.40,-.68,.009)).lerp(pos,t)
        v.z+=4*1.01*t*(1-t)
        v.y-=.36*math.sin(t*math.pi)
        crab.location=v
    else:
        crab.location=pos
    crab.rotation_euler=(.16*math.sin(f*.47)*ease(f,108,120),.07*math.sin(f*.5),-.17+.24*math.sin(f*.09))
    squat=ease(f,99,108)-ease(f,108,111)+.64*math.exp(-((f-130)/2.4)**2)
    crab.scale=(1+.14*squat,1+.11*squat,1-.32*squat)
    for prop in ('location','rotation_euler','scale'):crab.keyframe_insert(prop,frame=f)
    for leg,sign,j in legs:
        leg.rotation_euler.y=-sign*.23*max(0,math.sin(f*.64+sign*1.55+j*2))*(1-ease(f,75,86))
        leg.keyframe_insert('rotation_euler',frame=f)
    for claw,sign in claws:
        claw.rotation_euler.y=sign*(.31+.28*math.sin(f*.3+sign))
        claw.keyframe_insert('rotation_euler',frame=f)
print('BAKED',flush=True)
full='full' in sys.argv
frames=range(N) if full else (0,26,43,68,91,115,128,142,169)
if "framing" in sys.argv:
    frames=range(26,54)
if "eyeline" in sys.argv:
    frames=range(94,42,-1)
for f in frames:
    dest=out/f'p{f:03}.png'
    if full and 'resume' in sys.argv and dest.exists():continue
    sc.frame_set(f)
    sc.render.filepath=str(dest)
    bpy.ops.render.render(write_still=True)

