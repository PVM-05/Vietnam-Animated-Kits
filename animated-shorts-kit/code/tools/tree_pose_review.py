"""Render an isolated, fixed-camera performance review from an archive rig."""
from pathlib import Path
import sys, json, math


def capture(scene, folder, hero, props, frames):
    import bpy
    from mathutils import Vector
    rig=scene.objects[hero+'_V9ArmL'].parent
    keep={rig,*rig.children_recursive}
    for name in props:
        root=scene.objects[name]
        keep.update([root,*root.children_recursive])
    for obj in scene.objects:
        if obj.type=='LIGHT' and obj.data.type=='SUN':keep.add(obj)
    study=bpy.data.scenes.new('Acting study')
    for obj in keep:
        study.collection.objects.link(obj)
    bpy.context.window.scene=study
    study.render.engine='CYCLES'
    study.cycles.device=scene.cycles.device
    study.cycles.samples=6
    study.cycles.use_denoising=True
    study.cycles.denoiser='OPTIX' if study.cycles.device=='GPU' else 'OPENIMAGEDENOISE'
    study.view_settings.view_transform=scene.view_settings.view_transform
    study.world=bpy.data.worlds.new('Soft skylight')
    study.world.use_nodes=True
    bg=study.world.node_tree.nodes.get('Background')
    bg.inputs[0].default_value=(.63,.78,1.,1.)
    bg.inputs[1].default_value=.88
    # Seamless curved backdrop, real shadows under moving feet.
    profile=[(-9.,0.),(1.6,0.)]
    for j in range(1,25):
        angle=j*math.pi/48
        profile.append((1.6+1.7*math.sin(angle),1.7*(1-math.cos(angle))))
    profile.append((3.3,9.))
    mesh=bpy.data.meshes.new('Cyclorama')
    mesh.from_pydata([(x,y,z) for y,z in profile for x in (-12.,12.)],[],
                       [(i,i+1,i+3,i+2) for i in range(0,len(profile)*2-2,2)])
    for face in mesh.polygons:face.use_smooth=True
    study.collection.objects.link(bpy.data.objects.new('Sweep',mesh))
    mat=bpy.data.materials.new('Powder blue')
    mat.use_nodes=True
    bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    bs.inputs['Base Color'].default_value=(.18,.29,.414,1.)
    bs.inputs['Roughness'].default_value=.85
    mesh.materials.append(mat)
    cam=bpy.data.objects.new('Pose camera',bpy.data.cameras.new('Fixed'))
    study.collection.objects.link(cam)
    study.camera=cam
    cam.data.type='ORTHO'
    cam.data.ortho_scale=2.83
    cam.location=(1.45,-8,1.29)
    cam.rotation_euler=(Vector((.55,.55,1.14))-cam.location).to_track_quat('-Z','Y').to_euler()
    render=study.render
    render.resolution_x,render.resolution_y,render.resolution_percentage=720,720,100
    render.fps=30
    render.use_persistent_data=True
    render.image_settings.file_format='PNG'
    render.image_settings.color_depth='8'
    render.image_settings.compression=10
    folder.mkdir(parents=True,exist_ok=True)
    records=[]
    for f in frames:
        study.frame_set(f)
        data={'frame':f}
        for side in 'LR':
            leg=study.objects[hero+'_V9Leg'+side]
            pts=leg.data.splines[0].points
            data['ankle'+side]=(leg.matrix_world @ pts[2].co.xyz)[:]
            hand=study.objects[hero+'_V9Arm'+side+'_Hand'].matrix_world.translation
            data['grip'+side]=(study.objects['V9_HeroAxe'].matrix_world.inverted() @ hand)[:]
        records.append(data)
        dest=folder/f'{f:04}.png'
        if dest.exists():continue
        render.filepath=str(folder/'temp.png')
        bpy.ops.render.render(write_still=True,scene=study.name)
        (folder/'temp.png').replace(dest)
    (folder/'contacts.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    sys.path.insert(0,str(root))
    from pvm_engine import antigravity as a
    from mathutils import Vector
    doc=json.loads((root/'pvm_engine/examples/tree24.json').read_text())
    doc.update(fps=30)
    a.prepare_archives(doc)
    folder=Path(sys.argv[sys.argv.index('--')+1]).resolve()
    folder.mkdir(parents=True,exist_ok=True)
    scene=a.build_scene(doc['scenes'][0],folder,'proof')
    for obj in scene.objects:
        if obj.type=='LIGHT' and obj.data.type=='SUN':
            obj.data.angle=math.radians(3.)
            obj.data.energy=5.4
            obj.data.color=(1.,.81,.61)
            obj.rotation_euler=Vector((-.6,-.65,.84)).to_track_quat('Z','Y').to_euler()
    capture(scene,folder,'V9_BritishHero',['V9_HeroAxe','V9_RealTreeIntact','V9_RealTreeNotched',
            'V9_CutStump','V9_LaunchingTrunk','V9_FakeTree'],range(116))
