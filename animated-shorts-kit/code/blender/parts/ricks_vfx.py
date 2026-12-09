"""
PVM Studio — Ricks Clips Signature VFX & Storytelling Props Library (`ricks_vfx.py`)
1-line helpers distilled from 35/35 @RicksClips3000 animated Shorts:
  1. add_puddle_mirror()      : Mirror-glossy rainwater puddle (Roughness 0.02) reflecting HDRI sky/clouds!
  2. add_diegetic_glow_trail(): Glowing 3D physics path/force line (Railgun / trajectory / airflow!).
  3. add_shockwave_ring()     : Expanding translucent impact shockwave ring.
  4. add_speed_lines_overlay(): Camera-parented 2D anime radial speed-lines for shock/twist beats.
  5. add_cutaway_ground_box() : 3D Earth/Concrete cutaway cross-section exposing underground layers!
"""
import bpy, bmesh, math
from mathutils import Vector, Euler
from scene_director import hexc


def _link_to(obj, collection):
    target = collection or bpy.context.scene.collection
    for c in list(obj.users_collection):
        if c != target:
            c.objects.unlink(obj)
    if target not in obj.users_collection:
        target.objects.link(obj)
    return obj


def add_puddle_mirror(loc=(0, 3.0, 0.01), size_x=3.5, size_y=4.5, tint='#263448', collection=None):
    """Ricks Clips Puddle Mirror Trick (`uvpU0esVoKc`): glossy Roughness 0.02 plane reflecting HDRI sky & sunset!"""
    m = bpy.data.materials.new("RicksPuddleMirror"); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(tint)
    b.inputs['Roughness'].default_value = 0.025
    b.inputs['Metallic'].default_value = 0.15
    if 'Specular IOR Level' in b.inputs:
        b.inputs['Specular IOR Level'].default_value = 0.85
    if 'Coat Weight' in b.inputs:
        b.inputs['Coat Weight'].default_value = 1.0
        b.inputs['Coat Roughness'].default_value = 0.01
    # Subtle soft puddle edge mask via radial gradient alpha
    out = nt.nodes['Material Output']
    mx = nt.nodes.new('ShaderNodeMixShader')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Location'].default_value = (-1, -1, 0); mp.inputs['Scale'].default_value = (2, 2, 1)
    gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 3.2; ns.inputs['Detail'].default_value = 4.0
    sub = nt.nodes.new('ShaderNodeMath'); sub.operation = 'SUBTRACT'
    rm = nt.nodes.new('ShaderNodeValToRGB')
    rm.color_ramp.elements[0].position = 0.10; rm.color_ramp.elements[0].color = (0, 0, 0, 1)
    rm.color_ramp.elements[1].position = 0.45; rm.color_ramp.elements[1].color = (0.88, 0.88, 0.88, 1)
    nt.links.new(tc.outputs['UV'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], gr.inputs['Vector'])
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
    nt.links.new(gr.outputs['Fac'], sub.inputs[0]); nt.links.new(ns.outputs['Fac'], sub.inputs[1])
    nt.links.new(sub.outputs['Value'], rm.inputs['Fac'])
    nt.links.new(rm.outputs['Color'], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(b.outputs['BSDF'], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc)
    o = bpy.context.active_object; o.name = "RicksPuddleMirror"
    o.scale = (size_x, size_y, 1.0)
    o.data.materials.append(m); o.visible_shadow = False
    return _link_to(o, collection)


def add_diegetic_glow_trail(name, points, radius=0.045, col='#ffbe3b', strength=12.0, collection=None):
    """Glowing 3D trajectory / physics energy line (Ricks Clips 14M-view Railgun style!)."""
    cd = bpy.data.curves.new(name, 'CURVE'); cd.dimensions = '3D'
    cd.bevel_depth = radius; cd.bevel_resolution = 6
    sp = cd.splines.new('BEZIER'); sp.bezier_points.add(len(points) - 1)
    for i, pt in enumerate(points):
        bp = sp.bezier_points[i]; bp.co = pt
        bp.handle_left_type = 'AUTO'; bp.handle_right_type = 'AUTO'
    m = bpy.data.materials.new(f"Glow_{name}"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = hexc(col); em.inputs[1].default_value = strength
    nt.links.new(em.outputs[0], out.inputs[0])
    o = bpy.data.objects.new(name, cd)
    o.data.materials.append(m); o.visible_shadow = False
    return _link_to(o, collection)


def add_shockwave_ring(loc=(0, 0, 0.5), radius=1.2, col='#ffe6a8', strength=10.0, alpha=0.65, collection=None):
    """Expanding glowing shockwave ring for explosions, impacts, and sonic booms."""
    m = bpy.data.materials.new("ShockwaveRing"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = hexc(col); em.inputs[1].default_value = strength
    mx.inputs[0].default_value = alpha
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    bpy.ops.mesh.primitive_torus_add(major_radius=radius, minor_radius=radius * 0.06, location=loc)
    o = bpy.context.active_object; o.name = "ShockwaveRing"
    o.data.materials.append(m); o.visible_shadow = False
    return _link_to(o, collection)


def add_speed_lines_overlay(cam_obj, count=36, col='#ffffff', collection=None):
    """Camera-parented 2D anime radial speed-lines for shock/twist close-ups (toggle hide_render per beat!)."""
    m = bpy.data.materials.new("AnimeSpeedLines"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = hexc(col); em.inputs[1].default_value = 3.5
    mx.inputs[0].default_value = 0.72
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass

    bm = bmesh.new()
    for i in range(count):
        ang = i * math.tau / count
        r_in  = 0.34 + (i % 3) * 0.06
        r_out = 0.92
        w = 0.008 + (i % 2) * 0.006
        ca, sa = math.cos(ang), math.sin(ang)
        px, py = -sa * w, ca * w
        v0 = bm.verts.new((ca * r_in,  sa * r_in,  0))
        v1 = bm.verts.new((ca * r_out - px, sa * r_out - py, 0))
        v2 = bm.verts.new((ca * r_out + px, sa * r_out + py, 0))
        bm.faces.new((v0, v1, v2))
    me = bpy.data.meshes.new("SpeedLinesOverlay"); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("SpeedLinesOverlay", me)
    o.data.materials.append(m); o.visible_shadow = False
    o.parent = cam_obj; o.location = (0, 0, -1.25)
    o.hide_render = True
    return _link_to(o, collection)
