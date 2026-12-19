"""Optional Blender look-development pass. Only writes new stills under code/out."""
from pathlib import Path
import sys
import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def quality(scene, width=1080, samples=48):
    scene.render.resolution_x = width
    scene.render.resolution_y = width * 16 // 9
    scene.render.resolution_percentage = 100
    scene.cycles.samples = samples
    scene.cycles.adaptive_threshold = 0.009
    scene.cycles.use_animated_seed = False
    scene.cycles.seed = 0
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    scene.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    scene.cycles.denoising_prefilter = 'ACCURATE'
    scene.render.image_settings.file_format = 'PNG'


def surface(mat, wood=False):
    """Local-space grain and chalk mottling, stable when the camera moves."""
    nt = mat.node_tree
    new, link = nt.nodes.new, nt.links.new
    bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    base = bsdf.inputs['Base Color']
    if base.is_linked:
        raise ValueError(f'Expected plain material: {mat.name}')
    coord = new('ShaderNodeTexCoord')
    mapping = new('ShaderNodeVectorMath')
    mapping.operation = 'MULTIPLY'
    mapping.inputs[1].default_value = (3, 17, 38) if wood else (55, .55, 4.6)
    link(coord.outputs['Generated'], mapping.inputs[0])
    noise = new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 1.0
    noise.inputs['Detail'].default_value = 3.0
    noise.inputs['Roughness'].default_value = .56
    noise.inputs['Distortion'].default_value = .32 if wood else .08
    link(mapping.outputs[0],noise.inputs['Vector'])
    ramp = new('ShaderNodeValToRGB')
    low, high = ramp.color_ramp.elements
    low.position, high.position = .26, .74
    low.color = (.055,.057,.033,1) if wood else (.145,.159,.19,1)
    high.color = (.22,.196,.092,1) if wood else (.37,.385,.42,1)
    link(noise.outputs['Fac'], ramp.inputs[0])
    link(ramp.outputs[0],base)
    bump = new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .19
    bump.inputs['Distance'].default_value = .008 if wood else .016
    link(noise.outputs['Fac'],bump.inputs['Height'])
    link(bump.outputs[0],bsdf.inputs['Normal'])


def softbox(scene, name, pos, target, color, power, size):
    light = bpy.data.lights.new(name, 'AREA')
    light.energy, light.color, light.shape, light.size = power, color, 'DISK', size
    obj = bpy.data.objects.new(name, light)
    scene.collection.objects.link(obj)
    obj.location = pos
    obj.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat('-Z','Y').to_euler()


def ease(t):
    t = min(1., max(0., t))
    return t*t*t*(10+t*(-15+6*t))


def dialogue_camera(scene):
    """Keep both faces in view, then transfer focus in optical power, not distance."""
    cam = scene.camera
    lens = cam.data
    lens.dof.aperture_fstop = 2.4
    # Sample the untouched animation before adding any keys.
    track = []
    for f in range(176,300):
        scene.frame_set(f)
        view = cam.matrix_world.inverted()
        near = -(view @ Vector((-.15,.09,2.34))).z
        far = -(view @ Vector((5.95,24.5,4.475))).z
        focus = ease((f-236)/20)
        # Avoid a focus jump at the handoff between the actors and the horizon.
        distance = 1 / ((1-focus)/max(.5,near) + focus/max(.5,far))
        hold = 1-ease((f-230)/26)
        # Pan with the speaking pair, then land on the distant subject.
        x = -.095*ease((f-176)/58)*hold - .116*(1-hold)
        track.append((f, distance, lens.lens*(1+.105*hold), -.063*hold, x))
    for f, distance, mm, y, x in track:
        lens.dof.focus_distance = distance
        lens.dof.keyframe_insert(data_path='focus_distance',frame=f)
        lens.lens, lens.shift_y, lens.shift_x = mm,y,x
        for field in ('lens','shift_y','shift_x'):
            lens.keyframe_insert(data_path=field,frame=f)


def enhance(scene):
    import math
    for mat in bpy.data.materials:
        if mat.name.endswith('_OliveWood') or mat.name == 'V9_S2ConcreteWall':
            surface(mat,mat.name.endswith('_OliveWood'))
    sun = bpy.data.objects['V9_Shot2Sun'].data
    sun.angle = math.radians(5.4)
    sun.energy = 5.0
    scene.view_settings.exposure = -.24
    softbox(scene,'V98 Amber edge',(.45,.71,3.2),(-.12,0,2.2),(1,.66,.34),65,1.65)
    softbox(scene,'V98 Sky fill',(-1.6,-1.8,3.15),(-.1,0,2.12),(.62,.78,1),44,2.4)
    # Fade illumination with the volume density as well as scattering.
    # Constant volume emission would reveal the straight edges of the domain.
    fog = bpy.data.materials['V9_S2GoldenHaze_Mat'].node_tree
    volume = next(n for n in fog.nodes if n.bl_idname == 'ShaderNodeVolumePrincipled')
    density = volume.inputs['Density'].links[0].from_socket
    gain = fog.nodes.new('ShaderNodeMath')
    gain.operation = 'MULTIPLY'
    gain.inputs[1].default_value = .72
    fog.links.new(density, gain.inputs[0])
    fog.links.new(gain.outputs[0],volume.inputs['Emission Strength'])
    # Use the local linen texture, avoiding periodic wave bands on vertical sides.
    linen = bpy.data.materials['V9_S2CreamBags'].copy()
    linen.name = 'V98_ForegroundLinen'
    for node in linen.node_tree.nodes:
        if node.type == 'MAPPING':
            node.inputs['Scale'].default_value = (1.35,1.35,1.35)
        if node.type == 'MIX' and node.data_type == 'RGBA':
            node.inputs['A'].default_value = (.36,.33,.295,1)
            node.inputs['Factor'].default_value = .78
        if node.type == 'NORMAL_MAP':
            node.inputs['Strength'].default_value = .24
    bpy.data.materials['V9_S2CoarseFgBurlap'].user_remap(linen)
    dialogue_camera(scene)


def main():
    import act1_v9_full as source
    mode, *frames = sys.argv[sys.argv.index('--')+1:]
    frames = [int(f) for f in frames] or [185]
    if mode not in ('base', 'test', 'hero', 'strip') or not all(176 <= f <= 299 for f in frames):
        raise ValueError('Use base/test/hero/strip and frames 176..299')
    dest = HERE.parent / 'out' / 'v98_quality' / mode
    dest.mkdir(parents=True, exist_ok=True)
    scene = source.build_act1_part2_trench(w=1080,h=1920,samples=48,motion_blur=True)
    quality(scene, 540 if mode in ('strip','test') else 1080, 32 if mode in ('strip','test') else 48)
    scene.frame_set(frames[0])
    if mode != 'base':
        enhance(scene)
    import csv
    from bpy_extras.object_utils import world_to_camera_view
    with (dest / 'optics.csv').open('w',newline='') as out:
        writer = csv.writer(out)
        writer.writerow(['frame','focus_m','lens_mm','tree_x','left_x','right_x'])
        for f in range(176,300):
            scene.frame_set(f)
            cam = scene.camera
            xs = [world_to_camera_view(scene,cam,Vector(pt)).x for pt in
                  [(5.95,24.5,4.475),(-.68,.16,2.34),(.38,.02,2.34)]]
            writer.writerow([f,cam.data.dof.focus_distance,cam.data.lens,*xs])
    for f in frames:
        scene.frame_set(f)
        scene.render.filepath = str(dest / f'frame_{f:04d}.png')
        bpy.ops.render.render(write_still=True)
        print('SAVED',scene.render.filepath)

if __name__ == '__main__':
    main()
