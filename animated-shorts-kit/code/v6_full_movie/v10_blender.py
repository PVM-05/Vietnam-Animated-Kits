"""Apply the V10 profiles to independent Blender scenes without rewriting V9 assets."""
import sys
import math
import importlib
from pathlib import Path

import bpy
from mathutils import Vector

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from v10_plan import BY_NAME, lens_factor
from v98_quality import quality

OUTPUT=HERE.parent/'out'/'v10'/'raw'


def scene_builder(key):
    if key=='1b':
        import v99_beats
        sc=v99_beats.study.build(hold_reaction=True)
        v99_beats.enhance(sc)
        v99_beats.atmosphere(sc)
        v99_beats.OUT=OUTPUT.parent
        v99_beats.compose(sc)
        return sc
    module=importlib.import_module('act'+key[0]+'_v9_full')
    names=sorted(n for n in vars(module) if n.startswith('build_act'+key[0]))
    i=ord(key[1])-97 if len(key)>1 else 0
    builder=getattr(module,names[i])
    print('V10_BUILD',key,builder.__name__,flush=True)
    return builder(w=1080,h=1920,samples=32,motion_blur=True)


def animate_lens(sc,plan):
    # Sample before writing so intermediate keys cannot change the next sample.
    data=sc.camera.data
    if plan.name=='1b':
        return
    frames=range(plan.start,plan.end+1)
    samples=[]
    for f in frames:
        sc.frame_set(f)
        samples.append((f,data.lens*lens_factor(plan,f),data.shift_y+plan.aim_y))
    for f,mm,y in samples:
        if not 4<mm<300:
            raise RuntimeError((plan.name,f,mm))
        data.lens=mm
        data.shift_y=y
        data.keyframe_insert('lens',frame=f)
        data.keyframe_insert('shift_y',frame=f)


def relight(sc,plan):
    if plan.name=='1b':
        return
    sc.view_settings.exposure+=plan.exposure
    # Broader key and indirect bounce give the inked characters softer shadow edges.
    sc.cycles.diffuse_bounces=max(sc.cycles.diffuse_bounces,3)
    for ob in sc.objects:
        if ob.type!='LIGHT':
            continue
        light=ob.data
        if light.type=='SUN':
            light.angle=max(light.angle,math.radians(3.8 if plan.style!='moon' else 5))
        if light.type=='POINT' and plan.style in ('room','interior'):
            light.shadow_soft_size=max(light.shadow_soft_size,.12)
    # A broad bounce behind the lens, placed once so the light never follows a pan.
    sc.frame_set(plan.hero)
    cam=sc.camera.matrix_world
    power,tint={
        'clay':(32,(.82,.88,1)), 'dawn':(46,(1,.86,.68)),
        'moon':(13,(.53,.66,1)), 'gold':(28,(.68,.79,1)),
        'room':(26,(1,.82,.6)), 'interior':(14,(.63,.74,1)),
    }[plan.style]
    source=bpy.data.lights.new('V10 broad bounce','AREA')
    source.energy=power
    source.color=tint
    source.shape='DISK'
    source.size=3.6
    source.specular_factor=.15
    lamp=bpy.data.objects.new('V10 broad bounce',source)
    sc.collection.objects.link(lamp)
    lamp.location=cam @ Vector((1.5,.9,.18))
    lamp.rotation_euler=(cam @ Vector((0,0,-3))-lamp.location).to_track_quat('-Z','Y').to_euler()
    # The face cards keep their authored materials. Increase texture legibility on cloth.
    for m in bpy.data.materials:
        if not m.node_tree or not any(k in m.name.lower() for k in ('burlap','linen','sandbag')):
            continue
        for node in m.node_tree.nodes:
            if node.type=='NORMAL_MAP':
                inp=node.inputs['Strength']
                if not inp.is_linked:
                    inp.default_value=min(.29,inp.default_value*1.3)
            if node.type=='MIX' and node.data_type=='RGBA' and node.blend_type=='MULTIPLY':
                fac=node.inputs['Factor']
                if not fac.is_linked:
                    fac.default_value=min(.65,fac.default_value+.18)


def soften_atmosphere(sc,plan):
    """Smooth luminous spheres and taper density to zero at all six domain faces."""
    if plan.name=='3':
        for obj in sc.objects:
            if obj.type=='MESH' and 'Act3FullMoon' in obj.name:
                for face in obj.data.polygons:
                    face.use_smooth=True
                obj.modifiers.new('Smooth lunar silhouette','SUBSURF').render_levels=2
    if plan.name!='4c':
        return
    for obj in sc.objects:
        if not obj.name.startswith('V9_SurfSmoke_') or obj.type!='MESH':
            continue
        nt=obj.active_material.node_tree
        volume=next(n for n in nt.nodes if n.bl_idname=='ShaderNodeVolumePrincipled')
        density=volume.inputs['Density']
        source=density.links[0].from_socket
        new,link=nt.nodes.new,nt.links.new
        tc=new('ShaderNodeTexCoord')
        centre=new('ShaderNodeVectorMath')
        centre.operation='SUBTRACT'
        centre.inputs[1].default_value=(.5,.5,.5)
        link(tc.outputs['Generated'],centre.inputs[0])
        dist=new('ShaderNodeVectorMath')
        dist.operation='ABSOLUTE'
        link(centre.outputs[0],dist.inputs[0])
        axes=new('ShaderNodeSeparateXYZ')
        link(dist.outputs[0],axes.inputs[0])
        for axis in 'XYZ':
            fade=new('ShaderNodeMapRange')
            fade.interpolation_type='SMOOTHERSTEP'
            fade.clamp=True
            fade.inputs['From Min'].default_value=.31
            fade.inputs['From Max'].default_value=.49
            fade.inputs['To Min'].default_value=1
            fade.inputs['To Max'].default_value=0
            link(axes.outputs[axis],fade.inputs['Value'])
            multiply=new('ShaderNodeMath')
            multiply.operation='MULTIPLY'
            link(source,multiply.inputs[0])
            link(fade.outputs[0],multiply.inputs[1])
            source=multiply.outputs[0]
        link(source,density)


def render(key,frames):
    plan=BY_NAME[key]
    if not frames or not all(plan.start<=f<=plan.end for f in frames):
        raise ValueError((key,frames))
    OUTPUT.mkdir(parents=True,exist_ok=True)
    sc=scene_builder(key)
    sc.frame_start,sc.frame_end=plan.start,plan.end
    quality(sc,1080,32)
    sc.render.fps=30
    sc.render.fps_base=1
    sc.render.use_persistent_data=True
    sc.render.use_motion_blur=True
    sc.render.motion_blur_shutter=.175 if plan.style!='moon' else .135
    relight(sc,plan)
    soften_atmosphere(sc,plan)
    animate_lens(sc,plan)
    for f in frames:
        sc.frame_set(f)
        sc.render.filepath=str(OUTPUT/f'f{f:04}.png')
        bpy.ops.render.render(write_still=True)
        print('V10_SAVED',key,f,flush=True)


if __name__=='__main__':
    key,*frames=sys.argv[sys.argv.index('--')+1:]
    render(key,[int(v) for v in frames])
