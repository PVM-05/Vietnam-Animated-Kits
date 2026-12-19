"""Local space effects. Times are Blender frames. Cue frames are relative to film start."""
import math
import random
import bpy
from mathutils import Vector
from .reference_cast import paint


def window(obj, first, last):
    for f, hide in ((first-1, True), (first, False), (last, False), (last+1, True)):
        obj.hide_render = hide
        obj.keyframe_insert('hide_render',frame=f)
    return obj


def water(center, first, last, size=12, height=.12):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=96,y_subdivisions=96,size=size,location=center)
    sea=bpy.context.object
    sea.name="Rolling water"
    m=bpy.data.materials.new("Storm blue")
    m.use_nodes=True
    shader=m.node_tree.nodes.get("Principled BSDF")
    shader.inputs['Base Color'].default_value=(.016,.11,.21,1)
    shader.inputs['Roughness'].default_value=.22
    sea.data.materials.append(m)
    for poly in sea.data.polygons:
        poly.use_smooth=True
    sea.shape_key_add(name="Basis")
    fps=bpy.context.scene.render.fps
    for angle,length,amp,period in [(0,2.9,1,2.6),(.8,1.25,.38,1.35),(-.6,.58,.16,.83)]:
        for phase in (0,math.pi/2):
            k=sea.shape_key_add(name="Swell",from_mix=False)
            k.slider_min=-1
            for v in k.data:
                x,y,_=v.co
                v.co.z=height*amp*math.sin(math.tau*(x*math.cos(angle)+y*math.sin(angle))/length+phase)
            for f in range(first,last+1):
                k.value=math.cos(math.tau*(f-first)/(period*fps)+phase)
                k.keyframe_insert('value',frame=f)
    return window(sea,first,last)


def rain(center, first, last, width=6, height=4, count=220, seed=1):
    rng=random.Random(seed)
    mat=paint("Rain streak",(.51,.68,.83))
    cd=bpy.data.curves.new("Rain","CURVE")
    cd.dimensions='3D'
    cd.bevel_depth=.003
    cd.materials.append(mat)
    for _ in range(count):
        x,y,z=(rng.uniform(-width/2,width/2),rng.uniform(-width/2,width/2),rng.random()*height)
        s=cd.splines.new('POLY')
        s.points.add(1)
        s.points[0].co=(x,y,z,1)
        s.points[1].co=(x-.035,y,z+rng.uniform(.09,.22),1)
        s.points[1].radius=.14
    fps=bpy.context.scene.render.fps
    layers=[]
    for i in range(2):
        obj=bpy.data.objects.new("Rain",cd)
        bpy.context.collection.objects.link(obj)
        obj.visible_shadow=False
        for f in range(first,last+1):
            dz=(8*(f-first)/fps)%height
            obj.location=Vector(center)+Vector((.2*(dz-i*height),0,i*height-dz))
            obj.keyframe_insert("location",frame=f)
        layers.append(window(obj,first,last))
    return layers


def burst(kind, origin_fn, frame, count=22, seed=8):
    """Sample a moving contact point at birth. Gravity acts in world Z."""
    rgb={'splash':(.52,.85,1),'dust':(.52,.33,.17),'spark':(3,1.4,.13),'smoke':(.28,.29,.34)}
    mat=paint(kind,rgb[kind])
    rng=random.Random(seed)
    fps=bpy.context.scene.render.fps
    objects=[]
    for i in range(count):
        birth=frame+rng.randrange(3)
        origin=Vector(origin_fn(birth))
        angle=rng.random()*math.tau
        floating=kind in ('smoke','dust')
        speed=rng.uniform(.2,.65) if floating else rng.uniform(.5,2)
        vz=rng.uniform(.4,1) if floating else rng.uniform(1,3)
        velocity=Vector((math.cos(angle)*speed,math.sin(angle)*speed,vz))
        duration=rng.uniform(.5,1.4) if floating else 2*vz/9.81
        radius=rng.uniform(.024,.074) if floating else rng.uniform(.007,.023)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=radius)
        o=bpy.context.object
        o.data.materials.append(mat)
        o.visible_shadow=False
        end=birth+round(duration*fps)
        for f in range(birth,end+1):
            t=(f-birth)/fps
            o.location=origin+velocity*t+Vector((0,0,0 if floating else -4.905*t*t))
            u=(f-birth)/max(1,end-birth)
            size=(.5+2*u if floating else 1)*min(1,4*(1-u))
            o.scale=(size,size,size*(1 if floating else 1.7))
            o.keyframe_insert('location',frame=f)
            o.keyframe_insert('scale',frame=f)
        objects.append(window(o,birth,end))
    return objects


def pour(origin_fn, target_fn, first, last, radius=.018):
    cd=bpy.data.curves.new("Pour","CURVE")
    cd.dimensions='3D'
    cd.bevel_depth=radius
    cd.materials.append(paint("Amber",(.94,.47,.06)))
    s=cd.splines.new('POLY')
    s.points.add(15)
    o=bpy.data.objects.new("Stream",cd)
    bpy.context.collection.objects.link(o)
    for f in range(first,last+1):
        a,b=Vector(origin_fn(f)),Vector(target_fn(f))
        for i,p in enumerate(s.points):
            u=i/15
            pos=a.lerp(b,u)
            pos.z=a.z+(b.z-a.z)*u*u
            p.co=(*pos,1)
            p.keyframe_insert("co",frame=f)
    return window(o,first,last)
