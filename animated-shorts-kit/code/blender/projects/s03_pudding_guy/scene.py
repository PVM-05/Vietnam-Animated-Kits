# Blender stage, part 1: Ricks Clips EEVEE Look-Dev setup, Sky Gradient, Compositor (Mist + Fog Glow + Warm Lift),
# toon/procedural materials, inverted-hull ink outlines, and Three.js Y-up bmesh geometry helpers.
# Run (after build.py):
#   Proxy QA:   blender -b -P scene.py -- --data data --out frames_proxy --frames 0-449 --engine WORKBENCH --scale 0.5
#   Full 2x SS: blender -b -P scene.py -- --data data --out frames --frames 0-449 --engine EEVEE --scale 2 --samples 16 --resume
#   Demo stills: blender -b -P scene.py -- --demo --out demo --aspect 16:9
import bpy, bmesh, json, math, os, sys, random
from mathutils import Vector, Quaternion, Matrix

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def arg(k, d):
    return argv[argv.index(k) + 1] if k in argv else d

DATA = os.path.abspath(arg('--data', 'out'))
OUT = os.path.abspath(arg('--out', 'frames'))
ENGINE = arg('--engine', 'EEVEE').upper()
SCALE = float(arg('--scale', '1'))
SAMPLES = int(arg('--samples', '16'))
spec = arg('--frames', '0-449')
FR = []
for part in spec.split(','):
    if '-' in part:
        a, b = map(int, part.split('-'))
        FR += list(range(a, b + 1))
    else:
        FR.append(int(part))
RESUME = '--resume' in argv
INKX = float(arg('--ink', '3.4'))
USE_CREASE = '--no-crease' not in argv  # Level-3: ON by default for 100% Ricks Clips 6-12% interior crease ink!
NO_BLUR = '--no-blur' in argv
os.makedirs(OUT, exist_ok=True)
DEMO = '--demo' in argv
FRAMES = [] if DEMO else json.load(open(os.path.join(DATA, 'frames.json')))
ASPECT = arg('--aspect', '9:16')  # '9:16' Shorts or '16:9' Long-form

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.resolution_x, S.render.resolution_y = (
    (int(1080 * SCALE), int(1920 * SCALE)) if ASPECT == '9:16' else (int(1920 * SCALE), int(1080 * SCALE))
)
S.render.fps = 30
S.render.image_settings.file_format = 'JPEG'
S.render.image_settings.quality = 95
S.view_settings.view_transform = 'Standard'
S.view_settings.look = 'None'
S.view_settings.exposure = 0.08

if ENGINE == 'WORKBENCH':  # fast motion proxy for qa_motion.py only
    S.render.engine = 'BLENDER_WORKBENCH'
    S.display.shading.light = 'STUDIO'
    S.display.shading.color_type = 'TEXTURE'
    S.display.render_aa = 'OFF'
elif ENGINE == 'CYCLES':
    S.render.engine = 'CYCLES'
    S.cycles.samples = SAMPLES
    S.cycles.use_denoising = True
    try:
        pref = bpy.context.preferences.addons['cycles'].preferences
        pref.compute_device_type = 'CUDA'
        pref.get_devices()
        for d in pref.devices:
            d.use = True
        S.cycles.device = 'GPU' if any(d.type != 'CPU' for d in pref.devices) else 'CPU'
    except Exception:
        S.cycles.device = 'CPU'
else:
    S.render.engine = 'BLENDER_EEVEE'
    ee = S.eevee
    # Ricks Clips rule: NO SSAO (use_gtao=False) so shadows stay bright (~50%) & colored, never muddy grey!
    # Level-2 upgrade: subtle EEVEE Motion Blur (shutter=0.22) for silky smooth Burst->Drift camera moves!
    for k, v in [
        ('taa_render_samples', SAMPLES),
        ('use_shadows', True),
        ('use_raytracing', True),
        ('shadow_ray_count', 2),
        ('shadow_step_count', 6),
        ('use_gtao', False),
        ('use_motion_blur', not NO_BLUR and not DEMO),
        ('motion_blur_shutter', 0.22),
    ]:
        try:
            setattr(ee, k, v)
        except Exception:
            pass
    try:
        ee.ray_tracing_options.resolution_scale = '2'
    except Exception:
        pass
    if USE_CREASE:
        try:
            S.render.use_freestyle = True
            S.render.line_thickness = 1.9 * SCALE
            fs = S.view_layers[0].freestyle_settings
            fs.crease_angle = math.radians(132)
            ls = fs.linesets[0] if len(fs.linesets) else fs.linesets.new('PVM_Crease')
            ls.select_silhouette = False
            ls.select_border = True
            ls.select_crease = True
            ls.select_edge_mark = False
            ls.linestyle.color = (0.043, 0.039, 0.047)
        except Exception:
            pass

def hexc(h, a=1.0):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (a,)  # sRGB -> linear

# ---------------- world light (real Ricks sky gradient: deep top -> pale horizon) ----------------
W = bpy.data.worlds.new('W')
S.world = W
W.use_nodes = True
_wnt = W.node_tree
bg = _wnt.nodes['Background']
bg.inputs[0].default_value = hexc('#c9b8b0')
bg.inputs[1].default_value = 0.85
_wtc = _wnt.nodes.new('ShaderNodeTexCoord')
_wsep = _wnt.nodes.new('ShaderNodeSeparateXYZ')
_wramp = _wnt.nodes.new('ShaderNodeValToRGB')
_wramp.color_ramp.elements[0].position = 0.0
_wramp.color_ramp.elements[0].color = hexc('#d2e6f7')
_wramp.color_ramp.elements[1].position = 0.55
_wramp.color_ramp.elements[1].color = hexc('#4582d6')
_wnt.links.new(_wtc.outputs['Generated'], _wsep.inputs['Vector'])
_wnt.links.new(_wsep.outputs['Z'], _wramp.inputs['Fac'])
_wnt.links.new(_wramp.outputs['Color'], bg.inputs[0])

# Mist settings (aerial haze fading distant layers toward horizon)
try:
    S.view_layers[0].use_pass_mist = True
    W.mist_settings.start = 16.0
    W.mist_settings.depth = 65.0
    W.mist_settings.falloff = 'QUADRATIC'
except Exception:
    pass

# ---------------- Blender 5.x Compositor (Mist Pass + Fog Glow >=1.35 + Warm Shadow Lift) ----------------
_COMP_MIST_COL = None
_COMP_MIST_STR = None

def setup_compositor():
    global _COMP_MIST_COL, _COMP_MIST_STR
    if ENGINE == 'WORKBENCH':
        return
    try:
        ng = bpy.data.node_groups.new('PVM_Ricks_Comp', 'CompositorNodeTree')
        S.compositing_node_group = ng
        ng.interface.new_socket(name='Image', in_out='OUTPUT', socket_type='NodeSocketColor')
        rl = ng.nodes.new('CompositorNodeRLayers')
        out = ng.nodes.new('NodeGroupOutput')

        # 1. Aerial Mist Pass blend (horizon haze)
        mul = ng.nodes.new('ShaderNodeMath')
        mul.operation = 'MULTIPLY'
        mul.inputs[1].default_value = 0.28
        _COMP_MIST_STR = mul.inputs[1]

        mist_mix = ng.nodes.new('ShaderNodeMix')
        mist_mix.data_type = 'RGBA'
        mist_mix.blend_type = 'MIX'
        mist_mix.inputs[7].default_value = hexc('#cce2f7')
        _COMP_MIST_COL = mist_mix.inputs[7]

        ng.links.new(rl.outputs['Mist'], mul.inputs[0])
        ng.links.new(mul.outputs['Value'], mist_mix.inputs[0])
        ng.links.new(rl.outputs['Image'], mist_mix.inputs[6])

        # 2. Fog Glow ONLY on true emitters (threshold >= 1.35 so flat walls never bloom)
        gl = ng.nodes.new('CompositorNodeGlare')
        try:
            gl.inputs['Type'].default_value = 'Fog Glow'
            gl.inputs['Threshold'].default_value = 1.35
            gl.inputs['Strength'].default_value = 0.35
            gl.inputs['Size'].default_value = 0.65
        except Exception:
            pass
        ng.links.new(mist_mix.outputs[2], gl.inputs['Image'])

        # 3. Warm Lifted Shadows + Subtle Optical Corner Vignette (calibrated to real Ricks Clips frames!)
        cb = ng.nodes.new('CompositorNodeColorBalance')
        try:
            cb.inputs['Type'].default_value = 'Lift/Gamma/Gain'
            cb.inputs[4].default_value = (1.012, 1.003, 1.005, 1.0)  # warm shadow floor ~[32,22,24]
            cb.inputs[6].default_value = (0.96, 0.96, 0.96, 1.0)
            cb.inputs[8].default_value = (1.03, 1.02, 1.01, 1.0)
        except Exception:
            pass
        ng.links.new(gl.outputs['Image'], cb.inputs['Image'])

        # 4. Gentle 4-corner optical vignette (pushes viewer eye to bright white character face in center)
        try:
            em = ng.nodes.new('CompositorNodeEllipseMask')
            em.width = 0.88
            em.height = 0.88
            bl = ng.nodes.new('CompositorNodeBlur')
            try:
                bl.inputs['Size'].default_value = (260 * SCALE, 260 * SCALE)
            except Exception:
                pass
            vmix = ng.nodes.new('ShaderNodeMix')
            vmix.data_type = 'RGBA'
            vmix.blend_type = 'MULTIPLY'
            vmix.inputs[0].default_value = 0.24  # subtle vignette strength
            ng.links.new(em.outputs['Mask'], bl.inputs['Image'])
            ng.links.new(cb.outputs['Image'], vmix.inputs[6])
            ng.links.new(bl.outputs['Image'], vmix.inputs[7])
            ng.links.new(vmix.outputs[2], out.inputs['Image'])
        except Exception:
            ng.links.new(cb.outputs['Image'], out.inputs['Image'])
    except Exception as e:
        print('Compositor setup skipped:', e)

setup_compositor()

def set_sky_gradient(top_hex, hor_hex, strength=0.88, mist_strength=0.26):
    """Enable vertical sky gradient (Ricks look: rich top -> bright horizon) and sync Mist Pass."""
    _wramp.color_ramp.elements[0].color = hexc(hor_hex)
    _wramp.color_ramp.elements[1].color = hexc(top_hex)
    _wnt.links.new(_wramp.outputs['Color'], bg.inputs[0])
    bg.inputs[1].default_value = strength
    if _COMP_MIST_COL is not None:
        _COMP_MIST_COL.default_value = hexc(hor_hex)
    if _COMP_MIST_STR is not None:
        _COMP_MIST_STR.default_value = mist_strength

# 5 calibrated Ricks Clips lighting presets (day, night electric-blue, golden, indoor, crowd)
RICKS_LOOKS = {
    'day':    {'top': '#3372cc', 'hor': '#c8e0f7', 'str': 0.85, 'sun_e': 2.5, 'sun_c': (1.0, 0.96, 0.88), 'mist': 0.24},
    'night':  {'top': '#122668', 'hor': '#264cb8', 'str': 0.95, 'sun_e': 1.1, 'sun_c': (0.45, 0.65, 1.0), 'mist': 0.30},
    'golden': {'top': '#534f9c', 'hor': '#ffb868', 'str': 0.86, 'sun_e': 2.8, 'sun_c': (1.0, 0.74, 0.45), 'mist': 0.26},
    'indoor': {'top': '#d8c2a8', 'hor': '#efe0c8', 'str': 0.42, 'sun_e': 0.60, 'sun_c': (1.0, 0.90, 0.74), 'mist': 0.03},
    'crowd':  {'top': '#3a7ad4', 'hor': '#d2e6fa', 'str': 0.90, 'sun_e': 2.6, 'sun_c': (1.0, 0.97, 0.90), 'mist': 0.22},
}

# ---------------- materials (Ricks Clips 2.5D Cel-Shading via ShaderToRGB -> ColorRamp) ----------------
MATS = {}
def _cel_tint(c_lin, mul_rgb):
    return (min(1.0, c_lin[0] * mul_rgb[0]), min(1.0, c_lin[1] * mul_rgb[1]), min(1.0, c_lin[2] * mul_rgb[2]), 1.0)

def mat_toon(col, rough=0.72, spec=0.08, emit=None, emit_s=0.0, cel=True):
    """Crisp 2-3 tone Ricks Clips Cel-Shading material in EEVEE (warm colored shadows ~50%, never muddy grey)."""
    key = ('t', col, rough, spec, emit, emit_s, cel)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('m_' + col)
    m.use_nodes = True
    nt = m.node_tree
    if ENGINE == 'EEVEE' and cel and not emit:
        nt.nodes.clear()
        out = nt.nodes.new('ShaderNodeOutputMaterial')
        dif = nt.nodes.new('ShaderNodeBsdfDiffuse')
        dif.inputs['Color'].default_value = (1.0, 1.0, 1.0, 1.0)
        s2r = nt.nodes.new('ShaderNodeShaderToRGB')
        cr = nt.nodes.new('ShaderNodeValToRGB')
        c = hexc(col)
        # 3-stop cel ramp calibrated to real Ricks Clips contrast: rich warm shadow -> mid -> vibrant lit
        cr.color_ramp.elements[0].position = 0.22
        cr.color_ramp.elements[0].color = _cel_tint(c, (0.38, 0.32, 0.35))
        e_mid = cr.color_ramp.elements.new(0.40)
        e_mid.color = _cel_tint(c, (0.78, 0.75, 0.77))
        cr.color_ramp.elements[2].position = 0.56
        cr.color_ramp.elements[2].color = _cel_tint(c, (1.04, 1.02, 1.00))
        nt.links.new(dif.outputs['BSDF'], s2r.inputs['Shader'])
        nt.links.new(s2r.outputs['Color'], cr.inputs['Fac'])
        nt.links.new(cr.outputs['Color'], out.inputs['Surface'])
    else:
        b = nt.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = hexc(col)
        b.inputs['Roughness'].default_value = rough
        try:
            b.inputs['Specular IOR Level'].default_value = spec
        except Exception:
            pass
        if emit:
            b.inputs['Emission Color'].default_value = hexc(emit)
            b.inputs['Emission Strength'].default_value = emit_s
    MATS[key] = m
    return m

def mat_metal(col='#d4dce4', rough=0.22, metallic=0.85):
    """Glossy metal material (Ricks rule: only metal/chrome gets crisp specular highlights)."""
    key = ('met', col, rough, metallic)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('met_' + col)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(col)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metallic
    MATS[key] = m
    return m

def mat_planks(col1='#d6b482', col2='#c9a36f', mortar='#4a3423', scale=4.0, rough=0.68):
    """Bright saturated wood-plank toon material (L* ~72-80) with crisp thin dark seams (Ricks/Celyxi style)."""
    key = ('plk', col1, col2, mortar, scale)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('plk_' + col1)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord')
    br = nt.nodes.new('ShaderNodeTexBrick')
    br.offset = 0.5
    br.squash = 1.0
    br.inputs['Color1'].default_value = hexc(col1)
    br.inputs['Color2'].default_value = hexc(col2)
    br.inputs['Mortar'].default_value = hexc(mortar)
    br.inputs['Scale'].default_value = scale
    br.inputs['Mortar Size'].default_value = 0.014
    br.inputs['Mortar Smooth'].default_value = 0.05
    br.inputs['Brick Width'].default_value = 0.95
    br.inputs['Row Height'].default_value = 0.16
    nt.links.new(tc.outputs['Object'], br.inputs['Vector'])
    nt.links.new(br.outputs['Color'], b.inputs['Base Color'])
    MATS[key] = m
    return m

def mat_brick(col1='#c9624a', col2='#b8543d', mortar='#e6dcc8', scale=5.0, rough=0.72):
    """Stylized bright brick/tile toon material with thin mortar lines."""
    key = ('brk', col1, col2, mortar, scale)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('brk_' + col1)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord')
    br = nt.nodes.new('ShaderNodeTexBrick')
    br.offset = 0.5
    br.inputs['Color1'].default_value = hexc(col1)
    br.inputs['Color2'].default_value = hexc(col2)
    br.inputs['Mortar'].default_value = hexc(mortar)
    br.inputs['Scale'].default_value = scale
    br.inputs['Mortar Size'].default_value = 0.018
    br.inputs['Mortar Smooth'].default_value = 0.05
    br.inputs['Brick Width'].default_value = 0.48
    br.inputs['Row Height'].default_value = 0.22
    nt.links.new(tc.outputs['Object'], br.inputs['Vector'])
    nt.links.new(br.outputs['Color'], b.inputs['Base Color'])
    MATS[key] = m
    return m

def mat_ground_textured(col1='#8a8076', col2='#756b62', scale=3.2, rough=0.88):
    """Non-flat outdoor ground (subtle multi-scale dirt/asphalt variation so roads & yards never look like flat plastic)."""
    key = ('gnd', col1, col2, scale)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('gnd_' + col1)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord')
    ns = nt.nodes.new('ShaderNodeTexNoise')
    ns.inputs['Scale'].default_value = scale
    ns.inputs['Detail'].default_value = 5.0
    ns.inputs['Roughness'].default_value = 0.65
    cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position = 0.30
    cr.color_ramp.elements[0].color = hexc(col2)
    cr.color_ramp.elements[1].position = 0.72
    cr.color_ramp.elements[1].color = hexc(col1)
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
    nt.links.new(ns.outputs['Fac'], cr.inputs['Fac'])
    nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    MATS[key] = m
    return m

def mat_emit(col, s=3.0):
    key = ('e', col, s)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('e_' + col)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial')
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value = hexc(col)
    e.inputs[1].default_value = s
    nt.links.new(e.outputs[0], o.inputs[0])
    MATS[key] = m
    return m

IMGS = {}
def img(path):
    if path not in IMGS:
        IMGS[path] = bpy.data.images.load(path, check_existing=True)
    return IMGS[path]

def mat_tex(name, rep=(1, 1), alpha=False, unlit=False, rough=0.62):
    key = ('x', name, rep, alpha, unlit)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('x_' + name)
    m.use_nodes = True
    nt = m.node_tree
    p = os.path.join(DATA, 'tex', name + '.png')
    if not os.path.exists(p):
        return mat_toon('#d9a32e' if name == 'coin' else '#8fbf6a' if name == 'bill' else '#e9e1d2')
    t = nt.nodes.new('ShaderNodeTexImage')
    t.image = img(p)
    if rep != (1, 1):
        tc = nt.nodes.new('ShaderNodeTexCoord')
        mp = nt.nodes.new('ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (rep[0], rep[1], 1)
        nt.links.new(tc.outputs['UV'], mp.inputs[0])
        nt.links.new(mp.outputs[0], t.inputs[0])
    b = nt.nodes['Principled BSDF']
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    if unlit:
        nt.links.new(t.outputs['Color'], b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = 0.12
    if alpha:
        nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
        try:
            m.surface_render_method = 'DITHERED'
        except Exception:
            pass
    MATS[key] = m
    return m

def mat_fade(col, emit=False):
    m = bpy.data.materials.new('f_' + col)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(col)
    b.inputs['Roughness'].default_value = 0.8
    if emit:
        b.inputs['Emission Color'].default_value = hexc(col)
        b.inputs['Emission Strength'].default_value = 1.2
    try:
        m.surface_render_method = 'BLENDED'
    except Exception:
        pass
    return m

def set_alpha(m, a):
    m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = max(0.0, min(1.0, a))

# ink outline (inverted hull): Ricks measured near-black #0b0a0c
INK = bpy.data.materials.new('ink')
INK.use_nodes = True
nt = INK.node_tree
nt.nodes.clear()
_o = nt.nodes.new('ShaderNodeOutputMaterial')
_e = nt.nodes.new('ShaderNodeEmission')
_e.inputs[0].default_value = hexc('#0b0a0c')
_e.inputs[1].default_value = 1.0
_t = nt.nodes.new('ShaderNodeBsdfTransparent')
_g = nt.nodes.new('ShaderNodeNewGeometry')
_mx = nt.nodes.new('ShaderNodeMixShader')
nt.links.new(_g.outputs['Backfacing'], _mx.inputs[0])
nt.links.new(_e.outputs[0], _mx.inputs[1])
nt.links.new(_t.outputs[0], _mx.inputs[2])
nt.links.new(_mx.outputs[0], _o.inputs[0])
try:
    INK.surface_render_method = 'DITHERED'
except Exception:
    pass
INK.use_backface_culling = False
try:
    INK.use_backface_culling_shadow = True
except Exception:
    pass

# ---------------- geometry (built in three.js Y-up coordinates under a root rotated +90 deg on X) ----------------
ROOT = bpy.data.objects.new('ROOT', None)
S.collection.objects.link(ROOT)
ROOT.rotation_euler = (math.pi / 2, 0, 0)

def grp(name, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None)
    S.collection.objects.link(e)
    e.parent = parent or ROOT
    e.rotation_mode = 'ZYX'
    e.location = loc
    e.rotation_euler = rot
    return e

def bm_rotx(bm, ang):
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(ang, 3, 'X'))

def g_box(w, h, d):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, calc_uvs=True)
    bmesh.ops.scale(bm, vec=(w, h, d), verts=bm.verts)
    return bm

def g_cyl(rt, rb, h, seg=20, caps=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=caps, cap_tris=False, segments=seg, radius1=rb, radius2=rt, depth=h, calc_uvs=True)
    bm_rotx(bm, -math.pi / 2)
    return bm

def g_sphere(r, u=16, v=10):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r, calc_uvs=True)
    return bm

def g_plane(w, h):
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)]]
    f = bm.faces.new(vs)
    uv = bm.loops.layers.uv.new()
    for l, c in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        l[uv].uv = c
    return bm

def g_circle(r, seg=48):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new()
    c = bm.verts.new((0, 0, 0))
    ring = [bm.verts.new((math.cos(a) * r, math.sin(a) * r, 0)) for a in [i / seg * 2 * math.pi for i in range(seg)]]
    for i in range(seg):
        f = bm.faces.new([c, ring[i], ring[(i + 1) % seg]])
        for l in f.loops:
            x, y, _ = l.vert.co
            l[uv].uv = (0.5 + x / (2 * r), 0.5 + y / (2 * r))
    return bm

def g_ring(ri, ro, seg=32):
    bm = bmesh.new()
    A = [bm.verts.new((math.cos(i / seg * 2 * math.pi) * ri, math.sin(i / seg * 2 * math.pi) * ri, 0)) for i in range(seg)]
    B = [bm.verts.new((math.cos(i / seg * 2 * math.pi) * ro, math.sin(i / seg * 2 * math.pi) * ro, 0)) for i in range(seg)]
    for i in range(seg):
        bm.faces.new([A[i], B[i], B[(i + 1) % seg], A[(i + 1) % seg]])
    return bm

def g_torus(R, r, tseg=32, rseg=8, arc=2 * math.pi):
    bm = bmesh.new()
    closed = arc >= 2 * math.pi - 1e-6
    n = tseg if closed else tseg + 1
    rows = []
    for i in range(n):
        a = i / tseg * arc
        row = []
        for j in range(rseg):
            b = j / rseg * 2 * math.pi
            row.append(bm.verts.new(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b))))
        rows.append(row)
    for i in range(tseg if closed else tseg):
        A, B = rows[i], rows[(i + 1) % n]
        for j in range(rseg):
            bm.faces.new([A[j], B[j], B[(j + 1) % rseg], A[(j + 1) % rseg]])
    return bm

def g_cone(r, h, seg=12, open_end=False):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=not open_end, cap_tris=True, segments=seg, radius1=r, radius2=0.0, depth=h)
    bm_rotx(bm, -math.pi / 2)
    return bm

def g_octa(r):
    bm = bmesh.new()
    P = [(r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r), (0, 0, -r)]
    v = [bm.verts.new(p) for p in P]
    for a, b, c in [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]:
        bm.faces.new([v[a], v[b], v[c]])
    return bm

def g_tube(pts, r, seg=8):
    bm = bmesh.new()
    rings = []
    for i, p in enumerate(pts):
        p = Vector(p)
        d = (Vector(pts[min(i + 1, len(pts) - 1)]) - Vector(pts[max(i - 1, 0)])).normalized()
        up = Vector((0, 0, 1)) if abs(d.z) < 0.9 else Vector((1, 0, 0))
        n1 = d.cross(up).normalized()
        n2 = d.cross(n1)
        rings.append([bm.verts.new(p + (n1 * math.cos(j / seg * 6.283) + n2 * math.sin(j / seg * 6.283)) * r) for j in range(seg)])
    for i in range(len(rings) - 1):
        for j in range(seg):
            bm.faces.new([rings[i][j], rings[i + 1][j], rings[i + 1][(j + 1) % seg], rings[i][(j + 1) % seg]])
    return bm

MESHES = {}
def obj(name, bm, mats, loc=(0, 0, 0), rot=(0, 0, 0), parent=None, ink=0.012, share=None, smooth=False, shadow=True):
    if share and share in MESHES:
        me = MESHES[share]
    else:
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        if smooth:
            for p in me.polygons:
                p.use_smooth = True
        for m in (mats if isinstance(mats, list) else [mats]):
            me.materials.append(m)
        if ink:
            me.materials.append(INK)
        if share:
            MESHES[share] = me
    o = bpy.data.objects.new(name, me)
    S.collection.objects.link(o)
    o.parent = parent or ROOT
    o.rotation_mode = 'ZYX'
    o.location = loc
    o.rotation_euler = rot
    if ink:
        md = o.modifiers.new('ink', 'SOLIDIFY')
        md.thickness = ink * INKX
        md.offset = 1.0
        md.use_flip_normals = True
        md.use_rim = False
        md.material_offset = len(me.materials) - 1
    if not shadow:
        try:
            o.visible_shadow = False
        except Exception:
            pass
    return o

def _celify_material(m):
    """Convert an imported GLB Principled material into Ricks Clips 2.5D Cel-Shading while preserving base color/texture."""
    if not m or not m.use_nodes or ENGINE != 'EEVEE':
        return
    nt = m.node_tree
    bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'), None)
    if not bsdf or not out:
        return
    base_inp = bsdf.inputs['Base Color']
    src_link = base_inp.links[0].from_socket if base_inp.is_linked else None
    base_col = tuple(base_inp.default_value)
    dif = nt.nodes.new('ShaderNodeBsdfDiffuse')
    dif.inputs['Color'].default_value = (1.0, 1.0, 1.0, 1.0)
    s2r = nt.nodes.new('ShaderNodeShaderToRGB')
    cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position = 0.20
    cr.color_ramp.elements[0].color = (0.50, 0.43, 0.45, 1.0)
    e_mid = cr.color_ramp.elements.new(0.38)
    e_mid.color = (0.83, 0.80, 0.81, 1.0)
    cr.color_ramp.elements[2].position = 0.56
    cr.color_ramp.elements[2].color = (1.02, 1.01, 1.00, 1.0)
    mix = nt.nodes.new('ShaderNodeMix')
    mix.data_type = 'RGBA'
    mix.blend_type = 'MULTIPLY'
    mix.inputs[0].default_value = 1.0
    nt.links.new(dif.outputs['BSDF'], s2r.inputs['Shader'])
    nt.links.new(s2r.outputs['Color'], cr.inputs['Fac'])
    if src_link:
        nt.links.new(src_link, mix.inputs[6])
    else:
        mix.inputs[6].default_value = base_col
    nt.links.new(cr.outputs['Color'], mix.inputs[7])
    nt.links.new(mix.outputs[2], out.inputs['Surface'])

def import_glb_toon(path, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0, parent=None, ink=0.008):
    """Import a CC0 .glb/.gltf model into Y-up world coordinates, auto-applying Ricks Clips Cel-Shading + Inverted-Hull Ink."""
    g = grp('glb_' + os.path.splitext(os.path.basename(path))[0], loc, rot, parent=parent)
    g.scale = (scale, scale, scale) if isinstance(scale, (int, float)) else scale
    if not os.path.exists(path):
        print(f'[WARN] import_glb_toon missing file: {path}')
        return g
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    added = [o for o in bpy.data.objects if o not in before]
    roots = [o for o in added if o.parent is None]
    for r_ in roots:
        r_.parent = g
        r_.rotation_euler = (r_.rotation_euler[0] - math.pi / 2, r_.rotation_euler[1], r_.rotation_euler[2])
    for o in added:
        if o.type != 'MESH' or not o.data:
            continue
        for m in o.data.materials:
            _celify_material(m)
        if ink:
            o.data.materials.append(INK)
            md = o.modifiers.new('ink', 'SOLIDIFY')
            md.thickness = ink * INKX
            md.offset = 1.0
            md.use_flip_normals = True
            md.use_rim = False
            md.material_offset = len(o.data.materials) - 1
    return g

def glow_cone(parent, loc, h=2.4, r_top=0.18, r_bot=1.15, col='#ffbe6b', alpha=0.18):
    """Soft translucent light cone for streetlamps, doorways, and spotlights (iconic Ricks Clips night/indoor depth)."""
    m = mat_fade(col, emit=True)
    set_alpha(m, alpha)
    return obj('gcone', g_cyl(r_top, r_bot, h, 14, caps=False), m, loc, parent=parent, ink=0, smooth=True, shadow=False)

def mesh_from(bm, name='tmp'):
    return bm

R = random.Random(11).random
P2 = math.pi / 2

# Blender stage, part 2: reusable props (rooms, lamps, desks, shelves, books, rounded boxes, a cartoon car).
DARKW = mat_toon('#2a1d16')
def sign_mat(name, lines, bg, fg, w=1024, h=320, border='#f0c75a'):
    # signs are generated by the exporter (tex/<name>.png); fall back to a solid colour
    p = os.path.join(DATA, 'tex', name + '.png')
    return mat_tex(name, unlit=True) if os.path.exists(p) else mat_toon(bg)
def room(parent, w, d, h, wallmat, floormat, ceilcol='#3a2a2a', ink_trim='#e0b04a'):
    obj('fl', g_plane(w, d), floormat, (0, 0, 0), (-P2, 0, 0), parent, ink=0)
    obj('wb', g_plane(w, h), wallmat, (0, h / 2, -d / 2), (0, 0, 0), parent, ink=0)
    obj('wl', g_plane(d, h), wallmat, (-w / 2, h / 2, 0), (0, P2, 0), parent, ink=0)
    obj('wr', g_plane(d, h), wallmat, (w / 2, h / 2, 0), (0, -P2, 0), parent, ink=0)
    obj('NOCEIL', g_plane(w, d), mat_toon(ceilcol), (0, h, 0), (P2, 0, 0), parent, ink=0)
    obj('bb', g_box(w, 0.18, 0.06), mat_toon(ink_trim), (0, 0.09, -d / 2 + 0.03), parent=parent, ink=0.006)
def lamp(parent, x, y, z, energy=80, col=(1.0, 0.88, 0.7), r=0.3):
    L = bpy.data.lights.new('pl', 'POINT'); L.energy = energy; L.color = col; L.shadow_soft_size = r
    lo = bpy.data.objects.new('pl', L); S.collection.objects.link(lo); lo.parent = parent; lo.location = (x, y, z); return lo
def desk(parent, x, z, col='#8a5a34', w=1.0, d=0.6, h=0.72):
    g = grp('desk', (x, 0, z), parent=parent); obj('top', g_box(w, 0.05, d), mat_toon(col), (0, h, 0), parent=g, ink=0.008)
    for sx in (-1, 1):
        for sz in (-1, 1): obj('leg', g_box(0.05, h, 0.05), mat_toon('#4a3020'), (sx * (w / 2 - 0.05), h / 2, sz * (d / 2 - 0.05)), parent=g, ink=0.004)
    return g
def books(parent, x, y, z, n=8, w=0.9):
    cols = ['#b8282b', '#2a4f9c', '#2fa35a', '#e0b04a', '#8a3fd1', '#c98a3a', '#1f6f73']
    for i in range(n): hgt = 0.22 + (i * 37 % 9) / 60; obj('bk', g_box(w / n * 0.9, hgt, 0.18), mat_toon(cols[i % len(cols)]), (x - w / 2 + (i + 0.5) * w / n, y + hgt / 2, z), parent=parent, ink=0.004)
def shelf(parent, x, z, ry=0.0, rows=4, w=1.4):
    g = grp('shelf', (x, 0, z), (0, ry, 0), parent); obj('frame', g_box(w, 2.2, 0.32), mat_toon('#5a3420'), (0, 1.1, -0.04), parent=g, ink=0.01)
    for r in range(rows): obj('board', g_box(w - 0.08, 0.04, 0.3), mat_toon('#8a5a34'), (0, 0.3 + r * 0.5, 0.0), parent=g, ink=0); books(g, 0, 0.32 + r * 0.5, 0.02, 7 + r, w - 0.2)
    return g

# ---- rounded / tapered boxes for the car and props ----
def g_rbox(w, h, d, r=0.05, seg=3, top_x=1.0, top_z=1.0, top_dz=0.0):
    bm = g_box(w, h, d)
    for v in bm.verts:
        if v.co.y > 0: v.co.x *= top_x; v.co.z = v.co.z * top_z + top_dz
    if r > 0:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=r, segments=seg, profile=0.5, affect='EDGES', clamp_overlap=True)
    return bm
def tire(parent, loc, R_=0.34, white=True):
    w = grp('wheel', loc, parent=parent)
    obj('tyre', g_torus(R_ - 0.1, 0.11, 28, 10), mat_toon('#1a1418', 0.8), (0, 0, 0), (0, P2, 0), w, ink=0.008, smooth=True)
    if white: obj('ww', g_torus(R_ - 0.13, 0.035, 28, 6), mat_toon('#f6f3ee'), (0.075, 0, 0), (0, P2, 0), w, ink=0)
    obj('hub', g_cyl(R_ - 0.17, R_ - 0.17, 0.16, 20), mat_toon('#e8edf2', 0.15, 0.95), (0, 0, 0), (0, 0, P2), w, ink=0.004)
    obj('hubs', g_box(0.18, 0.04, 0.03), mat_toon('#d8282f'), (0.085, 0, 0), parent=w, ink=0)   # makes the spin visible
    return w
def make_car(parent, body='#3fc1c9', roof='#f6efe0', loc=(0, 0, 0), ry=0.0):
    car = grp('car', loc, (0, ry, 0), parent)
    B_ = mat_toon(body, 0.28, 0.55); RF = mat_toon(roof, 0.3, 0.4); CH = mat_toon('#eef3f8', 0.12, 0.95); GL = mat_toon('#9fd6f5', 0.08, 0.6, '#9fd6f5', 0.25)
    obj('body', g_rbox(1.9, 0.55, 4.7, 0.16, 4), B_, (0, 0.6, 0), parent=car, ink=0.016)
    obj('belt', g_rbox(1.94, 0.06, 4.5, 0.02, 2), CH, (0, 0.74, 0), parent=car, ink=0)
    obj('cabin', g_rbox(1.66, 0.5, 2.2, 0.08, 3, 0.9, 0.72), GL, (0, 1.1, -0.25), parent=car, ink=0.012)
    obj('roof', g_rbox(1.56, 0.08, 1.72, 0.04, 2), RF, (0, 1.37, -0.25), parent=car, ink=0.01)
    for sx in (-1, 1):
        obj('pillar', g_box(0.06, 0.48, 0.1), RF, (sx * 0.74, 1.1, -0.27), (0.0, 0, 0), car, ink=0.004)
        obj('fin', g_rbox(0.16, 0.34, 1.2, 0.05, 2, 0.6, 0.6, -0.25), B_, (sx * 0.84, 0.92, -1.75), parent=car, ink=0.008)
        obj('tail', g_sphere(0.07, 10, 8), mat_emit('#ff3a3a', 4), (sx * 0.84, 0.95, -2.37), parent=car, ink=0.003)
        obj('hlr', g_torus(0.11, 0.025, 20, 6), CH, (sx * 0.66, 0.7, 2.36), parent=car, ink=0)
        obj('hl', g_sphere(0.1, 12, 10), mat_emit('#fff6c8', 3), (sx * 0.66, 0.7, 2.33), parent=car, ink=0.003)
        obj('stripe', g_box(0.02, 0.1, 2.6), CH, (sx * 0.96, 0.55, 0.2), parent=car, ink=0)
    for z in (2.42, -2.42): obj('bump', g_rbox(2.0, 0.16, 0.16, 0.06, 3), CH, (0, 0.4, z), parent=car, ink=0.006)
    obj('grille', g_box(1.1, 0.22, 0.04), mat_toon('#2a2a30'), (0, 0.58, 2.36), parent=car, ink=0.004)
    for i in range(5): obj('gbar', g_box(1.08, 0.025, 0.03), CH, (0, 0.5 + i * 0.04, 2.38), parent=car, ink=0)
    obj('orn', g_cone(0.04, 0.16, 8), CH, (0, 0.92, 2.15), (P2 * 0.9, 0, 0), car, ink=0.002)
    obj('ant', g_cyl(0.006, 0.006, 0.8, 4), CH, (0.8, 1.2, 1.2), (0.25, 0, 0), car, ink=0)
    wheels = [tire(car, (sx * 0.86, 0.34, z)) for sx in (-1, 1) for z in (1.45, -1.45)]
    return car, wheels


# Blender stage reusable Vietnamese 3D environment builders (Ricks Clips inked EEVEE look)
# Import/include in build.py after b_props.py so any Vietnamese Short (9:16) or Long-form (16:9) set can drop in
# authentic Vietnamese architecture, sidewalk cafes, village houses, karst mountains, and Vietnamese 3D signposts.

def vn_signpost(parent, x, y, z, ry, tex_name, w=2.5, h=1.25):
    sg = grp('vn_sign_' + tex_name, (x, y, z), (0, ry, 0), parent=parent)
    obj('postL', g_cyl(0.07, 0.09, 2.2, 8), mat_toon('#5c3a1e'), (-w * 0.36, 1.1, 0), parent=sg, ink=0.008)
    obj('postR', g_cyl(0.07, 0.09, 2.2, 8), mat_toon('#5c3a1e'), (w * 0.36, 1.1, 0), parent=sg, ink=0.008)
    obj('board', g_rbox(w + 0.14, h + 0.14, 0.14, 0.03, 2), mat_toon('#6b4426'), (0, 1.9, 0), parent=sg, ink=0.012)
    obj('face', g_plane(w, h), mat_tex(tex_name, unlit=True), (0, 1.9, 0.08), parent=sg, ink=0)
    return sg

def vn_tube_house(parent, x, z, floors=3, col='#f0dfb8', awning='#c94a34', ry=0):
    """Authentic Vietnamese narrow tube house (nhà ống) with balcony, AC unit, shuttered windows, and striped awning."""
    hg = grp('vn_tube_house', (x, 0, z), (0, ry, 0), parent=parent)
    w, d, fh = 3.4, 4.2, 2.8
    h = floors * fh
    obj('body', g_rbox(w, h, d, 0.05, 2), mat_toon(col), (0, h * 0.5, 0), parent=hg, ink=0.016)
    # Recessed ground-floor storefront opening (deep recess, not flat sticker!)
    obj('shopDark', g_box(2.5, 2.3, 0.8), mat_toon('#2d3a42'), (0, 1.15, d * 0.5 - 0.35), parent=hg, ink=0.008)
    obj('awning', g_rbox(w + 0.1, 0.14, 1.1, 0.03, 2), mat_toon(awning), (0, 2.55, d * 0.5 + 0.45), (0.35, 0, 0), parent=hg, ink=0.01)
    # Upper floors: balconies + metal railings + AC condenser + windows
    for fl in range(1, floors):
        fy = fl * fh
        obj('balc', g_box(w - 0.2, 0.14, 0.75), mat_toon('#d8cbb0'), (0, fy + 0.08, d * 0.5 + 0.35), parent=hg, ink=0.008)
        obj('rail', g_box(w - 0.24, 0.78, 0.06), mat_toon('#343a40'), (0, fy + 0.52, d * 0.5 + 0.70), parent=hg, ink=0.006)
        obj('winL', g_box(0.85, 1.15, 0.08), mat_toon('#2f7a78'), (-0.75, fy + 1.45, d * 0.5 + 0.02), parent=hg, ink=0.007)
        obj('winR', g_box(0.85, 1.15, 0.08), mat_toon('#ffe9a8', 0.3, 0.3, '#ffe9a8', 0.35), (0.75, fy + 1.45, d * 0.5 + 0.02), parent=hg, ink=0.007)
        if fl == 1:
            obj('acBox', g_rbox(0.62, 0.44, 0.3, 0.02, 2), mat_toon('#e6e8eb'), (1.1, fy + 0.55, d * 0.5 + 0.25), parent=hg, ink=0.007)
    # Rooftop water tank (bồn nước inox) + parapet
    obj('parapet', g_box(w + 0.08, 0.45, d + 0.08), mat_toon(col), (0, h + 0.22, 0), parent=hg, ink=0.012)
    obj('tank', g_cyl(0.42, 0.42, 1.05, 12), mat_toon('#cdd8e0', 0.3, 0.7), (-0.7, h + 0.95, -0.4), parent=hg, ink=0.008)
    return hg

def vn_cafe_sidewalk(parent, x, z, ry=0):
    """Vietnamese sidewalk iced-coffee / trà đá setup: low table, red/blue plastic stools, umbrella, iced coffee cups."""
    cg = grp('vn_cafe', (x, 0, z), (0, ry, 0), parent=parent)
    obj('table', g_rbox(0.85, 0.08, 0.65, 0.02, 2), mat_toon('#3885b8'), (0, 0.52, 0), parent=cg, ink=0.007)
    for lx in (-0.34, 0.34):
        for lz in (-0.24, 0.24):
            obj('tleg', g_cyl(0.03, 0.03, 0.52, 6), mat_toon('#3885b8'), (lx, 0.26, lz), parent=cg, ink=0.004)
    for sx, sz, col in [(-0.72, 0.1, '#d04a34'), (0.72, 0.1, '#d04a34'), (0.0, 0.68, '#2b6aa3')]:
        obj('stool', g_cyl(0.18, 0.22, 0.34, 8), mat_toon(col), (sx, 0.17, sz), parent=cg, ink=0.007)
    # Iced coffee glasses + umbrella
    obj('cup1', g_cyl(0.055, 0.045, 0.14, 8), mat_toon('#8a5228'), (-0.18, 0.63, 0.05), parent=cg, ink=0.004)
    obj('cup2', g_cyl(0.055, 0.045, 0.14, 8), mat_toon('#d6b85a'), (0.18, 0.63, -0.05), parent=cg, ink=0.004)
    obj('pole', g_cyl(0.035, 0.04, 2.35, 8), mat_toon('#555860'), (0, 1.18, -0.45), parent=cg, ink=0.005)
    obj('umb', g_cyl(0.05, 1.35, 0.55, 10), mat_toon('#e07a32'), (0, 2.45, -0.45), parent=cg, ink=0.012)
    return cg

def vn_village_house(parent, x, z, ry=0):
    """Traditional Vietnamese countryside house (nhà cấp 4 mái ngói đỏ có hiên & đèn lồng)."""
    hg = grp('vn_village_house', (x, 0, z), (0, ry, 0), parent=parent)
    obj('wall', g_rbox(6.2, 3.2, 4.2, 0.05, 2), mat_toon('#f2e2c2'), (0, 1.6, 0), parent=hg, ink=0.016)
    obj('roofF', g_rbox(7.0, 0.25, 3.1, 0.05, 2), mat_toon('#c45032'), (0, 3.75, 1.05), (0.42, 0, 0), parent=hg, ink=0.014)
    obj('roofB', g_rbox(7.0, 0.25, 3.1, 0.05, 2), mat_toon('#b5462b'), (0, 3.75, -1.05), (-0.42, 0, 0), parent=hg, ink=0.014)
    obj('porch', g_box(6.4, 0.16, 1.7), mat_toon('#8c6239'), (0, 0.08, 2.8), parent=hg, ink=0.01)
    for px in (-2.7, 0.0, 2.7):
        obj('col', g_cyl(0.1, 0.11, 3.0, 8), mat_toon('#6b4426'), (px, 1.5, 3.4), parent=hg, ink=0.008)
    obj('door', g_box(1.3, 2.1, 0.12), mat_toon('#5c381e'), (0, 1.05, 2.12), parent=hg, ink=0.008)
    for wx in (-1.85, 1.85):
        obj('win', g_box(1.05, 1.05, 0.12), mat_toon('#2f7a78'), (wx, 1.85, 2.12), parent=hg, ink=0.008)
    obj('lantern', g_sphere(0.22, 10, 8), mat_emit('#ffbc42', 2.8), (0, 2.85, 3.1), parent=hg, ink=0.005)
    return hg

def vn_street_row(parent, z=-7.5, count=7, seed=42):
    """Row of varied Vietnamese tube houses extending past both frame edges + power poles & sidewalk curb."""
    r = random.Random(seed)
    cols = ['#f0dfb8', '#e6c89c', '#cfe2de', '#eed6c4', '#dde4c8', '#e8d2b4']
    awns = ['#c94a34', '#2f7a78', '#d98a2b', '#2b6aa3']
    row = grp('vn_street_row', (0, 0, z), parent=parent)
    start_x = -(count - 1) * 1.9
    for i in range(count):
        x = start_x + i * 3.8
        fl = 2 + (i + r.randint(0, 2)) % 3
        vn_tube_house(row, x, (i % 2) * 0.35, floors=fl, col=cols[i % len(cols)], awning=awns[i % len(awns)])
    # Yellow-black curb & utility poles
    obj('curb', g_box(count * 4.4, 0.16, 2.6), mat_toon('#c9c0ae'), (0, 0.08, 3.8), parent=row, ink=0.008)
    for px in (-8.5, 0.0, 8.5):
        obj('epole', g_cyl(0.11, 0.14, 7.2, 8), mat_toon('#6e7075'), (px, 3.6, 4.7), parent=row, ink=0.01)
    return row

def vn_karst_skyline(parent, z=-38, count=13):
    """Limestone karst mountain range wrapping wide beyond both frame edges (zero empty horizon)."""
    kg = grp('vn_karst', (0, 0, z), parent=parent)
    half = count // 2
    for i in range(-half, half + 1):
        mh = 16 + (abs(i * 7) % 14)
        obj('peak', g_cyl(0.6, 10.5, mh, 7), mat_toon('#557f73' if i % 2 else '#6e9696'),
            (i * 11.5, mh * 0.48, -(abs(i) % 3) * 7), parent=kg, ink=0.024)
    return kg

# Blender stage, part 3: 3D FX pool (coins, bills, smoke puffs, sweat drops, shock rings, sparks, a fly). Hidden until a shot uses them.
FXG = grp('FXG')
COINM = [mat_toon('#d9a32e', 0.3, 0.6), mat_tex('coin', rough=0.3)]
COINS = []
for i in range(64):
    o = obj('coin', g_cyl(0.065, 0.065, 0.014, 22), COINM, parent=FXG, ink=0.004, share='coin')
    COINS.append({'o': o, 'r': [R() for _ in range(5)]})
# put the $ texture on the coin caps only (faces whose normal points along the axis)
me = MESHES['coin']
for p in me.polygons: p.material_index = 1 if abs(p.normal.y) > 0.9 else 0
BILLS = [{'o': obj('bill', g_plane(0.2, 0.094), mat_tex('bill'), parent=FXG, ink=0, share='bill'), 'r': [R() for _ in range(4)]} for i in range(12)]
PUFFS = []
for i in range(26):
    m = mat_fade('#f1eadf'); o = obj('puff', g_sphere(1.0, 14, 10), m, parent=FXG, ink=0.0, smooth=True, shadow=False); PUFFS.append({'o': o, 'm': m, 'r': [R(), R(), R()]})
SMOKE, SLAMP, CRASHP = PUFFS[:6], PUFFS[6:14], PUFFS[14:26]
SW = mat_toon('#8fd4ff', 0.15, 0.7)
SWEAT = []
for i in range(2):
    g = grp('drop', parent=FXG); obj('dr', g_sphere(0.03, 12, 10), SW, parent=g, ink=0.004, smooth=True); obj('dc', g_cone(0.029, 0.06, 12), SW, (0, 0.04, 0), parent=g, ink=0.004); SWEAT.append(g)
RINGS = []
for i in range(4):
    m = mat_fade('#7af0ff', emit=True); RINGS.append({'o': obj('ring', g_torus(1.0, 0.06, 40, 8, math.pi * 0.9), m, parent=FXG, ink=0, shadow=False), 'm': m})
TAG = grp('TAG', parent=FXG)
obj('tagp', g_plane(0.3, 0.13), mat_tex('tag', alpha=True, unlit=True), (-0.15, 0, 0), parent=TAG, ink=0)
obj('tags', g_cyl(0.003, 0.003, 0.12, 4), DARKW, (0.02, 0.05, 0), (0, 0, 1.0), TAG, ink=0)
BANG = grp('BANG', parent=FXG); BM = mat_toon('#ffd84a', 0.4)
obj('bang1', g_cyl(0.07, 0.035, 0.32, 14), BM, (0, 0.2, 0), parent=BANG, ink=0.01); obj('bang2', g_sphere(0.05, 12, 10), BM, (0, -0.04, 0), parent=BANG, ink=0.01, smooth=True)
AMB = [{'o': obj('spark', g_octa(1.0), mat_emit('#fff6c8', 5), parent=FXG, ink=0, share='spark', shadow=False), 'p': ((R() - 0.5) * 5, 1.6 + R() * 3, -4 + R() * 5), 'k': R() * 6} for i in range(14)]
FLY = grp('FLY', parent=FXG); obj('flyb', g_sphere(0.018, 10, 8), mat_toon('#1a1418'), parent=FLY, ink=0.003)
WM = mat_fade('#e8f4ff'); set_alpha(WM, 0.8)
WINGS = [obj('wing', g_plane(0.03, 0.018), WM, (s * 0.016, 0.01, 0), parent=FLY, ink=0, shadow=False) for s in (-1, 1)]

# ---------------- key light ----------------
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); S.collection.objects.link(sun)
sun.data.energy = 2.2; sun.data.color = (1.0, 0.95, 0.88); sun.data.angle = math.radians(12); sun.rotation_euler = (math.radians(38), 0, math.radians(-35))
fill = bpy.data.objects.new('fill', bpy.data.lights.new('fill', 'AREA')); S.collection.objects.link(fill)
fill.data.energy = 155; fill.data.size = 6; fill.data.color = (0.85, 0.9, 1.0); fill.location = (0, -9, 4); fill.rotation_euler = (math.radians(70), 0, 0)

# Blender stage, part 4 (s03_pudding_guy): 4 richly detailed 3D sets for "The Pudding Guy" (California 1999)
# Sets: 'supermarket' (X=0), 'livingroom' (X=60), 'foodbank' (X=120), 'sky_finale' (X=-60)
SETS = {}
SET_X = {}
SET_LOOK = {}

def _pudding_cup(parent, loc, scale=1.0, share_prefix='pud'):
    """Recognizable 3D chocolate pudding cup: tapered brown cup, red label band, shiny silver foil lid."""
    g = grp('pudding', loc, parent=parent)
    g.scale = (scale, scale, scale)
    obj('cup', g_cyl(0.085, 0.068, 0.11, 10), mat_toon('#6b3e26', 0.55), (0, 0.055, 0), parent=g, ink=0.005, share=share_prefix+'_c')
    obj('band', g_cyl(0.082, 0.075, 0.042, 10), mat_toon('#d63b2f', 0.5), (0, 0.06, 0), parent=g, ink=0, share=share_prefix+'_b')
    obj('lid', g_cyl(0.092, 0.092, 0.012, 10), mat_metal('#dce4ec', 0.25, 0.8), (0, 0.115, 0), parent=g, ink=0.004, share=share_prefix+'_l')
    return g

def _pudding_tower(parent, x, z, cols=3, rows=4, cup_scale=1.55):
    """Stacked pyramid of 3D pudding cups (each layer slightly offset with seeded variety)."""
    tg = grp('pud_tower', (x, 0, z), parent=parent)
    step = 0.19 * cup_scale
    h_step = 0.122 * cup_scale
    for r in range(rows):
        n = max(1, cols - (r // 2))
        for c in range(n):
            px = (c - (n - 1) * 0.5) * step + ((r * 7 + c * 3) % 3 - 1) * 0.012
            pz = ((r + c) % 2 - 0.5) * 0.04
            _pudding_cup(tg, (px, r * h_step, pz), scale=cup_scale)
    return tg

def _cart(parent, loc, ry=0.0):
    """3D metal supermarket shopping cart overflowing with a pyramid of pudding cups."""
    cg = grp('cart', loc, (0, ry, 0), parent=parent)
    met = mat_metal('#c8d4de', 0.25, 0.85)
    red = mat_toon('#d63b2f')
    # Basket frame + slatted bars
    obj('base', g_rbox(0.82, 0.06, 1.15, 0.02, 2), met, (0, 0.36, 0), parent=cg, ink=0.008)
    obj('b_back', g_box(0.82, 0.56, 0.05), met, (0, 0.66, -0.56), parent=cg, ink=0.006)
    obj('b_front', g_box(0.76, 0.48, 0.05), met, (0, 0.62, 0.56), parent=cg, ink=0.006)
    for sx in (-0.4, 0.4):
        obj('b_side', g_box(0.04, 0.52, 1.12), met, (sx, 0.64, 0), parent=cg, ink=0.006)
        obj('leg', g_cyl(0.022, 0.022, 0.36, 6), met, (sx * 0.88, 0.18, -0.45), parent=cg, ink=0.004)
        obj('legf', g_cyl(0.022, 0.022, 0.36, 6), met, (sx * 0.85, 0.18, 0.45), parent=cg, ink=0.004)
        for wz in (-0.45, 0.45):
            obj('whl', g_cyl(0.07, 0.07, 0.04, 10), mat_toon('#242228'), (sx * 0.86, 0.07, wz), (0, 0, P2), parent=cg, ink=0.004)
    obj('handle', g_cyl(0.028, 0.028, 0.86, 8), red, (0, 0.98, -0.62), (0, 0, P2), parent=cg, ink=0.006)
    # Overflowing pyramid of pudding cups inside the cart
    for layer, cnt in [(0, 4), (1, 3), (2, 2), (3, 1)]:
        for i in range(cnt):
            for j in range(2 if layer < 2 else 1):
                _pudding_cup(cg, ((i - (cnt - 1) * 0.5) * 0.19, 0.42 + layer * 0.19, (j - 0.5) * 0.28 if layer < 2 else 0.0), scale=1.45)
    return cg

# ==================== SET 1: SUPERMARKET (X = 0) ====================
SET_X['supermarket'] = 0
SM = grp('set_supermarket', (0, 0, 0))
SETS['supermarket'] = SM
SET_LOOK['supermarket'] = 'indoor'

# Bright tiled floor + clean pastel supermarket walls
obj('fl', g_plane(22, 18), mat_brick('#ebe4d4', '#ded5c2', '#b8ae9c', scale=2.2), (0, 0, 0), (-P2, 0, 0), SM, ink=0)
obj('wb', g_plane(22, 4.4), mat_toon('#d6ebe6', 0.72), (0, 2.2, -5.5), (0, 0, 0), SM, ink=0)
obj('stripe_b', g_box(22, 0.42, 0.08), mat_toon('#e85d44'), (0, 3.65, -5.45), parent=SM, ink=0.006)
obj('stripe_y', g_box(22, 0.18, 0.08), mat_toon('#f4c430'), (0, 3.32, -5.45), parent=SM, ink=0.005)
obj('wl', g_plane(18, 4.4), mat_toon('#e3efe8', 0.72), (-9.5, 2.2, 0), (0, P2, 0), SM, ink=0)
obj('wr', g_plane(18, 4.4), mat_toon('#e3efe8', 0.72), (9.5, 2.2, 0), (0, -P2, 0), SM, ink=0)
obj('NOCEIL', g_plane(22, 18), mat_toon('#f2efe8'), (0, 4.4, 0), (P2, 0, 0), SM, ink=0)

# Back & side supermarket shelves packed with multi-colored grocery boxes (5+ hue families)
BOX_COLS = ['#e04f3e', '#2c82c9', '#f2b705', '#34a853', '#9b59b6', '#f27830', '#2f9e95']
for sx_idx, sx in enumerate([-6.2, -3.2, -0.2, 2.8, 5.8]):
    sh = grp(f'aisle_{sx_idx}', (sx, 0, -4.85), parent=SM)
    obj('back', g_box(2.7, 2.75, 0.12), mat_toon('#f5f2eb'), (0, 1.38, -0.28), parent=sh, ink=0.01)
    for row in range(4):
        ry_ = 0.35 + row * 0.62
        obj('plk', g_box(2.7, 0.06, 0.56), mat_toon('#465866'), (0, ry_, 0), parent=sh, ink=0.005)
        for bi in range(7):
            bh = 0.28 + ((sx_idx * 3 + row * 5 + bi * 7) % 4) * 0.05
            bw = 0.28
            col = BOX_COLS[(sx_idx + row * 2 + bi) % len(BOX_COLS)]
            obj('item', g_rbox(bw, bh, 0.24, 0.02, 1), mat_toon(col), (-1.08 + bi * 0.36, ry_ + 0.03 + bh * 0.5, 0.08), parent=sh, ink=0.005)

# Checkout counter + glowing cash register
CHK = grp('checkout', (2.3, 0, -1.6), parent=SM)
obj('belt_base', g_rbox(2.5, 0.92, 0.95, 0.04, 2), mat_toon('#2f7a78'), (0, 0.46, 0), parent=CHK, ink=0.012)
obj('belt_top', g_box(1.9, 0.04, 0.72), mat_toon('#343a40'), (-0.2, 0.94, 0), parent=CHK, ink=0.005)
obj('reg_body', g_rbox(0.46, 0.36, 0.42, 0.03, 2), mat_toon('#e8e4dc'), (0.72, 1.1, 0.1), parent=CHK, ink=0.008)
obj('reg_scr', g_box(0.32, 0.18, 0.04), mat_emit('#6bff9c', 2.4), (0.72, 1.36, 0.22), parent=CHK, ink=0.004)
# Pudding cups lined up on the checkout belt
for pi in range(5):
    _pudding_cup(CHK, (-0.95 + pi * 0.28, 0.96, 0.05), scale=1.3)

# Hero 3D sign: "25¢ SALE!" hanging cleanly on steel rods from ceiling
SIGN_SALE = grp('sign_sale', (-0.3, 3.05, -2.2), parent=SM)
obj('s_frame', g_rbox(2.5, 1.05, 0.12, 0.03, 2), mat_toon('#d63b2f'), (0, 0, 0), parent=SIGN_SALE, ink=0.012)
obj('s_face', g_plane(2.3, 0.86), mat_tex('sign_sale', unlit=True), (0, 0, 0.07), parent=SIGN_SALE, ink=0)
for rx in (-0.9, 0.9):
    obj('rod', g_cyl(0.02, 0.02, 1.35, 6), mat_metal('#7a848e'), (rx, 1.15, 0), parent=SIGN_SALE, ink=0.004)

# Hanging fluorescent supermarket lamps
for lx in (-4.5, 0.0, 4.5):
    obj('l_rod', g_cyl(0.02, 0.02, 0.7, 6), mat_metal('#88929c'), (lx, 4.05, -1.5), parent=SM, ink=0.004)
    obj('l_bar', g_rbox(1.8, 0.12, 0.28, 0.02, 2), mat_emit('#fff8e6', 2.2), (lx, 3.68, -1.5), parent=SM, ink=0.006)
lamp(SM, 0.0, 3.2, 0.5, energy=115, col=(1.0, 0.96, 0.88))
lamp(SM, -3.5, 3.0, -2.0, energy=75, col=(1.0, 0.95, 0.88))
lamp(SM, 3.5, 3.0, -2.0, energy=75, col=(1.0, 0.95, 0.88))

# Hero animated shopping cart + foreground pudding towers for parallax!
CART_HERO = _cart(SM, (-1.8, 0, -0.75), ry=P2 * 0.85)
_cart(SM, (-3.6, 0, -2.6), ry=P2 * 0.45)
_pudding_tower(SM, -2.6, 2.2, cols=3, rows=5, cup_scale=1.7)  # foreground left parallax
_pudding_tower(SM, 2.9, 2.1, cols=3, rows=4, cup_scale=1.65)  # foreground right parallax

# ==================== SET 2: LIVING ROOM (X = 60) ====================
SET_X['livingroom'] = 60
LR = grp('set_livingroom', (60, 0, 0))
SETS['livingroom'] = LR
SET_LOOK['livingroom'] = 'indoor'

room(LR, 10, 8.5, 3.6, mat_brick('#e6c9a2', '#dbb98c', '#f2e6d4', scale=3.2), mat_planks('#d8b886', '#caa470', '#5a3e28', scale=3.5))
# Window on back wall showing bright California sky + palm frond
obj('win_sky', g_plane(2.4, 1.5), mat_emit('#8cd0ff', 1.45), (-2.2, 2.05, -4.22), parent=LR, ink=0)
obj('win_fr', g_box(2.56, 0.12, 0.12), mat_toon('#f7f3ea'), (-2.2, 2.82, -4.18), parent=LR, ink=0.006)
obj('win_fb', g_box(2.56, 0.12, 0.12), mat_toon('#f7f3ea'), (-2.2, 1.28, -4.18), parent=LR, ink=0.006)
obj('win_m1', g_box(0.08, 1.54, 0.10), mat_toon('#f7f3ea'), (-2.2, 2.05, -4.18), parent=LR, ink=0.005)
obj('win_m2', g_box(2.48, 0.08, 0.10), mat_toon('#f7f3ea'), (-2.2, 2.05, -4.18), parent=LR, ink=0.005)

# Wall Calendar "MAY 31" (animated jiggle during deadline beat)
CAL_SIGN = grp('cal_sign', (2.0, 2.15, -4.15), parent=LR)
obj('cal_b', g_rbox(1.35, 1.45, 0.08, 0.02, 2), mat_toon('#f8f4ec'), (0, 0, 0), parent=CAL_SIGN, ink=0.01)
obj('cal_f', g_plane(1.22, 1.32), mat_tex('sign_cal', unlit=True), (0, 0, 0.05), parent=CAL_SIGN, ink=0)

# Cozy sofa + study desk with calculator & glowing lamp
obj('sofa_b', g_rbox(2.6, 0.55, 1.0, 0.08, 2), mat_toon('#2f7a78'), (-2.8, 0.28, -2.9), parent=LR, ink=0.012)
obj('sofa_k', g_rbox(2.6, 0.72, 0.26, 0.08, 2), mat_toon('#256361'), (-2.8, 0.78, -3.28), parent=LR, ink=0.012)
desk(LR, 0.3, -1.8, col='#8a5a34', w=1.6, d=0.82)
obj('dlamp_b', g_cyl(0.08, 0.11, 0.04, 10), mat_metal('#b8c4d0'), (0.9, 0.75, -1.8), parent=LR, ink=0.004)
obj('dlamp_s', g_cyl(0.02, 0.02, 0.35, 8), mat_metal('#b8c4d0'), (0.9, 0.94, -1.8), parent=LR, ink=0.004)
obj('dlamp_h', g_cone(0.20, 0.22, 12), mat_emit('#ffe8a6', 2.4), (0.9, 1.15, -1.8), parent=LR, ink=0.005)
obj('calc', g_rbox(0.28, 0.05, 0.36, 0.01, 1), mat_toon('#343a40'), (-0.15, 0.77, -1.7), parent=LR, ink=0.005)
obj('calc_s', g_box(0.20, 0.02, 0.09), mat_emit('#78ff9b', 1.8), (-0.15, 0.80, -1.8), parent=LR, ink=0)

# Room BURIED in towering stacks of pudding cups (left, right, back, and foreground parallax!)
_pudding_tower(LR, -1.5, -2.0, cols=4, rows=7, cup_scale=1.65)
_pudding_tower(LR, 2.2, -2.2, cols=4, rows=8, cup_scale=1.7)
_pudding_tower(LR, 0.2, -3.4, cols=5, rows=8, cup_scale=1.65)
_pudding_tower(LR, -3.4, -0.5, cols=3, rows=6, cup_scale=1.6)
_pudding_tower(LR, 3.2, -0.3, cols=3, rows=6, cup_scale=1.6)
_pudding_tower(LR, -2.0, 2.3, cols=3, rows=5, cup_scale=1.8)  # foreground left parallax
_pudding_tower(LR, 2.1, 2.2, cols=3, rows=4, cup_scale=1.8)   # foreground right parallax
lamp(LR, 0.0, 3.1, -0.5, energy=110, col=(1.0, 0.92, 0.78))
lamp(LR, -3.0, 2.6, -2.2, energy=60, col=(1.0, 0.88, 0.72))

# ==================== SET 3: FOOD BANK (X = 120, GOLDEN SUNSET) ====================
SET_X['foodbank'] = 120
FB = grp('set_foodbank', (120, 0, 0))
SETS['foodbank'] = FB
SET_LOOK['foodbank'] = 'golden'

obj('fb_road', g_plane(56, 36), mat_toon('#9c8e7c', 0.86), (0, 0, 0), (-P2, 0, 0), FB, ink=0)
obj('fb_curb', g_box(42, 0.16, 4.2), mat_toon('#d6cab4'), (0, 0.08, -3.4), parent=FB, ink=0.008)

# Food Bank brick building with real architecture (6-10 parts: brick, roof, awning, mullions, door, porch lamp, sign)
FBH = grp('fb_house', (0, 0, -7.2), parent=FB)
obj('fb_wall', g_rbox(11.5, 4.8, 4.6, 0.06, 2), mat_brick('#c96448', '#b8563c', '#ebd9c5', scale=4.2), (0, 2.4, 0), parent=FBH, ink=0.016)
obj('fb_trim', g_box(11.8, 0.38, 4.9), mat_toon('#f2e6d0'), (0, 4.95, 0), parent=FBH, ink=0.012)
obj('fb_awn', g_rbox(6.4, 0.16, 1.5, 0.03, 2), mat_toon('#d63b2f'), (0, 3.05, 2.85), (0.32, 0, 0), parent=FBH, ink=0.012)
obj('fb_door', g_rbox(1.5, 2.4, 0.14, 0.03, 2), mat_toon('#5a3420'), (0, 1.2, 2.32), parent=FBH, ink=0.008)
for wx in (-3.6, 3.6):
    obj('fb_w', g_box(1.7, 1.4, 0.12), mat_emit('#ffe59e', 1.4), (wx, 2.2, 2.32), parent=FBH, ink=0.008)
    obj('fb_m1', g_box(0.08, 1.42, 0.15), mat_toon('#f5efe6'), (wx, 2.2, 2.35), parent=FBH, ink=0.004)
    obj('fb_m2', g_box(1.72, 0.08, 0.15), mat_toon('#f5efe6'), (wx, 2.2, 2.35), parent=FBH, ink=0.004)
obj('fb_sign_b', g_rbox(4.8, 1.15, 0.14, 0.03, 2), mat_toon('#f5efe6'), (0, 4.15, 2.42), parent=FBH, ink=0.012)
obj('fb_sign_f', g_plane(4.55, 0.96), mat_tex('sign_foodbank', unlit=True), (0, 4.15, 2.51), parent=FBH, ink=0)
obj('fb_lamp', g_sphere(0.22, 12, 8), mat_emit('#ffd275', 3.0), (0, 2.72, 2.65), parent=FBH, ink=0.005)

# Neighboring California buildings & trees extending past both frame edges
for nx, nc in [(-10.5, '#e8cda4'), (10.5, '#c4dcd6'), (-18.0, '#d8b48a'), (18.0, '#e6c2a8')]:
    obj('nb', g_rbox(6.4, 4.4, 4.2, 0.05, 2), mat_toon(nc), (nx, 2.2, -7.8), parent=FB, ink=0.016)
for tx in (-7.2, 7.2, -13.5, 13.5):
    tr = grp('tree', (tx, 0, -5.2), parent=FB)
    obj('trk', g_cyl(0.16, 0.22, 2.2, 8), mat_toon('#6b4426'), (0, 1.1, 0), parent=tr, ink=0.008)
    obj('crn', g_sphere(1.35, 14, 10), mat_toon('#4d9a48'), (0, 2.9, 0), parent=tr, ink=0.014, smooth=True)
vn_karst_skyline(FB, z=-38, count=13)

# Donation tables + brown cardboard boxes + parked delivery car
for tx in (-2.0, 2.0):
    desk(FB, tx, -2.0, col='#c9a675', w=2.2, d=0.9, h=0.82)
    for bx in (-0.65, 0.0, 0.65):
        obj('crate', g_rbox(0.52, 0.42, 0.46, 0.02, 2), mat_toon('#c48a4e'), (tx + bx, 1.05, -2.0), parent=FB, ink=0.007)
        _pudding_cup(FB, (tx + bx, 1.27, -1.95), scale=1.2)
FB_CAR, _ = make_car(FB, body='#e07a32', roof='#f6efe0', loc=(-6.2, 0, -0.2), ry=P2 * 0.8)

# Animated floating barcode slips peeled by volunteers!
BARCODES = []
for i in range(14):
    bc = obj('barcode', g_plane(0.24, 0.14), mat_toon('#f8f8f5'), ((i % 7 - 3) * 0.75, 1.3 + (i % 3) * 0.4, -1.8), parent=FB, ink=0.003)
    BARCODES.append(bc)

# ==================== SET 4: SKY FINALE (X = -60, BRIGHT BLUE DAY + 3D JET!) ====================
SET_X['sky_finale'] = -60
SF = grp('set_sky_finale', (-60, 0, 0))
SETS['sky_finale'] = SF
SET_LOOK['sky_finale'] = 'day'

# Giant golden-lit mountain of pudding cups emerging from a sea of 3D clouds!
obj('cloud_floor', g_plane(70, 50), mat_toon('#eef6ff', 0.9), (0, -0.4, 0), (-P2, 0, 0), SF, ink=0)
FIN_CLOUDS = []
for i in range(10):
    cx_ = -14 + (i % 5) * 7.0
    cz_ = -16 - (i // 5) * 8
    cy_ = 0.6 + (i % 3) * 1.4
    cl = grp(f'fcloud_{i}', (cx_, cy_, cz_), parent=SF)
    FIN_CLOUDS.append(cl)
    for k in range(3):
        obj('cp', g_sphere(1.7 - k * 0.28, 12, 8), mat_toon('#ffffff', 0.9), (k * 1.4 - 1.4, 0.25 * (k % 2), 0), parent=cl, ink=0.01, smooth=True)

# Giant terraced pyramid of pudding cups as the hero stage
obj('pud_mtn1', g_cyl(3.2, 5.2, 1.2, 12), mat_toon('#784528'), (0, 0.4, -2.5), parent=SF, ink=0.018)
obj('pud_mtn2', g_cyl(2.2, 3.2, 0.9, 12), mat_toon('#d63b2f'), (0, 1.25, -2.5), parent=SF, ink=0.016)
obj('pud_mtn3', g_cyl(1.8, 2.2, 0.35, 12), mat_metal('#dce4ec', 0.25, 0.8), (0, 1.82, -2.5), parent=SF, ink=0.012)
for ring_i in range(8):
    ang = ring_i * (2 * math.pi / 8)
    _pudding_cup(SF, (math.cos(ang) * 2.5, 1.0, -2.5 + math.sin(ang) * 2.5), scale=2.2)

# Giant 3D "1.25M MILES" Golden Billboard
MILES_SIGN = grp('miles_sign', (0, 6.0, -7.2), parent=SF)
obj('ms_frame', g_rbox(5.6, 1.7, 0.24, 0.05, 2), mat_toon('#f2b705'), (0, 0, 0), parent=MILES_SIGN, ink=0.016)
obj('ms_face', g_plane(5.2, 1.4), mat_tex('sign_miles', unlit=True), (0, 0, 0.14), parent=MILES_SIGN, ink=0)

# Hero 3D Stylized Jet Airplane (analogy + spectacle!)
JET = grp('hero_jet', (-5.0, 3.4, -4.2), (0, 0.3, 0.15), parent=SF)
obj('fuselage', g_cyl(0.45, 0.52, 4.2, 16), mat_toon('#f8f9fa', 0.35), (0, 0, 0), (0, 0, P2), parent=JET, ink=0.014, smooth=True)
obj('nose', g_cone(0.45, 1.15, 16), mat_toon('#f2b705', 0.3), (2.65, 0, 0), (0, 0, -P2), parent=JET, ink=0.012, smooth=True)
obj('cockpit', g_sphere(0.42, 14, 10), mat_emit('#6fd4ff', 1.6), (1.7, 0.24, 0), parent=JET, ink=0.008, smooth=True)
obj('wingL', g_rbox(1.3, 0.10, 3.2, 0.03, 2), mat_toon('#e85d44'), (0.2, -0.05, 1.75), (0, -0.25, 0), parent=JET, ink=0.01)
obj('wingR', g_rbox(1.3, 0.10, 3.2, 0.03, 2), mat_toon('#e85d44'), (0.2, -0.05, -1.75), (0, 0.25, 0), parent=JET, ink=0.01)
obj('tailfin', g_rbox(0.9, 1.3, 0.12, 0.03, 2), mat_toon('#f2b705'), (-1.85, 0.72, 0), (0, 0, 0.28), parent=JET, ink=0.01)
obj('engL', g_cyl(0.22, 0.24, 0.9, 12), mat_metal('#b8c4d0'), (0.3, -0.25, 1.25), (0, 0, P2), parent=JET, ink=0.008)
obj('engR', g_cyl(0.22, 0.24, 0.9, 12), mat_metal('#b8c4d0'), (0.3, -0.25, -1.25), (0, 0, P2), parent=JET, ink=0.008)

def animate_sets(f, setname):
    """Per-frame 3D animation & FX so EVERY frame is alive (Ricks Clips Layer E + F)."""
    # Hide FX pool by default, selectively reveal per set
    for o_ in FXG.children_recursive:
        o_.hide_render = True

    if setname == 'supermarket':
        # Cart rolls smoothly forward into frame during hook
        t = min(1.0, f / 90.0)
        CART_HERO.location = (-2.6 + t * 1.4, 0, -0.75 + math.sin(f * 0.25) * 0.02)
        SIGN_SALE.rotation_euler = (0, 0, math.sin(f * 0.09) * 0.04)
        for sp in AMB[:6]:
            show(sp['o'], True)
            sp['o'].location = (sp['p'][0] * 0.7, 1.8 + math.sin(f * 0.12 + sp['k']) * 0.35, -1.5)
            s_ = 0.05 + 0.03 * abs(math.sin(f * 0.15 + sp['k']))
            sp['o'].scale = (s_, s_, s_)

    elif setname == 'livingroom':
        # Calendar jiggles urgently + coins pop up during math beat + sweat drops during deadline!
        CAL_SIGN.rotation_euler = (0, 0, math.sin(f * 0.45) * 0.07)
        for i, c in enumerate(COINS[:24]):
            show(c['o'], True)
            ph = ((f * 0.06 + i * 0.23) % 1.0)
            c['o'].location = ((i % 6 - 2.5) * 0.72, 0.8 + ph * 2.2, -1.6 + math.sin(i) * 0.6)
            c['o'].rotation_euler = (f * 0.18 + i, f * 0.14, 0)
            c['o'].scale = (1.6, 1.6, 1.6)
        if f >= 536:
            for i, sw in enumerate(SWEAT):
                show(sw, True)
                sw.location = (-0.5 + i * 1.1, 2.35 - ((f * 0.04 + i * 0.5) % 0.6), -0.6)
                sw.scale = (2.0, 2.0, 2.0)

    elif setname == 'foodbank':
        # Peeled barcode slips flutter upward from donation tables!
        for i, bc in enumerate(BARCODES):
            ph = ((f * 0.025 + i * 0.17) % 1.0)
            bc.location = ((i % 7 - 3) * 0.82 + math.sin(f * 0.12 + i) * 0.22, 1.2 + ph * 2.4, -1.9 + math.cos(f * 0.1 + i) * 0.3)
            bc.rotation_euler = (math.sin(f * 0.15 + i) * 0.6, f * 0.08 + i, math.cos(f * 0.12 + i) * 0.5)

    elif setname == 'sky_finale':
        # Clouds drift, Jet soars in a heroic arc, golden coins & boarding bills rain down!
        for i, cl in enumerate(FIN_CLOUDS):
            cl.location = ((-14 + (i % 5) * 7.0) + math.sin(f * 0.015 + i) * 1.2, cl.location[1], cl.location[2])
        ang = (f * 0.028)
        JET.location = (math.sin(ang) * 3.2, 4.55 + math.sin(ang * 2) * 0.35, -4.6 + math.cos(ang) * 0.8)
        JET.rotation_euler = (math.sin(ang) * 0.16, -math.cos(ang) * 0.22, 0.10)
        MILES_SIGN.location = (0, 6.0 + math.sin(f * 0.08) * 0.14, -7.2)
        for i, c in enumerate(COINS[:36]):
            show(c['o'], True)
            ph = ((f * 0.035 + i * 0.19) % 1.0)
            c['o'].location = ((i % 9 - 4) * 0.95, 5.2 - ph * 4.2, -2.5 + ((i * 7) % 5 - 2) * 0.65)
            c['o'].rotation_euler = (f * 0.2 + i, f * 0.16, 0)
            c['o'].scale = (1.8, 1.8, 1.8)
        for i, b in enumerate(BILLS):
            show(b['o'], True)
            ph = ((f * 0.028 + i * 0.21) % 1.0)
            b['o'].location = ((i % 6 - 2.5) * 1.3 + math.sin(f * 0.1 + i) * 0.4, 5.0 - ph * 3.8, -2.0 + (i % 3 - 1) * 0.7)
            b['o'].rotation_euler = (math.sin(f * 0.12 + i), f * 0.07 + i, 0.3)
            b['o'].scale = (2.2, 2.2, 2.2)

# Blender stage, part 5: unlit 2D character cards (pure white face ~0.97, emission + alpha, billboarded),
# soft elliptical blob shadows under feet (Ricks Clips rule: no hard full-body cast shadows for 2D cards), and camera.
CM = 2.25
CARDS = []
BLOBS = []

def card_mat(i):
    m = bpy.data.materials.new(f'card{i}')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial')
    t = nt.nodes.new('ShaderNodeTexImage')
    t.name = 'IMG'
    t.interpolation = 'Linear'
    e = nt.nodes.new('ShaderNodeEmission')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(t.outputs['Color'], e.inputs[0])
    e.inputs[1].default_value = 2 ** -0.08  # matches scene exposure +0.08 -> pure white face ~0.97
    nt.links.new(t.outputs['Alpha'], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(e.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], o.inputs[0])
    try:
        m.surface_render_method = 'DITHERED'
    except Exception:
        pass
    return m

def _make_blob_mat():
    """Soft radial elliptical foot shadow (warm dark tint, alpha falloff, zero hard silhouette)."""
    m = bpy.data.materials.new('blob_shadow')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = hexc('#231314')  # Ricks warm shadow floor RGB(35,19,20)
    em.inputs[1].default_value = 0.0
    mx = nt.nodes.new('ShaderNodeMixShader')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Location'].default_value = (-1.0, -1.0, 0.0)
    mp.inputs['Scale'].default_value = (2.0, 2.0, 1.0)
    grad = nt.nodes.new('ShaderNodeTexGradient')
    grad.gradient_type = 'QUADRATIC_SPHERE'
    mul = nt.nodes.new('ShaderNodeMath')
    mul.operation = 'MULTIPLY'
    mul.inputs[1].default_value = 0.42
    nt.links.new(tc.outputs['UV'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], grad.inputs['Vector'])
    nt.links.new(grad.outputs['Fac'], mul.inputs[0])
    nt.links.new(mul.outputs['Value'], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = 'BLENDED'
    except Exception:
        pass
    return m

BLOB_MAT = _make_blob_mat()

def get_card(i):
    while len(CARDS) <= i:
        k = len(CARDS)
        bm = g_plane(CM * 0.6, CM)
        bmesh.ops.translate(bm, vec=(0, CM / 2 - CM * 0.025, 0), verts=bm.verts)
        o = obj(f'card{k}', bm, card_mat(k), parent=ROOT, ink=0, shadow=False)
        CARDS.append(o)
        bbm = g_plane(0.95, 0.55)
        b = obj(f'blob{k}', bbm, BLOB_MAT, loc=(0, 0.012, 0), rot=(-P2, 0, 0), parent=ROOT, ink=0, shadow=False)
        BLOBS.append(b)
    return CARDS[i], BLOBS[i]

# ---------------- camera ----------------
camd = bpy.data.cameras.new('cam')
cam = bpy.data.objects.new('cam', camd)
S.collection.objects.link(cam)
S.camera = cam
camd.sensor_fit = 'VERTICAL'
camd.clip_start = 0.05
camd.clip_end = 400
camd.dof.use_dof = True

def B(p):
    return Vector((p[0], -p[2], p[1]))

# Blender stage, part 6: per-frame driver. Reads data/frames.json (exported from story.js in browser),
# switches sets, applies RICKS_LOOKS sky gradient + Mist Pass, places 2D character cards + blob shadows, renders & mixes dissolves.
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def show(o, v):
    o.hide_render = not v
    for c in o.children_recursive:
        c.hide_render = not v

for o_ in FXG.children_recursive:
    o_.hide_render = True  # FX start hidden; reveal them in animate_sets
NOCEIL = [o for o in S.objects if o.name.startswith('NOCEIL')]  # ceilings stay open so the camera can look in
CS = 1.3
IMG_CACHE = {}

def apply_look(look_spec):
    """Apply either a named RICKS_LOOKS preset ('day','night','golden','indoor','crowd') or legacy 4-tuple."""
    if isinstance(look_spec, str) and look_spec in RICKS_LOOKS:
        L = RICKS_LOOKS[look_spec]
        set_sky_gradient(L['top'], L['hor'], L['str'], L.get('mist', 0.24))
        sun.data.energy = L['sun_e']
        sun.data.color = L['sun_c']
    else:
        c_, s_, e_, col_ = look_spec
        set_sky_gradient(c_, c_, s_, 0.18)
        sun.data.energy = e_
        sun.data.color = col_

def apply(f, st):
    setname = st.get('set') or st['sid']
    for k_, g_ in SETS.items():
        show(g_, k_ == setname)
    for o_ in NOCEIL:
        o_.hide_render = True
    apply_look(SET_LOOK[setname])
    sx = SET_X[setname]
    fill.location = (sx, -9, 4)
    FXG.location = (sx, 0, 0)
    animate_sets(f, setname)
    C = st['cam']
    cam.location = B(C['pos'])
    d = B(C['look']) - B(C['pos'])
    q = d.to_track_quat('-Z', 'Y')
    q = q @ Quaternion((0, 0, 1), math.radians(C.get('roll', 0)))
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = q
    camd.angle_y = math.radians(C['fov'])
    D = st.get('dof', {'focus': 6, 'cinf': 0})
    camd.dof.focus_distance = D['focus']
    camd.dof.aperture_fstop = 2.2 if D.get('cinf', 0) > 5 else 4.5

    used = set()
    for i, a in enumerate(st['actors']):
        o, b = get_card(i)
        show(o, True)
        show(b, True)
        o.location = (a['x'], a['y'], a['z'])
        o.scale = (a['s'] * CS * a.get('sx', 1.0), a['s'] * CS * a.get('sy', 1.0), a['s'] * CS)
        yaw = math.radians(a['rotY']) if a.get('rotY') is not None else math.atan2(C['pos'][0] - a['x'], C['pos'][2] - a['z'])
        o.rotation_euler = (0, yaw, math.radians(a.get('lean', 0.0)))
        b.location = (a['x'], 0.012, a['z'])
        b.scale = (a['s'] * CS * a.get('sx', 1.0), a['s'] * CS, 1.0)
        path = os.path.join(DATA, 'cards', f"c{a['id']}.webp")
        if path not in IMG_CACHE:
            IMG_CACHE[path] = bpy.data.images.load(path, check_existing=True)
        o.active_material.node_tree.nodes['IMG'].image = IMG_CACHE[path]
        used.add(path)
    for j in range(len(st['actors']), len(CARDS)):
        show(CARDS[j], False)
        show(BLOBS[j], False)
    return used

if DEMO:  # no browser export: 3 stills per example set
    FRAMES = []
    for k, (name, x0) in enumerate(SET_X.items()):
        for j, u in enumerate((0.0, 0.5, 1.0)):
            a = math.radians(-22 + 44 * u)
            FRAMES.append({
                'f': k * 3 + j,
                'sid': name,
                'set': name,
                'actors': [],
                'dof': {'focus': 7.5, 'cinf': 0},
                'cam': {'pos': [x0 + 7.2 * math.sin(a), 2.1, 7.2 * math.cos(a) - 0.5], 'look': [x0, 1.5, -3.2], 'fov': 50, 'roll': 0},
            })
    FR = [fr['f'] for fr in FRAMES]

import time
BYF = {fr['f']: fr for fr in FRAMES}

def render_to(p):
    S.render.filepath = p
    bpy.ops.render.render(write_still=True)

def mix(pa, pb, w, outp):
    import numpy as np
    A = bpy.data.images.load(pa)
    Bi = bpy.data.images.load(pb)
    n = A.size[0] * A.size[1] * 4
    a = np.empty(n, np.float32)
    b = np.empty(n, np.float32)
    A.pixels.foreach_get(a)
    Bi.pixels.foreach_get(b)
    A.pixels.foreach_set(a * (1 - w) + b * w)
    A.save_render(outp, scene=S)
    bpy.data.images.remove(A)
    bpy.data.images.remove(Bi)

t0 = time.time()
n = 0
for f in FR:
    outp = os.path.join(OUT, f'f{f:04d}.jpg')
    if RESUME and os.path.exists(outp):
        continue
    fr = BYF[f]
    S.frame_set(f)
    used = apply(f, fr)
    if 'blend' in fr:  # moving dissolve between shots: render both states and mix
        ta, tb = os.path.join(OUT, '_a.jpg'), os.path.join(OUT, '_b.jpg')
        render_to(ta)
        used |= apply(f, fr['blend'])
        render_to(tb)
        mix(ta, tb, fr['blend']['w'], outp)
    else:
        render_to(outp)
    for pth in list(IMG_CACHE):
        if pth not in used:
            bpy.data.images.remove(IMG_CACHE.pop(pth))
    n += 1
    if n % 25 == 0:
        print(f'frame {f}  avg {(time.time() - t0) / n:.2f} s/frame', flush=True)
print(f'done {n} frames, {(time.time() - t0) / max(n, 1):.2f} s/frame')

