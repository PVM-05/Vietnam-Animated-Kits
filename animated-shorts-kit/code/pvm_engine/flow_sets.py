"""Reusable Blender sets, depth layers and movable props for directed episodes."""
import bpy
import math, random
from . import reference_cast, scratch_world, world_kit

def material(name,rgb,rough=.6):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(*rgb,1)
    bs.inputs['Roughness'].default_value=rough
    return m

def part(name,xyz,dims,mat,shape="box",parent=None):
    if shape=="box":
        bpy.ops.mesh.primitive_cube_add(size=2)
    elif shape=="cyl":
        bpy.ops.mesh.primitive_cylinder_add(vertices=24)
    elif shape=="ring":
        bpy.ops.mesh.primitive_torus_add(major_radius=.83,minor_radius=.17,major_segments=32,minor_segments=8)
    else:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2 if shape=='rock' else 4)
    o=bpy.context.object
    o.name=name
    o.parent=parent
    o.location=xyz
    for v in o.data.vertices:
        for i in range(3):v.co[i]*=dims[i]
    if shape=='box':
        bevel=o.modifiers.new("Rounded edges","BEVEL")
        bevel.width=min(.018,min(dims)*.24)
        bevel.segments=2
    if shape=="sphere":
        for p in o.data.polygons:p.use_smooth=True
    o.data.materials.append(mat)
    return o

def palette():
    return dict(wood=scratch_world.make_wood_mat("Honey wood",(.15,.062,.03),(.32,.16,.083)),
                iron=material('Iron',(.054,.073,.09),.27),brass=material('Brass',(.67,.36,.09),.31),
                red=material('Ochre red',(.74,.056,.021)),teal=material('Sea glass',(.022,.22,.23)),
                light=reference_cast.paint('Filament',(4,1.8,.41)))

def prop(key,p,m):
    kind,r=p['kind'],p['radius']
    if kind=='asset':
        return world_kit.spawn_prop(p['asset_id'],key,loc=p['at'],target_height=r*2,with_ink=True)
    body=material(key,p['color']) if 'color' in p else m['red']
    if kind=='letter':
        paper=material(key+' ivory',(.95,.79,.48))
        ink=material(key+' sepia',(.25,.12,.055))
        o=part(key,p['at'],(r,.045*r,.64*r),paper)
        for sign in (-1,1):
            edge=part('Fold',(.48*r*sign,-.054*r,.26*r),(.594*r,.012*r,.018*r),ink,parent=o)
            edge.rotation_euler.y=-sign*.59
        seal=part('Seal',(0,-.073*r,-.05*r),(.15*r,.025*r,.15*r),m['red'],'sphere',o)
        for j in range(3):
            part('Address',(-.53*r,.054*r,(.31-j*.18)*r),((.31-.05*j)*r,.01*r,.024*r),ink,parent=o)
        return o
    if kind=='ball':
        o=part(key,p['at'],(r,r,r),body,'sphere')
        reference_cast.rig.v6.add_solidify_ink(o,thickness=.014*r)
        part('Seam',(0,0,0),(1.005*r,1.005*r,.13*r),m['brass'],'ring',o)
        return o
    if kind=='wheel':
        o=part(key,p['at'],(r,r,r),m['iron'],'ring')
        for i in range(4):
            spoke=part('Spoke',(0,0,0),(.82*r,.04*r,.04*r),m['brass'],'box',o)
            spoke.rotation_euler.z=i*math.pi/4
        o.rotation_euler.x=math.pi/2
        return o
    if kind=='crate':
        o=part(key,p['at'],(r,r,r),m['wood'])
        for sign in (-1,1):
            for z in (-.82,.82):
                part('Brace',(0,sign*r,z*r),(r,.065*r,.07*r),m['iron'],'box',o)
        part('Strut',(0,-r,0),(1.17*r,.04*r,.07*r),m['brass'],'box',o).rotation_euler.y=.71
        return o
    lamp=kind=='lantern'
    w=r*(.59 if lamp else .76)
    o=part(key,p['at'],(w,w,r),m['light' if lamp else 'wood'],'cyl')
    for sign in (-1,1):
        part("Band",(0,0,r*.9*sign),(w*1.14,w*1.14,.1*r),m['iron'],'cyl',o)
    if lamp:
        for i in range(4):
            a=i*math.pi/2
            part('Guard',(math.cos(a)*w,math.sin(a)*w,0),(.046*r,.046*r,r),m['brass'],'cyl',o)
        part('Handle',(0,0,r*1.21),(.38*r,)*3,m['iron'],'ring',o).rotation_euler.x=math.pi/2
        data=bpy.data.lights.new('Glow','POINT')
        data.energy=18
        data.color=(1,.41,.13)
        lamp_obj=bpy.data.objects.new('Glow',data)
        bpy.context.collection.objects.link(lamp_obj)
        lamp_obj.parent=o
        lamp_obj.location=(0,-w*1.4,0)
    return o

def build(scene):
    m=palette()
    rng=random.Random(scene.get('seed',17))
    for node in m['wood'].node_tree.nodes:
        if node.type=='TEX_WAVE':
            node.bands_direction='Y'
            node.inputs['Scale'].default_value=1.25
        if node.type=='BUMP':node.inputs["Strength"].default_value=.08
    fg,mg,bg=[],[],[]
    world=scene['world']
    if world=="forest" and scene.get("director"):
        from . import woodland
        woodland.build(scene,fg,mg,bg)
    elif world=='forest':
        dirt=scratch_world.make_textured_terrain_mat("Trail",(.09,.04,.019),(.44,.23,.11))
        part("Trail",(0,0,-.06),(24,24,.06),dirt)
        greens=[material("Canopy",c) for c in ((.04,.18,.068),(.16,.33,.08),(.32,.45,.12))]
        for i in range(23):
            x=rng.choice([-1,1])*rng.uniform(1.6,6)
            y=rng.uniform(1.1,10)
            layer=bg if y>4 else mg
            h=rng.uniform(2.7,5.3)
            layer.append(part("Trunk",(x,y,h/2),(.15,.15,h/2),m['wood'],'cyl'))
            for j in range(3):
                part("Crown",(x+.54*(j-1),y,h-.4*abs(j-1)),(1,1,1.15),rng.choice(greens),'rock')
        for i in range(17):
            x=-12+1.5*i
            bg.append(part("Ridge",(x,13+rng.random()*2,-.3),(3,3,rng.uniform(2,4.7)),greens[i%3],'rock'))
        for i in range(30):
            x=rng.choice([-1,1])*rng.uniform(1.05,2.8)
            y=rng.uniform(-2.5,3)
            fg.append(part("Fern",(x,y,.12),(.23,.31,.18),rng.choice(greens),'rock'))
    else:
        for i in range(-16,30):
            part('Floor',(0,i*.36,-.05),(5,.178,.05),m['wood'])
        if world=='workshop':
            for i in range(16):
                bg.append(part('Panel',(0,4.6,.16+i*.32),(6,.07,.159),m['wood']))
            for x in (-2.6,0,2.6):
                for z in (.55,1.47,2.39):
                    mg.append(part('Shelf',(x,4,z),(1.27,.42,.045),m['iron']))
                    for j in range(5):
                        h=rng.uniform(.09,.29)
                        part('Spool',(x-1+j*.45,3.91,z+.046+h),(.14,.14,h),rng.choice(list(m.values())[:5]),'cyl')
                part('Beam',(x-1.26,4,2),(.08,.1,2),m['wood'])
                part('Cord',(x,2.7,3.7),(.01,.01,.88),m['iron'],'cyl')
                part('Pendant',(x,2.7,2.8),(.17,.17,.18),m['light'],'sphere')
        else:
            part("Sea",(0,24,-.54),(80,13,.05),material('Water',(.038,.29,.42),.18))
            for i in range(-8,9):
                bg.append(part("Karst",(i*2,18+rng.random()*4,0),(3,3,rng.uniform(1.4,4)),m["teal"],'rock'))
            for x in (-1.9,1.9):
                for y in (1.6,3.6,5.6,7.6):
                    mg.append(part("Post",(x,y,.45),(.085,.085,.45),m['wood'],'cyl'))
                    part('Cap',(x,y,.9),(.1,.1,.054),m['brass'],'cyl')
                part('Rail',(x,4.6,.72),(.035,3,.032),m['iron'])
                part('Pole',(x,4.6,1.65),(.048,.048,1.65),m['wood'],'cyl')
            for x in (-3.4,3.4):
                part("Hull",(x,7,-.08),(1.7,.75,.41),m["red"],"rock")
                part("Mast",(x,7,1.31),(.043,.043,1.48),m["wood"],"cyl")
                mesh=bpy.data.meshes.new("Canvas")
                mesh.from_pydata([(x,7,.38),(x-1.27,7,.38),(x,7,2.75)],[],[(0,1,2)])
                sail=bpy.data.objects.new("Sail",mesh)
                bpy.context.collection.objects.link(sail)
                mesh.materials.append(material('Linen',(.92,.79,.53)))
            for j in range(14):
                x=-1.82+j*.28
                z=2.85+.1*x*x
                mesh=bpy.data.meshes.new("Flag")
                mesh.from_pydata([(x-.14,4.6,z-.028*x),(x+.14,4.6,z+.028*x),(x+.025,4.58,z-.34)],[],[(0,1,2)])
                flag=bpy.data.objects.new("Flag",mesh)
                bpy.context.collection.objects.link(flag)
                mesh.materials.append([m["red"],m["brass"],m["teal"]][j%3])
        for i,x in enumerate((-1.72,1.83,-2.3,2.39)):
            fg.append(prop("Cargo"+str(i),dict(kind='barrel' if i%2 else 'crate',at=[x,.1+i*.39,.31],radius=.31),m))
    props={k:prop(k,v,m) for k,v in scene['props'].items()}
    return (fg,mg,bg),props

def living_set(scene,sc,fps):
    rng=random.Random(scene.get("seed",17)+103)
    world=scene["world"]
    metal=material("Aged nails",(.104,.094,.107),.38)
    cut=material("Scuffs",(.17,.088,.042))
    moss=material("Reeds",(.19,.34,.065))
    light=material("Sunlit leaves",(.45,.58,.14))
    water=material("Ripple",(.16,.41,.49),.14)
    end=sc.frame_end
    def animate(o,field,axis,amp,speed,phase):
        vec=getattr(o,field)
        origin=vec[axis]
        for f in range(0,end+6,5):
            vec[axis]=origin+amp*math.sin(speed*f/fps+phase)
            o.keyframe_insert(field,index=axis,frame=f)
    if world=="forest" and scene.get("director"):
        for x,y in ((-1.15,.7),(1.14,1.88),(-1.21,3.36)):
            if any(a.get('chore') and math.dist(a['at'][:2],(x,y))<1.5 for a in scene['cast'].values()):continue
            pool=part("Rain pool",(x,y,.002),(.41,.23,.006),water,"sphere")
            pool.rotation_euler.z=rng.uniform(-.7,.7)
    elif world=="forest":
        for i in range(21):
            x=rng.choice((-1,1))*rng.uniform(.84,2.5)
            y=rng.uniform(-2,4)
            for j in range(3):
                h=rng.uniform(.052,.156)
                leaf=part("Blade",(x+.045*j,y,h),(.018,.013,h),rng.choice([moss,light]),"rock")
                leaf.rotation_euler.y=(j-1)*.5
                animate(leaf,"rotation_euler",1,.105,3.2,x+y)
            part("Gravel",(x-.06,y-.04,.017),(.067,.052,.034),cut,"rock")
        for x,y in ((-.92,.42),(1.04,1.4),(-1.2,2.45)):
            part("Mud",(x,y,.004),(.52,.25,.009),cut,"rock")
            part("Puddle",(x,y,.013),(.41,.2,.007),water,"rock")
        for o in list(sc.objects):
            if o.name.startswith("Crown"):animate(o,"rotation_euler",1,.036,2.3,o.location.x)
    else:
        for j in range(-6,11):
            for x in (-1.19,1.19):
                part("Nail",(x,.36*j+.1,.003),(.018,.018,.005),metal,"cyl")
            for i in range(3):
                mark=part("Scratch",(rng.uniform(-1.7,1.7),j*.36+rng.uniform(-.14,.14),.002),
                     (rng.uniform(.05,.25),.004,.002),cut)
                mark.rotation_euler.z=rng.uniform(-.11,.11)
    if world=="workshop":
        for x in (-1.75,1.75):
            for j in range(3):
                part("Shaft",(x+j*.23,3.43,1.97),(.025,.025,.28),cut,"cyl")
                part("Hammer",(x+j*.23,3.43,2.21),(.106,.049,.061),metal)
        for o in list(sc.objects):
            if o.name.startswith("Glow") and o.type=="LIGHT":
                for b in scene["beats"]:
                    if b.get("impact"):
                        f=b["first"]+round((b["frames"]-1)*b.get("hit",.5))
                        for offset,energy in ((-1,18),(0,36),(3,3),(7,15)):
                            o.data.energy=energy
                            o.data.keyframe_insert("energy",frame=f+offset)
    if world=="harbor":
        for o in list(sc.objects):
            if o.name.startswith("Flag"):animate(o,"location",1,.09,4.1,o.data.vertices[0].co.x)
        for j in range(24):
            ripple=part("Wake",(rng.uniform(-7,7),rng.uniform(11.3,16),-.478),
                        (rng.uniform(.2,.94),.041,.021),water,"rock")
            animate(ripple,"location",0,.36,2.3,j)
    if world!="workshop":
        for j in range(3):
            for side in (-1,1):
                wing=part("Swift",(0,8+j,3.08+j*.27),(.15,.035,.021),metal,"rock")
                for v in wing.data.vertices:v.co.x+=side*.14
                for f in range(0,end+4,3):
                    wing.location.x=-3+j*.69+f/fps*1.47
                    wing.rotation_euler.y=side*.63*math.sin(f/fps*12+j)
                    wing.keyframe_insert("location",frame=f)
                    wing.keyframe_insert("rotation_euler",frame=f)
    data=bpy.data.lights.new("Bounce","AREA")
    data.energy=52 if world=="workshop" else 82
    data.size=4
    data.color=(1,.87,.76) if world=="workshop" else (.81,.9,1)
    obj=bpy.data.objects.new("Bounce",data)
    bpy.context.collection.objects.link(obj)
    obj.location=(-1,-2.1,3.3)
    obj.rotation_euler=(-obj.location).to_track_quat("-Z","Y").to_euler()
