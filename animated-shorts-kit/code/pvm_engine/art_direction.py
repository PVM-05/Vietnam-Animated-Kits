"""V14.2 stylised surfacing, layered set dressing and practical lights."""
import bpy
import math
import random
from mathutils import Vector
from .flow_sets import part,material
from .reference_cast import paint

def grain(name,lo,hi,scale):
    mat=material(name,lo,.73)
    tree=mat.node_tree
    def node(kind):return tree.nodes.new("ShaderNode"+kind)
    link=tree.links.new
    coord=node("TexCoord")
    stretch=node("VectorMath")
    stretch.operation="MULTIPLY"
    stretch.inputs[1].default_value=scale
    link(coord.outputs["Object"],stretch.inputs[0])
    noise=node("TexNoise")
    noise.noise_dimensions='4D'
    noise.inputs["Scale"].default_value=3.7
    noise.inputs["Detail"].default_value=4
    noise.inputs["Distortion"].default_value=.31
    link(stretch.outputs[0],noise.inputs["Vector"])
    link(node("ObjectInfo").outputs["Random"],noise.inputs["W"])
    ramp=node("ValToRGB")
    a,b=ramp.color_ramp.elements
    a.position=.29
    b.position=.72
    a.color=(*lo,1)
    b.color=(*hi,1)
    link(noise.outputs["Fac"],ramp.inputs[0])
    bs=tree.nodes.get("Principled BSDF")
    link(ramp.outputs[0],bs.inputs["Base Color"])
    bump=node("Bump")
    bump.inputs["Strength"].default_value=.21
    bump.inputs["Distance"].default_value=.035
    link(noise.outputs["Fac"],bump.inputs["Height"])
    link(bump.outputs[0],bs.inputs["Normal"])
    return mat

def beam(label,a,b,r,m,parent=None):
    a,b=Vector(a),Vector(b)
    o=part(label,(a+b)*.5,(r,r,(a-b).length*.5),m,"cyl",parent)
    o.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler()
    return o

def light(name,pos,target,power,size,color):
    data=bpy.data.lights.new(name,"AREA")
    data.energy=power
    data.size=size
    data.color=color
    o=bpy.data.objects.new(name,data)
    bpy.context.collection.objects.link(o)
    o.location=pos
    o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()

def tailor(ch,role):
    head=ch["head_mesh"]
    for v in head.data.vertices:
        x,y,z=v.co
        q=max(0,min(1,(-z+.06)/.32))
        v.co.x=x*(1.024+.052*q)-.008*q*q
        v.co.z=z*(.965 if z<0 else 1)+.012*x
    for m in head.modifiers:
        if m.type=="SOLIDIFY":m.thickness=.041
    head.data.update()
    hat=ch.get("helmet")
    if hat:
        for obj in [hat,*hat.children_recursive]:
            for slot in obj.material_slots:
                mat=slot.material
                if not mat or not mat.use_nodes:continue
                for n in mat.node_tree.nodes:
                    if n.type=="MAP_RANGE" and n.inputs["From Min"].default_value>.84:
                        n.inputs["To Max"].default_value=.139
                        n.inputs["From Min"].default_value=.91
                        n.inputs["From Max"].default_value=.979
                    if n.type=="BSDF_PRINCIPLED":
                        n.inputs["Roughness"].default_value=.64
                        n.inputs["Specular IOR Level"].default_value=.19
                    if n.type in ("BSDF_GLOSSY","BSDF_ANISOTROPIC"):
                        n.inputs["Roughness"].default_value=.62
    # Slight taper from curved shoulder to hem. Keep authored jacket UVs.
    torso=ch.get("torso")
    if torso and torso.type=="MESH" and role in ("worker","traveler"):
        lo=min(v.co.z for v in torso.data.vertices)
        hi=max(v.co.z for v in torso.data.vertices)
        for v in torso.data.vertices:
            t=(v.co.z-lo)/max(.001,hi-lo)
            v.co.x*=1.02+.082*t-.078*math.exp(-((t-.44)/.155)**2)+.064*math.exp(-((t-.19)/.13)**2)
            v.co.y*=.95+.048*math.cos(6*t)
            v.co.y-=.026*math.sin(math.pi*t)+.022*t*t
            v.co.x+=.009*math.sin(2*math.pi*t)
        torso.data.update()

def lamp_detail(o,r,metal,gold):
    for z,rad in ((-.96,.68),(-.68,.6),(.7,.61),(.98,.67),(1.07,.45)):
        part("Pressed rim",(0,0,z*r),(r*rad,r*rad,.033*r),gold,"cyl",o)
    part("Chimney",(0,0,1.12*r),(.32*r,.32*r,.11*r),metal,"cyl",o)
    for i in range(8):
        a=math.tau*(i+.5)/8
        x,y=.615*r*math.cos(a),.615*r*math.sin(a)
        beam("Guard",(x,y,-.84*r),(x,y,.84*r),.021*r,metal,o)
        part("Rivet",(1.12*x,1.12*y,-.89*r),(.034*r,)*3,gold,"rock",o)
    part("Latch",(0,-.705*r,-.87*r),(.1*r,.06*r,.093*r),gold,"cyl",o).rotation_euler.x=math.pi/2
    part("Wick",(0,-.591*r,0),(.076*r,.027*r,.36*r),paint("Incandescent",(6,3.3,.93)),"sphere",o)

def dress(scene,sc,props):
    rng=random.Random(scene.get("seed",17)+842)
    wood=grain("Worn planks",(.085,.052,.035),(.42,.26,.138),(.52,9,8))
    bark=grain("Split bark",(.055,.035,.028),(.28,.16,.071),(6,6,.44))
    iron=material("Blued steel",(.055,.074,.101),.37)
    gold=material("Aged brass",(.57,.305,.097),.34)
    world=scene["world"]
    linen=grain("Hemp fibres",(.31,.174,.072),(.84,.70,.44),(19,21,4))
    canvas=grain("Woven sail",(.52,.39,.22),(.87,.75,.53),(17,2,24))
    if world=="harbor":
        sea=grain("Tidal bands",(.017,.15,.27),(.072,.46,.51),(.41,4.8,1))
        nodes=sea.node_tree.nodes
        nodes.get("Principled BSDF").inputs["Roughness"].default_value=.23
        noise=next(n for n in nodes if n.type=='TEX_NOISE')
        w=noise.inputs["W"]
        sea.node_tree.links.remove(w.links[0])
        w.default_value=0
        w.keyframe_insert("default_value",frame=0)
        w.default_value=sc.frame_end/sc.render.fps*.29
        w.keyframe_insert("default_value",frame=sc.frame_end)
    # Build from a snapshot so instances added below are not visited twice.
    trees=[]
    for o in list(sc.objects):
        label=o.name.split('.')[0]
        if label in ("Floor","Panel","Brace","Beam","Post","Trunk","Shaft","Strut"):
            o.data.materials[0]=bark if label in ("Trunk","Beam","Post","Shaft") else wood
        if world=="harbor" and label=="Sea":o.data.materials[0]=sea
        if label in ("Sail","Canvas","Awning") and o.type=="MESH" and o.data.materials:o.data.materials[0]=canvas
        if label=="Pendant":
            x,y,z=o.location
            part("Shade rim",(x,y,z+.025),(.234,.234,.036),iron,"cyl")
            part("Shade cap",(x,y,z+.104),(.147,.147,.082),gold,"cyl")
            part("Socket",(x,y,z+.191),(.06,.06,.069),iron,"cyl")
        if label=="Floor":
            o.scale.y=.978
            # Stagger seams and recessed fixings along the deck.
            x=rng.uniform(-1.45,1.45)
            part("Board seam",(x,o.location.y,.0006),(.005,.169,.00055),bark)
            for dx in (-.052,.052):
                part("Flush nail",(x+dx,o.location.y+.09,.001),(.011,.011,.001),iron,"cyl")
        if label=="Trunk":trees.append(o)
        if world=="workshop" and label in ("Spool","Shelf","Hammer","Shaft") and abs(o.location.x)<1.26:
            o.hide_render=True
        if label=="Fern":
            o.scale=(.64,1,.48)
            o.location.z=.058
    for k,p in scene["props"].items():
        if p["kind"]=="lantern":lamp_detail(props[k],p["radius"],iron,gold)
    if world=="workshop":
        # Recessed glazing, muntins, sill, braces and a cooler pool of daylight.
        glass=paint("Overcast sky",(.88,1.17,1.47))
        part("Window",(0,4.46,2.3),(1.16,.034,1.19),glass)
        distance=paint("Distant warehouses",(.43,.584,.72))
        for j in range(9):
            h=.16+.21*math.sin(2.13*j)**2
            x=-1.04+.26*j
            part("Roofline",(x,4.404,1.13+h),(.128,.012,h),distance)
            if j%3==0:part("Chimney silhouette",(x,4.398,1.44+h),(.04,.015,.33),distance)
        for x in (-1.17,-.58,0,.58,1.17):
            part("Mullion",(x,4.36,2.3),(.034,.06,1.21),bark)
        for z in (1.11,1.92,2.73,3.49):
            part("Transom",(0,4.35,z),(1.22,.065,.033),wood)
        part("Sill",(0,4.27,1.08),(1.27,.2,.064),wood)
        for x in (-2.48,2.48):
            beam("Brace",(x,4.19,3.1),(x*.53,4.19,4.05),.075,bark)
        light("Window light",(0,3.85,2.7),(-.75,-.45,.3),250,1.8,(.61,.79,1))
        part("Bench",(.08,2.24,.91),(1.72,.46,.072),wood)
        for x in (-1.42,1.52):
            for y in (1.91,2.53):part("Bench leg",(x,y,.42),(.081,.077,.43),bark)
        part("Crossbar",(.06,2.15,.23),(1.54,.062,.057),wood)
        for x in (-.94,.045,1.03):
            part("Drawer",(x,1.9,.744),(.471,.09,.09),wood)
            part("Pull",(x,1.797,.75),(.104,.033,.023),iron)
        # A small vise, threaded shaft, plans and a can of tools.
        for x in (-.96,-.65):
            part("Vise jaw",(x,1.89,1.105),(.076,.157,.122),iron)
            part("Jaw pad",(x,1.89,1.214),(.084,.175,.032),gold)
        beam("Screw",(-1.31,1.89,1.06),(-.47,1.89,1.06),.04,iron)
        beam("Handle",(-1.27,1.72,.96),(-1.27,2.06,1.16),.016,gold)
        for i in range(3):
            part("Drawing",(.25,2.12,.99+.004*i),(.43,.23,.002),linen).rotation_euler.z=.11*i
        part("Tin",(1.16,2.16,1.107),(.119,.119,.126),iron,"cyl")
        for i in range(7):
            x=1.16+rng.uniform(-.08,.08)
            beam("File",(x,2.14,1.14),(x+rng.uniform(-.12,.12),2.15+rng.uniform(-.13,.13),rng.uniform(1.36,1.61)),.017,gold if i%2 else wood)
        for j in range(2):
            x=1.48+j*.27
            beam("Offcut",(x,1.31,0),(x-.15,1.54,1.7+.33*j),.073,bark)
        for i in range(32):
            x,y=rng.uniform(-1.16,1.16),rng.uniform(-1.2,1.64)
            if abs(x)<.32:continue
            o=part("Shaving",(x,y,.007),(.056,.011,.005),linen if i%2 else wood,"rock")
            o.rotation_euler.z=rng.random()*math.pi
    if world=="harbor":
        for x in (-1.92,1.92):
            for i in range(4):
                for j in range(3):
                    part("Lashing",(x,1.6+i*2,.64+j*.036),(.119,.119,.091),linen,"ring")
            for j in range(6):
                part("Coil",(x*.64,.8,.025+.031*j),(.27-.015*j,)*2+(.087,),linen,"ring")
            beam("Stay",(x,4.6,3.24),(x,1.6,.75),.014,iron)
            for i in range(3):
                part("Float",(x,2.08+i*.31,.52),(.114,.114,.179),iron,"sphere")
    if world!="workshop":
        light("Cool sky rim",(-1.65,2.31,3.8),(0,0,1),128,2.2,(.79,.88,1))



def walk_flex(ch):
    """Bend the jacket between the hip and collar, keeping its attachment rings fixed."""
    ob=ch.get("torso")
    if not ob or ob.type!="MESH":return
    if ob.data.users>1:ob.data=ob.data.copy()
    if not ob.data.shape_keys:ob.shape_key_add(name="Basis",from_mix=False)
    bend,twist,fold=[ob.shape_key_add(name=name,from_mix=False)
                     for name in ("Weight transfer","Shoulder lag","Fabric compression")]
    for key in (bend,twist,fold):key.slider_min=-1.
    z=[v.co.z for v in ob.data.vertices]
    lo=min(z)
    span=max(.001,max(z)-lo)
    for i,v in enumerate(ob.data.vertices):
        x,y,h=v.co
        u=(h-lo)/span
        w=math.sin(math.pi*u)**2
        bend.data[i].co.x-=.034*w
        bend.data[i].co.z+=.046*x*w
        angle=.139*math.sin(2*math.pi*u)*math.sin(math.pi*u)
        twist.data[i].co.x-=y*angle
        twist.data[i].co.y+=x*angle
        fold.data[i].co.y-=.014*w
        fold.data[i].co.x+=.041*x*w
        fold.data[i].co.z+=.013*math.sin(2*math.pi*u)*w
    return bend,twist,fold
