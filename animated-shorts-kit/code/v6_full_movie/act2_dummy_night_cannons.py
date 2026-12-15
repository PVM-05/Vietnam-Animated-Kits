"""ACT 2 V8.4 STUDIO CINEMA (f0300-f0499, 10.0s-16.7s):
- Sub-Scene 2A (f0300-f0373): Sunlit Trench Wattle Wall + Real-Lit Scouts + Dummy Head Shatter w/ Straw Burst + Blurred Foreground Sandbags (f0348 REF!).
- Sub-Scene 2B (f0374-f0499): Delegates directly to our V8.4 5-Gunner Continuous 1-Take Cannon Battery (`render_v82_cannon_4s_test.py`)
  with Zero-Grain OIDN + Directional Spiky Muzzle Flash + Real-Time Light Splash + Localized Volumetric Smoke + Gunner #5 Tiny Cannon Gag!
Keyframes audited at 1080p: 04_dummy_shot (f0348), 05_night_cannons (f0414/f0420), 06_mini_cannon (f0486).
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
import render_v82_cannon_4s_test as v84_cannons


def build_act2a_dummy(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 Day Trench Wattle-Wall + Real-Lit British Scouts + Dummy Head Decoy + Out-of-Focus FG Sandbags (f0348 REF!)."""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 300
    sc.frame_end = 373

    v6.setup_v6_world("bright_day_clouds")
    v6.add_sun("V84_SunDummy", rot_deg=(58, -14, -48), energy=6.4, col_rgb=(1.0, 0.86, 0.56), angle_deg=2.0)

    haze = (0.86, 0.88, 0.94)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V84_DummyBags", tint=(0.74, 0.66, 0.44), haze_col=haze, haze_amt=0.10)
    fg_bag_mat = v6.make_pbr_linen_sandbag_mat("V84_DummyFgBags", tint=(0.82, 0.74, 0.48), haze_col=haze, haze_amt=0.03)
    mud_bg = v6.make_pbr_wet_mud_mat("V84_DummyNoMansMud", fg_tint=(0.28, 0.26, 0.30), bg_tint=(0.38, 0.40, 0.46),
                                     haze_col=haze, haze_amt=0.45)
    bark_mat = v6.make_pbr_bark_mat("V84_DummyFarBark", tint=(0.68, 0.56, 0.42), haze_col=haze, haze_amt=0.30)
    dark_wood = v6.make_hazed_matte("V84_DummyWood", (0.24, 0.16, 0.10), 0.88, haze, 10, 48, 0.38)

    fg_list, mg_list, bg_list = [], [], []

    # Trench duckboard floor + Cratered No Man's Land beyond trench parapet!
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, -1.5, 0.0))
    fl = bpy.context.active_object; fl.name = "V84_DummyFloor"; fl.scale = (14.0, 4.2, 1.0)
    fl.data.materials.append(v6.make_pbr_planks_mat("V84_DummyFloorMat", tint=(0.54, 0.35, 0.20)))

    terrain = v8.make_cratered_battlefield_terrain(
        "V84_DummyNoMansLand", mat=mud_bg, size_x=56.0, size_y=40.0, center=(0.0, 20.0), nx=84, ny=64,
        flat_zone_xy=(-2.0, 2.0, -4.0, 3.0),
        craters=[(-4.5, 11.0, 3.2, 0.55), (4.2, 12.5, 3.5, 0.65), (-1.5, 17.5, 3.8, 0.70), (6.5, 19.0, 4.0, 0.80)],
        ridge_y=24.0, ridge_amp=1.20, seed=1918
    )
    terrain.location.z = 1.28
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, 12.5, 1.32))
    pw = bpy.context.active_object; pw.scale = (36.0, 9.0, 1.0); pw.data.materials.append(v6.a.make_water_mat())
    bg_list.append(pw)

    # Woven wattle trench wall + thick 4-row sandbag parapet + dense foreground out-of-focus sandbag wall! (f0348 REF!)
    mg_list.append(v6.make_v6_wattle_wall("V84_DummyWattle", loc=(0.0, 0.42, 0.0), width=7.2, height=1.24))
    mg_list.append(v6.make_highpoly_sandbag_wall("V84_DummyParapet", loc=(0.0, 0.72, 1.20),
                                                 cols_range=range(-6, 7), rows_count=4, bag_mat=bag_mat,
                                                 step_x=0.58, step_z=0.185, jitter_seed=1916, subsurf_lvl=2))
    # Prominent foreground bottom-edge sandbags (blurred softly by Optical DOF — EXACT f0348 REF framing!)
    fg_bags = v6.make_highpoly_sandbag_wall("V84_DummyFgCurb", loc=(0.0, -2.02, 0.72),
                                            cols_range=range(-2, 3), rows_count=2, bag_mat=fg_bag_mat,
                                            step_x=0.68, step_z=0.22, jitter_seed=1919, subsurf_lvl=2)
    fg_list.append(fg_bags)
    # Foreground trench crate & helmet on shelf
    cr_fg = v7.load_v7_asset("ammo_box", "V84_DummyAmmoFG", loc=(-1.35, -0.55, 0.0), rot_deg=(0, 0, 18), target_height=0.42)
    if cr_fg: fg_list.append(cr_fg)
    fg_list.append(v6.make_slatted_duckboard("V84_DummyDuck", loc=(0.0, -0.50, 0.0), rot_z_deg=0.0, length=2.4, width=0.9, wood_mat=dark_wood))

    # Distant barbed wire + chevaux-de-frise + telegraph line + Fake Tree silhouette + sniper muzzle flash star!
    for bx, by, rz in [(-4.2, 10.5, 14), (2.4, 11.2, -10), (5.8, 12.0, -6)]:
        bg_list.append(v8.make_chevaux_de_frise(f"V84_DummyX_{bx:.1f}", loc=(bx, by, 1.32), length=2.4, rot_z_deg=rz, wood_mat=dark_wood))
    tl_dum = v8.make_telegraph_line("V84_DummyTele", pts=[(-10.0, 16.5), (-3.5, 17.0), (3.5, 16.8), (10.0, 16.2)],
                                    height=3.2, wood_mat=dark_wood, wire_mat=v6.get_limb_ink_mat())
    tl_dum.location.z = 1.32
    bg_list.append(tl_dum)
    bg_list.append(v6.make_v5_braided_tree("V84_DummyFarTree", bark_mat, loc=(-1.85, 17.5, 1.32), height=4.4, v_notch=False))
    flash = v6.make_4pt_star_glint("V84_SniperDistFlash", loc=(-1.15, 16.6, 2.45), size=1.05)
    v6.key_vis_tree(flash, 300, False); v6.key_vis_tree(flash, 345, True); v6.key_vis_tree(flash, 353, False)

    # Real-Lit V7 Left Scout (olive khaki, sweating panicked wide eyes O O + clenched teeth @ f0345!)
    s_l = v7.build_v7_char(
        "ScoutLeft", loc=(-0.72, -0.32, 0.08), uniform_png="uni_british_olive.png", face_png="face_officer_deadpan.png",
        helmet_style="brodie", scale=0.92, ambient_floor=(0.24, 0.26, 0.32), rim_col=(1.0, 0.84, 0.50), rim_str=0.12,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.28, -0.04, 0.30), (-0.26, -0.06, 0.14)),
        arm_r_pts=((0.18, -0.02, 0.48), (0.28, -0.04, 0.30), (0.26, -0.06, 0.14)),
        extra_faces=["face_shock_sweat_teeth.png"],
    )
    v6.key_face_schedule(s_l, [(300, "face_officer_deadpan.png"), (345, "face_shock_sweat_teeth.png")])
    v6.key_loc(s_l["root"], 351, (-0.72, -0.32, 0.08))
    v6.key_loc(s_l["root"], 361, (-0.72, -0.32, -0.68))

    # Real-Lit V7 Right Scout (smug squinting grin holding wooden dummy stick via Grip IK!)
    stick_grip = Vector((0.76, -0.38, 1.38))
    s_r = v7.build_v7_char(
        "ScoutRight", loc=(0.28, -0.30, 0.10), uniform_png="uni_british.png", face_png="face_squint_grin.png",
        helmet_style="brodie", scale=0.92, ambient_floor=(0.24, 0.26, 0.32), rim_col=(1.0, 0.84, 0.50), rim_str=0.12,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.28, -0.04, 0.30), (-0.26, -0.06, 0.14)),
        arm_r_world=stick_grip, elbow_out_r=0.14,
        extra_faces=["face_shock_wide.png"],
    )
    v6.key_face_schedule(s_r, [(300, "face_squint_grin.png"), (351, "face_shock_wide.png")])
    v6.key_loc(s_r["root"], 353, (0.28, -0.30, 0.10))
    v6.key_loc(s_r["root"], 363, (0.28, -0.30, -0.66))

    # 3D Wooden Stick + Real-Lit Papier-Mache Cream Dummy Head wearing Brodie Helmet!
    dum_root = bpy.data.objects.new("V84_DummyStickRoot", None); bpy.context.collection.objects.link(dum_root)
    dum_root.location = (0.76, -0.38, 1.32)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.024, depth=1.35, location=(0, 0, -0.18))
    stk = bpy.context.active_object; stk.parent = dum_root
    stk.data.materials.append(v6.a.make_matte_mat("V84_DummyStickWood", (0.76, 0.54, 0.28), (0.42, 0.28, 0.12)))
    mg_list.append(dum_root)

    dum_head_grp = bpy.data.objects.new("V84_DummyHeadGrp", None); bpy.context.collection.objects.link(dum_head_grp)
    dum_head_grp.parent = dum_root; dum_head_grp.location = (0, 0, 0.62)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=18, radius=0.29, location=(0, 0, 0))
    dh = bpy.context.active_object; dh.parent = dum_head_grp; dh.scale = (1.05, 0.88, 0.96)
    for p in dh.data.polygons: p.use_smooth = True
    # Real-Lit cream papier-mache dummy head (slightly warmer ivory than real characters!)
    dm = v7._make_v7_reallit_head_mat(ambient_floor=(0.28, 0.25, 0.18), rim_col=(1.0, 0.86, 0.52), rim_str=0.14)
    for nd in dm.node_tree.nodes:
        if nd.type == 'BSDF_PRINCIPLED':
            nd.inputs["Base Color"].default_value = (0.95, 0.88, 0.68, 1.0)
            nd.inputs["Roughness"].default_value = 0.72
    dh.data.materials.append(dm)
    # Curved dummy smile face decal
    bm_f = bmesh.new(); uv_f = bm_f.loops.layers.uv.new("UVMap"); nu, nv = 10, 10; fg = []
    for iv in range(nv + 1):
        phi = (iv / nv - 0.5) * 1.45; row = []
        for iu in range(nu + 1):
            th = -math.pi / 2 + (iu / nu - 0.5) * 1.55
            row.append(bm_f.verts.new((0.312 * math.cos(phi) * math.cos(th), 0.264 * math.cos(phi) * math.sin(th), 0.286 * math.sin(phi))))
        fg.append(row)
    for iv in range(nv):
        for iu in range(nu):
            fc = bm_f.faces.new((fg[iv][iu], fg[iv][iu + 1], fg[iv + 1][iu + 1], fg[iv + 1][iu]))
            for lp, uv in zip(fc.loops, [(0.2 + 0.6 * iu / nu, 0.2 + 0.6 * iv / nv), (0.2 + 0.6 * (iu + 1) / nu, 0.2 + 0.6 * iv / nv),
                                         (0.2 + 0.6 * (iu + 1) / nu, 0.2 + 0.6 * (iv + 1) / nv), (0.2 + 0.6 * iu / nu, 0.2 + 0.6 * (iv + 1) / nv)]):
                lp[uv_f].uv = uv
    mf = bpy.data.meshes.new("V84_DummyFaceM"); bm_f.to_mesh(mf); bm_f.free()
    fo = bpy.data.objects.new("V84_DummyFace", mf); bpy.context.collection.objects.link(fo); fo.parent = dum_head_grp; fo.visible_shadow = False
    fo.data.materials.append(v7._make_v7_reallit_face_mat("face_dummy_smile.png", ambient_floor=(0.24, 0.22, 0.16)))
    v6.rig.build_helmet_3d("brodie", dum_head_grp, sun_dir=(-0.75, -0.35, 0.55), rim_col=(1.0, 0.80, 0.48))

    v6.key_loc(dum_root, 300, (0.76, -0.38, 0.68))
    v6.key_loc(dum_root, 326, (0.76, -0.38, 1.38))
    v6.key_loc(dum_root, 349, (0.76, -0.38, 1.40))
    v6.key_vis_tree(dum_head_grp, 300, True); v6.key_vis_tree(dum_head_grp, 351, False)

    # 3D Yellow Straw & Shell Shards Shatter Burst at f0351..f0366!
    rng = random.Random(1916)
    straw_m = v6.a.make_matte_mat("V84_DummyStraw", (0.94, 0.82, 0.34), (0.58, 0.48, 0.18))
    shard_m = v6.a.make_matte_mat("V84_DummyShard", (0.94, 0.88, 0.70), (0.60, 0.54, 0.40))
    for si in range(22):
        vx, vy, vz = rng.uniform(-1.2, 1.2), rng.uniform(-0.8, 0.8), rng.uniform(0.1, 1.4)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.76, -0.38, 2.00))
        sp = bpy.context.active_object
        sp.scale = (0.03, 0.02, rng.uniform(0.12, 0.28)) if si < 14 else (0.10, 0.04, 0.11)
        sp.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
        sp.data.materials.append(straw_m if si < 14 else shard_m)
        v6.key_vis_tree(sp, 300, False); v6.key_vis_tree(sp, 351, True)
        v6.key_loc(sp, 351, (0.76, -0.38, 2.00))
        v6.key_loc(sp, 366, (0.76 + vx, -0.38 + vy, max(0.05, 2.00 + vz - 1.6)))
        v6.key_vis_tree(sp, 368, False)

    # SmartRicksCamera + Optical DOF (sharp on scouts, dreamy blur on FG sandbags & distant fake tree — f0348 REF!)
    smart_cam = sd.SmartRicksCamera("Cam_Act2A", f_start=300, f_end=373)
    smart_cam.add_segment(300, 348, (0.04, -3.92, 1.72), (0.0, -3.68, 1.66), (0.0, 0.40, 1.42), (0.0, 0.40, 1.42), 32.0, 32.8, curve="linear", creep_hold=True)
    smart_cam.add_segment(348, 373, (0.0, -3.68, 1.66), (-0.04, -3.52, 1.60), (0.0, 0.40, 1.42), (0.0, 0.40, 1.36), 32.8, 33.5, curve="ease_in_out")
    smart_cam.add_impact_kick(351, amp_xy=0.048, amp_z=0.032, roll_deg=0.45, duration=7)
    smart_cam.set_auto_rack_focus(lambda f: Vector((-0.22, -0.30, 1.38)), fstop=2.2)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act2A_Dummy")
    return sc


def build_act2b_night_cannons(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 5-Gunner Continuous 1-Take Cannon Battery + Localized Volumetric Blast + Gunner #5 Tiny Cannon Gag!"""
    sc = v84_cannons.build_v82_cannon_world(w=w, h=h, samples=samples)
    if not motion_blur:
        sc.render.use_motion_blur = False
    return sc


if __name__ == "__main__":
    mode = sys.argv[-1] if len(sys.argv) > 1 and sys.argv[-1] in ("keyframes", "full") else "keyframes"
    if mode == "keyframes":
        raw_d = r"E:\remotion-tmp\v84_movie_raw"
        out_d = r"e:\Animation\animated-shorts-kit\code\out\v84_movie_keyframes"
        sc_a = build_act2a_dummy(w=1080, h=1920, samples=32, motion_blur=False)
        v6.render_frames_batch(sc_a, {348: ("04_dummy_shot", "day")}, raw_d, out_d)
        sc_b = build_act2b_night_cannons(w=1080, h=1920, samples=32, motion_blur=False)
        # Render Gun #3 Peak Blast (f0414) for 05_night_cannons + Gunner #5 1-Eye Peek (f0485) for 06_mini_cannon!
        v6.render_frames_batch(sc_b, {414: ("05_night_cannons", "night"), 485: ("06_mini_cannon", "night")}, raw_d, out_d)
    else:
        sc_a = build_act2a_dummy(w=540, h=960, samples=24, motion_blur=True)
        v6.render_frames_batch(sc_a, {f: (f"f_{f:04d}", "day") for f in range(300, 374)}, r"E:\remotion-tmp\v84_full_frames_raw", r"E:\remotion-tmp\v84_full_frames")
        sc_b = build_act2b_night_cannons(w=540, h=960, samples=24, motion_blur=True)
        v6.render_frames_batch(sc_b, {f: (f"f_{f:04d}", "night") for f in range(374, 500)}, r"E:\remotion-tmp\v84_full_frames_raw", r"E:\remotion-tmp\v84_full_frames")
