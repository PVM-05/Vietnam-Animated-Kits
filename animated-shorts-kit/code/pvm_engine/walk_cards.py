"""Frontal supporting actors from local transparent sheets. Never run their generators."""
from pathlib import Path
import math
import bpy

ROOT = Path(__file__).resolve().parents[3]


def catalog(root=ROOT):
    result = {}
    for folder in ("sheets_office", "sheets_random"):
        for path in sorted((Path(root)/folder/"layers").glob("*_walk0.png")):
            tag = path.stem[:-6]
            frames = [path.with_name(f"{tag}_walk{i}.png") for i in range(8)]
            if tag in result or not all(p.is_file() for p in frames):
                raise ValueError(f"Duplicate or incomplete walk: {tag}")
            result[tag] = frames
    return result


def add_walker(tag, first, last, loc, height=1.9, cycle_frames=24, phase=0,
               camera=None, root=ROOT):
    """Return a movable root. Rotate about Z only, keep the feet at ground level."""
    if last < first or cycle_frames < 8 or height <= 0:
        raise ValueError("Invalid walk duration or height")
    paths = catalog(root)[tag]
    actor = bpy.data.objects.new("Walk_"+tag, None)
    bpy.context.collection.objects.link(actor)
    actor.location = loc
    if camera:
        lock = actor.constraints.new('LOCKED_TRACK')
        lock.target, lock.track_axis, lock.lock_axis = camera, 'TRACK_NEGATIVE_Y', 'LOCK_Z'
    for i, path in enumerate(paths):
        img = bpy.data.images.load(str(path), check_existing=True)
        if tuple(img.size) != (740, 1600) or img.channels != 4:
            raise ValueError(str(path))
        bpy.ops.mesh.primitive_plane_add(size=1)
        obj = bpy.context.object
        obj.name = path.stem
        obj.parent = actor
        obj.location = (0, 0, height*(1563-800)/1600)
        obj.rotation_euler.x = math.pi/2
        obj.scale = (height*740/1600, height, 1)
        mat = bpy.data.materials.new(path.stem)
        mat.use_nodes = True
        nt = mat.node_tree
        nt.nodes.clear()
        tex = nt.nodes.new('ShaderNodeTexImage')
        tex.image = img
        emit = nt.nodes.new('ShaderNodeEmission')
        mix = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(tex.outputs['Color'], emit.inputs[0])
        nt.links.new(tex.outputs['Alpha'], mix.inputs[0])
        nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0], mix.inputs[1])
        nt.links.new(emit.outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs[0])
        obj.data.materials.append(mat)
        obj.visible_diffuse = obj.visible_glossy = False
        previous = None
        for f in range(first-1, last+2):
            hidden = not (first <= f <= last and ((f-first)*8//cycle_frames + phase)%8 == i)
            if hidden != previous:
                for key in ("hide_render", "hide_viewport"):
                    setattr(obj, key, hidden)
                    obj.keyframe_insert(key, frame=f)
                previous = hidden
    return actor
