"""Optional sun/sky and silhouette treatment for the archive renderer."""
import math


def geometry(sc):
    import bpy
    from mathutils import noise, Vector
    count = 0
    for obj in list(sc.objects):
        if obj.type != 'MESH':
            continue
        helmet = obj.name.startswith(('Brodie3D','Stahlhelm3D'))
        trunk = obj.name.startswith('V9_') and obj.name.endswith('_Trunk') and len(obj.data.vertices)==5088
        stub = '_Stub_' in obj.name and len(obj.data.vertices)==28
        if not (helmet or trunk or stub):
            continue
        if trunk or stub:
            if obj.data.users>1:
                obj.data=obj.data.copy()
            for vert in obj.data.vertices:
                co=vert.co
                if stub:
                    if co.z>0:
                        co.z+=.084*math.sin(39*co.x+27*co.y)+.045*math.sin(105*co.y)
                    continue
                # Preserve mating surfaces, foot and axe contacts across swaps.
                w=max(0.,min(1.,(co.z-1.32)*3,(obj.dimensions.z-co.z)*3))
                if w:
                    d=noise.noise(Vector((co.x*4,co.y*4,co.z*1.9)),noise_basis='PERLIN_NEW')
                    co.xy=co.xy*(1+w*.115*d)
        if stub:
            bevel=obj.modifiers.new('Broken edge','BEVEL')
            bevel.width=.004
            bevel.segments=2
        else:
            sub=obj.modifiers.new('Rounded silhouette','SUBSURF')
            sub.render_levels=2 if helmet else 1
            sub.levels=1
            obj.modifiers.move(len(obj.modifiers)-1,0)
            if trunk:
                tex=bpy.data.textures.new('Split grain','CLOUDS')
                tex.noise_scale=.079
                tex.noise_depth=2
                relief=obj.modifiers.new('Bark relief','DISPLACE')
                relief.texture=tex
                relief.texture_coords='LOCAL'
                relief.strength=.024
        count+=1
    return count


def sky(world, direction):
    tree=world.node_tree
    node,link=tree.nodes.new,tree.links.new
    backgrounds=[n for n in tree.nodes if n.type=='BACKGROUND']
    dot=node('ShaderNodeVectorMath')
    dot.operation='DOT_PRODUCT'
    link(node('ShaderNodeTexCoord').outputs['Generated'],dot.inputs[0])
    dot.inputs[1].default_value=direction
    color=None
    for radius,intensity in ((27,.39),(9,1.15),(2.6,4.2),(.86,35.)):
        fall=node('ShaderNodeMapRange')
        fall.interpolation_type='SMOOTHERSTEP'
        fall.inputs[1].default_value=math.cos(math.radians(radius))
        fall.inputs[2].default_value=math.cos(math.radians(radius*.62)) if radius<1 else 1.
        link(dot.outputs['Value'],fall.inputs[0])
        add=node('ShaderNodeMixRGB')
        add.blend_type='ADD'
        link(fall.outputs[0],add.inputs[0])
        if color is None:add.inputs[1].default_value=(0,0,0,1)
        else:link(color,add.inputs[1])
        add.inputs[2].default_value=(intensity,intensity*.68,intensity*.32,1)
        color=add.outputs[0]
    for bg in backgrounds:
        inp=bg.inputs[0]
        if not inp.is_linked:
            bg.inputs[0].default_value=(.62,.78,1.,1.)
            bg.inputs[1].default_value*=1.27
            continue
        add=node('ShaderNodeMixRGB')
        add.blend_type='ADD'
        add.inputs[0].default_value=1.
        link(inp.links[0].from_socket,add.inputs[1])
        link(color,add.inputs[2])
        link(add.outputs[0],inp)


def light(sc,p,golden=False):
    from mathutils import Vector
    count=geometry(sc)
    if p.style not in ('gold','dawn','clay'):
        return count
    sun=next((o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN'),None)
    if not sun:return count
    fabric(sc)
    if p.name=="1a":scree(sc)
    dawn=p.style=='dawn'
    warm=p.style!='clay'
    direction=(sun.matrix_world.to_3x3() @ Vector((0,0,1))).normalized()
    if p.name=='2a':
        trench(sc,p)
        direction=Vector((-.098,1,.067)).normalized()
        for n in sc.world.node_tree.nodes:
            if n.type=='VECT_MATH' and n.operation=='DOT_PRODUCT':
                n.inputs[1].default_value=direction
    elif p.name in ('1a','1b','6a'):
        direction=Vector((-.84,-.24,.43 if warm else .56)).normalized()
    sun.rotation_euler=direction.to_track_quat('Z','Y').to_euler()
    sun.data.angle=math.radians(1.15)
    sun.data.color=(1.,.717,.407) if warm else (1.,.83,.612)
    sun.data.energy=8.6 if dawn else 7.35
    if golden:
        from . import study_golden
        direction=study_golden.apply(sc,p,sun,direction)
        sun.rotation_euler=direction.to_track_quat('Z','Y').to_euler()
    import bpy
    for mat in bpy.data.materials:
        if not mat.node_tree or not any(t in mat.name for t in ('Brodie','Stahlhelm','HelmetBrass','Uniform')):continue
        for n in mat.node_tree.nodes:
            if n.type!='VECT_MATH':continue
            if n.operation=='DOT_PRODUCT' and not n.inputs[1].is_linked:
                n.inputs[1].default_value=direction
            if n.operation=='ADD' and not n.inputs[0].is_linked and n.inputs[1].is_linked:
                n.inputs[0].default_value=direction
    sky(sc.world,direction)
    sc["solar_direction"]=direction[:]
    for lamp in sc.objects:
        if lamp.type=='LIGHT' and lamp.data.type=='AREA' and 'bounce' in lamp.name.lower():
            lamp.data.color=(.77,.857,1.)
    return count


def trench(sc,p):
    from mathutils import Quaternion
    cam=sc.camera
    for f in range(p.start,p.end+1):
        sc.frame_set(f)
        cam.location.z+=.60
        if cam.rotation_mode=="QUATERNION":
            cam.rotation_quaternion=cam.rotation_quaternion @ Quaternion((1,0,0),-.036)
            cam.keyframe_insert('rotation_quaternion',frame=f)
        else:
            cam.rotation_euler.x-=.036
            cam.keyframe_insert('rotation_euler',frame=f)
        cam.data.lens*=.91
        cam.keyframe_insert('location',frame=f)
        cam.data.keyframe_insert('lens',frame=f)
    for obj in sc.objects:
        if obj.name=='V9_DummyImpactStar':
            for child in obj.children:
                child.scale*=.48
                child.location*=.48
        if obj.name=='V9_DummyFarTree':
            obj.scale*=.62
        if obj.name.startswith('V9_DummyParapet_') and obj.parent and obj.parent.name=='V9_DummyParapet':
            obj.scale.x*=.844
            obj.rotation_euler.y+=.10*math.sin(obj.location.x*18+obj.location.z*9)
        if obj.name=='V9_TrenchSkyFill':
            obj.data.energy=305
            obj.data.color=(1.,.81,.59)

def scree(sc):
    """Small clusters seated directly in the actual terrain."""
    import random,bpy,bmesh
    from mathutils import Vector
    rng=random.Random(471)
    floor=sc.objects.get('V9_Act1CraterMud')
    if floor is None:return
    mesh=bpy.data.meshes.new('Talus')
    obj=bpy.data.objects.new('Flint and clay shards',mesh)
    sc.collection.objects.link(obj)
    for col in ((.16,.094,.048),(.083,.057,.04),(.31,.19,.083),(.12,.108,.098)):
        mat=bpy.data.materials.new('Scree')
        mat.use_nodes=True
        bs=next(n for n in mat.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
        bs.inputs["Base Color"].default_value=(*col,1)
        bs.inputs["Roughness"].default_value=.94
        mesh.materials.append(mat)
    bm=bmesh.new()
    for _ in range(39):
        x,y=rng.uniform(-2.7,2.7),rng.uniform(-1.85,2.9)
        for j in range(10):
            start=Vector((rng.gauss(x,.20),rng.gauss(y,.17),1))
            ok,hit,_,_=floor.ray_cast(floor.matrix_world.inverted() @ start,Vector((0,0,-1)))
            if not ok:continue
            base=floor.matrix_world @ hit
            radius=rng.uniform(.009,.043) * (.53 if j>4 else 1.)
            vs=bmesh.ops.create_icosphere(bm,subdivisions=1,radius=radius)['verts']
            index=rng.randrange(4)
            for v in vs:
                v.co.x*=rng.uniform(.77,1.46)
                v.co.z*=rng.uniform(.29,.68)
                v.co+=base
                for face in v.link_faces:face.material_index=index
    bm.to_mesh(mesh)
    bm.free()


def fabric(sc):
    import bpy
    for mat in bpy.data.materials:
        if not mat.node_tree or not any(s in mat.name.lower() for s in ('bags','burlap','wattle','concretewall','cratermud','trenchfloor','parapet','brodiebronze')):continue
        tree=mat.node_tree
        new,link=tree.nodes.new,tree.links.new
        for bs in list(tree.nodes):
            if bs.type!='BSDF_PRINCIPLED':continue
            coord=new('ShaderNodeTexCoord')
            color=bs.inputs['Base Color']
            normal=bs.inputs['Normal']
            broad=new('ShaderNodeTexNoise')
            broad.inputs['Scale'].default_value=5.6
            broad.inputs['Detail'].default_value=5.
            link(coord.outputs['Object'],broad.inputs[0])
            fine=new('ShaderNodeTexNoise')
            fine.inputs['Scale'].default_value=104
            link(coord.outputs['Object'],fine.inputs[0])
            ramp=new('ShaderNodeValToRGB')
            a,b=ramp.color_ramp.elements
            a.position=.32
            a.color=(.29,.21,.17,1)
            b.position=.66
            b.color=(1.19,1.11,.99,1)
            link(broad.outputs[0],ramp.inputs[0])
            mix=new('ShaderNodeMixRGB')
            mix.blend_type='MULTIPLY'
            mix.inputs[0].default_value=.65
            if color.is_linked:link(color.links[0].from_socket,mix.inputs[1])
            else:mix.inputs[1].default_value=color.default_value[:]
            link(ramp.outputs[0],mix.inputs[2])
            link(mix.outputs[0],color)
            bump=new('ShaderNodeBump')
            bump.inputs['Strength'].default_value=.34
            bump.inputs['Distance'].default_value=.006
            link(fine.outputs[0],bump.inputs['Height'])
            if normal.is_linked:link(normal.links[0].from_socket,bump.inputs['Normal'])
            link(bump.outputs[0],normal)

def optics(image, sun):
    """Sky scatter in screen space, anchored to projected world sun, in BGR."""
    if sun is None:return image
    import cv2 as cv
    import numpy as np
    x,y=sun
    h,w=image.shape[:2]
    if x<-.6 or x>1.6 or y<-.36 or y>1.36:return image
    gy,gx=np.ogrid[:h,:w]
    r2=((gx-w*x)/h)**2+((gy-h*y)/h)**2
    r2=r2.astype('float32')
    rgb=image.astype('float32')/255.
    luma=cv.cvtColor(rgb,cv.COLOR_BGR2GRAY)
    sky=np.clip((luma-.60)*3.8,0,1)
    area=np.exp(-r2/.003)
    visible=float((area*sky).sum()/(area.sum()+1e-5))
    strength=visible*(.28*np.exp(-r2/.038)+.56*area)
    strength+=sky*(.92*np.exp(-r2/.007)+3.4*np.exp(-r2/.00022))
    scatter=np.exp(-strength[:,:,None]*np.array([.88,1.14,1.42],np.float32))
    rgb=1-(1-rgb)*scatter
    return np.clip(rgb*255+.5,0,255).astype('uint8')
