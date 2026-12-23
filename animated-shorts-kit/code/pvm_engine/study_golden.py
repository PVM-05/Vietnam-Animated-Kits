"""Golden low sun, wet earth and shaped clouds for daylight studies."""
import math


def clouds(sc):
    for n in sc.world.node_tree.nodes:
        if n.type=='MAPPING' and n.inputs['Scale'].default_value.y>1.2:
            n.inputs['Scale'].default_value=(.47,.76,1)
        elif n.type=='MAPPING' and abs(n.inputs['Location'].default_value.y+.32)<.001:
            n.inputs['Location'].default_value=(.13,-.14,.069)
        if n.type=='TEX_NOISE':
            n.inputs['Roughness'].default_value=.478
            n.inputs['Detail'].default_value=4.
            n.inputs['Distortion'].default_value=.70
        if n.type=='MAP_RANGE':
            lo,hi=n.inputs['From Min'],n.inputs['From Max']
            if .38<lo.default_value<.50 and .49<hi.default_value<.60:
                lo.default_value,hi.default_value=.423,.488
            if abs(lo.default_value+.02)<.001:
                lo.default_value,hi.default_value=-.076,.143
        if n.type=='MIX' and n.data_type=='RGBA' and not n.inputs['A'].is_linked and not n.inputs['B'].is_linked:
            if n.inputs['B'].default_value[0]>.9:
                n.inputs['A'].default_value=(.123,.139,.283,1)
                n.inputs['B'].default_value=(.91,.946,1.04,1)


def crane_offsets(frame):
    """Arc, height correction, pitch correction and lateral shift for the reveal."""
    t=max(0.,min(1.,(frame-110)/38))
    w=t*t*(3-2*t)
    # A short lead into the turn and longer drift back across the terrain.
    from .study_weight import smooth
    arc=.287*smooth(frame,105,117)-.766*smooth(frame,117,146)
    return arc,-1.76*w,.054*w,-.33*w


def battlefield(sc,p):
    import bpy
    from mathutils import Quaternion
    floor=sc.objects['V9_Act1CraterMud']
    # Extend only the far boundary beyond the oblique camera frustum.
    for v in floor.data.vertices:
        if v.co.x>30:v.co.x+=(v.co.x-30)**2*.42
    sub=floor.modifiers.new('Bank topology','SUBSURF')
    sub.render_levels=2
    sub.levels=1
    d=floor.modifiers.new('Rain channels','DISPLACE')
    tex=bpy.data.textures.new('Eroded banks','CLOUDS')
    tex.noise_scale=.59
    tex.noise_depth=2
    d.texture=tex
    d.strength=.163
    group=floor.vertex_groups.new(name='Banks outside action')
    for v in floor.data.vertices:
        x,y,z=floor.matrix_world @ v.co
        group.add([v.index],min(1,max(0,math.hypot(x,y-.6)-2.25)),'REPLACE')
    d.vertex_group=group.name
    for mat in bpy.data.materials:
        if not mat.node_tree:continue
        for n in mat.node_tree.nodes:
            if 'Act1UnifiedClayMud' in mat.name and n.type=='MAP_RANGE':
                lo,hi=n.inputs['From Min'],n.inputs['From Max']
                if -.16<lo.default_value<-.13:
                    lo.default_value+=.06
                    hi.default_value+=.06
                if lo.default_value>8:
                    lo.default_value,hi.default_value=23,74
            if 'Act1Bark' in mat.name and n.type=='MIX' and n.data_type=='RGBA' and not n.inputs['A'].is_linked:
                n.inputs['A'].default_value=(.156,.073,.032,1)
                n.inputs['B'].default_value=(.98,.78,.53,1)
    # A level surface intersects the displaced banks. No shading normals from dirt.
    mesh=bpy.data.meshes.new('Water table')
    mesh.from_pydata([(-33,-26,0),(33,-26,0),(33,43,0),(-33,43,0)],[],[(0,1,2,3)])
    water=bpy.data.objects.new('Rainwater',mesh)
    sc.collection.objects.link(water)
    water.location.z=-.081
    mat=bpy.data.materials.new('Cold sky in muddy pools')
    mat.use_nodes=True
    mesh.materials.append(mat)
    bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    for k,value in {'Base Color':(.048,.051,.081,1),'Roughness':.092,'Coat Weight':.81,'Coat Roughness':.058}.items():
        bs.inputs[k].default_value=value
    for o in sc.objects:
        if o.parent is not None:continue
        if o.name.startswith('V9_NearX_'):
            # Let sparse timber rails read against the water at the reveal.
            for child in o.children_recursive:
                child.hide_render=True
            o.location.y=-8.7+.48*math.sin(o.location.x*1.5)
            o.rotation_euler.z+=.15*math.sin(o.location.x)
            o.scale.z*=.82
        if o.name.startswith('V9_NearWire'):o.location.y=-12.3
    surface=mat.node_tree
    new,link=surface.nodes.new,surface.links.new
    tex=new('ShaderNodeTexNoise')
    tex.inputs['Scale'].default_value=2.85
    tex.inputs['Detail'].default_value=3.
    mapping=new('ShaderNodeVectorMath')
    mapping.operation='MULTIPLY'
    mapping.inputs[1].default_value=(.32,1.8,1.)
    link(new('ShaderNodeNewGeometry').outputs['Position'],mapping.inputs[0])
    link(mapping.outputs[0],tex.inputs[0])
    ripple=new('ShaderNodeBump')
    ripple.inputs['Strength'].default_value=.29
    ripple.inputs['Distance'].default_value=.029
    link(tex.outputs[0],ripple.inputs['Height'])
    link(ripple.outputs[0],bs.inputs['Normal'])
    field_detail(sc)
    from mathutils import Vector
    pivot=Vector((-.82,.85,0))
    # Align the defensive line with the final view while leaving the cast in place.
    turn=Quaternion((0,0,1),-.455)
    for obj in sc.objects:
        if not obj.parent and obj.name.startswith('V9_Act1FarmlandHorizon'):
            obj.scale.x*=1.6
        if obj.parent or not obj.name.startswith(('V9_FarX_', 'V9_FarTrenchParapet','V9_Act1CC0TeleLine','V9_NearWire','Leaning pickets','V9_Act1WireField')):continue
        obj.location=pivot+turn @ (obj.location-pivot)
        obj.rotation_euler=(turn @ obj.rotation_euler.to_quaternion()).to_euler()
    # Broad golden sky reflection, restricted to specular paths on wet surfaces.
    for idx,(x,y,z,width,energy) in enumerate(((3,12,7,14,385),(8,11,4.5,7,235))):
        source=bpy.data.lights.new('Warm cloud reflection','AREA')
        source.shape='RECTANGLE'
        source.size=width
        source.size_y=.72 if idx else 1.6
        source.energy=energy
        source.color=(1.,.56,.186)
        source.diffuse_factor=0.
        source.volume_factor=0.
        panel=bpy.data.objects.new('Amber sky strip',source)
        sc.collection.objects.link(panel)
        panel.location=(x,y,z)
        panel.rotation_euler=(Vector((0,-3,0))-panel.location).to_track_quat('-Z','Y').to_euler()
    cam=sc.camera
    for f in range(105,p.end+1):
        sc.frame_set(f)
        arc,dz,pitch,dx=crane_offsets(f)
        yaw=Quaternion((0,0,1),arc)
        cam.location=pivot+yaw @ (cam.location-pivot)
        cam.location.z+=dz
        cam.location.x+=dx
        cam.keyframe_insert('location',frame=f)
        if cam.rotation_mode=='QUATERNION':
            cam.rotation_quaternion=yaw @ cam.rotation_quaternion @ Quaternion((1,0,0),pitch)
            cam.keyframe_insert('rotation_quaternion',frame=f)
        else:
            rot=yaw @ cam.rotation_euler.to_quaternion() @ Quaternion((1,0,0),pitch)
            cam.rotation_euler=rot.to_euler(cam.rotation_mode,cam.rotation_euler)
            cam.keyframe_insert('rotation_euler',frame=f)


def tailor(sc):
    import bpy
    for o in list(sc.objects):
        if o.type!='MESH' or '_Torso3D' not in o.name:continue
        if o.data.users>1:o.data=o.data.copy()
        for v in o.data.vertices:
            x,y,z=v.co
            waist=math.exp(-((z-.255)/.103)**2)
            fold=.027*math.sin(68*z+7*x)*waist
            v.co.x*=1.025-.083*waist+fold
            v.co.y*=1.02-.064*waist+fold
        sub=o.modifiers.new('Tunic drape','SUBSURF')
        sub.render_levels=1
        o.modifiers.move(len(o.modifiers)-1,0)
        trim(sc,o)


def apply(sc,p,sun,direction):
    from mathutils import Vector
    tailor(sc)
    if p.style=='clay':
        clouds(sc)
        sun.data.color=(1.,.649,.332)
        sun.data.energy=10.6
        sun.data.angle=math.radians(1.06)
        direction=Vector((-.53,-.81,.405)).normalized()
    if p.name=='1a':battlefield(sc,p)
    return direction

def field_detail(sc):
    import bpy,bmesh,random
    from mathutils import Vector
    rng=random.Random(774)
    for obj in sc.objects:
        if obj.parent and obj.parent.name=='V9_BallisticChips':
            for v in obj.data.vertices:
                v.co.z*=rng.uniform(.18,.52)
                v.co.y*=rng.uniform(.28,.89)
                v.co.x+=rng.uniform(-.26,.26)
        if obj.name.startswith('V9_NearX_') and not obj.parent:
            obj.scale.x*=rng.uniform(.65,.92)
            obj.rotation_euler.x+=rng.uniform(-.3,.24)
            obj.scale.z*=rng.uniform(.69,.92)
    mesh=bpy.data.meshes.new('Fence hardware')
    ob=bpy.data.objects.new('Leaning pickets and tension wires',mesh)
    sc.collection.objects.link(ob)
    for col,metal in [((.25,.122,.052,1),0),((.077,.056,.049,1),.73)]:
        mat=bpy.data.materials.new('Oxidised wire' if metal else 'Fence oak')
        mat.use_nodes=True
        bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        bs.inputs['Base Color'].default_value=col
        bs.inputs['Metallic'].default_value=metal
        bs.inputs['Roughness'].default_value=.45
        mesh.materials.append(mat)
    bm=bmesh.new()
    def rod(a,b,r,metal=0):
        axis=b-a
        verts=bmesh.ops.create_cone(bm,segments=6,cap_ends=True,radius1=r,radius2=r*.91,depth=axis.length)['verts']
        q=axis.to_track_quat('Z','Y')
        for v in verts:
            v.co=q @ v.co+(a+b)*.5
            for face in v.link_faces:face.material_index=metal
    for at,angle in [(-6,.09),(-2.6,-.16),(.74,.13),(4.,-.18)]:
        posts=[]
        for j in range(4):
            base=Vector((at+j*.91,-8.95+angle*j,-.26))
            end=base+Vector((rng.uniform(-.29,.28),rng.uniform(-.2,.2),rng.uniform(1.08,1.48)))
            rod(base,end,.053)
            posts.append(base.lerp(end,.64))
            if j in (0,3):rod(base+Vector((.16,.55,0)),base.lerp(end,.8),.038)
        rod(posts[0],posts[-1],.064)
    for y in (-12.7,-6.15,4.4):
        prev=None
        for i in range(-8,9):
            a=Vector((i*1.44+rng.uniform(-.21,.21),y+rng.uniform(-.29,.29),-.33))
            b=a+Vector((rng.uniform(-.34,.27),rng.uniform(-.12,.16),rng.uniform(.94,1.32)))
            rod(a,b,.037)
            ends=[a.lerp(b,k) for k in (.56,.74,.92)]
            if prev:
                for u,v in zip(prev,ends):
                    m=u.lerp(v,.5)-Vector((0,0,rng.uniform(.018,.086)))
                    rod(u,m,.008,1)
                    rod(m,v,.008,1)
                    for pt in (m,m.lerp(v,.56),m.lerp(u,.46)):
                        off=Vector((.025,.024,.045))
                        rod(pt-off,pt+off,.006,1)
            prev=ends
    bm.to_mesh(mesh)
    bm.free()


def trim(sc,torso):
    """Raised folded collar with two seam lines on the existing skinned tunic."""
    import bpy
    curve=bpy.data.curves.new('Collar piping','CURVE')
    curve.dimensions='3D'
    curve.bevel_depth=.006
    curve.bevel_resolution=2
    obj=bpy.data.objects.new('Stitched collar',curve)
    sc.collection.objects.link(obj)
    obj.parent=torso
    mat=bpy.data.materials.new('Waxed thread')
    mat.use_nodes=True
    bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    bs.inputs['Base Color'].default_value=(.124,.068,.022,1)
    curve.materials.append(mat)
    r=max(v.co.x for v in torso.data.vertices)
    for sign in (-1,1):
        line=curve.splines.new('POLY')
        points=[(.02,.536),(.33,.48),(.58,.558),(.29,.605),(.02,.536)]
        line.points.add(len(points)-1)
        for pt,(x,z) in zip(line.points,points):
            depth=math.sqrt(max(.01,1-x*x-(max(0,z-.504)/.196)**2))
            pt.co=(sign*x*r,-.82*r*depth-.005,z,1)
    driver=obj.driver_add('hide_render').driver
    var=driver.variables.new()
    var.name='hidden'
    var.type='SINGLE_PROP'
    var.targets[0].id=torso
    var.targets[0].data_path='hide_render'
    driver.expression='hidden'

def grade_sun(frame):
    """Lift red clay midtones and roll off near-white clouds in BGR."""
    import numpy as np
    image=frame.astype('float32')/255
    b,g,r=np.moveaxis(image,-1,0)
    clay=np.clip((r-b-.017)*7,0,1)*np.clip((r-g)*9,0,1)
    mid=np.clip((r-.04)*5,0,1)*np.clip((.94-r)*2.1,0,1)
    silver=np.clip((b-r)*6,0,1)*np.clip((.56-b)*6,0,1)*np.clip((b-.07)*6,0,1)
    cloud=np.clip((b-.75)*5,0,1)*np.clip((g-.64)*4,0,1)*np.clip((r-.54)*4,0,1)
    # Lift reddish midtones toward amber without pushing white faces.
    image+=(clay*mid)[:,:,None]*np.array([.025,.092,.18],np.float32)
    image+=silver[:,:,None]*np.array([.093,.054,.042],np.float32)
    image-=cloud[:,:,None]*np.array([.017,.068,.083],np.float32)
    return np.clip(image*255+.5,0,255).astype('uint8')
