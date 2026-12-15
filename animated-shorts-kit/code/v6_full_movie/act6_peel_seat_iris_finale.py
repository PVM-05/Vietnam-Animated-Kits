"""ACT 6 V8.4 STUDIO CINEMA (f1495-f1999, 49.8s-66.7s):
- Sub-Scene 6A (f1495-f1739): 4-Panel Armored Bark Peel exposing V8.4 Riveted Steel Core + Peep-Slit over Cratered Sunset Mud Battlefield! (f1550 REF!)
- Sub-Scene 6B (f1740-f1858): Full V8.1 Verified Cramped Hollow Steel Seat (48 rivets + jagged torn bark + bolted A-frame wall seat + CC0 binos + sunset exterior + 4 crisp non-lip-sync expressions!) (f1835 REF!)
- Sub-Scene 6C (f1859-f1999): Golden-Hour Cannon Haul -> Furious Real-Lit Pickelhaube General Finale + 4 Ear Steam Clouds + Distant Tree Star Glint! (f1985 REF!)
Keyframes audited at 1080p: 18_peel_armor (f1550), 19_tunnel_seat (f1835), 20_sunset_finale (f1985).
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
import v8_smart_director as sd


def build_act6a_peel_armor(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 4-Panel Bark Peel-Open exposing Riveted Armored Steel Tube over Cratered Golden-Sunset Battlefield! (f1550 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 1495; sc.frame_end = 1739

    v6.setup_v6_world("golden_sunset")
    v6.add_sun("V84_SunPeel", rot_deg=(64, 14, -56), energy=6.8, col_rgb=(1.0, 0.78, 0.42), angle_deg=1.8)

    haze = (0.94, 0.84, 0.70)
    bark_mat = v6.make_pbr_bark_mat("V84_PeelBark", tint=(0.82, 0.64, 0.40))
    mud_mat = v6.make_pbr_wet_mud_mat("V84_PeelMud", fg_tint=(0.28, 0.16, 0.11), bg_tint=(0.38, 0.28, 0.20), haze_col=haze, haze_amt=0.38)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V84_PeelFgBags", tint=(0.68, 0.56, 0.42), haze_col=haze, haze_amt=0.14)
    dark_w = v6.make_hazed_matte("V84_PeelWood", (0.26, 0.16, 0.10), 0.88, haze, 10, 48, 0.36)

    fg_list, mg_list, bg_list = [], [], []

    # Real cratered golden-sunset wet battlefield + organic flooded mirror crater puddle! (f1550 REF!)
    terrain = v8.make_cratered_battlefield_terrain(
        "V84_PeelCraterMud", mat=mud_mat, size_x=64.0, size_y=56.0, center=(0.0, 12.0), nx=96, ny=84,
        flat_zone_xy=(-1.8, 1.8, -0.5, 2.2),
        craters=[(0.6, -1.2, 2.4, 0.34), (-3.8, 6.2, 3.2, 0.58), (4.5, 7.5, 3.6, 0.65),
                 (-5.5, 13.5, 4.2, 0.80), (5.8, 15.0, 4.4, 0.85)],
        ridge_y=18.0, ridge_amp=1.45, seed=1918
    )
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.5, -0.8, -0.08))
    wp = bpy.context.active_object; wp.scale = (14.0, 10.0, 1.0); wp.data.materials.append(v6.a.make_water_mat())
    fg_list.append(wp)

    # Foreground sandbag mound lower-left + mud clods + bark debris! (f1550 REF!)
    fg_list.append(v6.make_highpoly_sandbag_wall("V84_PeelFgBags", loc=(-1.05, -2.15, -0.04), cols_range=range(-2, 2), rows_count=2,
                                                 bag_mat=bag_mat, step_x=0.52, step_z=0.18, yaw_base=-0.38, jitter_seed=1918, subsurf_lvl=2))
    fg_list.append(v8.scatter_ground_debris("V84_PeelClods", center=(0.0, -1.2), radius_xy=(2.2, 1.4),
                                            count=24, base_z=0.0, mat=dark_w, size_range=(0.03, 0.08), seed=1918))

    # Midground/Background dense battlefield: barbed wire, chevaux-de-frise, telegraph line & distant European barn!
    mg_list.append(v6.make_concertina_barbed_wire("V84_PeelWire", loc=(0.0, 7.5, 0.02), length=12.0, n_coils=24, radius=0.35))
    mg_list.append(v8.make_chevaux_de_frise("V84_PeelX1", loc=(-3.8, 8.8, 0.02), length=2.4, rot_z_deg=15, wood_mat=dark_w))
    mg_list.append(v8.make_chevaux_de_frise("V84_PeelX2", loc=(4.0, 9.2, 0.02), length=2.4, rot_z_deg=-12, wood_mat=dark_w))
    bg_list.append(v8.make_telegraph_line("V84_PeelTele", pts=[(-10, 15.5), (-3.5, 16.2), (3.5, 15.8), (10.5, 15.0)],
                                          height=3.6, wood_mat=dark_w, wire_mat=v6.get_limb_ink_mat()))
    bg_list.append(v6.make_european_timber_barn("V84_PeelBarn", loc=(7.5, 22.0, 0.2), haze_col=haze,
                                                wall_mat=v6.make_hazed_matte("V84_PBW", (0.58, 0.42, 0.30), 0.90, haze, 14, 54, 0.40),
                                                roof_mat=v6.make_hazed_matte("V84_PBR", (0.72, 0.26, 0.16), 0.82, haze, 14, 54, 0.40),
                                                wood_mat=dark_w))
    bg_list.append(v8.make_ruined_gothic_cathedral("V84_PeelCathedral", loc=(-9.5, 26.0, 0.2), scale=0.82,
                                                   stone_mat=v6.make_hazed_matte("V84_PCS", (0.64, 0.54, 0.48), 0.88, haze, 14, 54, 0.42),
                                                   tree_mat=dark_w))

    # V8.4 HERO 4-PANEL PEELING ARMOR TREE (36 steel rivets + seam bands + peep-slit + bolted base!)
    pt = v6.make_v6_peel_armor_tree("V84_HeroPeelTree", bark_mat=bark_mat, loc=(0.0, 0.8, 0.0), height=4.70)
    cap = pt["cap"]; cap_z0 = cap.location.z
    v6.key_loc(cap, 1515, (0, 0, cap_z0))
    v6.key_loc(cap, 1545, (0, 0, cap_z0 + 1.32))
    v6.key_loc(cap, 1605, (0, 0, cap_z0 + 1.32))
    v6.key_loc(cap, 1638, (0, 0, cap_z0))

    for po, ang_mid in pt["panels"]:
        dx, dy = 0.72 * math.cos(ang_mid), 0.72 * math.sin(ang_mid)
        v6.key_loc(po, 1515, (0, 0, 0)); v6.key_loc(po, 1545, (dx, dy, 0))
        v6.key_loc(po, 1605, (dx, dy, 0)); v6.key_loc(po, 1638, (0, 0, 0))

    smart_cam = sd.SmartRicksCamera("Cam_Act6A", f_start=1495, f_end=1739)
    smart_cam.add_segment(1495, 1550, (-0.10, -4.40, 1.85), (-0.15, -5.85, 2.05), (0.0, 0.8, 2.15), (0.0, 0.8, 2.65), 32.0, 28.5, curve="smootherstep")
    smart_cam.add_segment(1550, 1640, (-0.15, -5.85, 2.05), (0.0, -6.10, 1.65),   (0.0, 0.8, 2.65), (0.0, 0.8, 1.75), 28.5, 29.0, curve="ease_in_out")
    smart_cam.add_segment(1640, 1739, (0.0, -6.10, 1.65),   (0.15, -5.20, 1.15),  (0.0, 0.8, 1.75), (0.0, 0.8, 1.05), 29.0, 31.0, curve="linear", creep_hold=True)
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.0, 0.80, 2.25)), fstop=3.2)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act6A_PeelArmor")
    return sc


def build_act6b_inside_seat(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.1/V8.4 Verified Cramped Hollow Steel Tree Seat: 48 Rivets + Jagged Torn Bark + Bolted Wall Seat + Sunset Exterior! (f1835 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 1740; sc.frame_end = 1858

    v6.setup_v6_world("golden_sunset")
    v6.add_sun("V84_SunSeat", rot_deg=(64, 16, -54), energy=6.2, col_rgb=(1.0, 0.78, 0.44), angle_deg=2.2)
    v6.add_point_light("V84_SeatWarmKey", loc=(0.55, -1.35, 1.55), energy=72.0, col_rgb=(1.0, 0.86, 0.68), radius=0.45)
    v6.add_point_light("V84_SeatSunsetBounce", loc=(1.45, -0.35, 1.65), energy=95.0, col_rgb=(1.0, 0.72, 0.34), radius=0.55)

    # Riveted Oxidized Steel Half-Cylinder Cutaway with VERTICAL WELDED PANEL SEAMS & 48 RIVETS! (V8.1 Verified!)
    steel_m = bpy.data.materials.new("V84_OxidizedSteel")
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

    bronze_m = v7._make_v7_reallit_helmet_mat("V84_BronzeHatch", (0.56, 0.40, 0.24), metallic=0.82, rough=0.28, coat=0.30)
    rivet_m = v7._make_v7_reallit_helmet_mat("V84_SteelRivets", (0.22, 0.24, 0.28), metallic=0.88, rough=0.25, coat=0.20)
    bark_edge = v6.make_pbr_bark_mat("V84_SeatBark", tint=(0.82, 0.52, 0.24))

    bm = bmesh.new(); segs = 36; r_in = 0.82
    rows = [[bm.verts.new((r_in * math.cos(-0.22 + (i / segs) * (math.pi + 0.44)),
                           r_in * math.sin(-0.22 + (i / segs) * (math.pi + 0.44)), z))
             for i in range(segs + 1)] for z in (-0.4, 2.95)]
    for i in range(segs): bm.faces.new((rows[0][i], rows[0][i + 1], rows[1][i + 1], rows[1][i]))
    ms = bpy.data.meshes.new("V84_SteelWall"); bm.to_mesh(ms); bm.free()
    os_w = bpy.data.objects.new("V84_SteelWall", ms); bpy.context.collection.objects.link(os_w)
    for p in os_w.data.polygons: p.use_smooth = True
    os_w.data.materials.append(steel_m)
    sol = os_w.modifiers.new("Thick", 'SOLIDIFY'); sol.thickness = 0.045

    for th in (0.35, 1.12, 1.98, 2.75):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.010, depth=3.2,
                                            location=((r_in - 0.008) * math.cos(th), (r_in - 0.008) * math.sin(th), 1.25))
        bpy.context.active_object.data.materials.append(rivet_m)
        for rz in (0.15, 0.40, 0.65, 0.90, 1.15, 1.40, 1.65, 1.90, 2.15, 2.40):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.014,
                                                location=((r_in - 0.014) * math.cos(th + 0.06), (r_in - 0.014) * math.sin(th + 0.06), rz))
            bpy.context.active_object.data.materials.append(rivet_m)

    bark_l = v8.make_jagged_cutaway_bark("V84_JaggedBarkL", x_pos=-0.84, z_min=-0.4, z_max=2.95, bark_mat=bark_edge, side=-1, seed=1918)
    bark_r = v8.make_jagged_cutaway_bark("V84_JaggedBarkR", x_pos=0.84, z_min=-0.4, z_max=2.95, bark_mat=bark_edge, side=1, seed=1919)

    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.68, depth=0.055, location=(-0.02, 0.24, 2.46))
    cap = bpy.context.active_object; cap.name = "V84_BronzeHatchCap"; cap.rotation_euler = Euler((0.68, 0.0, 0.0), 'XYZ')
    for p in cap.data.polygons: p.use_smooth = True
    cap.data.materials.append(bronze_m)
    for hi in range(8):
        ang = -math.pi * 0.90 + hi * (math.pi * 0.80 / 7.0)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.016,
                                            location=(0.61 * math.cos(ang), 0.61 * math.sin(ang), -0.028))
        hr = bpy.context.active_object; hr.parent = cap; hr.data.materials.append(rivet_m)
    for hx in (-0.06, 0.14):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.022, depth=0.75, location=(hx, 0.34, 2.86))
        bpy.context.active_object.data.materials.append(rivet_m)

    seat = v7.make_v7_wall_seat_bracket("V84_WallSeat", loc=(0.24, -0.02, 0.62), wall_y=0.76)
    binos = v7.load_v7_asset("vintage_binocular", "V84_PeepBinos", loc=(-0.48, -0.10, 1.56), rot_deg=(0, 0, 90), target_max_dim=0.42)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.56, -0.10, 1.48))
    bmt = bpy.context.active_object; bmt.scale = (0.48, 0.06, 0.036); bmt.data.materials.append(rivet_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.78, -0.08, 1.48))
    fpl = bpy.context.active_object; fpl.scale = (0.04, 0.22, 0.36); fpl.data.materials.append(rivet_m)

    # Full golden-hour sunset exterior visible outside both cutaway edges!
    ext_mud = v6.make_pbr_wet_mud_mat("V84_SunsetExtMud", fg_tint=(0.48, 0.28, 0.16), bg_tint=(0.64, 0.42, 0.24),
                                      haze_col=(0.98, 0.76, 0.48), haze_amt=0.22)
    ext_terrain = v8.make_cratered_battlefield_terrain(
        "V84_SunsetExtTerrain", mat=ext_mud, size_x=54.0, size_y=46.0, center=(0.0, 16.0),
        flat_zone_xy=(-1.4, 1.4, -3.5, 2.5), ridge_y=18.0, ridge_amp=1.35, seed=1918
    )
    ext_terrain.location.z = -0.35
    ext_wood = v6.make_hazed_matte("V84_SunsetExtWood", (0.28, 0.17, 0.11), rough=0.86, haze_col=(0.98, 0.76, 0.48), start_m=6, end_m=26, haze_amt=0.35)
    ex_l = v8.make_chevaux_de_frise("V84_ExtXBarL", loc=(-2.8, 5.2, -0.35), length=2.4, rot_z_deg=25, wood_mat=ext_wood)
    ex_r = v8.make_chevaux_de_frise("V84_ExtXBarR", loc=(2.6, 4.8, -0.35), length=2.4, rot_z_deg=-22, wood_mat=ext_wood)
    ex_w = v6.make_concertina_barbed_wire("V84_ExtWireR", loc=(3.2, 6.2, -0.35), length=5.5, n_coils=14, radius=0.35)
    ex_tl = v8.make_telegraph_line("V84_ExtTelegraph", pts=[(-5.5, 11.5), (-2.6, 10.8), (2.8, 10.5), (5.8, 11.2)],
                                   height=3.6, wood_mat=ext_wood, wire_mat=ext_wood)
    dark_canopy = v6.make_hazed_matte("V84_DarkCanopy", (0.08, 0.06, 0.08), rough=0.90, haze_amt=0.05)
    for cx, cz, cr in [(-1.25, 2.85, 0.55), (1.30, 2.75, 0.60)]:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=cr, location=(cx, 0.65, cz))
        cn = bpy.context.active_object; cn.scale = (1.4, 0.7, 0.55); cn.data.materials.append(dark_canopy)

    # Real-Lit Helmetless British Spotter seated FLUSH on wall seat — 4 crisp non-lip-sync micro-expressions!
    spot = v7.build_v7_char(
        "V84_TreeSpotter", loc=(0.24, -0.08, -0.08), uniform_png="uni_british.png", face_png="face_sly_side_smirk.png",
        helmet_style="none", scale=1.02, hip_lean_y=0.02, gaze_yaw=-0.06,
        ambient_floor=(0.22, 0.20, 0.18), rim_col=(1.0, 0.80, 0.46), rim_str=0.10,
        arm_l_pts=((-0.18, 0.02, 0.56), (-0.42, -0.06, 0.68), (-0.54, -0.02, 0.90)),
        arm_r_pts=((0.16, -0.06, 0.52), (-0.18, -0.22, 0.36), (-0.50, -0.08, 0.90)),
        leg_l_pts=((-0.08, -0.06, 0.06), (-0.34, -0.18, 0.02), (-0.44, -0.20, -0.44), (-0.52, -0.20, -0.44)),
        leg_r_pts=((0.08, -0.06, 0.06), (-0.18, -0.18, -0.02), (-0.28, -0.20, -0.48), (-0.36, -0.20, -0.48)),
        extra_faces=["face_eyes_shut_tense.png", "face_angry.png", "face_tired_sigh.png"],
    )
    v6.key_face_schedule(spot, [
        (1740, "face_eyes_shut_tense.png"),
        (1768, "face_angry.png"),
        (1796, "face_tired_sigh.png"),
        (1820, "face_sly_side_smirk.png"),
    ])

    smart_cam = sd.SmartRicksCamera("Cam_Act6B", f_start=1740, f_end=1858)
    smart_cam.add_segment(1740, 1835, (0.04, -3.75, 1.38), (0.0, -3.28, 1.44), (0.0, 0.05, 1.38), (0.02, 0.05, 1.44), 30.0, 31.0, curve="ease_in_out")
    smart_cam.add_segment(1835, 1858, (0.0, -3.28, 1.44),  (-0.24, -2.18, 1.50),(0.02, 0.05, 1.44), (-0.38, 0.0, 1.50), 31.0, 39.0, curve="smootherstep")
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.12, -0.04, 1.50)), fstop=2.4)
    cam = smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v7.audit_character_anatomy([spot], cam)
    v8.audit_set_dressing_density([bark_l, bark_r, fpl, bmt], [seat, binos, cap, os_w], [ex_l, ex_r, ex_w, ex_tl], terrain_obj=ext_terrain, label="Act6B_TunnelSeat")
    return sc


def build_act6c_finale(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 Sunset Cannon Haul -> Real-Lit Furious Pickelhaube General Finale + 4 Ear Steam Clouds + Distant Tree Star Glint! (f1985 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 1859; sc.frame_end = 1999

    v6.setup_v6_world("golden_sunset")
    v6.add_sun("V84_SunSunset", rot_deg=(66, 16, -54), energy=6.8, col_rgb=(1.0, 0.76, 0.40), angle_deg=1.8)

    haze_sun = (0.94, 0.82, 0.68)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V84_SunsetLinen", tint=(0.56, 0.46, 0.34), haze_col=haze_sun, haze_amt=0.18)
    far_bag_mat = v6.make_pbr_linen_sandbag_mat("V84_FarSunsetLinen", tint=(0.74, 0.64, 0.46), haze_col=haze_sun, haze_amt=0.45)
    mud_mat = v6.make_pbr_wet_mud_mat("V84_FinaleMud", fg_tint=(0.30, 0.135, 0.075), bg_tint=(0.24, 0.14, 0.08),
                                      haze_col=haze_sun, haze_amt=0.42, scale=0.35)
    water_mat = v6.a.make_water_mat()
    dugout_mat = v6.make_hazed_matte("V84_DugoutOrange", (0.86, 0.34, 0.08), 0.72, haze_sun, 10, 48, 0.25)
    dark_wood = v6.make_hazed_matte("V84_SunsetWood", (0.28, 0.18, 0.10), 0.88, haze_sun, 10, 48, 0.38)
    barn_wall = v6.make_hazed_matte("V84_BarnWall", (0.58, 0.42, 0.30), 0.90, haze_sun, 16, 58, 0.42)
    barn_roof = v6.make_hazed_matte("V84_BarnRoof", (0.72, 0.26, 0.16), 0.82, haze_sun, 16, 58, 0.42)
    bark_mat = v6.make_pbr_bark_mat("V84_FinaleBark", tint=(0.76, 0.56, 0.34), haze_col=haze_sun, haze_amt=0.32)

    fg_list, mg_list, bg_list = [], [], []

    terrain = v8.make_cratered_battlefield_terrain(
        "V84_FinaleCraterMud", mat=mud_mat, size_x=54.0, size_y=40.0, center=(0.0, 9.0), nx=84, ny=72,
        flat_zone_xy=(-7.0, 3.0, -3.5, 2.6),
        craters=[(-2.2, 7.5, 3.2, 0.55), (4.5, 8.2, 3.4, 0.62), (-5.5, 12.5, 4.0, 0.78)],
        ridge_y=16.0, ridge_amp=1.35, seed=1918
    )
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(-2.1, 7.6, -0.06))
    pud = bpy.context.active_object; pud.scale = (3.8, 2.6, 1.0); pud.data.materials.append(water_mat)
    mg_list.append(pud)

    fg_list.append(v6.make_highpoly_sandbag_wall("V84_CurbBags", loc=(0.0, 0.96, 0.0), cols_range=range(-7, 8), rows_count=2,
                                                 bag_mat=bag_mat, step_x=0.42, step_z=0.175, jitter_seed=1918, subsurf_lvl=2, end_on=True))
    fg_list.append(v6.make_highpoly_sandbag_wall("V84_MainParapet", loc=(0.0, 1.98, 0.16), cols_range=range(-9, 10), rows_count=4,
                                                 bag_mat=bag_mat, step_x=0.56, step_z=0.185, jitter_seed=1954, subsurf_lvl=2, end_on=False))
    fg_list.append(v8.scatter_ground_debris("V84_FinaleClods", center=(0.0, -0.8), radius_xy=(2.2, 1.2),
                                            count=24, base_z=0.0, mat=dark_wood, size_range=(0.025, 0.07), seed=1918))
    fg_list.append(v6.make_concertina_barbed_wire("V84_FinaleWire", loc=(0.0, 4.2, 0.02), length=10.0, n_coils=20, radius=0.36))

    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=20, radius=1.0, location=(2.0, 4.4, 0.30))
    dug = bpy.context.active_object; dug.scale = (2.4, 1.5, 1.25)
    for p in dug.data.polygons: p.use_smooth = True
    dug.data.materials.append(dugout_mat); mg_list.append(dug)

    mg_list.append(v8.make_chevaux_de_frise("V84_FinX1", loc=(-3.5, 8.8, 0.05), length=2.6, rot_z_deg=12, wood_mat=dark_wood))
    mg_list.append(v8.make_chevaux_de_frise("V84_FinX2", loc=(3.8, 9.2, 0.05), length=2.6, rot_z_deg=-10, wood_mat=dark_wood))
    bg_list.append(v6.make_highpoly_sandbag_wall("V84_FarTrench", loc=(0.0, 15.8, 0.95), cols_range=range(-24, 25), rows_count=2,
                                                 bag_mat=far_bag_mat, step_x=0.66, step_z=0.20, jitter_seed=1914, subsurf_lvl=1))

    for fnm, fl, fs, fr, fcol in [
        ("FieldMudSlope", (0.0, 11.5, 0.65), (42.0, 11.0, 1.0), (0.09, 0.0, 0.0), (0.42, 0.24, 0.14)),
        ("FieldWheat",    (0.0, 22.0, 2.15), (76.0, 14.0, 1.0), (0.11, 0.0, 0.0), (0.76, 0.58, 0.30)),
        ("FieldSage",     (-10.0, 28.5, 3.35), (38.0, 11.0, 1.0), (0.11, 0.0, 0.0), (0.50, 0.54, 0.30)),
        ("FieldPlow",     (12.0, 29.5, 3.45), (40.0, 11.0, 1.0), (0.11, 0.0, 0.0), (0.68, 0.40, 0.24)),
        ("FieldDistant",  (0.0, 38.0, 4.45), (96.0, 16.0, 1.0), (0.08, 0.0, 0.0), (0.82, 0.68, 0.44)),
    ]:
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=fl)
        fp = bpy.context.active_object; fp.name = fnm; fp.scale = fs; fp.rotation_euler = Euler(fr, 'XYZ')
        fp.data.materials.append(v6.make_hazed_matte(f"Mat_{fnm}", fcol, 0.95, haze_sun, 18, 66, 0.38))

    tl_f = v8.make_telegraph_line("V84_FinTele", pts=[(-11.0, 23.0), (-1.2, 23.5), (8.0, 23.0), (16.5, 22.5)],
                                  height=3.4, wood_mat=dark_wood, wire_mat=v6.get_limb_ink_mat())
    tl_f.location.z = 2.1; bg_list.append(tl_f)
    bg_list.append(v6.make_european_timber_barn("V84_EuroBarn", loc=(7.8, 24.5, 2.35), haze_col=haze_sun,
                                                wall_mat=barn_wall, roof_mat=barn_roof, wood_mat=dark_wood))

    # Cannon Haul squad off to the left (visible during f1859..f1935 sweeping fly-in!)
    v6.make_v6_spoked_cannon("V84_HaulCannon", loc=(-5.2, -0.5, 0.0), rot_z=0.12, scale=0.95)
    for hi in range(2):
        v7.build_v7_char(f"Hauler_{hi}", loc=(-3.4 + hi * 0.9, -0.5, 0.0), uniform_png="uni_german.png", face_png="face_angry.png",
                         helmet_style="stahlhelm", scale=0.95, hip_lean_y=-0.20,
                         ambient_floor=(0.24, 0.20, 0.22), rim_col=(1.0, 0.72, 0.30), rim_str=0.14)

    # Iconic Fake Tree silhouette + pulsing 4-point sniper star glint!
    ft_loc = (2.10, 12.8, 0.65)
    bg_list.append(v6.make_v5_braided_tree("V84_FinaleFakeTree", bark_mat, loc=ft_loc, height=5.0, v_notch=False))
    glint = v6.make_4pt_star_glint("V84_SniperGlintStar", loc=(ft_loc[0] - 0.14, ft_loc[1] - 0.62, 4.65), size=0.82)
    for fi in range(1940, 2000, 10):
        v6.key_scale(glint, fi, 1.0 if ((fi // 10) % 2 == 0) else 0.72)

    # Real-Lit V7 Furious Prussian Pickelhaube General!
    gen = v7.build_v7_char(
        "GermanGeneralFinale", loc=(-0.08, 0.0, 0.0), uniform_png="uni_general.png",
        face_png="face_general_furious.png", helmet_style="pickelhaube", scale=1.10, torso_r=0.228,
        hip_lean_y=0.02, head_tilt_x=-0.03, ambient_floor=(0.22, 0.20, 0.24), rim_col=(1.0, 0.74, 0.34), rim_str=0.16,
        arm_l_pts=((-0.22, -0.02, 0.50), (-0.54, -0.06, 0.52), (-0.76, -0.08, 0.86)),
        arm_r_pts=((0.22, -0.02, 0.50), (0.48, -0.05, 0.34), (0.22, -0.04, 0.16)),
        leg_l_pts=((-0.11, 0.0, 0.08), (-0.17, -0.02, -0.34), (-0.18, 0.0, -0.73), (-0.27, -0.02, -0.74)),
        leg_r_pts=((0.11, 0.0, 0.08), (0.17, -0.02, -0.34), (0.18, 0.0, -0.73), (0.09, -0.02, -0.74)),
    )
    v6.key_rot(gen["hip"], 1945, (0, 0.02, 0)); v6.key_rot(gen["hip"], 1965, (0, -0.04, 0))
    v6.key_rot(gen["hip"], 1985, (0, 0.02, 0)); v6.key_rot(gen["hip"], 1999, (0, -0.03, 0))

    puffs = [
        v6.make_cartoon_steam_puff("SteamL1", loc=(-0.62, -0.04, 1.88), scale=0.58),
        v6.make_cartoon_steam_puff("SteamL2", loc=(-0.68, -0.02, 2.08), scale=0.72),
        v6.make_cartoon_steam_puff("SteamR1", loc=(0.48, -0.04, 1.86), scale=0.54),
        v6.make_cartoon_steam_puff("SteamR2", loc=(0.54, -0.02, 2.06), scale=0.68),
    ]
    for pf in puffs:
        b_loc = pf.location.copy()
        v6.key_loc(pf, 1945, b_loc); v6.key_loc(pf, 1985, b_loc); v6.key_loc(pf, 1999, b_loc + Vector((0, 0, 0.14)))

    smart_cam = sd.SmartRicksCamera("Cam_Act6C", f_start=1859, f_end=1999)
    smart_cam.add_segment(1859, 1922, (-5.2, -9.5, 4.80), (-2.8, -6.2, 2.20), (-3.0, 0.0, 1.20), (-1.2, 0.5, 1.30), 28.0, 31.0, curve="smootherstep")
    smart_cam.add_segment(1922, 1955, (-2.8, -6.2, 2.20), (-0.15, -4.55, 1.52),(-1.2, 0.5, 1.30), (0.04, 1.0, 1.38), 31.0, 34.5, curve="smootherstep")
    smart_cam.add_segment(1955, 1999, (-0.15, -4.55, 1.52),(-0.02, -4.22, 1.46),(0.04, 1.0, 1.38), (0.08, 1.0, 1.38), 34.5, 35.5, curve="linear", creep_hold=True)
    smart_cam.set_auto_rack_focus(lambda f: Vector((-0.08, 0.0, 1.62)), fstop=2.8)
    cam = smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v7.audit_character_anatomy([gen], cam)
    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act6C_Finale")
    return sc


if __name__ == "__main__":
    mode = sys.argv[-1] if len(sys.argv) > 1 and sys.argv[-1] in ("keyframes", "full") else "keyframes"
    if mode == "keyframes":
        raw_d = r"E:\remotion-tmp\v84_movie_raw"
        out_d = r"e:\Animation\animated-shorts-kit\code\out\v84_movie_keyframes"
        for fn, fno, tag, pr in [
            (build_act6a_peel_armor,  1550, "18_peel_armor",    "sunset"),
            (build_act6b_inside_seat, 1835, "19_tunnel_seat",   "sunset"),
            (build_act6c_finale,      1985, "20_sunset_finale", "sunset"),
        ]:
            sc = fn(w=1080, h=1920, samples=32, motion_blur=False)
            v6.render_frames_batch(sc, {fno: (tag, pr)}, raw_d, out_d)
    else:
        for fn, f0, f1, pr in [
            (build_act6a_peel_armor,  1495, 1740, "sunset"),
            (build_act6b_inside_seat, 1740, 1859, "sunset"),
            (build_act6c_finale,      1859, 2000, "sunset"),
        ]:
            sc = fn(w=540, h=960, samples=20, motion_blur=True)
            sc.cycles.adaptive_threshold = 0.020
            v6.render_frames_batch(sc, {f: (f"f_{f:04d}", pr) for f in range(f0, f1)}, r"E:\remotion-tmp\v84_full_frames_raw", r"E:\remotion-tmp\v84_full_frames")
