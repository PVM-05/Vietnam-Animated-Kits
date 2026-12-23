"""PVM V12 Crisp Shadow, Cloud Gobo & Dynamic Light-Synced Cel-Clean Lighting Engine.

Solves BOTH visual gaps found in our 1:1 audit against reference Ricks-Clips video:
  1. CRISP SHADOWS (`sun.angle = 0.85°..1.3°`): Hard, clean Ricks outdoor sun shadows
     landing sharply on roads, terrain, and character uniforms + optional drifting
     `CloudGobo` casting soft moving cloud shadows across distant hills/fields.
  2. CEL-CLEAN CHARACTER HEAD/TORSO SHADING IN CYCLES RTX:
     - Pure crisp white faces even at night (`night_clean_floor` up to 0.42..0.52, ZERO muddy gray!)
     - 1-sided directional cel-shading terminator synced dynamically to the active scene light vector `L`
     - Crisp sunlit edge rim highlight
     - Still receives 100% REAL ray-traced Cycles shadows cast by hats, trees, roofs, and props!
"""
from __future__ import annotations

import math
import os
import sys
from pathlib import Path
import bpy
from mathutils import Vector, Euler

ENGINE_DIR = Path(__file__).resolve().parent
CODE_DIR = ENGINE_DIR.parent
MOVIE_DIR = CODE_DIR / "v6_full_movie"
HYBRID_DIR = CODE_DIR / "blender_hybrid_v4"
EXACT_DIR = CODE_DIR / "blender_rics_exact"
for _p in (str(MOVIE_DIR), str(HYBRID_DIR), str(EXACT_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import v6_core as v6


# Active lighting state exported per scene so Cel-Clean character shaders auto-sync to real light!
ACTIVE_LIGHT_STATE = {
    "preset": "day_crisp",
    "sun_dir": (-0.65, -0.42, 0.63),
    "is_night": False,
    "head_clean_floor": (0.28, 0.28, 0.30),
    "head_shade_tint": (0.82, 0.85, 0.92),
    "rim_col": (1.0, 0.94, 0.80),
    "rim_str": 0.28,
    "haze_col": (0.68, 0.78, 0.92),
}


def setup_v12_cycles_rtx(sc, w=540, h=960, samples=24, motion_blur=False, shutter=0.14):
    """RTX 4050 6GB safe, 0% film-grain Cycles OPTIX configuration."""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.015)
    sc.render.use_persistent_data = False
    sc.cycles.use_animated_seed = False
    sc.cycles.seed = 0
    sc.cycles.sample_clamp_direct = 10.0
    sc.cycles.sample_clamp_indirect = 3.0
    sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 1.6
    sc.render.use_motion_blur = bool(motion_blur)
    if motion_blur:
        sc.render.motion_blur_shutter = float(shutter)
    return sc


def _sun_dir_from_euler(rot_deg: tuple[float, float, float]) -> tuple[float, float, float]:
    """Compute normalized world vector pointing TOWARD a Blender SUN light from its Euler angles."""
    e = Euler(tuple(math.radians(a) for a in rot_deg), 'XYZ')
    # Blender Sun emits along local -Z -> vector toward sun is local +Z!
    v = (e.to_matrix() @ Vector((0.0, 0.0, 1.0))).normalized()
    return (float(v.x), float(v.y), float(v.z))


def add_crisp_sun(name: str, rot_deg: tuple[float, float, float], energy: float = 4.2,
                  color=(1.0, 0.96, 0.88), angle_deg: float = 0.95):
    """Add a true Ricks-Clips CRISP-SHADOW Sun lamp (`angle_deg <= 1.5°` for razor-clean shadows!)."""
    ld = bpy.data.lights.new(name, type='SUN')
    ld.energy = float(energy)
    ld.color = tuple(color[:3])
    ld.angle = math.radians(max(0.25, min(2.0, float(angle_deg))))
    obj = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(obj)
    obj.rotation_euler = Euler(tuple(math.radians(a) for a in rot_deg), 'XYZ')
    obj["pvm_sun_angle_deg"] = float(angle_deg)
    return obj, _sun_dir_from_euler(rot_deg)


def make_cloud_gobo(name="V12_CloudShadowGobo", z_height=26.0, size=64.0,
                    coverage=0.44, drift_xy=(6.0, 2.0), f_start=0, f_end=180):
    """Drifting overhead Cloud Shadow Caster:
    - 100% INVISIBLE to camera (`visible_camera=False`), ONLY casts soft drifting cloud patches
      across distant fields, hills & highways (`0:55`, `5:54` in reference Ricks video!)."""
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0.0, 14.0, z_height))
    gobo = bpy.context.active_object
    gobo.name = name
    gobo.visible_camera = False
    gobo.visible_diffuse = False
    gobo.visible_glossy = False
    gobo.visible_transmission = False
    gobo.visible_shadow = True

    m = bpy.data.materials.new(f"{name}_Mat")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 3.2
    n.inputs["Detail"].default_value = 3.5
    n.inputs["Roughness"].default_value = 0.55
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])

    # Soft cloud patches: 0 = clear sky (transparent), 1 = soft cloud shade (partial shadow!)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.interpolation_type = 'SMOOTHSTEP'
    mr.inputs["From Min"].default_value = max(0.32, 0.72 - coverage * 0.5)
    mr.inputs["From Max"].default_value = min(0.88, 0.88 - coverage * 0.35)
    mr.inputs["To Min"].default_value = 0.0
    mr.inputs["To Max"].default_value = 0.52  # Soft 52% cloud shadow so ground never turns pitch black!
    mr.clamp = True
    nt.links.new(n.outputs["Fac"], mr.inputs["Value"])

    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    sh = nt.nodes.new("ShaderNodeBsdfDiffuse")
    sh.inputs["Color"].default_value = (0.04, 0.05, 0.08, 1.0)
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mr.outputs["Result"], mx.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mx.inputs[1])
    nt.links.new(sh.outputs["BSDF"], mx.inputs[2])
    nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])
    gobo.data.materials.append(m)

    # Smooth linear drift across shot duration (Blender 5.3 layered-action safe!)
    if f_end > f_start:
        for f in range(f_start, f_end + 1, max(1, (f_end - f_start) // 12)):
            u = (f - f_start) / float(f_end - f_start)
            gobo.location = Vector((drift_xy[0] * u, 14.0 + drift_xy[1] * u, z_height))
            gobo.keyframe_insert("location", frame=f)
        gobo.location = Vector((drift_xy[0], 14.0 + drift_xy[1], z_height))
        gobo.keyframe_insert("location", frame=f_end)
    return gobo


# ==================== 7 CALIBRATED TIME-OF-DAY PRESETS ====================

def setup_v12_lighting(preset="day_crisp", with_cloud_gobo=False, f_start=0, f_end=180, warm_day=False):
    """Apply one of 7 Ricks-calibrated Cycles RTX lighting presets with CRISP shadows
    and auto-synced `ACTIVE_LIGHT_STATE` for cel-clean characters."""
    st = dict(ACTIVE_LIGHT_STATE)
    st["preset"] = preset

    if preset == "day_crisp":
        v6.setup_v6_world("bright_day_clouds")
        sun, sdir = add_crisp_sun("V12_DaySun", rot_deg=(48.0, 12.0, -42.0), energy=4.8,
                                  color=(1.0, 0.96, 0.88), angle_deg=0.85)
        st.update(sun_dir=sdir, is_night=False,
                  head_clean_floor=(0.24, 0.25, 0.28), head_shade_tint=(0.80, 0.84, 0.92),
                  rim_col=(1.0, 0.96, 0.86), rim_str=0.30, haze_col=(0.68, 0.78, 0.92))
        if warm_day:
            sun.data.color=(1.,.811,.542)
            sun.data.energy=5.6
            sun.data.angle=math.radians(1.06)
            st.update(rim_col=(1.,.82,.52),rim_str=.37)
            from pvm_engine.study_golden import clouds
            clouds(bpy.context.scene)
        if with_cloud_gobo:
            make_cloud_gobo(f_start=f_start, f_end=f_end)

    elif preset == "golden_sunset":
        v6.setup_v6_world("golden_sunset")
        sun, sdir = add_crisp_sun("V12_SunsetSun", rot_deg=(72.0, 8.0, -58.0), energy=4.4,
                                  color=(1.0, 0.72, 0.42), angle_deg=1.15)
        st.update(sun_dir=sdir, is_night=False,
                  head_clean_floor=(0.24, 0.22, 0.24), head_shade_tint=(0.76, 0.72, 0.86),
                  rim_col=(1.0, 0.76, 0.36), rim_str=0.42, haze_col=(0.86, 0.64, 0.56))

    elif preset == "dawn_mist":
        v6.setup_v6_world("sunrise_band")
        sun, sdir = add_crisp_sun("V12_DawnSun", rot_deg=(68.0, 6.0, 52.0), energy=4.2,
                                  color=(1.0, 0.82, 0.56), angle_deg=1.10)
        st.update(sun_dir=sdir, is_night=False,
                  head_clean_floor=(0.26, 0.25, 0.28), head_shade_tint=(0.78, 0.78, 0.88),
                  rim_col=(1.0, 0.84, 0.52), rim_str=0.38, haze_col=(0.88, 0.76, 0.68))

    elif preset == "night_moon_clean":
        v6.setup_v6_world("night_moonlit")
        sun, sdir = add_crisp_sun("V12_MoonKey", rot_deg=(54.0, 10.0, 38.0), energy=2.1,
                                  color=(0.72, 0.84, 1.0), angle_deg=1.25)
        # Key Ricks Night Secret: Clean pure white faces at night (NEVER muddy gray!), only ~14% soft crescent!
        st.update(sun_dir=sdir, is_night=True,
                  head_clean_floor=(0.46, 0.47, 0.50), head_shade_tint=(0.84, 0.86, 0.92),
                  rim_col=(0.76, 0.88, 1.0), rim_str=0.28, haze_col=(0.11, 0.16, 0.27))

    elif preset == "night_lantern_drama":
        v6.setup_v6_world("night_lantern")
        sun, sdir = add_crisp_sun("V12_NightRimMoon", rot_deg=(58.0, 8.0, 44.0), energy=1.65,
                                  color=(0.64, 0.78, 1.0), angle_deg=1.35)
        st.update(sun_dir=sdir, is_night=True,
                  head_clean_floor=(0.42, 0.43, 0.46), head_shade_tint=(0.82, 0.84, 0.90),
                  rim_col=(1.0, 0.78, 0.44), rim_str=0.30, haze_col=(0.09, 0.14, 0.24))

    elif preset == "interior_warm":
        v6.setup_v6_world("bunker_warm")
        sun, sdir = add_crisp_sun("V12_IntKey", rot_deg=(52.0, 14.0, -32.0), energy=2.2,
                                  color=(1.0, 0.90, 0.74), angle_deg=1.40)
        st.update(sun_dir=sdir, is_night=False,
                  head_clean_floor=(0.28, 0.27, 0.26), head_shade_tint=(0.84, 0.80, 0.82),
                  rim_col=(1.0, 0.86, 0.62), rim_str=0.26, haze_col=(0.22, 0.18, 0.14))

    else:  # interior_dark_map
        v6.setup_v6_world("night_lantern")
        sdir = (-0.5, -0.4, 0.76)
        st.update(sun_dir=sdir, is_night=True,
                  head_clean_floor=(0.40, 0.40, 0.44), head_shade_tint=(0.82, 0.82, 0.88),
                  rim_col=(1.0, 0.66, 0.28), rim_str=0.30, haze_col=(0.08, 0.08, 0.12))

    ACTIVE_LIGHT_STATE.clear()
    ACTIVE_LIGHT_STATE.update(st)
    return dict(st)


# ==================== DYNAMIC LIGHT-SYNCED CEL-CLEAN CHARACTER SHADERS ====================

def make_cel_clean_head_mat(name="V12_CelCleanHead", state: dict | None = None,
                            clean_floor=None, rim_col=None, rim_str=None,
                            unique: bool = False):
    """Ricks-Clips V13 Signature Crisp 2-Tone Cel-Shaded 3D White Head (`NOT FLAT` spec):
    - Pure crisp bright white on lit side (`0.995, 0.995, 1.000`) + RAZOR-CRISP cool blue-lavender
      cel crescent shadow on the opposite side synced dynamically to active scene `sun_dir`!
    - Crisp bright white sunlit crescent highlight hugging the upper-lit edge!
    - High cel-emission share (`0.66` day / `0.78` night) keeps the graphic 2-tone cel edge razor sharp
      (ZERO muddy billiard-ball gradient!), while the remaining Diffuse BSDF share (`0.34` / `0.22`)
      STILL receives 100% REAL ray-traced Cycles shadows cast by hats, trees, roofs, and props!
    - Includes animatable `RageFlush` Value node (`0.0` normal white -> `1.0` glowing purple rage)!
    """
    st = state or ACTIVE_LIGHT_STATE
    sdir = st["sun_dir"]
    cf = clean_floor if clean_floor is not None else st["head_clean_floor"]
    rc = rim_col if rim_col is not None else st["rim_col"]
    rs = rim_str if rim_str is not None else st["rim_str"]
    # Crisp clean cool periwinkle-lavender crescent (matches NOT FLAT reference 1:1!)
    shade_tint = (0.76, 0.79, 0.91) if not st["is_night"] else (0.78, 0.81, 0.92)

    shade_tint = st.get("portrait_tint", shade_tint)
    tag = f"{name}_{st['preset']}_{int(cf[0]*100)}"
    if not unique and tag in bpy.data.materials:
        return bpy.data.materials[tag]
    m = bpy.data.materials.new(tag)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    ln = math.sqrt(sdir[0]**2 + sdir[1]**2 + sdir[2]**2) or 1.0
    lvec = (sdir[0] / ln, sdir[1] / ln, sdir[2] / ln)

    # 1. Directional N·L -> RAZOR-CRISP 2-band cel crescent (follows character turn & real Sun!)
    dot_nl = nt.nodes.new("ShaderNodeVectorMath")
    dot_nl.operation = 'DOT_PRODUCT'
    dot_nl.inputs[1].default_value = lvec
    nt.links.new(geom.outputs["Normal"], dot_nl.inputs[0])

    cel_band = nt.nodes.new("ShaderNodeMapRange")
    cel_band.interpolation_type = 'SMOOTHSTEP'
    cel_band.inputs["From Min"].default_value = -0.10
    cel_band.inputs["From Max"].default_value = -0.02  # Tight 0.08 graphic cel terminator!
    cel_band.inputs["To Min"].default_value = 0.0
    cel_band.inputs["To Max"].default_value = 1.0
    cel_band.clamp = True
    nt.links.new(dot_nl.outputs["Value"], cel_band.inputs["Value"])

    # Mix crisp cool shadow crescent -> pure bright white
    mix_cel = nt.nodes.new("ShaderNodeMix")
    mix_cel.data_type = 'RGBA'
    mix_cel.inputs["A"].default_value = (*shade_tint, 1.0)
    mix_cel.inputs["B"].default_value = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(cel_band.outputs["Result"], mix_cel.inputs["Factor"])

    # 2. Optional animatable RageFlush (`0.0` normal white -> `1.0` vibrant purple rage flush!)
    rage_val = nt.nodes.new("ShaderNodeValue")
    rage_val.name = "RageFlush"
    rage_val.outputs[0].default_value = 0.0

    mix_rage_cel = nt.nodes.new("ShaderNodeMix")
    mix_rage_cel.data_type = 'RGBA'
    mix_rage_cel.inputs["A"].default_value = (0.28, 0.10, 0.58, 1.0)  # Deep violet shadow
    mix_rage_cel.inputs["B"].default_value = (0.50, 0.24, 0.88, 1.0)  # Bright royal purple lit
    nt.links.new(cel_band.outputs["Result"], mix_rage_cel.inputs["Factor"])

    mix_final_col = nt.nodes.new("ShaderNodeMix")
    mix_final_col.data_type = 'RGBA'
    nt.links.new(rage_val.outputs[0], mix_final_col.inputs["Factor"])
    nt.links.new(mix_cel.outputs["Result"], mix_final_col.inputs["A"])
    nt.links.new(mix_rage_cel.outputs["Result"], mix_final_col.inputs["B"])

    # 3. Crisp bright white sunlit crescent highlight along the lit silhouette (`NOT FLAT` spec!)
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.34
    rim_step = nt.nodes.new("ShaderNodeMapRange")
    rim_step.interpolation_type = 'SMOOTHSTEP'
    rim_step.inputs["From Min"].default_value = 0.56
    rim_step.inputs["From Max"].default_value = 0.68
    rim_step.clamp = True
    nt.links.new(lw.outputs["Facing"], rim_step.inputs["Value"])

    lit_mask = nt.nodes.new("ShaderNodeMapRange")
    lit_mask.interpolation_type = 'SMOOTHSTEP'
    lit_mask.inputs["From Min"].default_value = 0.22
    lit_mask.inputs["From Max"].default_value = 0.44
    lit_mask.clamp = True
    nt.links.new(dot_nl.outputs["Value"], lit_mask.inputs["Value"])

    m_rim = nt.nodes.new("ShaderNodeMath"); m_rim.operation = 'MULTIPLY'
    nt.links.new(rim_step.outputs["Result"], m_rim.inputs[0])
    nt.links.new(lit_mask.outputs["Result"], m_rim.inputs[1])

    m_rim_s = nt.nodes.new("ShaderNodeMath"); m_rim_s.operation = 'MULTIPLY'
    m_rim_s.inputs[1].default_value = max(0.32, float(rs))
    nt.links.new(m_rim.outputs["Value"], m_rim_s.inputs[0])

    # 4. Hybrid Crisp-Cel + Real Cast-Shadow Cycles surface:
    #    - High crisp cel emission (`cel_emit_w`) guarantees flat pure white lit side + razor cel crescent
    #    - Diffuse BSDF (`bsdf_w`) catches 100% REAL Cycles shadows from hats, trees, roofs, and limbs!
    bsdf = nt.nodes.new("ShaderNodeBsdfDiffuse")
    nt.links.new(mix_final_col.outputs["Result"], bsdf.inputs["Color"])

    em_cel = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(mix_final_col.outputs["Result"], em_cel.inputs["Color"])
    # Night uses strong clean white floor (`0.78`) so faces stay pure crisp white even in dark scenes!
    cel_emit_w = 0.76 if st["is_night"] else 0.58
    em_cel.inputs["Strength"].default_value = 1.05 if not st["is_night"] else 0.94

    mix_sh = nt.nodes.new("ShaderNodeMixShader")
    mix_sh.inputs["Fac"].default_value = cel_emit_w
    nt.links.new(bsdf.outputs["BSDF"], mix_sh.inputs[1])
    nt.links.new(em_cel.outputs["Emission"], mix_sh.inputs[2])

    # Add thin crisp white sunlit edge highlight on top
    em_r = nt.nodes.new("ShaderNodeEmission")
    em_r.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(m_rim_s.outputs["Value"], em_r.inputs["Strength"])

    add_s = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(mix_sh.outputs["Shader"], add_s.inputs[0])
    nt.links.new(em_r.outputs["Emission"], add_s.inputs[1])
    nt.links.new(add_s.outputs["Shader"], out.inputs["Surface"])

    return m


def make_cel_clean_torso_mat(uni_png_path: str, name="V12_CelTorso", state: dict | None = None,
                             fold_strength: float = 0.10):
    """V13 Real 3D wrapped clothing shader (`LIT BY THE SCENE` spec):
    - Follows the exact scene Sun: one side clearly brighter (`1.12x`), other side darker (`0.58x`)
    - Thin crisp sunlit edge highlight + soft fabric sheen
    - Subtle procedural fabric bunching fold lines near torso contours
    - Receives 100% REAL Cycles ray-traced shadows cast by head, hats, trees, and roofs!"""
    st = state or ACTIVE_LIGHT_STATE
    sdir = st["sun_dir"]
    tag = f"{name}_{Path(uni_png_path).stem}_{st['preset']}"
    if tag in bpy.data.materials:
        return bpy.data.materials[tag]
    m = bpy.data.materials.new(tag)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(str(uni_png_path), check_existing=True)

    # 1. Directional cel contrast on cloth (1 side clearly brighter, 1 side cleanly shaded)
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ln = math.sqrt(sdir[0]**2 + sdir[1]**2 + sdir[2]**2) or 1.0
    lvec = (sdir[0] / ln, sdir[1] / ln, sdir[2] / ln)
    dot_nl = nt.nodes.new("ShaderNodeVectorMath"); dot_nl.operation = 'DOT_PRODUCT'
    dot_nl.inputs[1].default_value = lvec
    nt.links.new(geom.outputs["Normal"], dot_nl.inputs[0])

    cel_c = nt.nodes.new("ShaderNodeMapRange"); cel_c.interpolation_type = 'SMOOTHSTEP'
    cel_c.inputs["From Min"].default_value = -0.22; cel_c.inputs["From Max"].default_value = 0.14
    cel_c.inputs["To Min"].default_value = 0.62; cel_c.inputs["To Max"].default_value = 1.12
    cel_c.clamp = True
    nt.links.new(dot_nl.outputs["Value"], cel_c.inputs["Value"])

    # 2. Subtle cloth fold lines where fabric bunches (wave + noise creases mixed into albedo & bump!)
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = 'BANDS'
    wave.bands_direction = 'DIAGONAL'
    wave.inputs["Scale"].default_value = 6.5
    wave.inputs["Distortion"].default_value = 4.2
    wave.inputs["Detail"].default_value = 2.0
    nt.links.new(tc.outputs["Object"], wave.inputs["Vector"])

    fold_dark = nt.nodes.new("ShaderNodeMapRange")
    fold_dark.inputs["From Min"].default_value = 0.0; fold_dark.inputs["From Max"].default_value = 0.35
    fold_dark.inputs["To Min"].default_value = 0.86; fold_dark.inputs["To Max"].default_value = 1.0
    fold_dark.clamp = True
    nt.links.new(wave.outputs["Fac"], fold_dark.inputs["Value"])

    mul_f0 = nt.nodes.new("ShaderNodeMath"); mul_f0.operation = 'MULTIPLY'
    nt.links.new(cel_c.outputs["Result"], mul_f0.inputs[0])
    nt.links.new(fold_dark.outputs["Result"], mul_f0.inputs[1])

    mul_c = nt.nodes.new("ShaderNodeMix"); mul_c.data_type = 'RGBA'; mul_c.blend_type = 'MULTIPLY'
    mul_c.inputs["Factor"].default_value = 1.0
    nt.links.new(tx.outputs["Color"], mul_c.inputs["A"])
    nt.links.new(mul_f0.outputs["Value"], mul_c.inputs["B"])

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(mul_c.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.72
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.22
    if "Sheen Weight" in bsdf.inputs:
        bsdf.inputs["Sheen Weight"].default_value = 0.35

    if fold_strength > 0.0:
        bmp = nt.nodes.new("ShaderNodeBump")
        bmp.inputs["Strength"].default_value = fold_strength
        bmp.inputs["Distance"].default_value = 0.008
        nt.links.new(wave.outputs["Fac"], bmp.inputs["Height"])
        nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    # Clean ambient cloth floor so clothing prints/plaids stay legible even at night while showing shadows
    fl_val = 0.28 if st["is_night"] else 0.14
    mul_f = nt.nodes.new("ShaderNodeMix"); mul_f.data_type = 'RGBA'; mul_f.blend_type = 'MULTIPLY'
    mul_f.inputs["Factor"].default_value = 1.0
    nt.links.new(mul_c.outputs["Result"], mul_f.inputs["A"])
    mul_f.inputs["B"].default_value = (fl_val, fl_val, fl_val * 1.04, 1.0)
    if "Emission Color" in bsdf.inputs:
        nt.links.new(mul_f.outputs["Result"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = 1.0

    # 3. Thin sunlit edge highlight along the lit torso contour
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.28
    r_mr = nt.nodes.new("ShaderNodeMapRange"); r_mr.interpolation_type = 'SMOOTHSTEP'
    r_mr.inputs["From Min"].default_value = 0.62; r_mr.inputs["From Max"].default_value = 0.80; r_mr.clamp = True
    nt.links.new(lw.outputs["Facing"], r_mr.inputs["Value"])
    l_mr = nt.nodes.new("ShaderNodeMapRange"); l_mr.interpolation_type = 'SMOOTHSTEP'
    l_mr.inputs["From Min"].default_value = 0.18; l_mr.inputs["From Max"].default_value = 0.45; l_mr.clamp = True
    nt.links.new(dot_nl.outputs["Value"], l_mr.inputs["Value"])
    rm1 = nt.nodes.new("ShaderNodeMath"); rm1.operation = 'MULTIPLY'
    nt.links.new(r_mr.outputs["Result"], rm1.inputs[0]); nt.links.new(l_mr.outputs["Result"], rm1.inputs[1])
    rm2 = nt.nodes.new("ShaderNodeMath"); rm2.operation = 'MULTIPLY'
    rm2.inputs[1].default_value = 0.28
    nt.links.new(rm1.outputs["Value"], rm2.inputs[0])

    em_r = nt.nodes.new("ShaderNodeEmission")
    em_r.inputs["Color"].default_value = (*st["rim_col"], 1.0)
    nt.links.new(rm2.outputs["Value"], em_r.inputs["Strength"])

    add_s = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(bsdf.outputs["BSDF"], add_s.inputs[0])
    nt.links.new(em_r.outputs["Emission"], add_s.inputs[1])
    nt.links.new(add_s.outputs["Shader"], out.inputs["Surface"])
    return m


def make_hat_highlight_mat(name: str, base_rgb: tuple, state: dict | None = None,
                           rough: float = 0.28, spec_strength: float = 0.55):
    """V13 Accessory/Hat/Hard-Hat shader: sun-synced 2-tone cel body + crisp glossy specular highlight
    (`gets its own highlights` spec — ideal for orange hard hats, caps, helmets, and hair!)."""
    st = state or ACTIVE_LIGHT_STATE
    sdir = st["sun_dir"]
    tag = f"{name}_{st['preset']}"
    if tag in bpy.data.materials:
        return bpy.data.materials[tag]
    m = bpy.data.materials.new(tag)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    ln = math.sqrt(sdir[0]**2 + sdir[1]**2 + sdir[2]**2) or 1.0
    lvec = (sdir[0] / ln, sdir[1] / ln, sdir[2] / ln)
    dot_nl = nt.nodes.new("ShaderNodeVectorMath"); dot_nl.operation = 'DOT_PRODUCT'
    dot_nl.inputs[1].default_value = lvec
    nt.links.new(geom.outputs["Normal"], dot_nl.inputs[0])

    cel = nt.nodes.new("ShaderNodeMapRange"); cel.interpolation_type = 'SMOOTHSTEP'
    cel.inputs["From Min"].default_value = -0.15; cel.inputs["From Max"].default_value = 0.10; cel.clamp = True
    nt.links.new(dot_nl.outputs["Value"], cel.inputs["Value"])

    dark_rgb = (base_rgb[0] * 0.55, base_rgb[1] * 0.52, base_rgb[2] * 0.62)
    mix_c = nt.nodes.new("ShaderNodeMix"); mix_c.data_type = 'RGBA'
    mix_c.inputs["A"].default_value = (*dark_rgb, 1.0)
    mix_c.inputs["B"].default_value = (*base_rgb, 1.0)
    nt.links.new(cel.outputs["Result"], mix_c.inputs["Factor"])

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(mix_c.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = float(rough)
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.65
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.45
        bsdf.inputs["Coat Roughness"].default_value = 0.14
    fl = 0.24 if st["is_night"] else 0.15
    if "Emission Color" in bsdf.inputs:
        mul_f = nt.nodes.new("ShaderNodeMix"); mul_f.data_type = 'RGBA'; mul_f.blend_type = 'MULTIPLY'
        mul_f.inputs["Factor"].default_value = 1.0
        nt.links.new(mix_c.outputs["Result"], mul_f.inputs["A"])
        mul_f.inputs["B"].default_value = (fl, fl, fl, 1.0)
        nt.links.new(mul_f.outputs["Result"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = 1.0

    # Crisp cartoon Blinn-Phong specular highlight patch!
    add_lv = nt.nodes.new("ShaderNodeVectorMath"); add_lv.operation = 'ADD'
    add_lv.inputs[0].default_value = lvec
    nt.links.new(geom.outputs["Incoming"], add_lv.inputs[1])
    norm_h = nt.nodes.new("ShaderNodeVectorMath"); norm_h.operation = 'NORMALIZE'
    nt.links.new(add_lv.outputs["Vector"], norm_h.inputs[0])
    dot_nh = nt.nodes.new("ShaderNodeVectorMath"); dot_nh.operation = 'DOT_PRODUCT'
    nt.links.new(geom.outputs["Normal"], dot_nh.inputs[0])
    nt.links.new(norm_h.outputs["Vector"], dot_nh.inputs[1])

    sp_mr = nt.nodes.new("ShaderNodeMapRange"); sp_mr.interpolation_type = 'SMOOTHSTEP'
    sp_mr.inputs["From Min"].default_value = 0.86; sp_mr.inputs["From Max"].default_value = 0.93
    sp_mr.inputs["To Min"].default_value = 0.0; sp_mr.inputs["To Max"].default_value = float(spec_strength)
    sp_mr.clamp = True
    nt.links.new(dot_nh.outputs["Value"], sp_mr.inputs["Value"])

    em_sp = nt.nodes.new("ShaderNodeEmission")
    em_sp.inputs["Color"].default_value = (1.0, 0.98, 0.92, 1.0)
    nt.links.new(sp_mr.outputs["Result"], em_sp.inputs["Strength"])

    add_s = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(bsdf.outputs["BSDF"], add_s.inputs[0])
    nt.links.new(em_sp.outputs["Emission"], add_s.inputs[1])
    nt.links.new(add_s.outputs["Shader"], out.inputs["Surface"])
    return m


def add_vehicle_headlights(name: str, parent, left_local=(-0.62, -2.05, 0.62),
                           right_local=(0.62, -2.05, 0.62), energy=2200.0,
                           spot_deg=48.0, color=(1.0, 0.95, 0.82)):
    """Dual real Cycles SpotLight vehicle headlights illuminating night roads & grass verges
    while surrounding fields stay dark (`GUARDRAILS` night reference!)."""
    lights = []
    for side, loc_l in (("L", left_local), ("R", right_local)):
        ld = bpy.data.lights.new(f"{name}_{side}", type='SPOT')
        ld.energy = float(energy)
        ld.color = tuple(color[:3])
        ld.spot_size = math.radians(float(spot_deg))
        ld.spot_blend = 0.42
        ld.shadow_soft_size = 0.12
        obj = bpy.data.objects.new(f"{name}_{side}", ld)
        bpy.context.collection.objects.link(obj)
        obj.parent = parent
        obj.location = Vector(loc_l)
        # Point forward along local -Y with gentle downward road pitch (~12 deg)
        obj.rotation_euler = Euler((math.radians(78.0), 0.0, 0.0), 'XYZ')
        lights.append(obj)
    return lights
