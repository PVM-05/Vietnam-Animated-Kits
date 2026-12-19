r"""V5 CYCLES OPTIX CINEMA ENGINE — 3 Native 1080x1920 Benchmark Shots.
Upgrades EVERY layer that separated V4.6 from Ricks Clips:
1. Blender 5.3 CYCLES on NVIDIA RTX 4050 OPTIX + OptiX AI Denoiser (silky-smooth, zero-blotch
   raytraced shadows & true sky-dome global illumination bounce — ZERO EEVEE shadow-map artifacts!).
2. REAL 2K Poly Haven 3D Equirectangular HDRI Sky Domes (kloofendal / kloppenheim / belfast_sunset)
   with IsCameraRay split (crisp 3D receding clouds for camera; sun-capped cool-indigo bounce for shadows!).
3. High-Poly Catmull-Clark Subsurf Level-2 Sculpted Burlap Sandbags with Poly Haven `rough_linen`
   diff/normal/roughness maps + end-on curb bags + per-bag organic variation!
4. Real Poly Haven `brown_mud_02` wet battlefield mud, `weathered_brown_planks` trench floor,
   `bark_brown_02` 144-segment braided tree bark, real `.glb` crates/barrels, coiled rusted steel
   concertina barbed wire, and a 6-layer European farmland + timber-truss barn battlefield backdrop!
5. True 3D View-Z Aerial Perspective Haze + Studio Cinema Post-Processing (Dual-Radius Bloom/Glare,
   Cool Indigo Split-Tone Shadow Lift, Warm Highlight Glow, Filmic S-Curve, and Soft Corner Vignette!).

Outputs:
  e:\Animation\animated-shorts-kit\code\out\v5_cycles_benchmark\v5_bench_01_chop.jpg
  e:\Animation\animated-shorts-kit\code\out\v5_cycles_benchmark\v5_bench_02_binos.jpg
  e:\Animation\animated-shorts-kit\code\out\v5_cycles_benchmark\v5_bench_03_finale.jpg
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler

V4_DIR = r"e:\Animation\animated-shorts-kit\code\blender_hybrid_v4"
V2_DIR = r"e:\Animation\animated-shorts-kit\code\blender_rics_exact"
CC0_DIR = os.path.join(V4_DIR, "assets_cc0")
HDRI_PUB = r"e:\Animation\animated-shorts-kit\code\public\hdri"
MODELS_PUB = r"e:\Animation\animated-shorts-kit\code\public\models"
OUT_DIR = r"e:\Animation\animated-shorts-kit\code\out\v5_cycles_benchmark"

for p in (V4_DIR, V2_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

os.makedirs(OUT_DIR, exist_ok=True)

import v4_hybrid_rig as rig
import v2_assets as a


# ==================== 1. CYCLES OPTIX + REAL 3D HDRI SKY DOME ====================

def reset_cycles_scene(samples=36):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'

    # Activate NVIDIA RTX 4050 OPTIX hardware raytracing + OptiX AI Denoiser (explicit Blender 5.3 API!)
    prefs = bpy.context.preferences.addons['cycles'].preferences
    activated = False
    for dev_type in ('OPTIX', 'CUDA'):
        try:
            prefs.compute_device_type = dev_type
            devs = prefs.get_devices_for_type(dev_type)
            gpu_found = False
            for d in devs:
                if d.type == dev_type:
                    d.use = True
                    gpu_found = True
                    print("CYCLES_GPU_ENABLED:", dev_type, d.name)
                else:
                    d.use = False
            if gpu_found:
                sc.cycles.device = 'GPU'
                activated = True
                break
        except Exception as e:
            print("CYCLES_DEV_ERR:", dev_type, e)
    if not activated:
        sc.cycles.device = 'CPU'
        print("CYCLES_FALLBACK_CPU")

    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.03
    sc.cycles.use_denoising = True
    try:
        sc.cycles.denoiser = 'OPTIX' if activated else 'OPENIMAGEDENOISE'
    except Exception:
        sc.cycles.denoiser = 'OPENIMAGEDENOISE'

    sc.cycles.max_bounces = 4
    sc.cycles.diffuse_bounces = 2
    sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 2
    sc.cycles.transparent_max_bounces = 8  # Essential for clean Solidify Backfacing ink & face decals!
    sc.cycles.sample_clamp_indirect = 4.0

    sc.render.resolution_x = 1080
    sc.render.resolution_y = 1920
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_depth = '16'

    # Khronos PBR Neutral keeps bright luminous white L* 97-99 faces + vivid sky + silky raytraced shadows!
    for vt in ('Khronos PBR Neutral', 'Standard'):
        try:
            sc.view_settings.view_transform = vt
            break
        except Exception:
            pass
    sc.view_settings.look = 'None'
    sc.view_settings.exposure = 0.0
    sc.view_settings.gamma = 1.0
    return sc


def setup_hdri_world(hdr_path, rot_z_deg=0.0, pitch_deg=0.0, bg_strength=1.18, bg_sat=1.22,
                     env_strength=0.26, env_tint=(0.36, 0.48, 1.18), env_cap=2.0, sky_mode="day_sweeping",
                     glossy_reflects_sky=False):
    """V5.5 BEST-OF-BOTH-WORLDS WORLD SHADER:
    - Camera Rays (IsCameraRay=1): INFINITE-RES 3D PERSPECTIVE STYLIZED PAINTERLY TOON SKY DOME!
      Sweeping perspective-foreshortened painterly clouds receding to the horizon (ZERO DSLR cotton fluff,
      ZERO blurry 2D sky JPEG!).
    - Lighting Rays (IsCameraRay=0): Low-intensity cool-indigo HDRI sky bounce -> Cycles RTX path-traces
      silky-smooth, deep, natural cool slate-indigo shadows (#1e2138) under blazing golden Key SUN!
    """
    w = bpy.data.worlds.new("V55_ToonCycles_World")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")

    tc = nt.nodes.new("ShaderNodeTexCoord")

    # ---- BRANCH 1 (CAMERA SKY): PURE 3D PERSPECTIVE STYLIZED PAINTERLY TOON SKY SHADER! ----
    sep_d = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep_d.inputs["Vector"])

    # Perspective cloud plane UV: (x, y) / max(z + 0.14, 0.05) -> authentic receding perspective ribbons!
    z_add = nt.nodes.new("ShaderNodeMath")
    z_add.operation = 'ADD'
    z_add.inputs[1].default_value = 0.14
    nt.links.new(sep_d.outputs["Z"], z_add.inputs[0])
    z_max = nt.nodes.new("ShaderNodeMath")
    z_max.operation = 'MAXIMUM'
    z_max.inputs[1].default_value = 0.055
    nt.links.new(z_add.outputs["Value"], z_max.inputs[0])

    div_x = nt.nodes.new("ShaderNodeMath")
    div_x.operation = 'DIVIDE'
    nt.links.new(sep_d.outputs["X"], div_x.inputs[0])
    nt.links.new(z_max.outputs["Value"], div_x.inputs[1])

    div_y = nt.nodes.new("ShaderNodeMath")
    div_y.operation = 'DIVIDE'
    nt.links.new(sep_d.outputs["Y"], div_y.inputs[0])
    nt.links.new(z_max.outputs["Value"], div_y.inputs[1])

    comb_uv = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(div_x.outputs["Value"], comb_uv.inputs["X"])
    nt.links.new(div_y.outputs["Value"], comb_uv.inputs["Y"])

    # V9.12b Ricks Clips Windswept Planar Stratocumulus Cel Clouds (crisp horizontal perspective layers, ZERO golf-ball dots or giant blobs!)
    mp_cld = nt.nodes.new("ShaderNodeMapping")
    if sky_mode == "sunrise_band":
        mp_cld.inputs["Scale"].default_value = (0.52, 1.85, 1.0)
        mp_cld.inputs["Location"].default_value = (0.65, -0.45, 0.0)
    elif sky_mode == "golden_sunset":
        mp_cld.inputs["Scale"].default_value = (0.48, 1.95, 1.0)
        mp_cld.inputs["Location"].default_value = (1.35, -0.28, 0.0)
    else:  # day_sweeping (Act 1 Ricks Clips layered windswept cumulus + vivid royal-cobalt sky windows!)
        mp_cld.inputs["Scale"].default_value = (0.66, 1.60, 1.0)
        mp_cld.inputs["Location"].default_value = (-0.42, 0.55, 0.0)
    nt.links.new(comb_uv.outputs["Vector"], mp_cld.inputs["Vector"])

    # Windswept painterly multi-octave cumulus (`Detail=5.2, Roughness=0.54` -> crisp organic tattered cloud edges, NOT soap bubbles!)
    n_cld = nt.nodes.new("ShaderNodeTexNoise")
    n_cld.inputs["Scale"].default_value = 1.24 if sky_mode == "day_sweeping" else (1.32 if sky_mode == "golden_sunset" else 1.22)
    n_cld.inputs["Detail"].default_value = 5.2
    n_cld.inputs["Roughness"].default_value = 0.54
    n_cld.inputs["Distortion"].default_value = 0.42
    nt.links.new(mp_cld.outputs["Vector"], n_cld.inputs["Vector"])

    # Offset sample for CRISP 2-tone cel cloud underside shadow!
    mp_sh = nt.nodes.new("ShaderNodeMapping")
    mp_sh.inputs["Location"].default_value = (0.18, -0.32, 0.0)
    nt.links.new(mp_cld.outputs["Vector"], mp_sh.inputs["Vector"])
    n_sh = nt.nodes.new("ShaderNodeTexNoise")
    n_sh.inputs["Scale"].default_value = n_cld.inputs["Scale"].default_value
    n_sh.inputs["Detail"].default_value = 4.6
    n_sh.inputs["Roughness"].default_value = 0.50
    n_sh.inputs["Distortion"].default_value = 0.38
    nt.links.new(mp_sh.outputs["Vector"], n_sh.inputs["Vector"])

    # Elevation gradient (0 at horizon -> 1 at zenith)
    elev_mr = nt.nodes.new("ShaderNodeMapRange")
    elev_mr.inputs["From Min"].default_value = 0.0
    elev_mr.inputs["From Max"].default_value = 0.52
    elev_mr.clamp = True
    nt.links.new(sep_d.outputs["Z"], elev_mr.inputs["Value"])

    # Mode-specific stylized Ricks Clips palettes! (Layered horizontal windswept cel clouds + vivid sky windows!)
    if sky_mode == "sunrise_band":
        # Warm apricot-cream horizon rising quickly into deep vivid royal-cobalt sky + sweeping white morning clouds (`REF f0705/f0765/f0805`!)
        sky_ramp = nt.nodes.new("ShaderNodeValToRGB")
        sky_ramp.color_ramp.elements[0].position = 0.0
        sky_ramp.color_ramp.elements[0].color = (0.94, 0.86, 0.78, 1.0)
        e_mid = sky_ramp.color_ramp.elements.new(0.15)
        e_mid.color = (0.10, 0.32, 0.86, 1.0)
        sky_ramp.color_ramp.elements[-1].position = 0.48
        sky_ramp.color_ramp.elements[-1].color = (0.028, 0.15, 0.68, 1.0)
        cld_hi_c = (0.99, 0.985, 0.98, 1.0)
        cld_sh_c = (0.48, 0.56, 0.80, 1.0)
        cld_lo, cld_hi = 0.456, 0.500
    elif sky_mode == "golden_sunset":
        # Rich Ricks Clips Theatrical Golden Sunset: warm peach-gold horizon -> soft cream-apricot mid -> crisp sky-blue zenith
        # with horizontal sunlit cream-gold stratocumulus ribbons & cool slate-lavender undersides (`REF f1910/f1963/f1992`!)
        sky_ramp = nt.nodes.new("ShaderNodeValToRGB")
        sky_ramp.color_ramp.elements[0].position = 0.0
        sky_ramp.color_ramp.elements[0].color = (1.00, 0.84, 0.56, 1.0)
        e_mid = sky_ramp.color_ramp.elements.new(0.22)
        e_mid.color = (0.96, 0.82, 0.66, 1.0)
        e_up  = sky_ramp.color_ramp.elements.new(0.52)
        e_up.color  = (0.38, 0.50, 0.82, 1.0)
        sky_ramp.color_ramp.elements[-1].position = 0.86
        sky_ramp.color_ramp.elements[-1].color = (0.16, 0.28, 0.66, 1.0)
        cld_hi_c = (1.02, 0.95, 0.80, 1.0)
        cld_sh_c = (0.44, 0.44, 0.64, 1.0)
        cld_lo, cld_hi = 0.454, 0.496
    else:  # day_sweeping
        # Crisp windswept white & slate-lavender cel cumulus framing open royal-cobalt sky windows (`REF f0126/f0215`!)
        sky_ramp = nt.nodes.new("ShaderNodeValToRGB")
        sky_ramp.color_ramp.elements[0].position = 0.0
        sky_ramp.color_ramp.elements[0].color = (0.88, 0.90, 0.94, 1.0)
        e_mid = sky_ramp.color_ramp.elements.new(0.24)
        e_mid.color = (0.18, 0.44, 0.88, 1.0)
        sky_ramp.color_ramp.elements[-1].position = 0.62
        sky_ramp.color_ramp.elements[-1].color = (0.030, 0.22, 0.82, 1.0)
        cld_hi_c = (0.98, 0.98, 0.99, 1.0)
        cld_sh_c = (0.34, 0.38, 0.60, 1.0)
        cld_lo, cld_hi = 0.468, 0.512
    nt.links.new(elev_mr.outputs["Result"], sky_ramp.inputs["Fac"])

    # Stylized cloud mask with CRISP graphic hand-painted edge (`width ~0.026`!) + clean horizon fade
    cld_mask = nt.nodes.new("ShaderNodeMapRange")
    cld_mask.interpolation_type = 'SMOOTHSTEP'
    cld_mask.inputs["From Min"].default_value = cld_lo
    cld_mask.inputs["From Max"].default_value = cld_hi
    cld_mask.clamp = True
    nt.links.new(n_cld.outputs["Fac"], cld_mask.inputs["Value"])

    # Restrict clouds cleanly above horizon (z > 0.012)
    hor_mr = nt.nodes.new("ShaderNodeMapRange")
    hor_mr.interpolation_type = 'SMOOTHSTEP'
    hor_mr.inputs["From Min"].default_value = 0.010
    hor_mr.inputs["From Max"].default_value = 0.055
    hor_mr.clamp = True
    nt.links.new(sep_d.outputs["Z"], hor_mr.inputs["Value"])

    m_alpha = nt.nodes.new("ShaderNodeMath")
    m_alpha.operation = 'MULTIPLY'
    nt.links.new(cld_mask.outputs["Result"], m_alpha.inputs[0])
    nt.links.new(hor_mr.outputs["Result"], m_alpha.inputs[1])

    if sky_mode == "sunrise_band":
        # Allow sculptural puffy white cumulus clouds high into cobalt sky (`z <= 0.72` — ZERO flat empty blue top!)
        top_cut = nt.nodes.new("ShaderNodeMapRange")
        top_cut.interpolation_type = 'SMOOTHSTEP'
        top_cut.inputs["From Min"].default_value = 0.78
        top_cut.inputs["From Max"].default_value = 0.56
        top_cut.clamp = True
        nt.links.new(sep_d.outputs["Z"], top_cut.inputs["Value"])
        m_alpha2 = nt.nodes.new("ShaderNodeMath")
        m_alpha2.operation = 'MULTIPLY'
        nt.links.new(m_alpha.outputs["Value"], m_alpha2.inputs[0])
        nt.links.new(top_cut.outputs["Result"], m_alpha2.inputs[1])
        final_cld_fac = m_alpha2.outputs["Value"]
    else:
        final_cld_fac = m_alpha.outputs["Value"]

    # Cloud interior lighting: SHARP graphic 2-tone cel sunlit top vs lavender-indigo belly!
    lit_diff = nt.nodes.new("ShaderNodeMath")
    lit_diff.operation = 'SUBTRACT'
    nt.links.new(n_cld.outputs["Fac"], lit_diff.inputs[0])
    nt.links.new(n_sh.outputs["Fac"], lit_diff.inputs[1])
    lit_mr = nt.nodes.new("ShaderNodeMapRange")
    lit_mr.interpolation_type = 'SMOOTHSTEP'
    lit_mr.inputs["From Min"].default_value = -0.020
    lit_mr.inputs["From Max"].default_value = 0.024
    lit_mr.clamp = True
    nt.links.new(lit_diff.outputs["Value"], lit_mr.inputs["Value"])

    mix_cld_col = nt.nodes.new("ShaderNodeMix")
    mix_cld_col.data_type = 'RGBA'
    mix_cld_col.inputs["A"].default_value = cld_sh_c
    mix_cld_col.inputs["B"].default_value = cld_hi_c
    nt.links.new(lit_mr.outputs["Result"], mix_cld_col.inputs["Factor"])

    mix_sky = nt.nodes.new("ShaderNodeMix")
    mix_sky.data_type = 'RGBA'
    nt.links.new(final_cld_fac, mix_sky.inputs["Factor"])
    nt.links.new(sky_ramp.outputs["Color"], mix_sky.inputs["A"])
    nt.links.new(mix_cld_col.outputs["Result"], mix_sky.inputs["B"])

    bg_cam = nt.nodes.new("ShaderNodeBackground")
    bg_cam.inputs["Strength"].default_value = bg_strength
    nt.links.new(mix_sky.outputs["Result"], bg_cam.inputs["Color"])

    # ---- BRANCH 2 (LIGHTING BOUNCE): LOW COOL-INDIGO HDRI SKY BOUNCE FOR SILKY DEEP SHADOWS! ----
    mp_h = nt.nodes.new("ShaderNodeMapping")
    mp_h.inputs["Rotation"].default_value = (math.radians(pitch_deg), 0.0, math.radians(rot_z_deg))
    nt.links.new(tc.outputs["Generated"], mp_h.inputs["Vector"])
    env_tex = nt.nodes.new("ShaderNodeTexEnvironment")
    env_tex.image = bpy.data.images.load(hdr_path, check_existing=True)
    nt.links.new(mp_h.outputs["Vector"], env_tex.inputs["Vector"])

    sep = nt.nodes.new("ShaderNodeSeparateColor")
    comb = nt.nodes.new("ShaderNodeCombineColor")
    nt.links.new(env_tex.outputs["Color"], sep.inputs["Color"])
    for ch_in, ch_out, mult in [("Red", "Red", env_tint[0]), ("Green", "Green", env_tint[1]), ("Blue", "Blue", env_tint[2])]:
        mn = nt.nodes.new("ShaderNodeMath")
        mn.operation = 'MINIMUM'
        mn.inputs[1].default_value = env_cap
        nt.links.new(sep.outputs[ch_in], mn.inputs[0])
        ml = nt.nodes.new("ShaderNodeMath")
        ml.operation = 'MULTIPLY'
        ml.inputs[1].default_value = mult
        nt.links.new(mn.outputs["Value"], ml.inputs[0])
        nt.links.new(ml.outputs["Value"], comb.inputs[ch_out])

    bg_lit = nt.nodes.new("ShaderNodeBackground")
    bg_lit.inputs["Strength"].default_value = env_strength
    nt.links.new(comb.outputs["Color"], bg_lit.inputs["Color"])

    # Branch 3 (Glossy Reflections): Clean NEUTRAL warm-white studio sky gradient so glossy jet-black
    # Pickelhaube helmets reflect a crisp neutral studio curve (ZERO blue-sky navy tinting!)
    bg_gloss = nt.nodes.new("ShaderNodeBackground")
    bg_gloss.inputs["Color"].default_value = (0.78, 0.76, 0.74, 1.0)
    bg_gloss.inputs["Strength"].default_value = 0.65

    lp = nt.nodes.new("ShaderNodeLightPath")
    mix_lg = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Glossy Ray"], mix_lg.inputs["Fac"])
    nt.links.new(bg_lit.outputs["Background"], mix_lg.inputs[1])
    if glossy_reflects_sky:
        nt.links.new(bg_cam.outputs["Background"], mix_lg.inputs[2])
    else:
        nt.links.new(bg_gloss.outputs["Background"], mix_lg.inputs[2])

    mix_sh = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Camera Ray"], mix_sh.inputs["Fac"])
    nt.links.new(mix_lg.outputs["Shader"], mix_sh.inputs[1])
    nt.links.new(bg_cam.outputs["Background"], mix_sh.inputs[2])
    nt.links.new(mix_sh.outputs["Shader"], out.inputs["Surface"])
    return w


def add_sun(name, rot_deg, energy, col_rgb, angle_deg=3.0, cast_shadow=True):
    ld = bpy.data.lights.new(name, 'SUN')
    ld.energy = energy
    ld.color = col_rgb
    ld.angle = math.radians(angle_deg)
    ld.use_shadow = cast_shadow
    lo = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(lo)
    lo.rotation_euler = Euler(tuple(math.radians(v) for v in rot_deg), 'XYZ')
    return lo


def make_camera(name, loc, target, lens=34.0, roll_deg=0.0):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_start = 0.05
    cd.clip_end = 400.0
    co = bpy.data.objects.new(name, cd)
    bpy.context.collection.objects.link(co)
    co.location = Vector(loc)
    direction = Vector(target) - Vector(loc)
    co.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    if abs(roll_deg) > 1e-4:
        co.rotation_euler.rotate_axis('Z', math.radians(roll_deg))
    bpy.context.scene.camera = co
    return co


# ==================== 2. POLY HAVEN CC0 PBR MATERIALS + 3D AERIAL HAZE ====================

def _load_cc0(filename, non_color=False):
    path = os.path.join(CC0_DIR, filename)
    img = bpy.data.images.load(path, check_existing=True)
    if non_color:
        try:
            img.colorspace_settings.name = 'Non-Color'
        except Exception:
            pass
    return img


def _apply_aerial_haze(nt, bsdf_socket, out_node, haze_col=(0.82, 0.84, 0.90), start_m=10.0, end_m=58.0, max_amt=0.58):
    """True 3D Camera View-Z Aerial Perspective Haze inside Cycles (separates far depth layers cleanly!)."""
    cam_d = nt.nodes.new("ShaderNodeCameraData")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.interpolation_type = 'SMOOTHSTEP'
    mr.inputs["From Min"].default_value = start_m
    mr.inputs["From Max"].default_value = end_m
    mr.inputs["To Min"].default_value = 0.0
    mr.inputs["To Max"].default_value = max_amt
    mr.clamp = True
    nt.links.new(cam_d.outputs["View Z Depth"], mr.inputs["Value"])

    em_haze = nt.nodes.new("ShaderNodeEmission")
    em_haze.inputs["Color"].default_value = (*haze_col, 1.0)
    em_haze.inputs["Strength"].default_value = 1.0

    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mr.outputs["Result"], mix.inputs["Fac"])
    nt.links.new(bsdf_socket, mix.inputs[1])
    nt.links.new(em_haze.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out_node.inputs["Surface"])


def make_pbr_linen_sandbag_mat(name="V5_LinenSandbag", tint=(0.86, 0.74, 0.50),
                               haze_col=(0.84, 0.82, 0.86), haze_amt=0.30):
    """V9.8 Ricks Clips Stylized Painterly Sandbag Material (ZERO photoreal photo-texture!):
    - Pure clean procedural painterly cloth variation + per-bag tone variance
    - Crisp Cycles `AmbientOcclusion` darkening into deep warm-ink contact crevices between stacked bags!"""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    # Broad painterly matte variation (NO gritty 1K photo-scanned burlap noise!)
    n_paint = nt.nodes.new("ShaderNodeTexNoise")
    n_paint.inputs["Scale"].default_value = 3.8
    n_paint.inputs["Detail"].default_value = 3.0
    n_paint.inputs["Roughness"].default_value = 0.45
    nt.links.new(tc.outputs["Object"], n_paint.inputs["Vector"])

    # Per-object subtle brightness variation (±8%) so stacked bags feel hand-painted
    obj_i = nt.nodes.new("ShaderNodeObjectInfo")
    val_mr = nt.nodes.new("ShaderNodeMapRange")
    val_mr.inputs["To Min"].default_value = 0.88
    val_mr.inputs["To Max"].default_value = 1.10
    nt.links.new(obj_i.outputs["Random"], val_mr.inputs["Value"])

    # Soft painterly light/mid tint blend
    col_var = nt.nodes.new("ShaderNodeMix")
    col_var.data_type = 'RGBA'
    col_var.inputs["A"].default_value = (tint[0] * 0.84, tint[1] * 0.82, tint[2] * 0.84, 1.0)
    col_var.inputs["B"].default_value = (*tint, 1.0)
    nt.links.new(n_paint.outputs["Fac"], col_var.inputs["Factor"])

    hsv = nt.nodes.new("ShaderNodeHueSaturation")
    hsv.inputs["Saturation"].default_value = 1.08
    nt.links.new(val_mr.outputs["Result"], hsv.inputs["Value"])
    nt.links.new(col_var.outputs["Result"], hsv.inputs["Color"])

    # Signature Ricks Clips crisp dark crevice separation between touching sandbags (`samples=2` -> 4x faster, OIDN-clean!)
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 2
    ao.inputs["Distance"].default_value = 0.24
    ao_rmp = nt.nodes.new("ShaderNodeValToRGB")
    ao_rmp.color_ramp.elements[0].position = 0.22
    ao_rmp.color_ramp.elements[0].color = (0.28, 0.24, 0.28, 1.0)
    ao_rmp.color_ramp.elements[1].position = 0.82
    ao_rmp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(ao.outputs["AO"], ao_rmp.inputs["Fac"])

    mix_ao = nt.nodes.new("ShaderNodeMix")
    mix_ao.data_type = 'RGBA'
    mix_ao.blend_type = 'MULTIPLY'
    mix_ao.inputs["Factor"].default_value = 0.78
    nt.links.new(hsv.outputs["Color"], mix_ao.inputs["A"])
    nt.links.new(ao_rmp.outputs["Color"], mix_ao.inputs["B"])
    nt.links.new(mix_ao.outputs["Result"], bsdf.inputs["Base Color"])

    bsdf.inputs["Roughness"].default_value = 0.88
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.12

    # Ultra-soft sculpted cloth dimple relief (ZERO noisy photoreal weave!)
    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.08
    bmp.inputs["Distance"].default_value = 0.015
    nt.links.new(n_paint.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    if haze_amt > 0.0:
        _apply_aerial_haze(nt, bsdf.outputs["BSDF"], out, haze_col=haze_col, start_m=12.0, end_m=52.0, max_amt=haze_amt)
    else:
        nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_pbr_wet_mud_mat(name="V5_PBRWetMud", fg_tint=(0.48, 0.21, 0.095), bg_tint=(0.17, 0.17, 0.21),
                         haze_col=(0.82, 0.84, 0.90), haze_amt=0.45, scale=0.38):
    """SILKY-SMOOTH STYLIZED TOON-CLAY MUD (ZERO gritty rocky photo dirt!) matching Crop 5
    (media_1797231955190_ddf3790d.png) 1:1 — smooth sweeping dunes catching warm sunlight & cool shadows!"""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.50
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.44
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.18
        bsdf.inputs["Coat Roughness"].default_value = 0.30

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geom.outputs["Position"], sep.inputs["Vector"])

    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 2.0
    mr.inputs["From Max"].default_value = 8.2
    mr.clamp = True
    nt.links.new(sep.outputs["Y"], mr.inputs["Value"])

    mix_z = nt.nodes.new("ShaderNodeMix")
    mix_z.data_type = 'RGBA'
    mix_z.inputs["A"].default_value = (*fg_tint, 1.0)
    mix_z.inputs["B"].default_value = (*bg_tint, 1.0)
    nt.links.new(mr.outputs["Result"], mix_z.inputs["Factor"])

    # Broad ultra-smooth stylized clay undulations ONLY (zero noisy rocky grit!)
    n_soft = nt.nodes.new("ShaderNodeTexNoise")
    n_soft.inputs["Scale"].default_value = 0.85
    n_soft.inputs["Detail"].default_value = 2.0
    n_soft.inputs["Roughness"].default_value = 0.35
    nt.links.new(geom.outputs["Position"], n_soft.inputs["Vector"])

    mix_c = nt.nodes.new("ShaderNodeMix")
    mix_c.data_type = 'RGBA'
    mix_c.inputs["Factor"].default_value = 0.14
    nt.links.new(mix_z.outputs["Result"], mix_c.inputs["A"])
    mix_c.inputs["B"].default_value = (fg_tint[0] * 0.72, fg_tint[1] * 0.72, fg_tint[2] * 0.82, 1.0)
    nt.links.new(n_soft.outputs["Fac"], mix_c.inputs["Factor"])
    nt.links.new(mix_c.outputs["Result"], bsdf.inputs["Base Color"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.04
    nt.links.new(n_soft.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    _apply_aerial_haze(nt, bsdf.outputs["BSDF"], out, haze_col=haze_col, start_m=11.0, end_m=52.0, max_amt=haze_amt)
    return m


def make_pbr_planks_mat(name="V5_TrenchPlanks", tint=(0.66, 0.44, 0.30)):
    """V9.9 Ricks Clips Stylized Painterly Wood Planks (ZERO photoreal photo-texture!):
    Clean sculpted timber planks with soft procedural wood grain & dark inked plank seams."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (2.2, 0.45, 2.2)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    # Soft painterly elongated wood grain (NO gritty photo scan!)
    n_grain = nt.nodes.new("ShaderNodeTexNoise")
    n_grain.inputs["Scale"].default_value = 3.2
    n_grain.inputs["Detail"].default_value = 3.0
    n_grain.inputs["Roughness"].default_value = 0.45
    n_grain.inputs["Distortion"].default_value = 0.65
    nt.links.new(mp.outputs["Vector"], n_grain.inputs["Vector"])

    # Clean graphic stylized plank seam stripes along X/Y
    w_seam = nt.nodes.new("ShaderNodeTexWave")
    w_seam.wave_type = 'BANDS'
    w_seam.bands_direction = 'X'
    w_seam.wave_profile = 'SAW'
    w_seam.inputs["Scale"].default_value = 2.6
    w_seam.inputs["Distortion"].default_value = 0.15
    nt.links.new(tc.outputs["Object"], w_seam.inputs["Vector"])

    seam_rmp = nt.nodes.new("ShaderNodeValToRGB")
    seam_rmp.color_ramp.elements[0].position = 0.0
    seam_rmp.color_ramp.elements[0].color = (0.34, 0.30, 0.32, 1.0)
    seam_rmp.color_ramp.elements[1].position = 0.08
    seam_rmp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(w_seam.outputs["Fac"], seam_rmp.inputs["Fac"])

    # Painterly 2-tone wood color blend
    col_var = nt.nodes.new("ShaderNodeMix")
    col_var.data_type = 'RGBA'
    col_var.inputs["A"].default_value = (tint[0] * 0.78, tint[1] * 0.75, tint[2] * 0.76, 1.0)
    col_var.inputs["B"].default_value = (*tint, 1.0)
    nt.links.new(n_grain.outputs["Fac"], col_var.inputs["Factor"])

    mix_s = nt.nodes.new("ShaderNodeMix")
    mix_s.data_type = 'RGBA'
    mix_s.blend_type = 'MULTIPLY'
    mix_s.inputs["Factor"].default_value = 0.62
    nt.links.new(col_var.outputs["Result"], mix_s.inputs["A"])
    nt.links.new(seam_rmp.outputs["Color"], mix_s.inputs["B"])
    nt.links.new(mix_s.outputs["Result"], bsdf.inputs["Base Color"])

    bsdf.inputs["Roughness"].default_value = 0.82
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.14

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.10
    bmp.inputs["Distance"].default_value = 0.012
    nt.links.new(seam_rmp.outputs["Color"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_pbr_bark_mat(name="V5_PBRBark", tint=(0.76, 0.58, 0.38), haze_col=None, haze_amt=0.0):
    """V9.9 Ricks Clips Stylized Sculpted Bark (ZERO photo-scanned bark textures!):
    Uses Cycles Pointiness ink-crevices + vertical painterly bark flutes matching Ricks Clips 1:1."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (4.8, 4.8, 0.48)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    # Painterly vertical fibrous bark ridges (pure procedural, ZERO photo noise!)
    n_bark = nt.nodes.new("ShaderNodeTexNoise")
    n_bark.inputs["Scale"].default_value = 2.6
    n_bark.inputs["Detail"].default_value = 3.5
    n_bark.inputs["Roughness"].default_value = 0.48
    n_bark.inputs["Distortion"].default_value = 0.45
    nt.links.new(mp.outputs["Vector"], n_bark.inputs["Vector"])

    # Cycles Geometry -> Pointiness drives RAZOR-SHARP dark crevice bark fissures + sunlit wood crests!
    geom_b = nt.nodes.new("ShaderNodeNewGeometry")
    pt_ramp = nt.nodes.new("ShaderNodeValToRGB")
    pt_ramp.color_ramp.elements[0].position = 0.476
    pt_ramp.color_ramp.elements[0].color = (0.04, 0.03, 0.035, 1.0)
    e_pm = pt_ramp.color_ramp.elements.new(0.502)
    e_pm.color = (0.72, 0.62, 0.50, 1.0)
    pt_ramp.color_ramp.elements[-1].position = 0.538
    pt_ramp.color_ramp.elements[-1].color = (1.14, 1.04, 0.90, 1.0)
    nt.links.new(geom_b.outputs["Pointiness"], pt_ramp.inputs["Fac"])

    col_var = nt.nodes.new("ShaderNodeMix")
    col_var.data_type = 'RGBA'
    col_var.inputs["A"].default_value = (tint[0] * 0.76, tint[1] * 0.72, tint[2] * 0.72, 1.0)
    col_var.inputs["B"].default_value = (*tint, 1.0)
    nt.links.new(n_bark.outputs["Fac"], col_var.inputs["Factor"])

    m2 = nt.nodes.new("ShaderNodeMix")
    m2.data_type = 'RGBA'
    m2.blend_type = 'MULTIPLY'
    m2.inputs["Factor"].default_value = 0.90
    nt.links.new(col_var.outputs["Result"], m2.inputs["A"])
    nt.links.new(pt_ramp.outputs["Color"], m2.inputs["B"])
    nt.links.new(m2.outputs["Result"], bsdf.inputs["Base Color"])

    bsdf.inputs["Roughness"].default_value = 0.74
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.22

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.16
    bmp.inputs["Distance"].default_value = 0.015
    nt.links.new(n_bark.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    if haze_col and haze_amt > 0.0:
        _apply_aerial_haze(nt, bsdf.outputs["BSDF"], out, haze_col=haze_col, start_m=10.0, end_m=48.0, max_amt=haze_amt)
    else:
        nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_hazed_matte(name, col_rgb, rough=0.88, haze_col=(0.86, 0.82, 0.86), start_m=12.0, end_m=56.0, haze_amt=0.45):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*col_rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.16
    _apply_aerial_haze(nt, bsdf.outputs["BSDF"], out, haze_col=haze_col, start_m=start_m, end_m=end_m, max_amt=haze_amt)
    return m


# ==================== 3. HIGH-POLY SCULPTED 3D MODELS ====================

def _create_sculpted_sandbag_mesh(name, seed, w_s, d_s, h_s):
    """Build ONE genuinely sculpted organic folded burlap sandbag (Catmull-Clark ready!)
    with sewn side pinch rims, weight-slumped center dip, tied corner ears, and soft wrinkles!"""
    rng = random.Random(seed)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=4, use_grid_fill=True)
    ph1 = rng.uniform(0, math.tau)
    ph2 = rng.uniform(0, math.tau)
    for v in bm.verts:
        px, py, pz = v.co.x * 2.0, v.co.y * 2.0, v.co.z * 2.0  # -1..+1
        # Natural heavy sack profile: softly slumped flat bottom, plump pillow top, pinched end seams!
        end_pinch = 1.0 - 0.54 * (px * px) ** 1.35
        side_curve = 1.0 - 0.24 * (py * py)
        # Tied cloth ears jutting slightly out at the 4 corners!
        ear = 0.08 * (px * px) * (py * py)
        # Organic fabric fold creases across top & front face
        fold = (0.09 * math.sin(px * 4.8 + ph1) * math.cos(py * 2.8 + ph2)
                + 0.045 * math.sin(px * 9.5 + py * 5.0))
        z_shape = pz * 0.5 * h_s * max(0.22, end_pinch * side_curve + fold)
        # Slight gravitational flattening on bottom & gentle sag in center
        if pz < 0:
            z_shape *= 0.85
        else:
            z_shape -= 0.018 * (1.0 - px * px) * (1.0 - py * py)
        v.co = Vector((
            px * 0.5 * w_s * (1.0 + ear),
            py * 0.5 * d_s * (1.0 - 0.14 * px * px + 0.06 * math.cos(px * 4.2 + ph1)),
            z_shape,
        ))
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    for p in mesh.polygons:
        p.use_smooth = True
    return mesh


def make_highpoly_sandbag_wall(name, loc, cols_range, rows_count, bag_mat,
                               step_x=0.58, step_z=0.185, yaw_base=0.0, jitter_seed=1918,
                               subsurf_lvl=2, end_on=False):
    """Build a stack of REAL individual high-poly Catmull-Clark sculpted linen sandbags!
    Supports `end_on=True` (rotates bags 90 deg so broad plump pillow tops & dark front ends face
    straight at camera — EXACT two-tier architecture of micro_03_finale.jpg REF!)."""
    rng = random.Random(jitter_seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0.0, 0.0, yaw_base), 'XYZ')

    variants = []
    for vi in range(6):
        m = _create_sculpted_sandbag_mesh(
            f"{name}_Var{vi}", jitter_seed + vi * 37,
            rng.uniform(0.56, 0.64), rng.uniform(0.36, 0.43), rng.uniform(0.20, 0.235)
        )
        m.materials.append(bag_mat)
        variants.append(m)

    for rz in range(rows_count):
        for sx in cols_range:
            bm_v = variants[rng.randint(0, len(variants) - 1)]
            o = bpy.data.objects.new(f"{name}_{rz}_{sx}", bm_v)
            bpy.context.collection.objects.link(o)
            o.parent = root
            ox = sx * step_x + (rz % 2) * (step_x * 0.48) + rng.uniform(-0.025, 0.025)
            oy = rng.uniform(-0.04, 0.04)
            oz = rz * step_z + 0.095 + rng.uniform(-0.008, 0.008)
            o.location = (ox, oy, oz)
            bag_yaw = (math.pi / 2 if end_on else 0.0) + rng.uniform(-0.10, 0.10)
            o.rotation_euler = Euler((rng.uniform(-0.05, 0.05), rng.uniform(-0.06, 0.06), bag_yaw), 'XYZ')
            o.scale = (rng.uniform(0.95, 1.06), rng.uniform(0.94, 1.06), rng.uniform(0.94, 1.05))
            if subsurf_lvl > 0:
                sub = o.modifiers.new("Subsurf", 'SUBSURF')
                sub.levels = subsurf_lvl
                sub.render_levels = subsurf_lvl
    return root


def make_concertina_barbed_wire(name, loc, length=3.4, n_coils=9, radius=0.35):
    """Organic irregular thin rusted-steel coiled barbed wire (NOT a rigid uniform slinky spring!)
    matching media_1797231878048_82b00d83.jpg Left!"""
    rust_m = bpy.data.materials.new(f"{name}_RustSteel")
    rust_m.use_nodes = True
    nt = rust_m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.16, 0.065, 0.035, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.55
    bsdf.inputs["Roughness"].default_value = 0.58
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    curve_d = bpy.data.curves.new(f"{name}_Coil", 'CURVE')
    curve_d.dimensions = '3D'
    curve_d.bevel_depth = 0.0034
    curve_d.bevel_resolution = 3
    rng = random.Random(1917)

    # Individual slightly varied upright elliptical loops spaced organically like real hand-strung concertina wire!
    for ci in range(n_coils):
        spl = curve_d.splines.new('POLY')
        npts = 20
        spl.points.add(npts - 1)
        cx = -length * 0.48 + (ci / max(1, n_coils - 1)) * length * 0.96 + rng.uniform(-0.08, 0.08)
        cy = rng.uniform(-0.10, 0.10)
        rx = rng.uniform(0.14, 0.24)
        rz = rng.uniform(0.32, 0.46)
        yaw = rng.uniform(-0.55, 0.55)
        tilt = rng.uniform(-0.18, 0.18)
        for j in range(npts):
            th = j / float(npts - 1) * math.tau
            lx = rx * math.cos(th)
            lz = rz * (0.95 + math.sin(th)) + 0.01
            px = cx + lx * math.cos(yaw) + lz * math.sin(tilt) * 0.25
            py = cy + lx * math.sin(yaw)
            pz = max(0.01, lz)
            spl.points[j].co = (px, py, pz, 1.0)

    obj = bpy.data.objects.new(name, curve_d)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.data.materials.append(rust_m)
    return obj


def make_european_timber_barn(name, loc, haze_col, wall_mat, roof_mat, wood_mat):
    """Detailed multi-part European WW1 farmhouse barn with exposed diagonal timber gable trusses,
    overhanging red-tiled roof, recessed dark doorway & side lean-to shed (matching media_1797230848700_16ba2159.jpg!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    # Main barn walls + dark recessed open doorway
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 1.10))
    body = bpy.context.active_object
    body.parent = root
    body.scale = (4.2, 2.6, 2.2)
    body.data.materials.append(wall_mat)

    dark_m = make_hazed_matte(f"{name}_DarkDoor", (0.06, 0.04, 0.04), rough=0.95, haze_col=haze_col, haze_amt=0.40)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.85, -1.32, 0.72))
    door = bpy.context.active_object
    door.parent = root
    door.scale = (1.15, 0.12, 1.44)
    door.data.materials.append(dark_m)

    # Pitched overhanging red-tiled gable roof (2 crisp sloped roof planes + ridge beam!)
    for side, ang in [(-1, 0.52), (1, -0.52)]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, side * 0.88, 2.72))
        rf = bpy.context.active_object
        rf.parent = root
        rf.scale = (4.65, 2.15, 0.14)
        rf.rotation_euler = Euler((ang, 0.0, 0.0), 'XYZ')
        rf.data.materials.append(roof_mat)

    # Exposed diagonal wooden gable truss framework on left end (exact silhouette from Ref right horizon!)
    bm_tr = bmesh.new()
    posts = [
        ((-2.25, -1.2, 1.1), (0.14, 0.14, 2.2), (0, 0, 0)),
        ((-2.25, 1.2, 1.1), (0.14, 0.14, 2.2), (0, 0, 0)),
        ((-2.25, 0.0, 1.5), (0.14, 0.14, 3.0), (0, 0, 0)),
        ((-2.85, -0.6, 1.1), (0.12, 0.12, 2.1), (0, 0.25, 0)),
        ((-3.35, -0.6, 1.1), (0.12, 0.12, 2.1), (0, -0.25, 0)),
        ((-3.05, -0.6, 1.85), (1.85, 0.12, 0.12), (0, 0, 0)),
        ((-3.05, -0.6, 0.95), (1.85, 0.12, 0.12), (0, 0, 0)),
    ]
    for pl, ps, pr in posts:
        r = bmesh.ops.create_cube(bm_tr, size=1.0)
        rm = Euler(pr, 'XYZ').to_matrix()
        for v in r['verts']:
            v.co = (rm @ Vector((v.co.x * ps[0], v.co.y * ps[1], v.co.z * ps[2]))) + Vector(pl)
    mtr = bpy.data.meshes.new(f"{name}_Truss")
    bm_tr.to_mesh(mtr)
    bm_tr.free()
    otr = bpy.data.objects.new(f"{name}_Truss", mtr)
    bpy.context.collection.objects.link(otr)
    otr.parent = root
    otr.data.materials.append(wood_mat)
    return root


def import_glb_prop(glb_name, loc, scale=1.0, rot_z=0.0):
    """Import a real high-poly CC0 .glb prop cleanly from public/models/."""
    path = os.path.join(MODELS_PUB, glb_name)
    if not os.path.exists(path):
        return None
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    added = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(f"GLB_{glb_name}", None)
    bpy.context.collection.objects.link(root)
    for o in added:
        if o.parent is None:
            o.parent = root
    root.location = loc
    root.scale = (scale, scale, scale)
    root.rotation_euler = Euler((0.0, 0.0, rot_z), 'XYZ')
    return root


def make_v5_braided_tree(name, bark_mat, loc=(0, 0, 0), height=4.70, v_notch=True):
    """REAL 144-segment x 96-ring sculpted 3D braided bark dead tree trunk with sharp vertical flutes!"""
    bm = bmesh.new()
    segs_a, segs_z = 144, 96
    verts = []
    for iz in range(segs_z + 1):
        v = iz / segs_z
        z = v * height
        t = z / height
        r_base = 0.52 - 0.10 * t
        if t < 0.16:
            r_base += 0.34 * ((1.0 - t / 0.16) ** 1.80)
        elif t > 0.78:
            r_base += 0.24 * (((t - 0.78) / 0.22) ** 1.45)

        row = []
        for ia in range(segs_a):
            th = ia / segs_a * math.tau
            # Counter-helix DIAMOND-INTERTWINING braided bark strands (NOT parallel Greek-pillar flutes! micro_01 REF!)
            helix_a = th * 15.0 + t * 9.5 + math.sin(t * 7.0 + th * 3.0) * 1.45
            helix_b = th * 15.0 - t * 8.2 + math.cos(t * 6.5 - th * 2.0) * 1.35
            braid = max(1.0 - abs(math.sin(helix_a)), 1.0 - abs(math.sin(helix_b))) ** 0.78
            fine_bark = 0.028 * (1.0 - abs(math.sin(th * 34.0 + t * 4.5)))
            root_flute = (0.090 * (1.0 - abs(math.sin(th * 12.0)))) * max(0.0, 1.0 - t * 4.5)
            r = r_base + 0.072 * braid + fine_bark + root_flute

            if v_notch and 0.74 < z < 1.26 and abs(math.atan2(math.sin(th), math.cos(th))) < 1.25:
                ang_f = max(0.0, math.cos(th * 1.1))
                cut_f = max(0.0, (z - 0.74) / 0.22) if z < 0.96 else max(0.0, (1.26 - z) / 0.30)
                r -= 0.44 * ang_f * cut_f

            z_cur = z
            if v > 0.91:
                jag = (v - 0.91) / 0.09
                z_cur += jag * (0.24 * abs(math.sin(th * 5.0 + 0.6)) + 0.14 * math.sin(th * 11.0))
            row.append(bm.verts.new((r * math.cos(th), r * math.sin(th), z_cur)))
        verts.append(row)

    for iz in range(segs_z):
        for ia in range(segs_a):
            ia2 = (ia + 1) % segs_a
            bm.faces.new((verts[iz][ia], verts[iz][ia2], verts[iz + 1][ia2], verts[iz + 1][ia]))
    bm.faces.new(verts[-1])
    bm.faces.new(list(reversed(verts[0])))

    stub_specs = [
        (0.42, 0.18, 0.85, 0.13, 0.04, 0.34, -0.24),
        (-0.44, 0.16, 0.95, 0.14, 0.04, -0.32, 0.26),
        (0.15, 0.42, 0.70, 0.12, 0.035, 0.12, 0.35),
        (-0.18, -0.40, 0.82, 0.12, 0.035, -0.15, -0.32),
        (0.44, -0.20, 0.66, 0.11, 0.035, 0.40, -0.26),
        (-0.40, -0.24, 0.74, 0.11, 0.035, -0.36, -0.22),
        (0.04, -0.14, 1.02, 0.11, 0.03, 0.06, -0.10),
    ]
    for idx, (sx, sy, h, r1, r2, rx, ry) in enumerate(stub_specs):
        rm = Euler((rx, ry, idx * 0.7), 'XYZ').to_matrix()
        res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=12, radius1=r1, radius2=r2, depth=h)
        for v in res['verts']:
            v.co = (rm @ v.co) + Vector((sx, sy, height + h * 0.26))

    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    for p in obj.data.polygons:
        p.use_smooth = True
    obj.data.materials.append(bark_mat)
    return obj


def make_cartoon_steam_puff(name, loc, scale=1.0):
    bm = bmesh.new()
    for c, rad in [((0, 0, 0), 0.14), ((-0.11, 0.01, -0.02), 0.10), ((0.11, 0.01, -0.01), 0.105),
                   ((0.03, -0.02, 0.07), 0.095), ((-0.05, -0.01, 0.06), 0.085)]:
        r = bmesh.ops.create_icosphere(bm, subdivisions=3, radius=rad)
        for v in r['verts']:
            v.co = Vector((v.co.x * 1.15 + c[0], v.co.y * 0.72 + c[1], v.co.z * 0.85 + c[2]))
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.scale = (scale, scale, scale)
    obj.visible_shadow = False
    for p in obj.data.polygons:
        p.use_smooth = True
    mat_name = "V5_EarSteam"
    if mat_name not in bpy.data.materials:
        m = bpy.data.materials.new(mat_name)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        rig._build_winklore_npr_shader(nt, out, (0.98, 0.98, 0.99), shade_tint=(0.86, 0.86, 0.92),
                                       sun_dir=(-0.6, -0.4, 0.7), rim_col=(1.0, 0.95, 0.85), rim_str=0.2)
    obj.data.materials.append(bpy.data.materials[mat_name])
    return obj


def make_4pt_star_glint(name, loc, size=0.72):
    glint_m = a.make_emis_mat("V5_StarGlint", (1.0, 0.98, 0.88), strength=14.0)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=size * 0.14, location=(0, 0, 0))
    c = bpy.context.active_object
    c.parent = root
    c.visible_shadow = False
    c.data.materials.append(glint_m)
    for ang, ln, rad in [(0.0, size * 1.9, size * 0.042), (math.pi / 2, size * 1.7, size * 0.038),
                         (math.pi / 4, size * 0.95, size * 0.024), (-math.pi / 4, size * 0.95, size * 0.024)]:
        for sgn in (1.0, -1.0):
            bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=rad, radius2=0.001, depth=ln * 0.5, location=(0, 0, 0))
            sp = bpy.context.active_object
            sp.parent = root
            sp.visible_shadow = False
            sp.rotation_euler = Euler((0, ang + (0 if sgn > 0 else math.pi), 0), 'XYZ')
            sp.location = (sgn * math.sin(ang) * ln * 0.25, 0, sgn * math.cos(ang) * ln * 0.25)
            sp.data.materials.append(glint_m)
    return root


def make_splintered_bg_tree(name, loc, height=4.4, radius=0.22, lean_y=0.0, bark_mat=None, pale_mat=None):
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0.0, lean_y, 0.0), 'XYZ')
    bpy.ops.mesh.primitive_cone_add(vertices=18, radius1=radius * 1.25, radius2=radius * 0.72,
                                    depth=height, location=(0, 0, height * 0.5))
    tr = bpy.context.active_object
    tr.parent = root
    for p in tr.data.polygons:
        p.use_smooth = True
    tr.data.materials.append(bark_mat)
    rng = random.Random(hash(name) & 0xFFFF)
    for k in range(6):
        ang = k / 6.0 * math.tau + rng.uniform(-0.2, 0.2)
        ox, oy = radius * 0.45 * math.cos(ang), radius * 0.45 * math.sin(ang)
        sh = rng.uniform(0.45, 0.95)
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=radius * 0.22, radius2=0.008,
                                        depth=sh, location=(ox, oy, height + sh * 0.35))
        sp = bpy.context.active_object
        sp.parent = root
        sp.rotation_euler = Euler((rng.uniform(-0.18, 0.18), rng.uniform(-0.18, 0.18), ang), 'XYZ')
        sp.data.materials.append(pale_mat)
    for sx, sz, tilt in [(-0.26, height * 0.70, 0.65), (0.28, height * 0.62, -0.58)]:
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=radius * 0.32, radius2=0.025,
                                        depth=0.95, location=(sx, 0, sz))
        br = bpy.context.active_object
        br.parent = root
        br.rotation_euler = Euler((0, tilt, 0), 'XYZ')
        br.data.materials.append(bark_mat)
    return root


# ==================== 4. STUDIO CINEMA POST-PROCESSING (HẬU KỲ!) ====================

def postprocess_v5_cinema(raw_png_path, out_jpg_path, shadow_lift_rgb=(0.075, 0.082, 0.138),
                          bloom_thr=0.92, bloom_amt=0.28, warm_hi=(1.03, 1.01, 0.96), vignette=0.22):
    """Filmic Cinema Post-Processing (Hậu kỳ):
    1. Dual-radius optical Glare/Bloom on highlights > bloom_thr (glint stars & sunlit rims glow!).
    2. Split-Tone Cool Indigo Shadow Lift -> lifts crushed blacks to silky slate-indigo (#222438)
       matching Ricks Clips' signature non-crushed blue-indigo shadows!
    3. Gentle filmic contrast S-curve + warm sunlit highlight balance + soft corner vignette!"""
    import numpy as np
    from PIL import Image, ImageFilter

    im = Image.open(raw_png_path).convert("RGB")
    arr = np.asarray(im, dtype=np.float32) / 255.0

    # 1. Dual-radius soft optical Bloom/Glare ONLY on super-bright emissive highlights
    hi_mask = np.clip((arr - bloom_thr) / (1.0 - bloom_thr + 1e-4), 0.0, 1.0)
    hi_im = Image.fromarray((hi_mask * 255).astype(np.uint8), mode="RGB")
    b1 = np.asarray(hi_im.filter(ImageFilter.GaussianBlur(10)), dtype=np.float32) / 255.0
    b2 = np.asarray(hi_im.filter(ImageFilter.GaussianBlur(32)), dtype=np.float32) / 255.0
    bloom = (0.55 * b1 + 0.45 * b2) * bloom_amt
    arr = np.clip(arr + bloom, 0.0, 1.0)

    # 2. Split-Tone Cool Indigo Shadow Lift (ONLY affects shadow luma < 0.28; keeps pure ink outlines dark!)
    luma = 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]
    # Preserve pure ink lines (luma < 0.028) while lifting shadow regions (0.04..0.28) to smooth cool slate-indigo!
    sh_w = np.clip((luma - 0.025) / 0.06, 0.0, 1.0) * np.clip((0.30 - luma) / 0.22, 0.0, 1.0)
    lift = np.array(shadow_lift_rgb, dtype=np.float32)[None, None, :]
    arr = np.clip(arr + lift * sh_w[..., None] * 0.55, 0.0, 1.0)

    # 3. Gentle warm highlight kiss + subtle filmic saturation punch
    hi_w = np.clip((luma - 0.50) / 0.45, 0.0, 1.0)[..., None]
    warm = np.array(warm_hi, dtype=np.float32)[None, None, :]
    arr = np.clip(arr * (1.0 - hi_w + hi_w * warm), 0.0, 1.0)

    # 4. Soft cinematic corner vignette (especially grounding bottom foreground mud!)
    H, W = arr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx / W - 0.5) * 2.0
    ny = (yy / H - 0.46) * 2.0
    r2 = nx * nx * 0.75 + ny * ny * 0.85
    vig = 1.0 - vignette * np.clip((r2 - 0.55) / 1.15, 0.0, 1.0) ** 1.4
    arr = np.clip(arr * vig[..., None], 0.0, 1.0)

    out_im = Image.fromarray((arr * 255.0).astype(np.uint8), mode="RGB")
    out_im.save(out_jpg_path, quality=95)
    print("POST_OK:", out_jpg_path)


# ==================== 5. SHOT 1: CHOPPING DEAD TREE (CYCLES OPTIX + HDRI) ====================

def render_v5_01_chop():
    sc = reset_cycles_scene(samples=36)
    hdr_day = os.path.join(HDRI_PUB, "kloofendal_48d_partly_cloudy_puresky_2k.hdr")
    # Stylized 3D sweeping toon sky + low cool-indigo Cycles sky bounce -> blazing golden sun vs crisp deep shadows!
    setup_hdri_world(hdr_day, rot_z_deg=68.0, pitch_deg=-3.5, bg_strength=1.10, bg_sat=1.22,
                     env_strength=0.28, env_tint=(0.36, 0.46, 1.18), env_cap=2.0, sky_mode="day_sweeping")
    add_sun("V5_SunDay", rot_deg=(64, 14, -72), energy=6.4, col_rgb=(1.0, 0.80, 0.44), angle_deg=1.8)

    haze_day = (0.78, 0.84, 0.94)
    bark_mat = make_pbr_bark_mat("V5_HeroBark", tint=(0.76, 0.62, 0.42))
    # Exact REF calibrated dusty terracotta-plum mud (RGB ~ 110,72,66 — ZERO carrot-orange!)
    mud_mat = make_pbr_wet_mud_mat("V5_ChopMud", fg_tint=(0.30, 0.135, 0.105), bg_tint=(0.15, 0.15, 0.19),
                                   haze_col=haze_day, haze_amt=0.48)
    water_mat = a.make_water_mat()
    dark_wood = make_hazed_matte("V5_DarkWood", (0.24, 0.16, 0.10), 0.88, haze_day, 12, 50, 0.45)
    pine_wood = a.make_matte_mat("V5_PineWood", (0.86, 0.65, 0.34), (0.42, 0.28, 0.13))
    crate_mat = make_hazed_matte("V5_CrateWood", (0.72, 0.46, 0.18), 0.82, haze_day, 10, 48, 0.35)
    bag_mat = make_pbr_linen_sandbag_mat("V5_ChopBags", tint=(0.86, 0.76, 0.56), haze_col=haze_day, haze_amt=0.40)
    steel_mat = a.make_metal_mat("V5_Steel", (0.24, 0.28, 0.34), 0.78, 0.28)
    smoke_mat = make_hazed_matte("V5_Smoke", (0.82, 0.79, 0.80), 0.96, haze_day, 16, 60, 0.38)
    ember_mat = a.make_emis_mat("V5_Ember", (1.0, 0.48, 0.12), 5.0)

    # 1. Sculpted 4-Zone Terracotta Battlefield Terrain + Reflective Cycles Crater Water
    bm = bmesh.new()
    nx, ny = 84, 96
    grid = []
    for iy in range(ny + 1):
        y = -8.0 + iy * (42.0 / ny)
        row = []
        for ix in range(nx + 1):
            x = -15.0 + ix * (30.0 / nx)
            row.append(bm.verts.new((x, y, a.mud_height(x, y))))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            bm.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
    tm = bpy.data.meshes.new("V5_MudMesh")
    bm.to_mesh(tm)
    bm.free()
    to = bpy.data.objects.new("V5_MudTerrain", tm)
    bpy.context.collection.objects.link(to)
    for p in to.data.polygons:
        p.use_smooth = True
    to.data.materials.append(mud_mat)

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 4.5, a.WATER_Z))
    wp = bpy.context.active_object
    wp.scale = (24.0, 22.0, 1.0)
    wp.data.materials.append(water_mat)

    # Rich WW1 battlefield props + REAL imported CC0 .glb crates & barrels!
    a.make_battlefield_props(bark_mat, dark_wood, pine_wood, crate_mat, bag_mat, steel_mat, smoke_mat, ember_mat)
    # Push distant village houses slightly lower & further back so soldier's head pops cleanly against cool cloud sky! (micro_01 REF!)
    for obj in list(bpy.data.objects):
        if any(k in obj.name for k in ("House", "Roof", "Church", "Spire", "Town", "Building", "Village")):
            if obj.parent is None and "Smoke" not in obj.name:
                obj.location.y += 9.5
                obj.location.z -= 0.65
                obj.scale = (obj.scale.x * 0.76, obj.scale.y * 0.76, obj.scale.z * 0.76)
    if "TownSmoke_Main" in bpy.data.objects:
        sm_o = bpy.data.objects["TownSmoke_Main"]
        sm_o.location = (0.75, 38.0, -0.4)
        sm_o.scale = (0.48, 0.48, 0.70)
    for hide_nm in ("NightDuckboard", "CutawayFGBags", "TownSmoke_Right"):
        if hide_nm in bpy.data.objects:
            bpy.data.objects[hide_nm].location = (0.0, 0.0, -40.0)
    # Place real detailed .glb crate & barrel in midground!
    import_glb_prop("wooden-crate-e46521.glb", (1.25, 7.6, max(a.WATER_Z, a.mud_height(1.25, 7.6))), scale=0.72, rot_z=0.35)
    import_glb_prop("barrel-8d63c4.glb", (0.25, 9.8, max(a.WATER_Z, a.mud_height(0.25, 9.8))), scale=0.75, rot_z=0.8)

    # 2. Hero 144-Segment Sculpted 3D Braided Tree with Poly Haven Bark + V-Notch!
    tree_loc = (-0.82, 0.85, a.mud_height(-0.82, 0.85) - 0.06)
    make_v5_braided_tree("V5_HeroTree", bark_mat, loc=tree_loc, height=4.70, v_notch=True)

    pale_cut_mat = a.make_matte_mat("V5_FreshCutWood", (0.82, 0.68, 0.46), (0.42, 0.30, 0.18), rough=0.80)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.48, depth=0.04,
                                        location=(tree_loc[0] + 0.06, tree_loc[1] - 0.06, tree_loc[2] + 0.86))
    bpy.context.active_object.scale = (1.15, 0.85, 1.0)
    bpy.context.active_object.data.materials.append(pale_cut_mat)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.46, depth=0.04,
                                        location=(tree_loc[0] + 0.04, tree_loc[1] - 0.06, tree_loc[2] + 1.06))
    ct = bpy.context.active_object
    ct.rotation_euler = Euler((0.0, -0.34, 0.0), 'XYZ')
    ct.scale = (1.10, 0.85, 1.0)
    ct.data.materials.append(pale_cut_mat)

    # 3. Hybrid 3D British Brodie Soldier (WinkLore bright NPR face/uniform + Cycles real cast shadows!)
    sx, sy = 1.12, 0.56
    sz = a.mud_height(sx, sy)
    ch = rig.build_hybrid_character(
        "BritishChopper", loc=(sx, sy, sz), uniform_png="uni_british.png", face_png="face_angry.png",
        helmet_style="brodie", scale=1.02, hip_lean_y=-0.16, head_tilt_y=-0.06, helmet_tilt_y=-0.12,
        gaze_yaw=-0.16, rim_col=(1.0, 0.72, 0.30), sun_dir=(-0.92, -0.15, 0.35),
        arm_l_pts=((-0.18, -0.05, 0.50), (-0.30, -0.14, 0.44), (-0.36, -0.18, 0.44)),
        arm_r_pts=((0.16, -0.06, 0.50), (-0.02, -0.16, 0.47), (-0.18, -0.18, 0.47)),
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.28, -0.02, -0.30), (-0.28, 0.0, -0.74), (-0.39, -0.02, -0.74)),
        leg_r_pts=((0.10, 0.0, 0.08), (0.30, -0.02, -0.32), (0.50, 0.0, -0.74), (0.61, -0.02, -0.74)),
    )

    # 3D Long-Handled Woodcutter Axe embedded deep inside the V-notch
    axe_root = bpy.data.objects.new("V5_HeroAxe3D", None)
    bpy.context.collection.objects.link(axe_root)
    axe_root.parent = ch["hip"]
    axe_root.location = (-0.20, -0.19, 0.47)
    axe_root.rotation_euler = Euler((0.0, -0.22, -0.12), 'XYZ')
    axe_wood = a.make_matte_mat("V5_AxeGoldPine", (0.92, 0.68, 0.26), (0.54, 0.36, 0.14), rough=0.70)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.038, depth=1.64, location=(-0.74, 0, 0))
    hdl = bpy.context.active_object
    hdl.parent = axe_root
    hdl.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    for p in hdl.data.polygons:
        p.use_smooth = True
    hdl.data.materials.append(axe_wood)
    rig.add_solidify_ink(hdl, thickness=0.008)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.48, 0, -0.08))
    bld = bpy.context.active_object
    bld.parent = axe_root
    bld.scale = (0.28, 0.08, 0.36)
    bld.data.materials.append(steel_mat)
    rig.add_solidify_ink(bld, thickness=0.010)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.14, radius2=0.01, depth=0.16, location=(-1.48, 0, -0.28))
    edg = bpy.context.active_object
    edg.parent = axe_root
    edg.rotation_euler = Euler((math.pi, 0, math.pi / 4), 'XYZ')
    edg.scale = (1.1, 0.25, 1.0)
    edg.data.materials.append(a.make_metal_mat("V5_AxeEdge", (0.88, 0.90, 0.95), 0.90, 0.18))

    # Flying 3D wood chips bursting from V-notch
    rng = random.Random(1916)
    chip_dark = a.make_matte_mat("V5_ChipBark", (0.22, 0.14, 0.08), (0.08, 0.05, 0.03))
    for ci in range(14):
        cx = tree_loc[0] + 0.42 + rng.uniform(0.0, 0.85)
        cy = tree_loc[1] - 0.18 + rng.uniform(-0.18, 0.18)
        cz = tree_loc[2] + 0.85 + rng.uniform(-0.12, 0.72)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, cy, cz))
        cp = bpy.context.active_object
        cp.scale = (rng.uniform(0.06, 0.14), rng.uniform(0.03, 0.07), rng.uniform(0.05, 0.12))
        cp.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
        cp.data.materials.append(pale_cut_mat if ci % 2 == 0 else chip_dark)

    make_camera("Cam_V5_01", loc=(0.28, -4.85, 1.26), target=(0.06, 0.85, 1.82), lens=29.5)

    raw_p = os.path.join(OUT_DIR, "raw_01.png")
    sc.render.filepath = raw_p
    bpy.ops.render.render(write_still=True)
    print("CYCLES_RAW_OK:", raw_p)


# ==================== 6. SHOT 2: 3 GERMAN SOLDIERS + 3D BINOCULARS (CYCLES + HDRI + COIL WIRE) ====================

def render_v5_02_binos():
    sc = reset_cycles_scene(samples=36)
    hdr_clear = os.path.join(CC0_DIR, "kloppenheim_06_puresky_2k.hdr")
    # Stylized royal-cobalt sky + crisp white cloud band + LOW deep-indigo sky bounce -> golden bags & deep silky blue shadows!
    setup_hdri_world(hdr_clear, rot_z_deg=210.0, pitch_deg=-4.0, bg_strength=1.12, bg_sat=1.30,
                     env_strength=0.22, env_tint=(0.28, 0.38, 1.25), env_cap=1.8, sky_mode="sunrise_band")
    add_sun("V5_SunSunrise", rot_deg=(68, -10, 44), energy=6.6, col_rgb=(1.0, 0.82, 0.46), angle_deg=1.8)

    haze_col = (0.78, 0.82, 0.90)
    bag_mat = make_pbr_linen_sandbag_mat("V5_BinosLinen", tint=(0.82, 0.70, 0.44), haze_col=haze_col, haze_amt=0.14)
    far_bag_mat = make_pbr_linen_sandbag_mat("V5_FarLinenWhite", tint=(0.86, 0.86, 0.90), haze_col=haze_col, haze_amt=0.45)
    trench_floor = make_pbr_planks_mat("V5_TrenchFloorPlanks", tint=(0.56, 0.36, 0.28))
    dust_hill = make_pbr_wet_mud_mat("V5_BinosDustHills", fg_tint=(0.62, 0.56, 0.50), bg_tint=(0.64, 0.62, 0.60),
                                     haze_col=haze_col, haze_amt=0.58, scale=0.28)
    bark_grey = make_pbr_bark_mat("V5_BinosDeadBark", tint=(0.56, 0.48, 0.42), haze_col=haze_col, haze_amt=0.35)
    pale_splinter = make_hazed_matte("V5_PaleSplinter", (0.94, 0.90, 0.80), 0.82, haze_col, 8, 44, 0.28)
    dark_wood = make_hazed_matte("V5_PostWood", (0.38, 0.24, 0.14), 0.88, haze_col, 8, 44, 0.32)
    bino_rim = a.make_matte_mat("V5_BinoDarkRim", (0.11, 0.12, 0.14), (0.04, 0.045, 0.055), rough=0.48, spec=0.28)
    steel_mat = a.make_metal_mat("V5_BinoSteel", (0.10, 0.11, 0.13), 0.35, 0.44)

    # 1. Ribbed Plank/Dirt Foreground Trench Floor + Dusty No Man's Land Hills
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, -2.5, 0.0))
    fg = bpy.context.active_object
    fg.scale = (18.0, 10.0, 1.0)
    fg.data.materials.append(trench_floor)

    bm_bg = bmesh.new()
    nx, ny = 48, 36
    grid = []
    for iy in range(ny + 1):
        y = 1.2 + iy * (36.0 / ny)
        row = []
        for ix in range(nx + 1):
            x = -24.0 + ix * (48.0 / nx)
            z = 0.72 + 0.055 * y + 0.32 * math.sin(x * 0.36) * math.cos(y * 0.22) + 0.12 * math.sin(x * 1.1 + y * 0.8)
            row.append(bm_bg.verts.new((x, y, z)))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            bm_bg.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
    m_bg = bpy.data.meshes.new("V5_BinosHills")
    bm_bg.to_mesh(m_bg)
    bm_bg.free()
    o_bg = bpy.data.objects.new("V5_BinosHills", m_bg)
    bpy.context.collection.objects.link(o_bg)
    for p in o_bg.data.polygons:
        p.use_smooth = True
    o_bg.data.materials.append(dust_hill)

    # 2. REAL HIGH-POLY CATMULL-CLARK SCULPTED LINEN SANDBAG PARAPETS!
    make_highpoly_sandbag_wall("V5_FrontParapet", loc=(0.0, 0.0, 0.01),
                               cols_range=range(-6, 7), rows_count=5, bag_mat=bag_mat,
                               step_x=0.58, step_z=0.185, jitter_seed=1917, subsurf_lvl=2)
    make_highpoly_sandbag_wall("V5_RearParapet", loc=(0.0, 4.8, 0.80),
                               cols_range=range(-12, 13), rows_count=3, bag_mat=far_bag_mat,
                               step_x=0.62, step_z=0.19, jitter_seed=2026, subsurf_lvl=1)

    # REAL Irregular Rusted Steel Concertina Barbed Wire + Scattered Tin Can + Grass!
    make_concertina_barbed_wire("V5_FrontConcertina", loc=(0.0, -0.52, 0.0), length=3.2, n_coils=9, radius=0.35)
    # Scattered small tin can on trench floor (iconic micro-detail from media_1797230823421_f2bb9042.png!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.042, depth=0.14, location=(-0.56, -1.18, 0.042))
    tin = bpy.context.active_object
    tin.rotation_euler = Euler((math.pi / 2, 0.0, 0.45), 'XYZ')
    tin.data.materials.append(a.make_matte_mat("V5_TinRed", (0.78, 0.14, 0.14), (0.32, 0.06, 0.06), rough=0.35, spec=0.6))
    grass_m = a.make_matte_mat("V5_GrassTuft", (0.86, 0.78, 0.38), (0.44, 0.38, 0.16))
    for gx, gy in [(-0.88, -1.35), (-0.76, -1.42), (-0.64, -1.30)]:
        for ang in (-0.35, 0.0, 0.32):
            bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.012, radius2=0.002, depth=0.22, location=(gx, gy, 0.10))
            gr = bpy.context.active_object
            gr.rotation_euler = Euler((0, ang, 0), 'XYZ')
            gr.data.materials.append(grass_m)

    # REAL GIANT FAKE TREE SHADOW CASTER (traced along exact sun ray dir (-0.69, +0.62, -0.37)!):
    # 1) Upper tree crown shadow blocker -> lands WITH MILLIMETER PRECISION across ALL 5 sandbag rows (x=-1.06..+1.18, z=0..1.06),
    #    leaving bright sunlit sandbag slivers ONLY on far-left & far-right while keeping soldiers' heads 100% sunlit!
    # 2) Diagonal trunk/wall blocker -> casts crisp diagonal shadow across RIGHT 70% of trench floor, leaving sunlit mud wedge on LEFT 30%!
    sh_mat = a.make_matte_mat("V5_ShadowCaster", (0.28, 0.18, 0.10), (0.10, 0.06, 0.04))
    for nm_sh, pl, ps, ry in [
        ("OffcamCrownShadow", (1.84, -1.61, 1.48), (2.30, 0.52, 1.06), 0.02),
        ("OffcamJaggedTwigL", (0.68, -1.55, 1.72), (0.55, 0.35, 0.45), -0.35),
        # Shifted right (+0.95m) so LEFT 35% of trench floor catches warm golden sunrise wedge while RIGHT 65% stays deep cool-plum!
        ("OffcamFloorTrunk",  (3.38, -2.56, 0.85), (2.55, 2.15, 1.70), 0.0),
    ]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pl)
        sc_o = bpy.context.active_object
        sc_o.name = nm_sh
        sc_o.scale = ps
        sc_o.rotation_euler = Euler((0, ry, 0), 'XYZ')
        sc_o.visible_camera = False
        sc_o.data.materials.append(sh_mat)

    for wx in (-1.38, 1.38):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(wx, 0.45, 0.85))
        po = bpy.context.active_object
        po.scale = (0.16, 0.16, 1.75)
        po.data.materials.append(dark_wood)

    # 3. THREE BRIGHT HYBRID 3D GERMAN STAHLHELM SOLDIERS tucked tightly behind parapet + 3D CHARCOAL BINOS!
    rig.build_hybrid_character(
        "GermanLeft", loc=(-0.86, 0.48, -0.14), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.92, hip_lean_y=0.04, rim_col=(1.0, 0.52, 0.38),
        sun_dir=(0.92, -0.15, 0.35), show_legs=False,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.30, -0.06, 0.32), (-0.28, -0.08, 0.16)),
        arm_r_pts=((0.18, -0.02, 0.48), (0.30, -0.10, 0.30), (0.42, -0.14, 0.38)),
    )
    ger_mid = rig.build_hybrid_character(
        "GermanCenterBinos", loc=(0.0, 0.44, -0.24), uniform_png="uni_german.png", face_png="face_focus_bino.png",
        helmet_style="stahlhelm", scale=0.92, rim_col=(1.0, 0.52, 0.38),
        sun_dir=(0.92, -0.15, 0.35), show_legs=False,
        arm_l_pts=((-0.19, -0.04, 0.46), (-0.28, -0.20, 0.64), (-0.20, -0.32, 0.92)),
        arm_r_pts=((0.19, -0.04, 0.46), (0.28, -0.20, 0.64), (0.20, -0.32, 0.92)),
    )
    bino_obj = a.make_3d_front_binoculars(ger_mid["head"], loc=(0.0, -0.19, 0.03), brass_mat=bino_rim, steel_mat=steel_mat)
    bino_obj.scale = (0.82, 0.85, 0.82)
    # Matte charcoal-slate binocular lenses (NO blue sky-mirror glare! micro_02_binos.jpg REF!)
    if "BinoLensBlue" in bpy.data.materials:
        lm = bpy.data.materials["BinoLensBlue"]
        for nd in lm.node_tree.nodes:
            if nd.type == 'BSDF_PRINCIPLED':
                nd.inputs["Base Color"].default_value = (0.07, 0.08, 0.10, 1.0)
                nd.inputs["Metallic"].default_value = 0.05
                nd.inputs["Roughness"].default_value = 0.46

    rig.build_hybrid_character(
        "GermanRight", loc=(0.86, 0.50, -0.34), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.90, hip_lean_y=-0.04, rim_col=(1.0, 0.52, 0.38),
        sun_dir=(0.92, -0.15, 0.35), show_legs=False,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.32, -0.08, 0.30), (-0.36, -0.10, 0.24)),
        arm_r_pts=((0.18, -0.02, 0.48), (0.34, -0.08, 0.30), (0.38, -0.10, 0.26)),
    )

    # 4. Background Splintered Dead Trees + Barbed-Wire Fence + White Observation Kite Balloon!
    for nm, loc_t, ht, rd, ly in [
        ("BgTreeL1", (-2.6, 9.5, 1.0), 4.6, 0.24, 0.08),
        ("BgTreeL2", (-4.4, 15.0, 1.3), 3.9, 0.20, -0.06),
        ("BgTreeMid", (-0.9, 22.0, 1.8), 4.5, 0.16, -0.08),
        ("BgTreeR1", (3.1, 10.2, 1.1), 5.6, 0.26, -0.08),
        ("BgTreeR2", (1.6, 17.5, 1.5), 3.3, 0.16, 0.05),
        ("BgTreeFarR", (3.8, 5.2, 0.9), 6.2, 0.34, 0.02),
    ]:
        make_splintered_bg_tree(nm, loc_t, height=ht, radius=rd, lean_y=ly, bark_mat=bark_grey, pale_mat=pale_splinter)

    wire_m = rig.get_limb_ink_mat()
    f_pts = [(-3.2, 7.2, 2.75), (-1.4, 7.2, 2.75), (1.4, 7.2, 2.75), (3.4, 7.2, 2.75)]
    for idx, (fx, fy, fz) in enumerate(f_pts):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.045, depth=2.3, location=(fx, fy, fz - 1.0))
        bpy.context.active_object.data.materials.append(dark_wood)
        if idx > 0:
            p0, p1 = Vector(f_pts[idx - 1]), Vector((fx, fy, fz))
            for wz in (-0.15, -0.55):
                cd = bpy.data.curves.new(f"BinoWire_{idx}_{wz}", 'CURVE')
                cd.dimensions = '3D'
                cd.bevel_depth = 0.010
                sp = cd.splines.new('POLY')
                sp.points.add(6)
                for si in range(7):
                    u = si / 6.0
                    pt = p0.lerp(p1, u)
                    pt.z += wz - 0.14 * math.sin(u * math.pi)
                    sp.points[si].co = (pt.x, pt.y, pt.z, 1.0)
                wo = bpy.data.objects.new(f"BinoWireObj_{idx}_{wz}", cd)
                bpy.context.collection.objects.link(wo)
                wo.data.materials.append(wire_m)

    bln_m = make_hazed_matte("V5_WhiteBalloon", (0.96, 0.95, 0.94), 0.72, haze_col, 14, 58, 0.28)
    bln_root = bpy.data.objects.new("ObsBalloon", None)
    bpy.context.collection.objects.link(bln_root)
    bln_root.location = (0.45, 31.0, 8.2)
    bln_root.scale = (0.70, 0.70, 0.70)
    bln_root.rotation_euler = Euler((0.08, 0.12, -0.45), 'XYZ')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=1.55, location=(0, 0, 0))
    bh = bpy.context.active_object
    bh.parent = bln_root
    bh.scale = (1.32, 0.92, 0.94)
    for p in bh.data.polygons:
        p.use_smooth = True
    bh.data.materials.append(bln_m)
    for fl in [(1.55, 0.0, -0.68), (1.55, 0.62, 0.0), (1.55, -0.62, 0.0)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.58, location=fl)
        fn = bpy.context.active_object
        fn.parent = bln_root
        fn.scale = (1.25, 0.65, 0.65)
        for p in fn.data.polygons:
            p.use_smooth = True
        fn.data.materials.append(bln_m)

    # Pitch slightly down into trench so soldiers sit at y=40..52%, shadowed sandbags y=52..68%, sunlit+shaded trench floor y=68..100%!
    make_camera("Cam_V5_02", loc=(0.0, -4.15, 1.62), target=(0.0, 0.60, 1.08), lens=36.0)

    raw_p = os.path.join(OUT_DIR, "raw_02.png")
    sc.render.filepath = raw_p
    bpy.ops.render.render(write_still=True)
    print("CYCLES_RAW_OK:", raw_p)


# ==================== 7. SHOT 3: FURIOUS PICKELHAUBE GENERAL + 6-LAYER BACKDROP FINALE ====================

def render_v5_03_finale():
    sc = reset_cycles_scene(samples=36)
    hdr_sunset = os.path.join(HDRI_PUB, "belfast_sunset_puresky_2k.hdr")
    # Infinite-res 3D perspective golden sunset toon sky + low cool slate-indigo bounce -> warm golden bags & deep blue shadows!
    setup_hdri_world(hdr_sunset, rot_z_deg=118.0, pitch_deg=-3.5, bg_strength=1.12, bg_sat=1.20,
                     env_strength=0.25, env_tint=(0.34, 0.42, 1.24), env_cap=2.0, sky_mode="golden_sunset")
    add_sun("V5_SunSunset", rot_deg=(66, 16, -54), energy=6.4, col_rgb=(1.0, 0.76, 0.40), angle_deg=1.8)

    haze_sun = (0.94, 0.82, 0.68)
    # Deeper calibrated weathered khaki-taupe sandbag & mud RGB matching micro_03_finale.jpg REF (150,117,95 & 120,70,49)!
    bag_mat = make_pbr_linen_sandbag_mat("V5_SunsetLinen", tint=(0.56, 0.46, 0.34), haze_col=haze_sun, haze_amt=0.18)
    far_bag_mat = make_pbr_linen_sandbag_mat("V5_FarSunsetLinen", tint=(0.74, 0.64, 0.46), haze_col=haze_sun, haze_amt=0.45)
    mud_mat = make_pbr_wet_mud_mat("V5_FinaleMud", fg_tint=(0.30, 0.135, 0.075), bg_tint=(0.24, 0.14, 0.08),
                                   haze_col=haze_sun, haze_amt=0.42, scale=0.35)
    water_mat = a.make_water_mat()
    dugout_mat = make_hazed_matte("V5_DugoutOrange", (0.86, 0.34, 0.08), 0.72, haze_sun, 10, 48, 0.25)
    dark_wood = make_hazed_matte("V5_SunsetWood", (0.28, 0.18, 0.10), 0.88, haze_sun, 10, 48, 0.38)
    barn_wall = make_hazed_matte("V5_BarnWall", (0.58, 0.42, 0.30), 0.90, haze_sun, 16, 58, 0.42)
    barn_roof = make_hazed_matte("V5_BarnRoof", (0.72, 0.26, 0.16), 0.82, haze_sun, 16, 58, 0.42)
    bark_mat = make_pbr_bark_mat("V5_FinaleBark", tint=(0.76, 0.56, 0.34), haze_col=haze_sun, haze_amt=0.32)

    # LAYER 1: Sculpted Undulating Wet Mud Foreground + Cratered No Man's Land!
    bm = bmesh.new()
    nx, ny = 72, 72
    grid = []
    for iy in range(ny + 1):
        y = -6.0 + iy * (30.0 / ny)
        row = []
        for ix in range(nx + 1):
            x = -20.0 + ix * (40.0 / nx)
            # Smooth foreground under General, bumpy cratered No Man's Land beyond y > 3.5!
            z = 0.04 * math.sin(x * 0.55) * math.cos(y * 0.45)
            if y > 3.5:
                f_nml = min(1.0, (y - 3.5) / 3.0)
                z += f_nml * (0.22 * math.sin(x * 0.85) * math.cos(y * 0.72) - 0.14 * math.exp(-((x + 2.2) ** 2 + (y - 7.5) ** 2) / 3.2))
            row.append(bm.verts.new((x, y, z)))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            bm.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
    gm = bpy.data.meshes.new("V5_FinaleGround")
    bm.to_mesh(gm)
    bm.free()
    go = bpy.data.objects.new("V5_FinaleGround", gm)
    bpy.context.collection.objects.link(go)
    for p in go.data.polygons:
        p.use_smooth = True
    go.data.materials.append(mud_mat)

    # Small sunlit water puddle glistening inside No Man's Land crater behind left sandbags!
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(-2.1, 7.6, -0.06))
    pud = bpy.context.active_object
    pud.scale = (3.4, 2.2, 1.0)
    pud.data.materials.append(water_mat)

    # LAYER 2: TWO-TIER SCULPTED LINEN SANDBAGS (EXACT micro_03_finale.jpg REF architecture!):
    # Front curb row = END-ON sacks rotated 90 deg pointing straight at camera (broad bright pillow tops + dark slate fronts!)
    make_highpoly_sandbag_wall("V5_CurbBags", loc=(0.0, 0.96, 0.0),
                               cols_range=range(-7, 8), rows_count=2, bag_mat=bag_mat,
                               step_x=0.42, step_z=0.175, yaw_base=0.0, jitter_seed=1918, subsurf_lvl=2, end_on=True)
    make_highpoly_sandbag_wall("V5_MainParapet", loc=(0.0, 1.98, 0.16),
                               cols_range=range(-9, 10), rows_count=4, bag_mat=bag_mat,
                               step_x=0.56, step_z=0.185, yaw_base=0.0, jitter_seed=1954, subsurf_lvl=2, end_on=False)

    # LAYER 3: Curved Orange Dugout Roof + Dense 45 Barbed-Wire Stakes + Sagging Wires + 18 Wooden X-Barricades!
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=20, radius=1.0, location=(2.0, 4.4, 0.30))
    dug = bpy.context.active_object
    dug.scale = (2.4, 1.5, 1.25)
    for p in dug.data.polygons:
        p.use_smooth = True
    dug.data.materials.append(dugout_mat)

    # Dense wooden X-barricades + 45 thin dark iron fence stakes across No Man's Land!
    fbm = bmesh.new()
    rng = random.Random(1918)
    for row_y, cnt in [(5.8, 12), (9.2, 16), (13.4, 18)]:
        for k in range(cnt):
            px = -10.0 + k * (20.0 / max(1, cnt - 1)) + rng.uniform(-0.3, 0.3)
            py = row_y + rng.uniform(-0.5, 0.5)
            if row_y == 9.2:
                for tilt in (0.56, -0.56):
                    r = bmesh.ops.create_cube(fbm, size=1.0)
                    rm = Euler((0, tilt, rng.uniform(-0.2, 0.2)), 'XYZ').to_matrix()
                    for v in r['verts']:
                        v.co = (rm @ Vector((v.co.x * 0.055, v.co.y * 0.055, v.co.z * 1.15))) + Vector((px, py, 0.52))
            else:
                # Thin vertical barbed-wire stake
                r = bmesh.ops.create_cube(fbm, size=1.0)
                rm = Euler((rng.uniform(-0.1, 0.1), rng.uniform(-0.12, 0.12), 0), 'XYZ').to_matrix()
                for v in r['verts']:
                    v.co = (rm @ Vector((v.co.x * 0.032, v.co.y * 0.032, v.co.z * 1.10))) + Vector((px, py, 0.50))
    fm_x = bpy.data.meshes.new("V5_FinaleNoMansLandProps")
    fbm.to_mesh(fm_x)
    fbm.free()
    fo_x = bpy.data.objects.new("V5_FinaleNoMansLandProps", fm_x)
    bpy.context.collection.objects.link(fo_x)
    fo_x.data.materials.append(dark_wood)

    # LAYER 4: Opposing Far Sandbag Trench Wall + Rising Warm Patchwork Countryside Hills BEHIND General's Helmet!
    make_highpoly_sandbag_wall("V5_FarTrench", loc=(0.0, 15.8, 0.95),
                               cols_range=range(-24, 25), rows_count=2, bag_mat=far_bag_mat,
                               step_x=0.66, step_z=0.20, jitter_seed=1914, subsurf_lvl=1)

    # LAYER 5: 4-Band Rising Sunlit European Patchwork Farmland Hills + Telegraph Poles + Timber Barn framing Pickelhaube!
    field_bands = [
        ("FieldMudSlope", (0.0, 11.5, 0.65), (42.0, 11.0, 1.0), (0.09, 0.0, 0.0), (0.42, 0.24, 0.14)),
        ("FieldWheat",    (0.0, 22.0, 2.15), (76.0, 14.0, 1.0), (0.11, 0.0, 0.0), (0.76, 0.58, 0.30)),
        ("FieldSage",     (-10.0, 28.5, 3.35), (38.0, 11.0, 1.0), (0.11, 0.0, 0.0), (0.50, 0.54, 0.30)),
        ("FieldPlow",     (12.0, 29.5, 3.45), (40.0, 11.0, 1.0), (0.11, 0.0, 0.0), (0.68, 0.40, 0.24)),
        ("FieldDistant",  (0.0, 38.0, 4.45), (96.0, 16.0, 1.0), (0.08, 0.0, 0.0), (0.82, 0.68, 0.44)),
    ]
    for fnm, fl, fs, fr, fcol in field_bands:
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=fl)
        fp = bpy.context.active_object
        fp.name = fnm
        fp.scale = fs
        fp.rotation_euler = Euler(fr, 'XYZ')
        fp.data.materials.append(make_hazed_matte(f"Mat_{fnm}", fcol, 0.95, haze_sun, 18, 66, 0.38))

    # Receding Wooden Telegraph Poles & Sagging Wires along distant farmland ridge!
    wire_m = rig.get_limb_ink_mat()
    tp_pts = [(-11.0, 23.0, 5.2), (-1.2, 23.5, 5.2), (8.0, 23.0, 5.2), (16.5, 22.5, 5.2)]
    for idx, (tx, ty, tz) in enumerate(tp_pts):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.06, depth=3.2, location=(tx, ty, tz - 1.5))
        bpy.context.active_object.data.materials.append(dark_wood)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tx, ty, tz - 0.15))
        cb = bpy.context.active_object
        cb.scale = (0.75, 0.06, 0.06)
        cb.data.materials.append(dark_wood)
        if idx > 0:
            p0, p1 = Vector(tp_pts[idx - 1]), Vector((tx, ty, tz))
            cd = bpy.data.curves.new(f"TeleWire_{idx}", 'CURVE')
            cd.dimensions = '3D'
            cd.bevel_depth = 0.014
            sp = cd.splines.new('POLY')
            sp.points.add(8)
            for si in range(9):
                u = si / 8.0
                pt = p0.lerp(p1, u)
                pt.z -= 0.42 * math.sin(u * math.pi)
                sp.points[si].co = (pt.x, pt.y, pt.z, 1.0)
            wo = bpy.data.objects.new(f"TeleWireObj_{idx}", cd)
            bpy.context.collection.objects.link(wo)
            wo.data.materials.append(wire_m)

    # Detailed Timber-Truss European Farmhouse Barn on far right horizon!
    make_european_timber_barn("V5_EuroBarn", loc=(7.8, 24.5, 2.35),
                              haze_col=haze_sun, wall_mat=barn_wall, roof_mat=barn_roof, wood_mat=dark_wood)

    # THE PUNCHLINE: Distant 144-Seg Braided-Bark Fake Tree standing tall over General's right shoulder + 4-Pt Star Glint!
    ft_loc = (2.10, 12.8, 0.65)
    make_v5_braided_tree("V5_FinaleFakeTree", bark_mat, loc=ft_loc, height=5.0, v_notch=False)
    make_4pt_star_glint("V5_SniperGlintStar", loc=(ft_loc[0] - 0.14, ft_loc[1] - 0.62, 4.65), size=0.82)

    # HERO HYBRID 3D FURIOUS PICKELHAUBE GENERAL (Broad Authoritative Torso + Gleaming Jet-Black Lacquer Dome!)
    rig.build_hybrid_character(
        "GermanGeneralFinale", loc=(-0.08, 0.0, 0.0), uniform_png="uni_general.png",
        face_png="face_general_furious.png", helmet_style="pickelhaube", scale=1.10, torso_r=0.228,
        hip_lean_y=0.02, head_tilt_x=-0.03, rim_col=(1.0, 0.70, 0.30), sun_dir=(-0.92, -0.15, 0.35),
        arm_l_pts=((-0.22, -0.02, 0.50), (-0.54, -0.06, 0.52), (-0.76, -0.08, 0.86)),
        arm_r_pts=((0.22, -0.02, 0.50), (0.48, -0.05, 0.34), (0.22, -0.04, 0.16)),
        leg_l_pts=((-0.11, 0.0, 0.08), (-0.17, -0.02, -0.34), (-0.18, 0.0, -0.73), (-0.27, -0.02, -0.74)),
        leg_r_pts=((0.11, 0.0, 0.08), (0.17, -0.02, -0.34), (0.18, 0.0, -0.73), (0.09, -0.02, -0.74)),
    )

    make_cartoon_steam_puff("SteamL1", loc=(-0.62, -0.04, 1.88), scale=0.58)
    make_cartoon_steam_puff("SteamL2", loc=(-0.68, -0.02, 2.08), scale=0.72)
    make_cartoon_steam_puff("SteamR1", loc=(0.48, -0.04, 1.86), scale=0.54)
    make_cartoon_steam_puff("SteamR2", loc=(0.54, -0.02, 2.06), scale=0.68)

    make_camera("Cam_V5_03", loc=(-0.05, -4.35, 1.48), target=(0.06, 1.0, 1.38), lens=35.0)

    raw_p = os.path.join(OUT_DIR, "raw_03.png")
    sc.render.filepath = raw_p
    bpy.ops.render.render(write_still=True)
    print("CYCLES_RAW_OK:", raw_p)


def main():
    render_v5_01_chop()
    render_v5_02_binos()
    render_v5_03_finale()
    print("ALL_V5_CYCLES_BENCHMARKS_DONE")


if __name__ == "__main__":
    main()
