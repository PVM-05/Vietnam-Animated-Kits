"""Standalone portrait still from the night sequence."""
from pathlib import Path
import sys, random, math
sys.path.insert(0,str(Path(__file__).parent))
from v10_blender import bpy, Vector, quality, scene_builder, soften_atmosphere, BY_NAME, OUTPUT
import v6_core as core

sc=scene_builder('3')
sc.frame_set(582)
quality(sc,1080,128)
sc.cycles.adaptive_threshold=.004
sc.render.use_motion_blur=False
sc.render.image_settings.color_mode='RGB'
soften_atmosphere(sc,BY_NAME['3'])
cam=sc.camera
cam.animation_data_clear()
cam.data.animation_data_clear()
cam.location=(-.14,-4.63,.73)
cam.rotation_quaternion=(Vector((-.035,.86,1.70))-cam.location).to_track_quat('-Z','Y')
cam.data.lens=24.85
moon=sc.objects['V9_Act3FullMoon']
moon.location=(-6.85,24,15.8)
moon.scale=(1.85,)*3
for ob in sc.objects:
    if ob.type=='LIGHT' and ob.data.type=='SUN':
        ob.data.angle=math.radians(1.9)
def disk(name,loc,point,w,size,color):
    data=bpy.data.lights.new(name,'AREA')
    data.shape='DISK'
    data.size=size
    data.energy=w
    data.color=color
    data.specular_factor=.25
    ob=bpy.data.objects.new(name,data)
    sc.collection.objects.link(ob)
    ob.location=loc
    ob.rotation_euler=(Vector(point)-ob.location).to_track_quat('-Z','Y').to_euler()
disk('Silver rim',(-3.6,3.4,5),(0,.8,1.8),480,2.2,(.32,.53,1))
disk('Cloud reflection',(2.8,-3.6,3.9),(0,.7,1.7),125,3.5,(.67,.75,1))
disk('Lantern bounce',(-.14,-.76,.68),(0,.88,1.55),48,1.25,(1,.48,.14))
rng=random.Random(582)
dust=core.a.make_emis_mat('Suspended gold',(1,.52,.13),strength=3.4)
for i in range(50):
    a=rng.uniform(-math.pi,0)
    r=rng.uniform(.56,1.09)
    loc=(r*math.cos(a),.84+r*math.sin(a),.14+1.54*rng.random()**2)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=rng.uniform(.002,.009),location=loc)
    ob=bpy.context.object
    ob.scale.z=rng.uniform(1,2.2)
    ob.data.materials.append(dust)
    ob.visible_shadow=False
sc.render.filepath=str(OUTPUT.parent/'Moonfall-0582.png')
bpy.ops.render.render(write_still=True)
