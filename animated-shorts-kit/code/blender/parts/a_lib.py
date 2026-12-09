# Blender stage, part 1: @RicksClips3000 Cinematic PBR 3D World + 2D Hand-Drawn Stickman EEVEE Pipeline.
# Default mode is PBR_MODE=True (AgX - Punchy, zero 3D cartoon outlines, procedural PBR materials + Sky/Clouds/Sun Fog Glow).
# Pass --toon for legacy 2.5D cel-shaded inverted-hull mode.
# Run (after build.py):
#   Proxy QA:   blender -b -P scene.py -- --data data --out frames_proxy --frames 0-449 --engine WORKBENCH --scale 0.5
#   Full PBR:   blender -b -P scene.py -- --data data --out frames --frames 0-449 --engine EEVEE --scale 1.5 --samples 24 --resume
#   Demo stills: blender -b -P scene.py -- --demo --out demo --aspect 9:16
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
PBR_MODE = '--toon' not in argv  # @RicksClips3000 default: Cinematic PBR 3D World (ZERO 3D cartoon outlines!)
INKX = 0.0 if PBR_MODE else float(arg('--ink', '3.4'))
USE_CREASE = (not PBR_MODE) and ('--no-crease' not in argv)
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
if PBR_MODE:
    S.view_settings.view_transform = 'AgX'
    S.view_settings.look = 'AgX - Punchy'
    S.view_settings.exposure = -0.22
    S.view_settings.gamma = 1.0
else:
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
    # In PBR_MODE: enable EEVEE Raytracing + Fast GI / AO for deep realistic contact shadows under props/sandbags/crates!
    # In legacy --toon mode: keep use_gtao=False for flat bright cel shadows.
    for k, v in [
        ('taa_render_samples', SAMPLES),
        ('use_shadows', True),
        ('use_raytracing', True),
        ('shadow_ray_count', 3 if PBR_MODE else 2),
        ('shadow_step_count', 8 if PBR_MODE else 6),
        ('shadow_resolution_scale', 1.0),
        ('use_gtao', PBR_MODE),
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

# ---------------- world light (vivid Ricks sky gradient + wispy clouds + glowing sun halo in PBR mode) ----------------
W = bpy.data.worlds.new('W')
S.world = W
W.use_nodes = True
_wnt = W.node_tree
_wn = _wnt.nodes
_wl = _wnt.links
bg = _wn['Background']
bg.inputs[0].default_value = hexc('#c9b8b0')
bg.inputs[1].default_value = 1.05 if PBR_MODE else 0.85
_wtc = _wn.new('ShaderNodeTexCoord')
_wsep = _wn.new('ShaderNodeSeparateXYZ')
_wramp = _wn.new('ShaderNodeValToRGB')
_wramp.color_ramp.elements[0].position = 0.0
_wramp.color_ramp.elements[0].color = hexc('#8cb6f5') if PBR_MODE else hexc('#9fb6e6')
_wramp.color_ramp.elements[1].position = 0.55 if PBR_MODE else 0.34
_wramp.color_ramp.elements[1].color = hexc('#1d56d8') if PBR_MODE else hexc('#5e93d9')
_wl.new(_wtc.outputs['Generated'], _wsep.inputs['Vector'])
_wl.new(_wsep.outputs['Z'], _wramp.inputs['Fac'])

_WSUN_DIR = None
_WSUN_STR = None
_WSUN_CORE_STR = None
_WCLOUD_STR = None

if PBR_MODE:
    # Wispy procedural clouds layered on top of vivid azure sky
    _cmap = _wn.new('ShaderNodeMapping')
    _cmap.inputs['Scale'].default_value = (1.4, 1.4, 4.5)
    _wl.new(_wtc.outputs['Generated'], _cmap.inputs['Vector'])
    _cns = _wn.new('ShaderNodeTexNoise')
    _cns.inputs['Scale'].default_value = 2.8
    _cns.inputs['Detail'].default_value = 7.0
    _cns.inputs['Roughness'].default_value = 0.56
    _wl.new(_cmap.outputs['Vector'], _cns.inputs['Vector'])
    _crmp = _wn.new('ShaderNodeValToRGB')
    _crmp.color_ramp.elements[0].position = 0.50
    _crmp.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    _crmp.color_ramp.elements[1].position = 0.78
    _crmp.color_ramp.elements[1].color = (0.42, 0.42, 0.42, 1.0)
    _wl.new(_cns.outputs['Fac'], _crmp.inputs['Fac'])
    _cmul = _wn.new('ShaderNodeMath')
    _cmul.operation = 'MULTIPLY'
    _cmul.inputs[1].default_value = 1.0
    _WCLOUD_STR = _cmul.inputs[1]
    _wl.new(_crmp.outputs['Color'], _cmul.inputs[0])
    _mix_cl = _wn.new('ShaderNodeMix')
    _mix_cl.data_type = 'RGBA'
    _mix_cl.inputs['B'].default_value = (0.95, 0.97, 1.0, 1.0)
    _wl.new(_cmul.outputs['Value'], _mix_cl.inputs['Factor'])
    _wl.new(_wramp.outputs['Color'], _mix_cl.inputs['A'])

    # Tight glowing sun halo + sun core (triggers clean Fog Glow bloom without washing out the blue sky)
    _sdir = Vector((-0.14, 0.92, 0.34)).normalized()
    _dot = _wn.new('ShaderNodeVectorMath')
    _dot.operation = 'DOT_PRODUCT'
    _dot.inputs[1].default_value = (_sdir.x, _sdir.y, _sdir.z)
    _WSUN_DIR = _dot.inputs[1]
    _wl.new(_wtc.outputs['Generated'], _dot.inputs[0])

    _hrmp = _wn.new('ShaderNodeValToRGB')
    _hrmp.color_ramp.interpolation = 'EASE'
    _hrmp.color_ramp.elements[0].position = 0.972
    _hrmp.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    _eh1 = _hrmp.color_ramp.elements.new(0.990)
    _eh1.color = (0.45, 0.45, 0.45, 1.0)
    _hrmp.color_ramp.elements[1].position = 0.999
    _hrmp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    _wl.new(_dot.outputs['Value'], _hrmp.inputs['Fac'])

    _smul = _wn.new('ShaderNodeMath')
    _smul.operation = 'MULTIPLY'
    _smul.inputs[1].default_value = 1.0
    _WSUN_STR = _smul.inputs[1]
    _wl.new(_hrmp.outputs['Color'], _smul.inputs[0])

    _sglow = _wn.new('ShaderNodeMix')
    _sglow.data_type = 'RGBA'
    _sglow.blend_type = 'ADD'
    _sglow.inputs['B'].default_value = (1.65, 1.60, 1.45, 1.0)
    _wl.new(_smul.outputs['Value'], _sglow.inputs['Factor'])
    _wl.new(_mix_cl.outputs['Result'], _sglow.inputs['A'])

    _core = _wn.new('ShaderNodeValToRGB')
    _core.color_ramp.elements[0].position = 0.9980
    _core.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    _core.color_ramp.elements[1].position = 0.9996
    _core.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    _wl.new(_dot.outputs['Value'], _core.inputs['Fac'])

    _cmul2 = _wn.new('ShaderNodeMath')
    _cmul2.operation = 'MULTIPLY'
    _cmul2.inputs[1].default_value = 1.0
    _WSUN_CORE_STR = _cmul2.inputs[1]
    _wl.new(_core.outputs['Color'], _cmul2.inputs[0])

    _score = _wn.new('ShaderNodeMix')
    _score.data_type = 'RGBA'
    _score.blend_type = 'ADD'
    _score.inputs['B'].default_value = (5.5, 5.2, 4.4, 1.0)
    _wl.new(_cmul2.outputs['Value'], _score.inputs['Factor'])
    _wl.new(_sglow.outputs['Result'], _score.inputs['A'])
    _wl.new(_score.outputs['Result'], bg.inputs[0])
else:
    _wl.new(_wramp.outputs['Color'], bg.inputs[0])

# Mist settings (depth.md: skyline objects blend ~40% toward horizon color, dark floor lifted 15%)
try:
    S.view_layers[0].use_pass_mist = True
    W.mist_settings.start = 14.0
    W.mist_settings.depth = 55.0
    W.mist_settings.falloff = 'QUADRATIC'
except Exception:
    pass

# ---------------- Blender 5.x Compositor (Mist Pass + Emissive-Only Fog Glow + Per-Look Vignette) ----------------
_COMP_MIST_COL = None
_COMP_MIST_STR = None
_COMP_VIG_STR = None

def setup_compositor():
    global _COMP_MIST_COL, _COMP_MIST_STR, _COMP_VIG_STR
    if ENGINE == 'WORKBENCH':
        return
    try:
        ng = bpy.data.node_groups.new('PVM_Ricks_Comp', 'CompositorNodeTree')
        S.compositing_node_group = ng
        ng.interface.new_socket(name='Image', in_out='OUTPUT', socket_type='NodeSocketColor')
        rl = ng.nodes.new('CompositorNodeRLayers')
        out = ng.nodes.new('NodeGroupOutput')

        # 1. Aerial Mist Pass blend (horizon haze: depth.md ~38% at skyline)
        mul = ng.nodes.new('ShaderNodeMath')
        mul.operation = 'MULTIPLY'
        mul.inputs[1].default_value = 0.35
        _COMP_MIST_STR = mul.inputs[1]

        mist_mix = ng.nodes.new('ShaderNodeMix')
        mist_mix.data_type = 'RGBA'
        mist_mix.blend_type = 'MIX'
        mist_mix.inputs[7].default_value = hexc('#9fb6e6')
        _COMP_MIST_COL = mist_mix.inputs[7]

        ng.links.new(rl.outputs['Mist'], mul.inputs[0])
        ng.links.new(mul.outputs['Value'], mist_mix.inputs[0])
        ng.links.new(rl.outputs['Image'], mist_mix.inputs[6])

        # 2. Fog Glow ONLY on true emitters (sun, lamps, fire, sparks — white 2D faces NEVER bloom!)
        gl = ng.nodes.new('CompositorNodeGlare')
        try:
            gl.inputs['Type'].default_value = 'Fog Glow'
            gl.inputs['Threshold'].default_value = 1.95 if PBR_MODE else 1.35
            gl.inputs['Strength'].default_value = 0.45 if PBR_MODE else 0.38
            gl.inputs['Size'].default_value = 0.75 if PBR_MODE else 0.68
        except Exception:
            pass
        ng.links.new(mist_mix.outputs[2], gl.inputs['Image'])

        # 3. Color balance (AgX PBR needs only subtle clean polish; legacy toon uses warm lift)
        cb = ng.nodes.new('CompositorNodeColorBalance')
        try:
            cb.inputs['Type'].default_value = 'Lift/Gamma/Gain'
            if PBR_MODE:
                cb.inputs[4].default_value = (1.004, 1.002, 1.006, 1.0)
                cb.inputs[6].default_value = (1.00, 1.00, 1.00, 1.0)
                cb.inputs[8].default_value = (1.01, 1.01, 1.00, 1.0)
            else:
                cb.inputs[4].default_value = (1.012, 1.003, 1.005, 1.0)
                cb.inputs[6].default_value = (0.97, 0.97, 0.97, 1.0)
                cb.inputs[8].default_value = (1.03, 1.02, 1.01, 1.0)
        except Exception:
            pass
        ng.links.new(gl.outputs['Image'], cb.inputs['Image'])

        # 4. Per-look 4-corner optical vignette (grade.md: day 0.14, golden 0.25, indoor 0.33, night 0.54!)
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
            vmix.inputs[0].default_value = 0.14
            _COMP_VIG_STR = vmix.inputs[0]
            ng.links.new(em.outputs['Mask'], bl.inputs['Image'])
            ng.links.new(cb.outputs['Image'], vmix.inputs[6])
            ng.links.new(bl.outputs['Image'], vmix.inputs[7])
            ng.links.new(vmix.outputs[2], out.inputs['Image'])
        except Exception:
            ng.links.new(cb.outputs['Image'], out.inputs['Image'])
    except Exception as e:
        print('Compositor setup skipped:', e)

setup_compositor()

HDRI_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'hdri'))
if not os.path.isdir(HDRI_DIR):
    HDRI_DIR = r'e:\Animation\animated-shorts-kit\code\public\hdri'

def set_hdri_world(slug='kloofendal_48d_partly_cloudy_puresky', strength=1.0, rot_z_deg=0.0):
    """Switch World to a real 2K Poly Haven CC0 HDRI Sky for photographic clouds, reflections, and sky-bounce lighting!"""
    cand = None
    for fn in (f'{slug}_2k.hdr', f'{slug}_2k.exr', f'{slug}_1k.hdr', f'{slug}.hdr'):
        p = os.path.join(HDRI_DIR, fn)
        if os.path.exists(p):
            cand = p
            break
    if not cand:
        print(f'[WARN] set_hdri_world missing HDRI: {slug} (run fetch_polyhaven.py --get-hdri {slug})')
        return False
    _wn.clear()
    ow = _wn.new('ShaderNodeOutputWorld')
    bw = _wn.new('ShaderNodeBackground')
    bw.inputs['Strength'].default_value = strength
    tc_ = _wn.new('ShaderNodeTexCoord')
    mp_ = _wn.new('ShaderNodeMapping')
    mp_.inputs['Rotation'].default_value = (0.0, 0.0, math.radians(rot_z_deg))
    env = _wn.new('ShaderNodeTexEnvironment')
    env.image = bpy.data.images.load(cand, check_existing=True)
    _wl.new(tc_.outputs['Generated'], mp_.inputs['Vector'])
    _wl.new(mp_.outputs['Vector'], env.inputs['Vector'])
    _wl.new(env.outputs['Color'], bw.inputs['Color'])
    _wl.new(bw.outputs['Background'], ow.inputs['Surface'])
    return True

def set_sky_gradient(top_hex, hor_hex, strength=1.05, mist_strength=0.35, vig_strength=0.14, sun_glow=1.0, clouds=1.0):
    """Update vertical sky gradient, clouds, sun halo, Mist Pass, and per-look Vignette."""
    _wramp.color_ramp.elements[0].color = hexc(hor_hex)
    _wramp.color_ramp.elements[1].color = hexc(top_hex)
    if not PBR_MODE:
        _wnt.links.new(_wramp.outputs['Color'], bg.inputs[0])
    bg.inputs[1].default_value = strength
    if _WSUN_STR is not None:
        _WSUN_STR.default_value = sun_glow
    if _WSUN_CORE_STR is not None:
        _WSUN_CORE_STR.default_value = 1.0 if sun_glow > 0.05 else 0.0
    if _WCLOUD_STR is not None:
        _WCLOUD_STR.default_value = clouds
    if _COMP_MIST_COL is not None:
        _COMP_MIST_COL.default_value = hexc(hor_hex)
    if _COMP_MIST_STR is not None:
        _COMP_MIST_STR.default_value = mist_strength
    if _COMP_VIG_STR is not None:
        _COMP_VIG_STR.default_value = vig_strength

# 5 calibrated Ricks Clips lighting presets (vivid PBR skies + dramatic lighting contrast)
RICKS_LOOKS = {
    'day':    {'top': '#1d56d8', 'hor': '#8cb6f5', 'str': 1.05, 'sun_e': 3.4, 'sun_c': (1.0, 0.95, 0.86), 'mist': 0.34, 'vig': 0.14, 'sun_glow': 1.0, 'clouds': 1.0},
    'night':  {'top': '#0a1848', 'hor': '#1d3c8f', 'str': 0.72, 'sun_e': 1.2, 'sun_c': (0.48, 0.68, 1.0), 'mist': 0.32, 'vig': 0.50, 'sun_glow': 0.0, 'clouds': 0.25},
    'golden': {'top': '#5c4b8a', 'hor': '#ff9d5c', 'str': 0.95, 'sun_e': 3.6, 'sun_c': (1.0, 0.72, 0.42), 'mist': 0.36, 'vig': 0.24, 'sun_glow': 1.2, 'clouds': 0.8},
    'indoor': {'top': '#2a2420', 'hor': '#4a3d34', 'str': 0.35, 'sun_e': 0.55, 'sun_c': (1.0, 0.90, 0.74), 'mist': 0.03, 'vig': 0.34, 'sun_glow': 0.0, 'clouds': 0.0},
    'crowd':  {'top': '#2262e0', 'hor': '#9cc2f5', 'str': 1.05, 'sun_e': 3.2, 'sun_c': (1.0, 0.96, 0.88), 'mist': 0.28, 'vig': 0.14, 'sun_glow': 0.8, 'clouds': 0.9},
}

# ---------------- materials (Cinematic PBR default + legacy cel-shading fallback via --toon) ----------------
MATS = {}
def _cel_tint(c_lin, mul_rgb):
    return (min(1.0, c_lin[0] * mul_rgb[0]), min(1.0, c_lin[1] * mul_rgb[1]), min(1.0, c_lin[2] * mul_rgb[2]), 1.0)

def mat_pbr(col, rough=0.65, metallic=0.0, bump_s=0.18, noise_scale=18.0, coat=0.0, emit=None, emit_s=0.0):
    """Rich procedural PBR material (Principled BSDF + subtle surface micro-bump & roughness variation)."""
    key = ('pbr', col, rough, metallic, bump_s, noise_scale, coat, emit, emit_s)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('pbr_' + col)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(col)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metallic
    if coat > 0.0:
        try:
            b.inputs['Coat Weight'].default_value = coat
            b.inputs['Coat Roughness'].default_value = 0.08
        except Exception:
            pass
    if emit:
        b.inputs['Emission Color'].default_value = hexc(emit)
        b.inputs['Emission Strength'].default_value = emit_s
    if bump_s > 0.0:
        tc = nt.nodes.new('ShaderNodeTexCoord')
        ns = nt.nodes.new('ShaderNodeTexNoise')
        ns.inputs['Scale'].default_value = noise_scale
        ns.inputs['Detail'].default_value = 6.0
        ns.inputs['Roughness'].default_value = 0.6
        bmp = nt.nodes.new('ShaderNodeBump')
        bmp.inputs['Strength'].default_value = bump_s
        bmp.inputs['Distance'].default_value = 0.018
        nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
        nt.links.new(ns.outputs['Fac'], bmp.inputs['Height'])
        nt.links.new(bmp.outputs['Normal'], b.inputs['Normal'])
    MATS[key] = m
    return m

def mat_pbr_wood(col1='#3d2b22', col2='#6b5142', scale=4.5, rough=0.82, bump_s=0.55):
    """Weathered PBR timber with stretched wood-grain fibers & bump."""
    key = ('pwood', col1, col2, scale, rough)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('pwood_' + col1)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1.5, 16.0, 10.0)
    ns = nt.nodes.new('ShaderNodeTexNoise')
    ns.inputs['Scale'].default_value = scale
    ns.inputs['Detail'].default_value = 10.0
    ns.inputs['Distortion'].default_value = 1.2
    cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position = 0.25
    cr.color_ramp.elements[0].color = hexc(col1)
    cr.color_ramp.elements[1].position = 0.82
    cr.color_ramp.elements[1].color = hexc(col2)
    bmp = nt.nodes.new('ShaderNodeBump')
    bmp.inputs['Strength'].default_value = bump_s
    bmp.inputs['Distance'].default_value = 0.02
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], ns.inputs['Vector'])
    nt.links.new(ns.outputs['Fac'], cr.inputs['Fac'])
    nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(ns.outputs['Fac'], bmp.inputs['Height'])
    nt.links.new(bmp.outputs['Normal'], b.inputs['Normal'])
    MATS[key] = m
    return m

def mat_pbr_gravel(scale=18.0, rough=0.86):
    """Multi-colored river gravel/ballast PBR with dark crevices & strong pebble bump."""
    key = ('pgrv', scale, rough)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('pgrv')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord')
    vor = nt.nodes.new('ShaderNodeTexVoronoi')
    vor.feature = 'F1'
    vor.inputs['Scale'].default_value = scale
    vor_e = nt.nodes.new('ShaderNodeTexVoronoi')
    vor_e.feature = 'DISTANCE_TO_EDGE'
    vor_e.inputs['Scale'].default_value = scale
    rc = nt.nodes.new('ShaderNodeValToRGB')
    rc.color_ramp.interpolation = 'CONSTANT'
    rc.color_ramp.elements[0].position = 0.0
    rc.color_ramp.elements[0].color = (0.09, 0.075, 0.072, 1.0)
    rc.color_ramp.elements.new(0.25).color = (0.20, 0.145, 0.12, 1.0)
    rc.color_ramp.elements.new(0.50).color = (0.24, 0.22, 0.21, 1.0)
    rc.color_ramp.elements.new(0.75).color = (0.32, 0.16, 0.11, 1.0)
    rc.color_ramp.elements[1].position = 0.88
    rc.color_ramp.elements[1].color = (0.38, 0.30, 0.24, 1.0)
    crev = nt.nodes.new('ShaderNodeValToRGB')
    crev.color_ramp.elements[0].position = 0.02
    crev.color_ramp.elements[0].color = (0.08, 0.07, 0.08, 1.0)
    crev.color_ramp.elements[1].position = 0.22
    crev.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    mul = nt.nodes.new('ShaderNodeMix')
    mul.data_type = 'RGBA'
    mul.blend_type = 'MULTIPLY'
    mul.inputs['Factor'].default_value = 1.0
    bmp = nt.nodes.new('ShaderNodeBump')
    bmp.inputs['Strength'].default_value = 0.90
    bmp.inputs['Distance'].default_value = 0.04
    nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
    nt.links.new(tc.outputs['Object'], vor_e.inputs['Vector'])
    nt.links.new(vor.outputs['Color'], rc.inputs['Fac'])
    nt.links.new(vor_e.outputs['Distance'], crev.inputs['Fac'])
    nt.links.new(rc.outputs['Color'], mul.inputs['A'])
    nt.links.new(crev.outputs['Color'], mul.inputs['B'])
    nt.links.new(mul.outputs['Result'], b.inputs['Base Color'])
    nt.links.new(vor_e.outputs['Distance'], bmp.inputs['Height'])
    nt.links.new(bmp.outputs['Normal'], b.inputs['Normal'])
    MATS[key] = m
    return m

def mat_pbr_rock(col_dark='#4a1c12', col_mid='#9e3b20', col_lit='#c75b30', scale=1.4, rough=0.90):
    """Chunky stratified sandstone/cliff rock PBR."""
    key = ('prock', col_dark, col_mid, col_lit, scale)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('prock_' + col_mid)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (0.2, 0.2, 0.8)
    wv = nt.nodes.new('ShaderNodeTexWave')
    wv.bands_direction = 'Z'
    wv.inputs['Scale'].default_value = 0.45
    wv.inputs['Distortion'].default_value = 7.5
    ns = nt.nodes.new('ShaderNodeTexNoise')
    ns.inputs['Scale'].default_value = scale
    ns.inputs['Detail'].default_value = 10.0
    ns.inputs['Roughness'].default_value = 0.72
    mf = nt.nodes.new('ShaderNodeMix')
    mf.data_type = 'FLOAT'
    mf.inputs['Factor'].default_value = 0.65
    cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position = 0.22
    cr.color_ramp.elements[0].color = hexc(col_dark)
    cr.color_ramp.elements.new(0.55).color = hexc(col_mid)
    cr.color_ramp.elements[1].position = 0.88
    cr.color_ramp.elements[1].color = hexc(col_lit)
    bmp = nt.nodes.new('ShaderNodeBump')
    bmp.inputs['Strength'].default_value = 0.95
    bmp.inputs['Distance'].default_value = 0.25
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], wv.inputs['Vector'])
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
    nt.links.new(wv.outputs['Fac'], mf.inputs['A'])
    nt.links.new(ns.outputs['Fac'], mf.inputs['B'])
    nt.links.new(mf.outputs['Result'], cr.inputs['Fac'])
    nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(mf.outputs['Result'], bmp.inputs['Height'])
    nt.links.new(bmp.outputs['Normal'], b.inputs['Normal'])
    MATS[key] = m
    return m

def mat_pbr_asphalt(col='#2c2d32', rough=0.84):
    """PBR road asphalt with fine aggregate grit bump."""
    return mat_pbr(col, rough=rough, metallic=0.0, bump_s=0.45, noise_scale=42.0)

def mat_pbr_glass(col='#cbe4ff', rough=0.06, alpha=0.35):
    """Reflective PBR glass for car windows, storefronts, and jars."""
    key = ('pglass', col, rough, alpha)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new('pglass')
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(col)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Alpha'].default_value = alpha
    try:
        b.inputs['Coat Weight'].default_value = 0.9
        m.surface_render_method = 'BLENDED'
    except Exception:
        pass
    MATS[key] = m
    return m

PBR_TEX_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'pbr_textures'))
if not os.path.isdir(PBR_TEX_DIR):
    PBR_TEX_DIR = r'e:\Animation\animated-shorts-kit\code\public\pbr_textures'

def mat_pbr_tex(slug, uv_scale=(2.0, 2.0), normal_s=1.0, bump_s=0.35, use_box=True):
    """Load real 2K photographic CC0 PBR texture set (Diffuse + Rough + Normal + Disp) downloaded by fetch_polyhaven.py."""
    key = ('ptex', slug, uv_scale, normal_s, bump_s, use_box)
    if key in MATS:
        return MATS[key]
    tdir = os.path.join(PBR_TEX_DIR, slug)
    if not os.path.isdir(tdir):
        print(f'[WARN] mat_pbr_tex missing folder: {tdir} (run fetch_polyhaven.py --get-tex {slug})')
        return mat_pbr('#6a5d52', rough=0.82)
    m = bpy.data.materials.new('ptex_' + slug)
    m.use_nodes = True
    nt = m.node_tree; n = nt.nodes; l = nt.links
    b = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord')
    mp = n.new('ShaderNodeMapping')
    sx, sy = (uv_scale, uv_scale) if isinstance(uv_scale, (int, float)) else uv_scale
    mp.inputs['Scale'].default_value = (sx, sy, sx)
    l.new(tc.outputs['Object' if use_box else 'UV'], mp.inputs['Vector'])

    def _load(prefix, non_color=False):
        for ext in ('jpg', 'png', 'exr'):
            p = os.path.join(tdir, f'{prefix}.{ext}')
            if os.path.exists(p):
                tn = n.new('ShaderNodeTexImage')
                tn.image = img(p)
                if non_color:
                    try: tn.image.colorspace_settings.name = 'Non-Color'
                    except Exception: pass
                if use_box:
                    tn.projection = 'BOX'; tn.projection_blend = 0.25
                l.new(mp.outputs['Vector'], tn.inputs['Vector'])
                return tn
        return None

    t_diff = _load('diff', False)
    if t_diff: l.new(t_diff.outputs['Color'], b.inputs['Base Color'])
    t_rough = _load('rough', True)
    if t_rough: l.new(t_rough.outputs['Color'], b.inputs['Roughness'])
    t_nor = _load('nor', True)
    t_disp = _load('disp', True)
    cur_norm = None
    if t_nor:
        nm = n.new('ShaderNodeNormalMap')
        nm.inputs['Strength'].default_value = normal_s
        l.new(t_nor.outputs['Color'], nm.inputs['Color'])
        cur_norm = nm.outputs['Normal']
    if t_disp and bump_s > 0:
        bm = n.new('ShaderNodeBump')
        bm.inputs['Strength'].default_value = bump_s
        bm.inputs['Distance'].default_value = 0.04
        l.new(t_disp.outputs['Color'], bm.inputs['Height'])
        if cur_norm: l.new(cur_norm, bm.inputs['Normal'])
        cur_norm = bm.outputs['Normal']
    if cur_norm:
        l.new(cur_norm, b.inputs['Normal'])
    MATS[key] = m
    return m

def mat_toon(col, rough=0.72, spec=0.08, emit=None, emit_s=0.0, cel=True, shadow_hex=None):
    """In PBR_MODE (default): builds tactile PBR Principled BSDF. In --toon mode: 2.5D Cel-Shading."""
    if PBR_MODE:
        return mat_pbr(col, rough=rough, metallic=0.0, bump_s=0.14 if not emit else 0.0, noise_scale=16.0, emit=emit, emit_s=emit_s)
    key = ('t', col, rough, spec, emit, emit_s, cel, shadow_hex)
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
        sh_col = hexc(shadow_hex) if shadow_hex else _cel_tint(c, (0.48, 0.42, 0.44))
        cr.color_ramp.elements[0].position = 0.22
        cr.color_ramp.elements[0].color = sh_col
        e_mid = cr.color_ramp.elements.new(0.40)
        e_mid.color = _cel_tint(c, (0.80, 0.77, 0.79))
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

def mat_planks(col1='#f0b868', col2='#dea04b', mortar='#571e00', scale=4.0, rough=0.68):
    """Bright saturated wood-plank toon material (textures.md: L* 68-74, thin crisp dark seams 3.3% pitch)."""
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
    br.inputs['Mortar Size'].default_value = 0.009  # textures.md: thin crisp 3-4 px gaps, not thick blurry lines
    br.inputs['Mortar Smooth'].default_value = 0.03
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
    use_ink = 0.0 if PBR_MODE else ink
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
        if use_ink:
            me.materials.append(INK)
        if share:
            MESHES[share] = me
    o = bpy.data.objects.new(name, me)
    S.collection.objects.link(o)
    o.parent = parent or ROOT
    o.rotation_mode = 'ZYX'
    o.location = loc
    o.rotation_euler = rot
    if use_ink:
        md = o.modifiers.new('ink', 'SOLIDIFY')
        md.thickness = use_ink * INKX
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

# Built-in CC0 .glb model library (code/public/models/) for 1-line import_glb_toon(model_path('sedan'), ...)
MODELS_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'models'))
if not os.path.isdir(MODELS_DIR):
    MODELS_DIR = r'e:\Animation\animated-shorts-kit\code\public\models'
MODELS_LIB = {
    'sedan':         'boxy-sedan-70s-7d55f7.glb',
    'truck':         'sound-recording-truck-e85459.glb',
    'scooter':       'rental-scooter-031ee2.glb',
    'bicycle':       'city-bicycle-5b67d1.glb',
    'oak_tree':      'oak-tree-50ee7c.glb',
    'shrub':         'potted-shrub-43bd21.glb',
    'bench':         'park-bench-3059dc.glb',
    'street_lamp':   'street-lamp-29f365.glb',
    'traffic_light': 'traffic-light-b217a2.glb',
    'wall_lantern':  'wall-lantern-abf2b1.glb',
    'sofa':          'sofa-9c0e7e.glb',
    'desk':          'office-desk-021eb3.glb',
    'chair':         'office-chair-7c9874.glb',
    'floor_lamp':    'floor-lamp-f0ba3f.glb',
    'tv':            'flat-screen-television-97b1f3.glb',
    'computer':      'computer-bench-run-lit-87d9cf.glb',
    'barrel':        'barrel-8d63c4.glb',
    'crate':         'wooden-crate-e46521.glb',
    'trash_can':     'metal-trash-can-f57043.glb',
}
def model_path(key):
    """Resolve a built-in CC0 .glb key (e.g. 'sedan', 'oak_tree', 'sofa') or custom filename in code/public/models/."""
    fn = MODELS_LIB.get(key, key if key.endswith('.glb') else key + '.glb')
    return os.path.join(MODELS_DIR, fn)

def import_glb_toon(path, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0, parent=None, ink=0.008):
    """Import a CC0 .glb/.gltf model into Y-up world. In PBR_MODE (default): keeps full PBR textures/roughness/metallic with ZERO 3D ink!"""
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
    if not PBR_MODE:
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

import_glb_pbr = import_glb_toon  # Clean alias for Cinematic PBR mode

def mat_volumetric_beam(col='#d8e8ff', strength=2.2, max_alpha=0.26, edge_power=2.6):
    """Cinema-grade soft-edge volumetric beam (Fresnel edge fade * vertical Z fade — NEVER a hard solid cone!)."""
    m = bpy.data.materials.new('VolBeam')
    m.use_nodes = True
    nt = m.node_tree; n = nt.nodes; l = nt.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial')
    mx  = n.new('ShaderNodeMixShader')
    tr  = n.new('ShaderNodeBsdfTransparent')
    em  = n.new('ShaderNodeEmission')
    em.inputs[0].default_value = hexc(col); em.inputs[1].default_value = strength
    # Soft Fresnel edge falloff: 1.0 at center, 0.0 at silhouette edges!
    lw  = n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.5
    inv = n.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    pw  = n.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = edge_power
    l.new(lw.outputs['Facing'], inv.inputs[1]); l.new(inv.outputs['Value'], pw.inputs[0])
    # Soft vertical Z fade (bright at source top, dissolves softly to 0 at bottom!)
    tc  = n.new('ShaderNodeTexCoord')
    sep = n.new('ShaderNodeSeparateXYZ')
    l.new(tc.outputs['Generated'], sep.inputs['Vector'])
    zf  = n.new('ShaderNodeValToRGB'); zf.color_ramp.interpolation = 'EASE'
    zf.color_ramp.elements[0].position = 0.0;  zf.color_ramp.elements[0].color = (0, 0, 0, 1)
    zf.color_ramp.elements[1].position = 0.85; zf.color_ramp.elements[1].color = (max_alpha, max_alpha, max_alpha, 1)
    l.new(sep.outputs['Z'], zf.inputs['Fac'])
    mul = n.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
    l.new(pw.outputs['Value'], mul.inputs[0]); l.new(zf.outputs['Color'], mul.inputs[1])
    l.new(mul.outputs['Value'], mx.inputs[0])
    l.new(tr.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m

def glow_cone(parent, loc, h=2.4, r_top=0.18, r_bot=1.15, col='#ffbe6b', alpha=0.22):
    """Soft Fresnel-feathered volumetric light cone for searchlights, streetlamps, and god-rays."""
    m = mat_volumetric_beam(col=col, strength=2.2, max_alpha=alpha, edge_power=2.6)
    return obj('gcone', g_cyl(r_top, r_bot, h, 24, caps=False), m, loc, parent=parent, ink=0, smooth=True, shadow=False)

def make_parachute_flare(parent, loc, col='#ffbe55'):
    """Realistic falling wartime parachute flare: glowing burning core + curved luminous smoke trail + warm sky glow."""
    fg = grp('ParachuteFlare', loc, parent=parent)
    m_core = mat_emit(col, s=16.0)
    m_tail = mat_volumetric_beam(col='#ff9d42', strength=3.4, max_alpha=0.45, edge_power=1.6)
    obj('flare_core', g_sphere(0.16, 12, 8), m_core, (0, 0, 0), parent=fg, ink=0, smooth=True, shadow=False)
    # 3 slanted luminous smoke-trail ribbons drifting upward behind the falling flare!
    for i, (dx, dz, h, r1, r2) in enumerate([(0.35, 1.4, 2.8, 0.08, 0.24), (0.85, 3.6, 3.2, 0.16, 0.36), (1.45, 5.8, 3.0, 0.24, 0.45)]):
        o = obj(f'flare_smoke_{i}', g_cyl(r2, r1, h, 14, caps=False), m_tail, (dx, 0, dz), parent=fg, ink=0, smooth=True, shadow=False)
        o.rotation_euler = (0, math.radians(-16 - i * 4), 0)
    return fg

def make_cloud_3tone(parent, loc, scale=1.0):
    """Forensic Ricks Clips 3-tone cloud (textures.md): white sunlit top, pale blue-white mid, lavender underside #b7b3d4."""
    cg = grp('cloud3', loc, parent=parent)
    cg.scale = (scale, scale, scale)
    m_cloud = mat_toon('#ffffff', shadow_hex='#b7b3d4')  # lavender underside in shadow!
    for dx, dy, r in [(-1.2, -0.05, 0.95), (0.0, 0.25, 1.3), (1.15, -0.02, 1.0), (-0.5, 0.1, 1.05), (0.55, 0.08, 1.08)]:
        obj('cp', g_sphere(r, 12, 8), m_cloud, (dx, dy, 0), parent=cg, ink=0.008, smooth=True, shadow=False)
    return cg

def mesh_from(bm, name='tmp'):
    return bm

R = random.Random(11).random
P2 = math.pi / 2
