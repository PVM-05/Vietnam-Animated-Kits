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

def glow_cone(parent, loc, h=2.4, r_top=0.18, r_bot=1.15, col='#ffbe6b', alpha=0.18):
    """Soft translucent light cone for streetlamps, doorways, and spotlights (iconic Ricks Clips night/indoor depth)."""
    m = mat_fade(col, emit=True)
    set_alpha(m, alpha)
    return obj('gcone', g_cyl(r_top, r_bot, h, 14, caps=False), m, loc, parent=parent, ink=0, smooth=True, shadow=False)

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

# ---------------- key light (Cinematic PBR directional sun + subtle sky fill) ----------------
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); S.collection.objects.link(sun)
sun.data.energy = 3.4 if PBR_MODE else 2.2
sun.data.color = (1.0, 0.95, 0.86)
sun.data.angle = math.radians(2.4 if PBR_MODE else 12)
sun.rotation_euler = (math.radians(52), 0, math.radians(-38))
fill = bpy.data.objects.new('fill', bpy.data.lights.new('fill', 'AREA')); S.collection.objects.link(fill)
fill.data.energy = 60 if PBR_MODE else 155
fill.data.size = 6; fill.data.color = (0.78, 0.88, 1.0); fill.location = (0, -9, 4); fill.rotation_euler = (math.radians(70), 0, 0)

# ---------------- 2D Anime Radial Speed-Lines Overlay (iconic @RicksClips3000 reaction close-up FX) ----------------
def make_speed_lines_mat():
    m = bpy.data.materials.new('fx_speed_lines')
    m.use_nodes = True
    nt = m.node_tree; n = nt.nodes; l = nt.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial')
    mx = n.new('ShaderNodeMixShader')
    tr = n.new('ShaderNodeBsdfTransparent')
    em = n.new('ShaderNodeEmission')
    em.inputs[0].default_value = (1.0, 1.0, 1.0, 1.0)
    em.inputs[1].default_value = 1.65
    tc = n.new('ShaderNodeTexCoord')
    mp = n.new('ShaderNodeMapping')
    mp.inputs['Location'].default_value = (-0.5, -0.5, 0.0)
    l.new(tc.outputs['UV'], mp.inputs['Vector'])
    # Radial angle lines + center clear mask
    rad = n.new('ShaderNodeTexGradient')
    rad.gradient_type = 'RADIAL'
    l.new(mp.outputs['Vector'], rad.inputs['Vector'])
    wv = n.new('ShaderNodeTexWave')
    wv.wave_type = 'BANDS'
    wv.inputs['Scale'].default_value = 42.0
    wv.inputs['Distortion'].default_value = 1.8
    l.new(rad.outputs['Fac'], wv.inputs['Vector'])
    dist = n.new('ShaderNodeVectorMath')
    dist.operation = 'LENGTH'
    l.new(mp.outputs['Vector'], dist.inputs[0])
    rmp_r = n.new('ShaderNodeValToRGB')
    rmp_r.color_ramp.elements[0].position = 0.26
    rmp_r.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    rmp_r.color_ramp.elements[1].position = 0.48
    rmp_r.color_ramp.elements[1].color = (0.85, 0.85, 0.85, 1.0)
    l.new(dist.outputs['Value'], rmp_r.inputs['Fac'])
    rmp_w = n.new('ShaderNodeValToRGB')
    rmp_w.color_ramp.elements[0].position = 0.72
    rmp_w.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    rmp_w.color_ramp.elements[1].position = 0.88
    rmp_w.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    l.new(wv.outputs['Fac'], rmp_w.inputs['Fac'])
    mul = n.new('ShaderNodeMath')
    mul.operation = 'MULTIPLY'
    l.new(rmp_r.outputs['Color'], mul.inputs[0])
    l.new(rmp_w.outputs['Color'], mul.inputs[1])
    l.new(mul.outputs['Value'], mx.inputs[0])
    l.new(tr.outputs[0], mx.inputs[1])
    l.new(em.outputs[0], mx.inputs[2])
    l.new(mx.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = 'BLENDED'
    except Exception:
        pass
    return m

SPEED_LINES = obj('speed_lines', g_plane(2.4, 4.2), make_speed_lines_mat(), (0, -99, 0), parent=FXG, ink=0, shadow=False)

# Blender stage, part 4: YOUR SETS. One group per set, each at its own X offset so they never overlap.
# Example showcases PVM Vietnamese Ricks Clips EEVEE Look-Dev:
#   - 'street': Vietnamese tube-house street + sidewalk trà đá cafe + karst skyline + moving car + clouds (preset 'day')
#   - 'study':  Warm bright wood-plank interior study with bookshelves, desk, lamps, and globe (preset 'indoor')
# Replace with your story's sets (matching SET names & X offsets in story.js).
SETS = {}      # name -> group (shown only while a shot uses it)
SET_X = {}     # name -> x offset
SET_LOOK = {}  # name -> preset key ('day'|'night'|'golden'|'indoor'|'crowd') OR tuple (sky_hex, sky_str, sun_e, sun_rgb)

# ---------- Vietnamese town street (outdoors, Ricks 'day' preset) ----------
SET_X['street'] = 0
ST = grp('set_street', (0, 0, 0))
SETS['street'] = ST
SET_LOOK['street'] = 'day'

obj('road', g_plane(56, 34), mat_toon('#7d766e', 0.88), (0, 0, 0), (-P2, 0, 0), ST, ink=0)
# Road markings
for rx in range(-20, 24, 4):
    obj('dash', g_box(1.8, 0.02, 0.16), mat_toon('#f2efe6'), (rx, 0.01, -0.4), parent=ST, ink=0)

vn_street_row(ST, z=-7.2, count=9, seed=42)
vn_cafe_sidewalk(ST, x=-2.4, z=-2.6, ry=0.15)
vn_cafe_sidewalk(ST, x=4.2, z=-2.7, ry=-0.2)
vn_karst_skyline(ST, z=-38, count=13)

for i in range(7):
    x = -12 + i * 4.0
    lp = grp('lamp', (x, 0, -2.3), parent=ST)
    obj('post', g_cyl(0.05, 0.06, 2.8, 10), mat_toon('#2c2a33'), (0, 1.4, 0), parent=lp, ink=0.006)
    obj('bulb', g_sphere(0.14, 12, 10), mat_emit('#fff1c4', 2.6), (0, 2.9, 0), parent=lp, ink=0.004)

CLOUDS = []
for i in range(6):
    c = grp('cloud', (-16 + i * 6.5, 9.5 + (i % 3), -24), parent=ST)
    CLOUDS.append(c)
    for k in range(3):
        obj('puff', g_sphere(1.3 - k * 0.2, 12, 8), mat_toon('#ffffff', 0.9), (k * 1.15 - 1.15, 0.2 * (k % 2), 0), parent=c, ink=0.01, smooth=True)

CAR, WHEELS = make_car(ST, body='#3fc1c9', roof='#f6efe0', loc=(-6, 0, 0.6), ry=P2)

# ---------- study (indoors, Ricks 'indoor' preset with bright wood planks L* 72-80) ----------
SET_X['study'] = 60
SD = grp('set_study', (60, 0, 0))
SETS['study'] = SD
SET_LOOK['study'] = 'indoor'

room(SD, 9, 8, 3.5, mat_brick('#d6a87c', '#c9986b', '#eadbc8', scale=3.2), mat_planks('#d8b886', '#caa470', '#5a3e28', scale=3.5))
shelf(SD, -3.2, -3.6)
shelf(SD, 3.2, -3.6)
desk(SD, 0, -1.6, col='#9a683e', w=1.4, d=0.75)
lamp(SD, 0, 2.7, -1.0, energy=95)
lamp(SD, -3, 2.4, -2.5, energy=55)
lamp(SD, 3, 2.4, -2.5, energy=55)
obj('globe', g_sphere(0.24, 18, 12), mat_toon('#3f86c9', 0.35), (0.35, 0.98, -1.6), parent=SD, ink=0.006, smooth=True)
obj('lamp_base', g_cyl(0.08, 0.11, 0.04, 12), mat_metal('#b8c4d0'), (-0.42, 0.76, -1.6), parent=SD, ink=0.004)
obj('lamp_stem', g_cyl(0.02, 0.02, 0.32, 8), mat_metal('#b8c4d0'), (-0.42, 0.94, -1.6), parent=SD, ink=0.004)
obj('lamp_shade', g_cone(0.20, 0.22, 14), mat_emit('#ffe8a6', 2.2), (-0.42, 1.15, -1.6), parent=SD, ink=0.005)

def animate_sets(f, setname):
    """Per-frame life for each set (call every frame). Keep something moving in every shot."""
    if setname == 'street':
        for i, c in enumerate(CLOUDS):
            c.location = ((-16 + i * 6.5) + f * 0.012, c.location[1], c.location[2])
        CAR.location = (-6 + f * 0.05, 0, 0.6)
        for w in WHEELS:
            w.rotation_euler = (f * 0.14, 0, 0)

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
    # Calibrated for AgX - Punchy (exposure -0.22 -> 1.65 keeps #ffffff crisp pure white without blooming Fog Glow >= 1.95!)
    e.inputs[1].default_value = 1.65 if PBR_MODE else (2 ** -0.08)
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
    em.inputs[0].default_value = hexc('#0e0a0e') if PBR_MODE else hexc('#231314')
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

def make_projected_shadow_mat(name='char_proj_shadow', tint_hex='#121b2e', opacity=0.46):
    """Real sun-projected moving silhouette shadow for a 2D character card (uses the character's own alpha!)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; n = nt.nodes; l = nt.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial')
    tr = n.new('ShaderNodeBsdfTransparent')
    dk = n.new('ShaderNodeBsdfDiffuse')
    dk.inputs[0].default_value = hexc(tint_hex)
    tx = n.new('ShaderNodeTexImage'); tx.name = 'SHADOW_IMG'
    mul = n.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
    mul.inputs[1].default_value = opacity
    mx = n.new('ShaderNodeMixShader')
    l.new(tx.outputs['Alpha'], mul.inputs[0])
    l.new(mul.outputs['Value'], mx.inputs[0])
    l.new(tr.outputs[0], mx.inputs[1])
    l.new(dk.outputs[0], mx.inputs[2])
    l.new(mx.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = 'BLENDED'
    except Exception:
        pass
    return m, tx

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
        set_sky_gradient(L['top'], L['hor'], L['str'], L.get('mist', 0.34), L.get('vig', 0.14), L.get('sun_glow', 1.0), L.get('clouds', 1.0))
        sun.data.energy = L['sun_e']
        sun.data.color = L['sun_c']
    else:
        c_, s_, e_, col_ = look_spec
        set_sky_gradient(c_, c_, s_, 0.22, 0.14)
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

