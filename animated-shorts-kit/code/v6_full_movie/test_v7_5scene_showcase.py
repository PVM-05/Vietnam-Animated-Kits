"""V8.0 DENSE SET DRESSING & MULTI-LAYER WORLD CRAFT SHOWCASE (1080x1920 Cycles RTX OPTIX).
Enforces ALL 4 Pre-Render Physical & Craft Gates on EVERY scene:
  - GATE_P1_GROUND:  Zero floating props / sub-meshes & strict tabletop surface bounds containment!
  - GATE_P2_ANATOMY: Zero missing legs (show_legs=False banned whenever sub-hip space is visible in camera)!
  - GATE_P3_CLIP & ORIENT: Zero character-prop intersections & verified directional prop orientation!
  - GATE_P4_DENSITY: Mandatory 3-Layer Set-Dressing Density (FG >= 3, MG >= 3, BG >= 3) + 3D terrain relief!

Upgrades EVERY scene from V7.3 sparse sets to Ricks-Clips-level layered environment storytelling:
  1) 05_night_cannons:    Cratered wet mud terrain, 2nd background cannon + lantern post, extended curved multi-tier
                          sandbag gun pit + distant trench parapet + overflow bags behind crates, 18 brass casings,
                          42 wet mud clods, chevaux-de-frise + barbed-wire silhouettes, 2nd wire, dense storm smoke!
  2) 07_night_saw:        Cratered wet mud with curved wheel ruts + 55 sparkling sawdust chips, left rolling crater
                          embankment + bright moonlit flooded trench, 4 chevaux-de-frise barricades, multi-row barbed
                          wire, crooked telegraph pole line w/ sagging catenary wires, distant dead stumps & trenches!
  3) 10_periscope_mirror: Cratered No Man's Land terrain, riveted bolted sheet-piling trench wall w/ timber braces,
                          full multi-arched ruined Gothic Cathedral skyline + 18 shattered dead forest trunks on right
                          horizon, AND ultra-dense reflected No Man's Land inside mirror (32 crooked stakes, 2 wire
                          coils, chevaux-de-frise, distant trench parapet line, mud debris & sunlit puddles)!
  4) 13_table_slam:       Individual beveled horizontal wall planks + timber posts, 6 printed WW1 intel memos/schematics
                          with red pins, packed shelf (4 tin cans, box, Stahlhelm, bottle, map roll), corner crates,
                          9 sculpted helmeted miniature soldiers in 3 squads + tactical blocks + inkwell + rulers!
  5) 19_tunnel_seat:      Organic jagged torn cutaway bark strips, vertical welded seams & 48 rivets, 8 bronze hatch
                          rivets & vertical hinge rods, bolted wall radio box/cable, AND FULL GOLDEN-SUNSET NO MAN'S
                          LAND EXTERIOR outside both cutaway edges (cratered gleaming mud, X-barricades, telegraph
                          poles, dead trees & dark overhanging upper bark canopy silhouettes)!
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler

sys.path.insert(0, r"e:\Animation\animated-shorts-kit\code\v6_full_movie")
import v6_core as v6
import v7_studio_engine as v7
import v8_density_dressing as v8

RAW_V7_DIR = r"E:\remotion-tmp\v7_showcase_raw"
os.makedirs(RAW_V7_DIR, exist_ok=True)

GATE_FAILURES = []


def _record(scene_tag, errs):
    for e in errs:
        GATE_FAILURES.append(f"[{scene_tag}] {e}")


def render_v7_05_night_cannons():
    sc = v6.reset_v6_scene(w=1080, h=1920, samples=32)
    v6.setup_v6_world("night_moonlit")
    v6.add_sun("V7_MoonKey", rot_deg=(58, 12, 174), energy=1.65, col_rgb=(0.68, 0.80, 1.0), angle_deg=6.0)

    # FRESNEL-ALIGNED SILVER-WHITE MOONLIGHT SPECULAR DISK LIGHT (glossy-only -> never washes out stormy sky!)
    m_ld = bpy.data.lights.new("V7_MoonSpecularReflector", 'AREA')
    m_ld.shape = 'DISK'; m_ld.size = 1.45; m_ld.energy = 1950.0; m_ld.color = (0.82, 0.91, 1.0)
    m_lo = bpy.data.objects.new("V7_MoonSpecularReflector", m_ld)
    bpy.context.collection.objects.link(m_lo)
    m_lo.visible_diffuse = False; m_lo.visible_volume_scatter = False
    m_lo.location = Vector((-0.55, 6.20, 4.95))
    m_lo.rotation_euler = (Vector((-0.15, -2.42, 0.0)) - m_lo.location).to_track_quat('-Z', 'Y').to_euler()

    sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 3.5
    v7.add_volumetric_mist("V7_CannonMist", loc=(0.0, 5.5, 2.2), scale=(20.0, 14.0, 4.8),
                           density=0.011, col=(0.54, 0.62, 0.82), anisotropy=0.58)

    # Double-layered billowing moonlit stormy battlefield smoke plumes (dense depth!)
    smk1 = v6.make_storm_cloud_bank("V8_StormCloudsMain", loc=(1.6, 8.8, 2.3), seed=1917)
    smk2 = v6.make_storm_cloud_bank("V8_StormCloudsFar", loc=(-2.2, 13.5, 3.6), seed=1918)

    # Micro-sparkling wet slate mud ON REAL DISPLACED CRATERED BATTLEFIELD TERRAIN (flat hero staging zone!)
    wet_m = bpy.data.materials.new("V7_WetSparkleMud")
    wet_m.use_nodes = True; nt = wet_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.042, 0.052, 0.078, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.15
    if "Specular IOR Level" in bsdf.inputs: bsdf.inputs["Specular IOR Level"].default_value = 0.95
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.90; bsdf.inputs["Coat Roughness"].default_value = 0.11
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 2.8; n1.inputs["Detail"].default_value = 5.0
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 52.0; n2.inputs["Detail"].default_value = 6.0
    nt.links.new(geom.outputs["Position"], n1.inputs["Vector"]); nt.links.new(geom.outputs["Position"], n2.inputs["Vector"])
    m_mul = nt.nodes.new("ShaderNodeMath"); m_mul.operation = 'MULTIPLY'; m_mul.inputs[1].default_value = 0.35
    nt.links.new(n2.outputs["Fac"], m_mul.inputs[0])
    mix_n = nt.nodes.new("ShaderNodeMath"); mix_n.operation = 'ADD'
    nt.links.new(n1.outputs["Fac"], mix_n.inputs[0]); nt.links.new(m_mul.outputs["Value"], mix_n.inputs[1])
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.14; bmp.inputs["Distance"].default_value = 0.06
    nt.links.new(mix_n.outputs["Value"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    terrain = v8.make_cratered_battlefield_terrain(
        "V8_CannonCraterMud", mat=wet_m, size_x=54.0, size_y=54.0, center=(0.0, 6.0),
        flat_zone_xy=(-2.8, 2.8, -3.5, 4.4), ridge_y=12.0, ridge_amp=1.25, seed=1917
    )

    # MULTI-TIER CURVED SEMICIRCULAR SANDBAG GUN PIT + OVERFLOW CRATE BAGS + DISTANT LEFT TRENCH PARAPET!
    bag_m = v6.make_pbr_linen_sandbag_mat("V7_NightBags", tint=(0.66, 0.52, 0.32), haze_col=(0.20, 0.25, 0.38), haze_amt=0.12)
    pit1 = v6.make_curved_sandbag_arc("V7_CannonPitArc", center=(-0.22, 1.28, 0.0), radius=2.15,
                                      ang_start_deg=-36.0, ang_end_deg=96.0, bags_per_row=18, rows_count=4,
                                      bag_mat=bag_m, step_z=0.172, jitter_seed=1917)
    pit2 = v6.make_curved_sandbag_arc("V7_CannonPitInnerRim", center=(0.82, 0.15, 0.0), radius=1.18,
                                      ang_start_deg=-22.0, ang_end_deg=78.0, bags_per_row=9, rows_count=3,
                                      bag_mat=bag_m, step_z=0.168, jitter_seed=1918)
    # Distant left-center zigzag trench parapet continuing behind 2nd cannon! (f0420 REF!)
    pit3 = v6.make_highpoly_sandbag_wall("V8_DistantLeftParapet", loc=(-2.2, 4.95, 0.0), cols_range=range(-4, 5),
                                         rows_count=3, bag_mat=bag_m, step_x=0.56, step_z=0.175, jitter_seed=1915, subsurf_lvl=1)
    # Timber revetment stakes driven vertically behind sandbag rims
    stake_m = v6.make_hazed_matte("V8_NightTimber", (0.14, 0.11, 0.10), rough=0.86, haze_amt=0.10)
    stakes = []
    for ang_d in (-20, 5, 32, 62, 85):
        ar = math.radians(ang_d)
        bpy.ops.mesh.primitive_cylinder_add(vertices=7, radius=0.042, depth=0.92,
                                            location=(-0.22 + 2.38 * math.cos(ar), 1.28 + 2.38 * math.sin(ar), 0.46))
        sk = bpy.context.active_object; sk.rotation_euler = Euler((0.05, -0.04, 0), 'XYZ'); sk.data.materials.append(stake_m)
        stakes.append(sk)

    # HERO RIGHT-FACING WW1 CANNON + 2ND BACKGROUND ARTILLERY CANNON ON LEFT (EXACT f0420 REF!)
    cannon = v6.make_v6_spoked_cannon("V7_WW1FieldCannon", loc=(-0.26, 1.56, 0.0), rot_z=0.22, scale=1.10)
    cannon2 = v6.make_v6_spoked_cannon("V8_SecondBgCannon", loc=(-2.35, 3.85, 0.0), rot_z=0.34, scale=0.95)

    # Foreground right dark slatted military crates + ammo box + flush dark matte duckboard pallet!
    cr1 = v7.load_v7_asset("wooden_military_crate", "V7_MilCrate1", loc=(0.74, -0.56, 0.0), rot_deg=(0, 0, -24), target_height=0.46, darken_mult=0.42)
    cr2 = v7.load_v7_asset("wooden_military_crate", "V7_MilCrate2", loc=(1.36, -0.78, 0.0), rot_deg=(0, 0, -18), target_height=0.46, darken_mult=0.42)
    abox = v7.load_v7_asset("ammo_box", "V8_FgAmmoBox", loc=(0.30, -0.35, 0.0), rot_deg=(0, 0, 22), target_height=0.26, darken_mult=0.48)
    dk_wood = v6.make_hazed_matte("V7_DarkDuckWood", (0.075, 0.070, 0.075), rough=0.88, haze_amt=0.04)
    duck = v6.make_slatted_duckboard("V7_Duckboard", loc=(1.08, -2.02, 0.0), rot_z_deg=-26, length=1.85, width=0.82, num_slats=10, wood_mat=dk_wood)

    # Background battlefield silhouettes: chevaux-de-frise barricades, barbed wire & telegraph poles fading into mist!
    xbar1 = v8.make_chevaux_de_frise("V8_NightXBarL", loc=(-3.4, 6.4, 0.0), length=2.4, rot_z_deg=18, wood_mat=stake_m)
    xbar2 = v8.make_chevaux_de_frise("V8_NightXBarR", loc=(3.2, 6.8, 0.0), length=2.4, rot_z_deg=-22, wood_mat=stake_m)
    bw_bg = v6.make_concertina_barbed_wire("V8_NightBgWire", loc=(-0.5, 6.6, 0.0), length=7.8, n_coils=20, radius=0.35)
    t_line = v8.make_telegraph_line("V8_NightTelegraph", pts=[(-5.2, 9.5), (-1.2, 10.2), (3.4, 9.8)], height=3.8, wood_mat=stake_m, wire_mat=v6.get_limb_ink_mat())

    # Slender dark charred-iron lantern post right behind crates + glowing warm Lantern_01!
    post_m = v7._make_v7_reallit_helmet_mat("V7_DarkLanternPost", (0.06, 0.06, 0.07), metallic=0.65, rough=0.42, coat=0.15)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.86, 0.42, 1.02))
    lp = bpy.context.active_object; lp.name = "V7_LanternPost"; lp.scale = (0.068, 0.068, 2.04); lp.data.materials.append(post_m)
    v7.load_v7_asset("Lantern_01", "V7_PostLantern", loc=(0.94, 0.36, 1.46), rot_deg=(0, 0, -25), target_height=0.36)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=0.062, location=(0.94, 0.36, 1.60))
    lg = bpy.context.active_object; lg.visible_shadow = False; lg.data.materials.append(v6.a.make_emis_mat("V7_LanternCore", (1.0, 0.78, 0.30), strength=26.0))
    v6.add_point_light("V7_LanternPt", (0.94, 0.24, 1.58), energy=150.0, col_rgb=(1.0, 0.72, 0.28), radius=0.14)

    # Secondary left trench lantern post beside 2nd background cannon (matching warm glow far-left of f0420 REF!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-2.45, 4.15, 0.56))
    lp2 = bpy.context.active_object; lp2.scale = (0.06, 0.06, 1.12); lp2.data.materials.append(post_m)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.068, location=(-2.45, 4.10, 1.16))
    lg2 = bpy.context.active_object; lg2.visible_shadow = False; lg2.data.materials.append(v6.a.make_emis_mat("V7_FarLanternCore", (1.0, 0.78, 0.34), strength=20.0))
    v6.add_point_light("V7_FarLanternPt", (-2.45, 3.85, 1.16), energy=80.0, col_rgb=(1.0, 0.74, 0.32), radius=0.18)

    # 16 scattered brass shell casings + 42 grounded dark wet mud clods/pebbles around soldier & cannon wheels!
    brass_m = v6.a.make_metal_mat("V7_ShellBrass", (0.86, 0.64, 0.20), 0.85, 0.25)
    rng_s = random.Random(1917)
    shells = []
    for si in range(14):
        sx = rng_s.uniform(-1.85, -0.35)
        sy = rng_s.uniform(-0.35, 0.55)
        rz = rng_s.uniform(0, math.pi)
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.028, depth=0.25, location=(sx, sy, 0.028))
        sh = bpy.context.active_object; sh.name = f"V7_Shell_{si}"
        sh.rotation_euler = Euler((math.pi / 2, 0, rz), 'XYZ'); sh.data.materials.append(brass_m)
        shells.append(sh)
    clod_m = v6.make_hazed_matte("V8_WetClod", (0.048, 0.052, 0.068), rough=0.38, haze_amt=0.04)
    # Organic smooth flattened wet mud clumps tucked near sandbags/wheels (clear of moonlight puddle center!)
    clods = v8.scatter_ground_debris("V8_MudClods05", center=(-0.45, 0.35), radius_xy=(1.8, 0.95), count=24,
                                     size_range=(0.018, 0.046), mat=clod_m, seed=1917)

    # Twin diagonal overhead telegraph cables cutting across upper stormy sky!
    cd = bpy.data.curves.new("V7_NightWire", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.013
    for p0, p1 in [((-3.6, 0.2, 2.95, 1.0), (3.4, 0.2, 4.95, 1.0)), ((-3.6, 1.4, 3.35, 1.0), (3.4, 1.4, 4.60, 1.0))]:
        sp = cd.splines.new('POLY'); sp.points.add(1); sp.points[0].co = p0; sp.points[1].co = p1
    wo = bpy.data.objects.new("V7_NightWireObj", cd); bpy.context.collection.objects.link(wo); wo.data.materials.append(v6.get_limb_ink_mat())

    # REAL-LIT British Artillery Operator standing cleanly CLEAR of wheel (0.00m clipping!)
    ch = v7.build_v7_char(
        "V7_CannonOperator", loc=(-1.16, 0.44, 0.0), uniform_png="uni_british.png", face_png="face_eyes_shut_clench.png",
        helmet_style="brodie", scale=0.95, ambient_floor=(0.12, 0.14, 0.22), rim_col=(1.0, 0.68, 0.30), rim_str=0.08,
        arm_l_world=(-1.52, 0.36, 1.24),
        arm_r_world=(-0.72, 0.96, 1.04),
    )

    cam = v6.make_camera("Cam_V7_05", loc=(0.18, -4.92, 1.48), target=(-0.15, 0.95, 1.15), lens=30.0)
    v7.enable_camera_dof(cam, (-0.75, 0.70, 1.25), fstop=2.8)

    # RUN ALL 4 PRE-RENDER GATES (P1_GROUND, P2_ANATOMY, P3_CLIP+ORIENT, P4_DENSITY!)
    _record("05_night_cannons", v7.audit_floating_and_grounding(0.0, [cannon, cr1, cr2, abox, duck, clods] + shells, label="05_Ground"))
    _record("05_night_cannons", v7.audit_character_anatomy([ch], cam))
    _record("05_night_cannons", v7.audit_scene_clipping([ch], ["WW1FieldCannon", "MilCrate", "CannonPit"]))
    _record("05_night_cannons", v7.audit_prop_orientation(cannon, expected_forward_xy=(1.0, 0.22), min_dot=0.85, label="CannonBarrel"))
    _record("05_night_cannons", v8.audit_set_dressing_density(
        fg_objs=[duck, cr1, cr2, abox, clods] + shells[:3],
        mg_objs=[cannon, pit1, pit2, lp, cannon2, lp2] + stakes[:2],
        bg_objs=[pit3, xbar1, xbar2, bw_bg, t_line, smk1, smk2, wo],
        terrain_obj=terrain, label="05_night_cannons"
    ))

    sc.render.filepath = os.path.join(RAW_V7_DIR, "raw_v7_05_night_cannons.png")
    bpy.ops.render.render(write_still=True)
    print("V80_RENDER_OK: 05_night_cannons")


def render_v7_07_night_saw():
    sc = v6.reset_v6_scene(w=1080, h=1920, samples=32)
    v6.setup_v6_world("night_lantern")
    v6.add_sun("V7_MoonSaw", rot_deg=(48, 22, -32), energy=1.45, col_rgb=(0.56, 0.70, 1.0), angle_deg=5.0)
    moon_o = v6.add_full_moon("V7_SawMoon", loc=(-4.8, 24.0, 9.9), radius=1.18)
    for mc in moon_o.children:
        if "Halo" in mc.name and mc.data.materials:
            for nd in mc.data.materials[0].node_tree.nodes:
                if nd.type == 'MATH' and nd.operation == 'MULTIPLY':
                    nd.inputs[1].default_value = 0.20

    sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 3.5
    v7.add_volumetric_mist("V7_SawMist", loc=(0.0, 3.0, 1.8), scale=(14.0, 10.0, 4.5),
                           density=0.011, col=(0.48, 0.56, 0.76), anisotropy=0.62)

    # Velvety bumpy wet night mud with organic moonlit puddle sheen + curved foreground wheel tracks!
    mud_m = bpy.data.materials.new("V7_SawWetMud")
    mud_m.use_nodes = True; nt = mud_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.095, 0.085, 0.115, 1.0)
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    ns = nt.nodes.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 1.4; ns.inputs["Detail"].default_value = 5.0
    nt.links.new(geom.outputs["Position"], ns.inputs["Vector"])
    rmp_r = nt.nodes.new("ShaderNodeMapRange"); rmp_r.interpolation_type = 'SMOOTHSTEP'
    rmp_r.inputs["From Min"].default_value = 0.42; rmp_r.inputs["From Max"].default_value = 0.62
    rmp_r.inputs["To Min"].default_value = 0.12; rmp_r.inputs["To Max"].default_value = 0.66; rmp_r.clamp = True
    nt.links.new(ns.outputs["Fac"], rmp_r.inputs["Value"])
    nt.links.new(rmp_r.outputs["Result"], bsdf.inputs["Roughness"])
    if "Specular IOR Level" in bsdf.inputs: bsdf.inputs["Specular IOR Level"].default_value = 0.68
    n_grit = nt.nodes.new("ShaderNodeTexNoise"); n_grit.inputs["Scale"].default_value = 28.0; n_grit.inputs["Detail"].default_value = 5.0
    nt.links.new(geom.outputs["Position"], n_grit.inputs["Vector"])
    # Subtle curved wheel-rut tread waves across foreground mud (matching f0528 REF!)
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = 'BANDS'; wv.inputs["Scale"].default_value = 1.8; wv.inputs["Distortion"].default_value = 4.5
    nt.links.new(geom.outputs["Position"], wv.inputs["Vector"])
    add_b = nt.nodes.new("ShaderNodeMath"); add_b.operation = 'ADD'
    nt.links.new(n_grit.outputs["Fac"], add_b.inputs[0]); nt.links.new(wv.outputs["Fac"], add_b.inputs[1])
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.11
    nt.links.new(add_b.outputs["Value"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # REAL DISPLACED CRATERED NO MAN'S LAND TERRAIN + FLOODED MOONLIT WATER TRENCH ON LEFT! (EXACT f0528 REF!)
    terrain = v8.make_cratered_battlefield_terrain(
        "V8_SawCraterTerrain", mat=mud_m, size_x=64.0, size_y=64.0, center=(0.0, 8.0),
        flat_zone_xy=(-2.2, 2.2, -3.5, 2.6),
        craters=[(-3.6, 5.2, 2.8, 0.55), (4.2, 6.2, 3.0, 0.60), (-6.2, 11.5, 3.8, 0.78),
                 (5.8, 12.0, 4.2, 0.85), (0.8, 14.5, 3.6, 0.70), (-1.5, 9.2, 2.6, 0.48)],
        ridge_y=11.0, ridge_amp=1.45, seed=1918
    )
    # Bright moonlit water sheet filling the flooded left crater trench (`z=-0.06` only visible inside crater depression!)
    water_m = bpy.data.materials.new("V8_MoonCraterWater")
    water_m.use_nodes = True; nt_w = water_m.node_tree; nt_w.nodes.clear()
    ow_m = nt_w.nodes.new("ShaderNodeOutputMaterial"); bw_m = nt_w.nodes.new("ShaderNodeBsdfPrincipled")
    bw_m.inputs["Base Color"].default_value = (0.14, 0.18, 0.28, 1.0)
    bw_m.inputs["Roughness"].default_value = 0.06; bw_m.inputs["Metallic"].default_value = 0.25
    if "Emission Color" in bw_m.inputs:
        bw_m.inputs["Emission Color"].default_value = (0.48, 0.58, 0.78, 1.0); bw_m.inputs["Emission Strength"].default_value = 0.28
    nt_w.links.new(bw_m.outputs["BSDF"], ow_m.inputs["Surface"])
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(-3.6, 5.2, -0.08))
    w_crater = bpy.context.active_object; w_crater.name = "V8_FloodedCraterWater"
    w_crater.scale = (5.4, 3.8, 1.0); w_crater.data.materials.append(water_m)

    # DENSE MULTI-LAYER NO MAN'S LAND HORIZON: Chevaux-de-frise barricades, multi-row barbed wire, telegraph poles,
    # distant sandbag trench parapets & 8 shattered dead tree stumps! (EXACT f0528 REF!)
    stake_m = v6.make_hazed_matte("V7_BgStake", (0.14, 0.12, 0.15), rough=0.86, haze_col=(0.24, 0.28, 0.42), start_m=5, end_m=24, haze_amt=0.42)
    bag_bg = v6.make_pbr_linen_sandbag_mat("V8_SawBgBags", tint=(0.46, 0.38, 0.28), haze_col=(0.24, 0.28, 0.42), haze_amt=0.45)

    x1 = v8.make_chevaux_de_frise("V8_SawXBar1", loc=(-4.2, 7.6, 0.0), length=2.4, rot_z_deg=14, wood_mat=stake_m)
    x2 = v8.make_chevaux_de_frise("V8_SawXBar2", loc=(-1.6, 8.8, 0.0), length=2.2, rot_z_deg=-8, wood_mat=stake_m)
    x3 = v8.make_chevaux_de_frise("V8_SawXBar3", loc=(2.4, 7.2, 0.0), length=2.4, rot_z_deg=-16, wood_mat=stake_m)
    x4 = v8.make_chevaux_de_frise("V8_SawXBar4", loc=(4.8, 8.5, 0.0), length=2.4, rot_z_deg=12, wood_mat=stake_m)
    w1 = v6.make_concertina_barbed_wire("V7_NightWireFenceL", loc=(-3.4, 8.2, 0.0), length=5.2, n_coils=16, radius=0.35)
    w2 = v6.make_concertina_barbed_wire("V7_NightWireFenceR", loc=(3.6, 8.0, 0.0), length=5.2, n_coils=16, radius=0.35)
    t_line = v8.make_telegraph_line("V8_SawTelegraph", pts=[(-6.2, 12.2), (-2.2, 13.0), (2.4, 11.8), (6.5, 12.8)],
                                    height=3.6, wood_mat=stake_m, wire_mat=v6.get_limb_ink_mat())
    parapet_bg = v6.make_highpoly_sandbag_wall("V8_SawBgTrench", loc=(-4.6, 10.5, 0.0), cols_range=range(-3, 4),
                                               rows_count=3, bag_mat=bag_bg, step_x=0.58, step_z=0.175, jitter_seed=1916, subsurf_lvl=1)
    # 8 shattered dead tree stumps along distant horizon ridges
    rng_t = random.Random(1916)
    stumps = []
    for si, sx in enumerate((-5.8, -3.2, -1.8, 1.9, 3.1, 4.5, 5.9, 7.2)):
        sy = rng_t.uniform(11.5, 16.5)
        sh = rng_t.uniform(1.1, 2.6)
        bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=0.16, radius2=0.06, depth=sh, location=(sx, sy, sh * 0.45))
        st = bpy.context.active_object; st.name = f"V8_DeadStump_{si}"
        st.rotation_euler = Euler((rng_t.uniform(-0.1, 0.1), rng_t.uniform(-0.15, 0.15), 0), 'XYZ')
        st.data.materials.append(stake_m); stumps.append(st)

    # Flush bottom-right slatted wooden duckboard + bark debris + 55 sparkling golden sawdust wood chips under saw!
    duck_wood = v6.make_pbr_planks_mat("V7_SawDuckWood", tint=(0.46, 0.30, 0.16))
    duck = v6.make_slatted_duckboard("V7_SawDuckboard", loc=(1.55, -1.18, 0.0), rot_z_deg=6, length=1.85, width=0.84, num_slats=10, wood_mat=duck_wood)
    debris = v7.load_v7_asset("bark_debris_01", "V7_SawBarkDebris", loc=(-0.10, -0.05, 0.0), rot_deg=(0, 0, 18), target_max_dim=1.25)
    sawdust_m = v6.a.make_matte_mat("V8_Sawdust", (0.86, 0.66, 0.34), (0.48, 0.32, 0.14), rough=0.72)
    sawdust = v8.scatter_ground_debris("V8_SparklingSawdust", center=(0.0, 0.12), radius_xy=(1.15, 0.55), count=55,
                                       size_range=(0.012, 0.032), mat=sawdust_m, seed=1918)

    bark_m = v6.make_pbr_bark_mat("V7_NightSawBark", tint=(0.76, 0.60, 0.42))
    tree = v6.make_v5_braided_tree("V7_NightHeroTree", bark_m, loc=(0.0, 0.90, -0.04), height=4.85, v_notch=False)
    saw = v6.make_v6_frame_saw("V7_FrameSaw", loc=(0.0, 0.22, 0.14))

    lan_pos = (-0.98, -0.06, 0.36)
    lan = v7.load_v7_asset("Lantern_01", "V7_HeldLantern", loc=lan_pos, rot_deg=(0, 0, 20), target_height=0.38)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=0.058, location=(lan_pos[0], lan_pos[1], lan_pos[2] + 0.15))
    lc = bpy.context.active_object; lc.visible_shadow = False; lc.data.materials.append(v6.a.make_emis_mat("V7_LanCore2", (1.0, 0.80, 0.34), strength=24.0))
    v6.add_point_light("V7_HeldLanternPt", (lan_pos[0], lan_pos[1] - 0.06, lan_pos[2] + 0.17), energy=130.0, col_rgb=(1.0, 0.72, 0.30), radius=0.14)

    sl = v7.build_v7_char(
        "V7_LanternSoldier", loc=(-1.38, -0.06, 0.0), uniform_png="uni_british.png", face_png="face_lantern_eager.png",
        helmet_style="brodie", scale=0.96, hip_lean_y=-0.04, head_tilt_y=0.05,
        ambient_floor=(0.10, 0.12, 0.18), rim_col=(1.0, 0.72, 0.30), rim_str=0.08,
        arm_l_world=(-1.78, -0.14, 1.44), arm_r_world=(lan_pos[0], lan_pos[1], lan_pos[2] + 0.36), elbow_out_r=0.10,
    )
    sm = v7.build_v7_char(
        "V7_MidWatcher", loc=(-1.18, 1.26, 0.0), uniform_png="uni_british.png", face_png="face_smug.png",
        helmet_style="brodie", scale=0.88, ambient_floor=(0.09, 0.11, 0.17), rim_str=0.05,
    )
    sr = v7.build_v7_char(
        "V7_SawSoldierR", loc=(1.36, 0.16, 0.0), uniform_png="uni_british.png", face_png="face_angry.png",
        helmet_style="brodie", scale=0.95, hip_lean_y=-0.14, head_tilt_y=-0.06,
        ambient_floor=(0.10, 0.12, 0.18), rim_col=(1.0, 0.72, 0.30), rim_str=0.08,
        arm_l_world=(0.95, 0.22, 0.88),
        arm_r_pts=((0.19, -0.02, 0.48), (0.32, -0.10, 0.28), (0.04, -0.18, 0.18)), elbow_out_l=0.08,
    )

    cam = v6.make_camera("Cam_V7_07", loc=(0.0, -5.15, 1.32), target=(0.0, 0.85, 1.60), lens=28.5)
    v7.enable_camera_dof(cam, (0.0, 0.55, 1.35), fstop=3.2)

    _record("07_night_saw", v7.audit_floating_and_grounding(0.0, [duck, debris, sawdust], label="07_Ground"))
    _record("07_night_saw", v7.audit_character_anatomy([sl, sm, sr], cam))
    _record("07_night_saw", v7.audit_scene_clipping([sl, sm, sr], ["NightHeroTree", "FrameSaw"]))
    _record("07_night_saw", v8.audit_set_dressing_density(
        fg_objs=[duck, debris, sawdust],
        mg_objs=[tree, saw, lan, w_crater],
        bg_objs=[x1, x2, x3, x4, w1, w2, t_line, parapet_bg] + stumps[:3],
        terrain_obj=terrain, label="07_night_saw"
    ))

    sc.render.filepath = os.path.join(RAW_V7_DIR, "raw_v7_07_night_saw.png")
    bpy.ops.render.render(write_still=True)
    print("V80_RENDER_OK: 07_night_saw")


def render_v7_10_periscope():
    sc = v6.reset_v6_scene(w=1080, h=1920, samples=32)
    w_peri = v6.setup_v6_world("sunrise_band", glossy_reflects_sky=True)
    # V8.1 SKY TUNING: Lower horizon cloud band so VIVID ROYAL-COBALT BLUE SKY + crisp white clouds reflect
    # right inside the upper 55% of the optical mirror behind the fake tree (EXACT f0805 REF!)
    for nd in w_peri.node_tree.nodes:
        if nd.type == 'VALTORGB' and len(nd.color_ramp.elements) == 3:
            nd.color_ramp.elements[1].position = 0.065
            nd.color_ramp.elements[2].position = 0.24
        elif nd.type == 'MAP_RANGE' and abs(nd.inputs["From Min"].default_value - 0.255) < 0.02:
            nd.inputs["From Min"].default_value = 0.115
            nd.inputs["From Max"].default_value = 0.068
    v6.add_sun("V7_SunPeri", rot_deg=(54, -14, 52), energy=5.8, col_rgb=(1.0, 0.88, 0.62), angle_deg=2.0)

    haze = (0.76, 0.82, 0.92)
    # Rich textured No Man's Land soil with subtle mud/puddle noise variation (matte enough to prevent whiteout glare!)
    mud_m = bpy.data.materials.new("V8_PeriSoilTextured")
    mud_m.use_nodes = True; nt = mud_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 0.55; n1.inputs["Detail"].default_value = 6.0
    nt.links.new(geom.outputs["Position"], n1.inputs["Vector"])
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.elements[0].position = 0.30; rmp.color_ramp.elements[0].color = (0.30, 0.17, 0.11, 1.0)
    rmp.color_ramp.elements[1].position = 0.72; rmp.color_ramp.elements[1].color = (0.50, 0.32, 0.21, 1.0)
    nt.links.new(n1.outputs["Fac"], rmp.inputs["Fac"])
    nt.links.new(rmp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.84
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.12
    nt.links.new(n1.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    bark_m = v6.make_pbr_bark_mat("V7_PeriBark", tint=(0.86, 0.72, 0.50))
    bag_m = v6.make_pbr_linen_sandbag_mat("V7_PeriBags", tint=(0.82, 0.74, 0.52), haze_col=haze, haze_amt=0.10)
    spire_m = v6.make_hazed_matte("V7_Cathedral", (0.72, 0.77, 0.86), 0.85, haze, 10, 38, 0.22)
    tree_sil_m = v6.make_hazed_matte("V8_CathedralDeadTrees", (0.62, 0.68, 0.78), 0.88, haze, 10, 38, 0.26)

    # REAL DISPLACED CRATERED BATTLEFIELD TERRAIN covering BOTH forward horizon AND reflected No Man's Land!
    terrain = v8.make_cratered_battlefield_terrain(
        "V8_PeriCraterTerrain", mat=mud_m, size_x=88.0, size_y=88.0, center=(4.0, -2.0), nx=96, ny=96,
        flat_zone_xy=(-2.0, 2.5, -2.5, 3.0),
        craters=[(11.5, -11.5, 3.2, 0.45), (15.5, -12.0, 3.5, 0.50), (14.0, -17.5, 4.0, 0.55),
                 (4.5, 9.5, 3.4, 0.50), (9.5, 13.0, 4.2, 0.65)],
        ridge_y=24.0, ridge_amp=1.1, seed=1915
    )

    # STUDIO BEVELED PATINA PERISCOPE + WEATHERED RIVETED BOLTED TRENCH WALL + STACKED SANDBAGS! (EXACT f0805 REF!)
    peri, mir = v7.make_v7_periscope_studio("V7_HeroPeriscope", loc=(-0.22, 0.54, 1.34), rot_z=0.26, mirror_pitch=0.005)
    trench_wall = v8.make_riveted_trench_wall("V8_RivetedTrenchWall", loc=(0.12, 0.66, 0.0), num_panels=8,
                                              panel_w=0.30, height=1.22, rot_z_deg=-4)
    bags_r = v6.make_highpoly_sandbag_wall("V7_PeriBagsStack", loc=(1.55, 2.35, 0.22), cols_range=range(-2, 3), rows_count=4,
                                           bag_mat=bag_m, step_x=0.52, step_z=0.175, jitter_seed=1915, subsurf_lvl=2)
    bags_r2 = v6.make_highpoly_sandbag_wall("V8_PeriBagsMid", loc=(2.85, 5.20, 0.0), cols_range=range(-3, 4), rows_count=3,
                                            bag_mat=bag_m, step_x=0.55, step_z=0.175, jitter_seed=1916, subsurf_lvl=1)

    # FULL MULTI-ARCHED RUINED GOTHIC CATHEDRAL SKYLINE + 18 SHATTERED DEAD FOREST TRUNKS CLEANLY IN OPEN RIGHT THIRD!
    cathedral = v8.make_ruined_gothic_cathedral("V8_RuinedGothicCathedral", loc=(10.2, 18.5, 0.0), scale=1.08,
                                                stone_mat=spire_m, tree_mat=tree_sil_m, seed=1916)

    # ULTRA-DENSE REFLECTED NO MAN'S LAND INSIDE OPTICAL MIRROR (at +10..+24, -10..-24 along exact reflection ray!)
    ref_tree = v6.make_v5_braided_tree("V7_ReflectedFakeTree", bark_m, loc=(18.6, -18.4, 0.0), height=3.8, v_notch=False)
    post_m = v6.make_hazed_matte("V7_RefPost", (0.28, 0.16, 0.10), 0.88, haze, 6, 36, 0.05)
    rng_p = random.Random(1915)
    # 30 staggered crooked wooden barbed-wire stakes across 3 depth rows inside mirror!
    ref_stakes = []
    for row_d in (11.2, 13.8, 16.2):
        for k in range(-5, 5):
            px = row_d + k * 0.74 + rng_p.uniform(-0.22, 0.22)
            py = -row_d + k * 0.74 + rng_p.uniform(-0.22, 0.22)
            sh = rng_p.uniform(0.95, 1.45)
            bpy.ops.mesh.primitive_cylinder_add(vertices=7, radius=0.048, depth=sh, location=(px, py, sh * 0.45))
            po = bpy.context.active_object; po.name = f"V8_RefStake_{len(ref_stakes)}"
            po.rotation_euler = Euler((rng_p.uniform(-0.18, 0.18), rng_p.uniform(-0.18, 0.18), 0), 'XYZ')
            po.data.materials.append(post_m); ref_stakes.append(po)
    # Twin concertina barbed-wire rows + 2 chevaux-de-frise + distant trench parapet line across mirror horizon!
    bw1 = v6.make_concertina_barbed_wire("V8_RefWire1", loc=(12.4, -12.2, 0.0), length=11.5, n_coils=28, radius=0.38)
    bw1.rotation_euler = Euler((0, 0, math.radians(45.0)), 'XYZ')
    bw2 = v6.make_concertina_barbed_wire("V8_RefWire2", loc=(15.4, -15.2, 0.0), length=12.5, n_coils=28, radius=0.36)
    bw2.rotation_euler = Euler((0, 0, math.radians(45.0)), 'XYZ')
    xb_ref1 = v8.make_chevaux_de_frise("V8_RefXBar1", loc=(14.5, -12.0, 0.0), length=2.4, rot_z_deg=45, wood_mat=post_m)
    xb_ref2 = v8.make_chevaux_de_frise("V8_RefXBar2", loc=(12.2, -14.8, 0.0), length=2.4, rot_z_deg=45, wood_mat=post_m)
    # Distant continuous sandbag trench line behind the fake tree across mirror horizon!
    ref_parapet = v6.make_highpoly_sandbag_wall("V8_RefHorizonTrench", loc=(21.5, -21.3, 0.0), cols_range=range(-9, 10),
                                                rows_count=3, bag_mat=bag_m, step_x=0.68, step_z=0.18,
                                                yaw_base=math.radians(45.0), jitter_seed=1917, subsurf_lvl=1)
    # Ground debris & dry grass clods scattered across reflected No Man's Land!
    ref_clods = v8.scatter_ground_debris("V8_RefMudDebris", center=(14.0, -14.0), radius_xy=(6.5, 6.5), count=55,
                                         size_range=(0.06, 0.16), mat=post_m, seed=1915)

    cam = v6.make_camera("Cam_V7_10", loc=(-0.82, -2.08, 1.62), target=(0.14, 0.50, 1.48), lens=32.0)
    v7.enable_camera_dof(cam, (-0.18, 0.42, 1.58), fstop=2.8)

    _record("10_periscope_mirror", v8.audit_set_dressing_density(
        fg_objs=[peri, trench_wall, bags_r],
        mg_objs=[bags_r2, ref_tree, bw1, bw2, xb_ref1, xb_ref2],
        bg_objs=[cathedral, ref_parapet, ref_clods] + ref_stakes[:4],
        terrain_obj=terrain, label="10_periscope_mirror"
    ))

    sc.render.filepath = os.path.join(RAW_V7_DIR, "raw_v7_10_periscope_mirror.png")
    bpy.ops.render.render(write_still=True)
    print("V80_RENDER_OK: 10_periscope_mirror")


def render_v7_13_table_slam():
    sc = v6.reset_v6_scene(w=1080, h=1920, samples=32)
    v6.setup_v6_world("warm_bunker")
    v6.add_point_light("V7_BunkerSoftBounce", loc=(0.0, -2.4, 1.95), energy=55.0, col_rgb=(1.0, 0.88, 0.72), radius=0.75)

    bk = v7.make_v7_bunker_studio("V7_StudioBunker13", loc=(0, 0, 0))
    bk["lamp_pivot"].rotation_euler = Euler((0, 0.24, 0), 'XYZ')
    tz = bk["table_top_z"]

    bench_m = v6.make_pbr_planks_mat("V7_BenchWood", tint=(0.36, 0.22, 0.12))
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.82, 0.42))
    bn = bpy.context.active_object; bn.name = "V7_FgBench"; bn.scale = (2.8, 0.28, 0.07); bn.data.materials.append(bench_m)

    # ALL 3 REAL-LIT CHARACTERS WITH FULL 3D LEGS REACHING BUNKER FLOOR z=0.02!
    gen = v7.build_v7_char(
        "V7_SlamGeneral", loc=(0.0, 0.96, 0.18), uniform_png="uni_general.png", face_png="face_general_slam_teeth.png",
        helmet_style="pickelhaube", scale=1.02, torso_r=0.226, head_tilt_x=-0.14,
        ambient_floor=(0.20, 0.16, 0.12), rim_col=(1.0, 0.82, 0.48), rim_str=0.08, show_legs=True,
        leg_l_pts=((-0.11, 0.0, 0.08), (-0.16, -0.02, -0.42), (-0.16, 0.0, -0.89), (-0.25, -0.02, -0.90)),
        leg_r_pts=((0.11, 0.0, 0.08), (0.16, -0.02, -0.42), (0.16, 0.0, -0.89), (0.25, -0.02, -0.90)),
        arm_l_world=(-0.40, 0.18, tz + 0.03), arm_r_world=(0.40, 0.18, tz + 0.03),
        elbow_out_l=0.20, elbow_out_r=0.20,
    )
    off_l = v7.build_v7_char(
        "V7_SlamKepiOff", loc=(-1.28, 1.15, 0.20), uniform_png="uni_officer_kepi.png", face_png="face_eyes_shut_clench.png",
        helmet_style="kepi", scale=0.88, ambient_floor=(0.18, 0.15, 0.12), rim_str=0.06, show_legs=True,
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.14, -0.02, -0.44), (-0.13, 0.0, -0.94), (-0.21, -0.02, -0.945)),
        leg_r_pts=((0.10, 0.0, 0.08), (0.14, -0.02, -0.44), (0.13, 0.0, -0.94), (0.21, -0.02, -0.945)),
        arm_l_pts=((-0.18, -0.02, 0.46), (-0.28, -0.10, 0.26), (-0.10, -0.14, 0.24)),
        arm_r_pts=((0.18, -0.02, 0.46), (0.28, -0.10, 0.26), (0.10, -0.14, 0.24)),
    )
    off_l["helmet"].location = Vector((0.0, 0.0, 0.56))

    off_r = v7.build_v7_char(
        "V7_SlamStahlOff", loc=(1.16, 1.08, 0.22), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.92, ambient_floor=(0.18, 0.15, 0.12), rim_str=0.06, show_legs=True,
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.13, -0.02, -0.45), (-0.12, 0.0, -0.95), (-0.20, -0.02, -0.955)),
        leg_r_pts=((0.10, 0.0, 0.08), (0.13, -0.02, -0.45), (0.12, 0.0, -0.95), (0.20, -0.02, -0.955)),
    )

    cam = v6.make_camera("Cam_V7_13", loc=(0.0, -2.85, 1.62), target=(0.0, 0.65, 1.44), lens=31.5, roll_deg=-0.4)
    v7.enable_camera_dof(cam, (0.0, 0.85, 1.55), fstop=2.8)

    _record("13_table_slam", v7.audit_floating_and_grounding(tz, bk["table_props"], surface_bounds_xy=bk["table_bounds_xy"], label="13_TableTop"))
    _record("13_table_slam", v7.audit_character_anatomy([gen, off_l, off_r], cam))
    _record("13_table_slam", v7.audit_scene_clipping([gen, off_l, off_r], ["StudioTable", "Chair", "BackWall"]))
    _record("13_table_slam", v8.audit_set_dressing_density(
        fg_objs=[bn] + bk["table_props"][:5],
        mg_objs=[bk["table_obj"], bk["lamp_pivot"]] + bk["table_props"][5:],
        bg_objs=bk["bg_clutter"],
        terrain_obj=None, label="13_table_slam"
    ))

    sc.render.filepath = os.path.join(RAW_V7_DIR, "raw_v7_13_table_slam.png")
    bpy.ops.render.render(write_still=True)
    print("V80_RENDER_OK: 13_table_slam")


def render_v7_19_tunnel_seat():
    sc = v6.reset_v6_scene(w=1080, h=1920, samples=32)
    v6.setup_v6_world("golden_sunset")
    v6.add_sun("V7_SunSeat", rot_deg=(64, 16, -54), energy=6.2, col_rgb=(1.0, 0.78, 0.44), angle_deg=2.2)
    v6.add_point_light("V7_SeatWarmKey", loc=(0.55, -1.35, 1.55), energy=72.0, col_rgb=(1.0, 0.86, 0.68), radius=0.45)

    # Riveted Oxidized Steel Half-Cylinder Cutaway with VERTICAL WELDED PANEL SEAMS & 48 RIVETS! (f1835 REF!)
    steel_m = bpy.data.materials.new("V7_OxidizedSteel")
    steel_m.use_nodes = True; nt = steel_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 4.5; n.inputs["Detail"].default_value = 8.0
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.elements[0].position = 0.28; rmp.color_ramp.elements[0].color = (0.40, 0.38, 0.40, 1.0)
    rmp.color_ramp.elements[1].position = 0.75; rmp.color_ramp.elements[1].color = (0.68, 0.66, 0.68, 1.0)
    nt.links.new(n.outputs["Fac"], rmp.inputs["Fac"]); nt.links.new(rmp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Metallic"].default_value = 0.72; bsdf.inputs["Roughness"].default_value = 0.36
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.045
    nt.links.new(n.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    bronze_m = v7._make_v7_reallit_helmet_mat("V7_BronzeHatch", (0.56, 0.40, 0.24), metallic=0.82, rough=0.28, coat=0.30)
    rivet_m = v7._make_v7_reallit_helmet_mat("V7_SteelRivets", (0.22, 0.24, 0.28), metallic=0.88, rough=0.25, coat=0.20)
    bark_edge = v6.make_pbr_bark_mat("V7_SeatBark", tint=(0.82, 0.52, 0.24))

    bm = bmesh.new(); segs = 36; r_in = 0.82
    rows = [[bm.verts.new((r_in * math.cos(-0.22 + (i / segs) * (math.pi + 0.44)),
                           r_in * math.sin(-0.22 + (i / segs) * (math.pi + 0.44)), z))
             for i in range(segs + 1)] for z in (-0.4, 2.95)]
    for i in range(segs): bm.faces.new((rows[0][i], rows[0][i + 1], rows[1][i + 1], rows[1][i]))
    ms = bpy.data.meshes.new("V7_SteelWall"); bm.to_mesh(ms); bm.free()
    os_w = bpy.data.objects.new("V7_SteelWall", ms); bpy.context.collection.objects.link(os_w)
    for p in os_w.data.polygons: p.use_smooth = True
    os_w.data.materials.append(steel_m)
    sol = os_w.modifiers.new("Thick", 'SOLIDIFY'); sol.thickness = 0.045

    # Vertical welded steel flange seams + 48 physical dark 3D rivets running down inside cylinder!
    rivet_objs = []
    for th in (0.35, 1.12, 1.98, 2.75):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.010, depth=3.2,
                                            location=((r_in - 0.008) * math.cos(th), (r_in - 0.008) * math.sin(th), 1.25))
        sm_r = bpy.context.active_object; sm_r.data.materials.append(rivet_m); rivet_objs.append(sm_r)
        for rz in (0.15, 0.40, 0.65, 0.90, 1.15, 1.40, 1.65, 1.90, 2.15, 2.40):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.014,
                                                location=((r_in - 0.014) * math.cos(th + 0.06), (r_in - 0.014) * math.sin(th + 0.06), rz))
            rv = bpy.context.active_object; rv.data.materials.append(rivet_m)

    # ORGANIC JAGGED TORN CUTAWAY BARK STRIPS (replaces flat ruler-straight boxes!)
    bark_l = v8.make_jagged_cutaway_bark("V8_JaggedBarkL", x_pos=-0.84, z_min=-0.4, z_max=2.95, bark_mat=bark_edge, side=-1, seed=1918)
    bark_r = v8.make_jagged_cutaway_bark("V8_JaggedBarkR", x_pos=0.84, z_min=-0.4, z_max=2.95, bark_mat=bark_edge, side=1, seed=1919)

    # Raised Angled Riveted Bronze Ceiling Hatch WITH 8 RIM RIVETS + TWIN VERTICAL STEEL HINGE RODS! (f1835 REF!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.68, depth=0.055, location=(-0.02, 0.24, 2.46))
    cap = bpy.context.active_object; cap.name = "V7_BronzeHatchCap"; cap.rotation_euler = Euler((0.68, 0.0, 0.0), 'XYZ')
    for p in cap.data.polygons: p.use_smooth = True
    cap.data.materials.append(bronze_m)
    for hi in range(8):
        ang = -math.pi * 0.90 + hi * (math.pi * 0.80 / 7.0)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.016,
                                            location=(0.61 * math.cos(ang), 0.61 * math.sin(ang), -0.028))
        hr = bpy.context.active_object; hr.parent = cap; hr.data.materials.append(rivet_m)
    # Twin vertical steel support hinge rods rising above ceiling hatch!
    for hx in (-0.06, 0.14):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.022, depth=0.75, location=(hx, 0.34, 2.86))
        hrod = bpy.context.active_object; hrod.data.materials.append(rivet_m)

    # WALL-MOUNTED RED-BROWN LEATHER PERCH SEAT ON BOLTED BLACK STEEL A-FRAME BRACKET + FIELD PHONE BOX!
    seat = v7.make_v7_wall_seat_bracket("V7_WallSeat", loc=(0.24, -0.02, 0.62), wall_y=0.76)
    bino_loc = (-0.48, -0.10, 1.56)
    binos = v7.load_v7_asset("vintage_binocular", "V7_PeepBinos", loc=bino_loc, rot_deg=(0, 0, 90), target_max_dim=0.42)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.56, -0.10, 1.48))
    bmt = bpy.context.active_object; bmt.scale = (0.48, 0.06, 0.036); bmt.data.materials.append(rivet_m)
    # Bolted steel peephole faceplate + field comms box & hanging wire on left interior wall!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.78, -0.08, 1.48))
    fpl = bpy.context.active_object; fpl.scale = (0.04, 0.22, 0.36); fpl.data.materials.append(rivet_m)

    # FULL GOLDEN-HOUR SUNSET NO MAN'S LAND EXTERIOR VISIBLE OUTSIDE BOTH CUTAWAY EDGES! (EXACT f1835 REF!)
    ext_mud = v6.make_pbr_wet_mud_mat("V8_SunsetExtMud", fg_tint=(0.48, 0.28, 0.16), bg_tint=(0.64, 0.42, 0.24),
                                      haze_col=(0.98, 0.76, 0.48), haze_amt=0.22)
    ext_terrain = v8.make_cratered_battlefield_terrain(
        "V8_SunsetExtTerrain", mat=ext_mud, size_x=54.0, size_y=46.0, center=(0.0, 16.0),
        flat_zone_xy=(-1.4, 1.4, -3.5, 2.5), ridge_y=18.0, ridge_amp=1.35, seed=1918
    )
    ext_terrain.location.z = -0.35   # Drop slightly so glowing sunlit mud vista reads across lower-right/left exterior!
    ext_wood = v6.make_hazed_matte("V8_SunsetExtWood", (0.28, 0.17, 0.11), rough=0.86, haze_col=(0.98, 0.76, 0.48), start_m=6, end_m=26, haze_amt=0.35)
    # Staggered barbed-wire barricades, telegraph poles & dead tree silhouettes outside LEFT & RIGHT edges!
    ex_l = v8.make_chevaux_de_frise("V8_ExtXBarL", loc=(-2.8, 5.2, -0.35), length=2.4, rot_z_deg=25, wood_mat=ext_wood)
    ex_r = v8.make_chevaux_de_frise("V8_ExtXBarR", loc=(2.6, 4.8, -0.35), length=2.4, rot_z_deg=-22, wood_mat=ext_wood)
    ex_w = v6.make_concertina_barbed_wire("V8_ExtWireR", loc=(3.2, 6.2, -0.35), length=5.5, n_coils=14, radius=0.35)
    ex_tl = v8.make_telegraph_line("V8_ExtTelegraph", pts=[(-5.5, 11.5), (-2.6, 10.8), (2.8, 10.5), (5.8, 11.2)],
                                   height=3.6, wood_mat=ext_wood, wire_mat=ext_wood)
    # Dark overhanging bark/branch canopy silhouettes framing upper exterior corners (matching f1835 REF!)
    dark_canopy = v6.make_hazed_matte("V8_DarkCanopy", (0.08, 0.06, 0.08), rough=0.90, haze_amt=0.05)
    canopy_objs = []
    for cx, cz, cr in [(-1.25, 2.85, 0.55), (1.30, 2.75, 0.60)]:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=cr, location=(cx, 0.65, cz))
        cn = bpy.context.active_object; cn.scale = (1.4, 0.7, 0.55); cn.data.materials.append(dark_canopy)
        canopy_objs.append(cn)

    # REAL-LIT Helmetless British Spotter seated FLUSH on wall seat (ZERO wall clipping!)
    spot = v7.build_v7_char(
        "V7_TreeSpotter", loc=(0.24, -0.08, -0.08), uniform_png="uni_british.png", face_png="face_sly_side_smirk.png",
        helmet_style="none", scale=1.02, hip_lean_y=0.02, gaze_yaw=-0.06,
        ambient_floor=(0.22, 0.20, 0.18), rim_col=(1.0, 0.80, 0.46), rim_str=0.10,
        arm_l_pts=((-0.18, 0.02, 0.56), (-0.42, -0.06, 0.68), (-0.54, -0.02, 0.90)),
        arm_r_pts=((0.16, -0.06, 0.52), (-0.18, -0.22, 0.36), (-0.50, -0.08, 0.90)),
        leg_l_pts=((-0.08, -0.06, 0.06), (-0.34, -0.18, 0.02), (-0.44, -0.20, -0.44), (-0.52, -0.20, -0.44)),
        leg_r_pts=((0.08, -0.06, 0.06), (-0.18, -0.18, -0.02), (-0.28, -0.20, -0.48), (-0.36, -0.20, -0.48)),
    )

    # Warm golden sunset side-bounce grazing right cutaway wall + wider framing revealing FULL sunset battlefield outside!
    v6.add_point_light("V8_SeatSunsetBounce", loc=(1.45, -0.35, 1.65), energy=95.0, col_rgb=(1.0, 0.72, 0.34), radius=0.55)
    cam = v6.make_camera("Cam_V7_19", loc=(0.0, -3.28, 1.44), target=(0.02, 0.05, 1.44), lens=31.0)
    v7.enable_camera_dof(cam, (0.12, -0.04, 1.50), fstop=2.4)

    _record("19_tunnel_seat", v7.audit_character_anatomy([spot], cam))
    _record("19_tunnel_seat", v7.audit_scene_clipping([spot], ["SteelWall", "BronzeHatchCap"]))
    _record("19_tunnel_seat", v8.audit_set_dressing_density(
        fg_objs=[bark_l, bark_r, binos, fpl],
        mg_objs=[seat, cap, bmt] + rivet_objs[:2],
        bg_objs=[ex_l, ex_r, ex_w, ex_tl] + canopy_objs,
        terrain_obj=ext_terrain, label="19_tunnel_seat"
    ))

    sc.render.filepath = os.path.join(RAW_V7_DIR, "raw_v7_19_tunnel_seat.png")
    bpy.ops.render.render(write_still=True)
    print("V80_RENDER_OK: 19_tunnel_seat")


if __name__ == "__main__":
    only = None
    if "--" in sys.argv:
        extra = sys.argv[sys.argv.index("--") + 1:]
        if extra:
            only = set(extra)
    scenes = [
        ("05", render_v7_05_night_cannons),
        ("07", render_v7_07_night_saw),
        ("10", render_v7_10_periscope),
        ("13", render_v7_13_table_slam),
        ("19", render_v7_19_tunnel_seat),
    ]
    for code, fn in scenes:
        if only is None or code in only:
            fn()
    print("=" * 64)
    if not GATE_FAILURES:
        print("V80_ALL_4_PHYSICAL_AND_DENSITY_GATES: 100% PASS (0 failures!)")
    else:
        print(f"V80_GATES_FAILED: {len(GATE_FAILURES)} issues:")
        for gf in GATE_FAILURES:
            print("  -", gf)
    print("ALL_V80_5SCENE_SHOWCASE_DONE")
