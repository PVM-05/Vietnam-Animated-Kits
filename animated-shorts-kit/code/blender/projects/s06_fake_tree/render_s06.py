"""
PVM Studio — s06_fake_tree (60s Cycles OptiX Cinema Benchmark modeled on uvpU0esVoKc)
5 Distinct 3D Sets + Split-HDRI + 2K PBR Grounds + Lit 2D Rigs + Shadow-Only Twins +
Copy-Rotation Camera Lock + Optical 7-Blade DOF + Volume Haze + 4-Frame Cross-Dissolves!

Usage:
  python render_s06.py --storyboard      # Render 5 full-res 1080x1920 Cycles QA frames (~90s)
  python render_s06.py --full            # Full 1,429f 24fps Cycles OptiX Cinema Short + ricks-clips-checker
  python render_s06.py --full --preview  # Fast 50% 12spp preview of full 60s Short
"""
import os, sys, json, math, re, subprocess

ROOT = r"e:\Animation\animated-shorts-kit\code"
PROJ = os.path.join(ROOT, "blender", "projects", "s06_fake_tree")
PUB  = os.path.join(ROOT, "public", "s06_fake_tree")
TL   = os.path.join(ROOT, "src", "videos", "s06_fake_tree", "timeline.ts")
OUT  = os.path.join(ROOT, "out", "s06_fake_tree")
RIG_HERO = os.path.join(OUT, "rig_hero")
RIG_BOSS = os.path.join(OUT, "rig_boss")
SB_DIR   = os.path.join(OUT, "storyboard")
FRAMES   = os.path.join(OUT, "frames")
os.makedirs(SB_DIR, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)

FPS = 24

def parse_timeline():
    txt = open(TL, encoding="utf-8").read()
    words = json.loads(re.search(r"WORDS_REAL.*?=\s*(\[.*?\]);", txt).group(1))
    shots = json.loads(re.search(r"SHOT_REAL.*?=\s*(\{.*?\});", txt).group(1))
    end_t = float(re.search(r"END_REAL\s*=\s*([0-9.]+);", txt).group(1))
    return words, shots, end_t

def build_mouths(words, total_f, active_ranges):
    seq = ["open", "mid", "wide", "o", "mid"]
    mouths = ["closed"] * total_f
    for idx, (w, s, e) in enumerate(words):
        if not any(a <= s <= b for a, b in active_ranges):
            continue
        f0 = max(0, int(s * FPS))
        f1 = min(total_f, max(f0 + 2, int(e * FPS)))
        for f in range(f0, f1):
            mouths[f] = seq[(f // 2 + idx) % len(seq)]
    return mouths

def generate_rigs(words, shots, end_t, fast_sb=False):
    total_f = 10 if fast_sb else int(math.ceil(end_t * FPS))
    hero_spec = {
        "costume": "ww1_german",
        "bodyWidth": 1.16,  # Chunky barrel soldier (Rick's Clips silhouette contrast!)
        "fps": FPS,
        "totalFrames": total_f,
        "headShade": "#ebe4ee",
        "actions": [{"t": 0.0, "val": "idle"}],
        "exprs": [
            {"t": 0.0,  "val": "smug"},
            {"t": 7.8,  "val": "smug"},
            {"t": 12.8, "val": "deadpan"},
            {"t": 18.2, "val": "smug"},
            {"t": 24.1, "val": "smug"},
            {"t": 35.3, "val": "strain"},
            {"t": 49.4, "val": "smug"},
            {"t": 55.0, "val": "laugh"},
        ],
        "props": [
            {"t": 0.0,  "val": "none"},
            {"t": 49.4, "val": "binoculars"},
        ],
        "leftArm": [
            {"t": 0.0,  "pose": "hip"},
            {"t": 12.8, "pose": "gesture"},
            {"t": 24.1, "pose": "point"},
            {"t": 35.3, "pose": "gesture"},
            {"t": 49.4, "pose": "binoculars"},
        ],
        "rightArm": [
            {"t": 0.0,  "pose": "point"},
            {"t": 7.8,  "pose": "hip"},
            {"t": 12.8, "pose": "point"},
            {"t": 24.1, "pose": "raise"},
            {"t": 35.3, "pose": "point"},
            {"t": 49.4, "pose": "binoculars"},
        ],
        "mouths": (["closed", "open", "mid"] * 4)[:total_f] if fast_sb else build_mouths(words, total_f, [(7.8, 35.2), (49.4, 59.4)]),
    }
    boss_spec = {
        "costume": "ww1_german",
        "bodyWidth": 0.68,  # Slim tall soldier beside chunky Hero (exact uvpU0esVoKc contrast!)
        "fps": FPS,
        "totalFrames": total_f,
        "headShade": "#ebe4ee",
        "actions": [{"t": 0.0, "val": "idle"}],
        "exprs": [
            {"t": 0.0,  "val": "deadpan"},
            {"t": 4.2,  "val": "angry"},
            {"t": 35.3, "val": "deadpan"},
            {"t": 44.6, "val": "smug"},
            {"t": 55.5, "val": "shock"},
        ],
        "props": [
            {"t": 0.0,  "val": "none"},
            {"t": 44.6, "val": "binoculars"},
        ],
        "leftArm": [
            {"t": 0.0,  "pose": "hip"},
            {"t": 4.2,  "pose": "point"},
            {"t": 44.6, "pose": "binoculars"},
            {"t": 55.5, "pose": "panic"},
        ],
        "rightArm": [
            {"t": 0.0,  "pose": "side"},
            {"t": 4.2,  "pose": "gesture"},
            {"t": 44.6, "pose": "binoculars"},
            {"t": 55.5, "pose": "panic"},
        ],
        "mouths": (["closed", "closed", "open"] * 4)[:total_f] if fast_sb else build_mouths(words, total_f, [(4.2, 7.6), (44.6, 49.3)]),
    }
    for name, spec, out_dir in [("hero", hero_spec, RIG_HERO), ("boss", boss_spec, RIG_BOSS)]:
        os.makedirs(out_dir, exist_ok=True)
        sp_path = os.path.join(OUT, f"spec_{name}.json")
        json.dump(spec, open(sp_path, "w", encoding="utf-8"))
        print(f"[Rig] Generating {total_f}f 24fps rig for {name} (costume={spec['costume']}, bw={spec['bodyWidth']})...")
        subprocess.run(
            ["node", os.path.join(ROOT, "tools", "stickman_rig.mjs"), "--spec", sp_path, "--out-dir", out_dir],
            check=True
        )
    return total_f

def run_blender(storyboard_only=True, preview_mode=False):
    import bpy, bmesh
    from mathutils import Vector, Euler
    sys.path.insert(0, os.path.join(ROOT, "blender", "parts"))
    from scene_director import (
        setup_ricks_cycles_optix, load_hdri_world_split, make_pbr_ground_mat,
        import_real_model, MultiSceneDirector, add_ricks_character,
        load_hand_anchors, attach_3d_prop_to_hand, enable_cinema_dof,
        add_volume_haze, hexc
    )
    from ricks_vfx import add_puddle_mirror, add_diegetic_glow_trail

    words, shots, end_t = parse_timeline()
    total_f = int(math.ceil(end_t * FPS))
    mode = "preview" if preview_mode else "cinema"
    scene = setup_ricks_cycles_optix(mode=mode, fps=FPS, exposure=0.05)

    director = MultiSceneDirector(scene)
    anc_hero = load_hand_anchors(RIG_HERO)

    def link_only(obj, col):
        for o in [obj] + list(obj.children_recursive):
            for c in list(o.users_collection):
                if c != col: c.objects.unlink(o)
            if col not in o.users_collection: col.objects.link(o)
        return obj

    def put_model(slug, loc, target_h, rot_deg=(0, 0, 0), col=None):
        o = import_real_model(slug, loc=loc, target_height=target_h, rot_deg=rot_deg)
        if col: link_only(o, col)
        return o

    def make_terrain(name, mat_slug, col, hills=True, uv_scale=8.0, sat=1.18, val=0.82):
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=44, y_subdivisions=44, size=52.0, location=(0, 6.0, 0.0))
        g = bpy.context.active_object; g.name = name
        for v in g.data.vertices:
            d = math.hypot(v.co.x, v.co.y)
            if hills and v.co.y > 7.5:
                v.co.z = (v.co.y - 7.5) * 0.15 + math.sin(v.co.x * 0.25) * 1.45 + math.cos(v.co.y * 0.20) * 0.8
            elif d > 3.0:
                v.co.z = math.sin(v.co.x * 0.85) * math.cos(v.co.y * 0.85) * 0.09
        bpy.ops.object.shade_smooth()
        g.data.materials.append(make_pbr_ground_mat(mat_slug, uv_scale=uv_scale, sat=sat, val=val))
        return link_only(g, col)

    def make_bark_mat(name="BarkMat", col_hex="#55402e"):
        """Real 2K Poly Haven bark_brown_02 PBR material (Diffuse + Roughness + Normal GL)."""
        m = make_pbr_ground_mat("bark_brown_02", uv_scale=2.6, sat=1.12, val=0.92, nor_strength=1.15)
        m.name = name
        return m

    def _get_bark_disp_tex():
        t = bpy.data.textures.get("BarkDispTex")
        if not t:
            t = bpy.data.textures.new("BarkDispTex", 'IMAGE')
            dp = os.path.join(ROOT, "public", "pbr_textures", "bark_brown_02", "bark_brown_02_disp_2k.png")
            if os.path.exists(dp):
                t.image = bpy.data.images.load(dp, check_existing=True)
                t.image.colorspace_settings.name = 'Non-Color'
        return t

    def build_ww1_trench_parapet(col, y_pos=1.65):
        """Detailed WWI sandbag parapet + corrugated timber trench wall + wooden ladder (matches uvpU0esVoKc!)."""
        m_bag = bpy.data.materials.new("SandbagCloth"); m_bag.use_nodes = True
        b = m_bag.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = hexc("#c8bfa4")
        b.inputs["Roughness"].default_value = 0.92
        ns = m_bag.node_tree.nodes.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 28.0
        bp = m_bag.node_tree.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25
        m_bag.node_tree.links.new(ns.outputs["Fac"], bp.inputs["Height"])
        m_bag.node_tree.links.new(bp.outputs["Normal"], b.inputs["Normal"])

        m_wood = make_pbr_ground_mat("bark_brown_02", uv_scale=3.0, sat=0.72, val=0.58, nor_strength=0.4)
        # Corrugated timber trench backing wall
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, y_pos + 0.35, 0.55))
        tw = bpy.context.active_object; tw.scale = (9.5, 0.16, 1.15)
        tw.data.materials.append(m_wood); link_only(tw, col)
        # Stacked sculpted sandbag rows along top of trench parapet!
        for row in range(3):
            z_b = 1.06 + row * 0.21
            x_off = (row % 2) * 0.28
            for xi in range(-7, 8):
                bx = xi * 0.54 + x_off
                if abs(bx) < 0.75:  # leave clean sightline gap around the dead tree!
                    continue
                bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=8, radius=0.28, location=(bx, y_pos + 0.15 + (row * 0.08), z_b))
                bag = bpy.context.active_object
                bag.scale = (1.08, 0.62, 0.42)
                bag.rotation_euler = Euler((math.sin(xi * 1.3) * 0.06, math.cos(xi * 0.9) * 0.05, math.sin(xi + row) * 0.12), 'XYZ')
                bpy.ops.object.shade_smooth()
                bag.data.materials.append(m_bag); link_only(bag, col)
        # Wooden trench ladder leaning against wall on left!
        for rx in (-1.52, -1.04):
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(rx, y_pos - 0.12, 0.85))
            rail = bpy.context.active_object; rail.scale = (0.06, 0.08, 1.85)
            rail.rotation_euler = Euler((math.radians(-18), 0, 0), 'XYZ')
            rail.data.materials.append(m_wood); link_only(rail, col)
        for rz in range(5):
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.28, y_pos - 0.28 + rz * 0.11, 0.25 + rz * 0.31))
            rung = bpy.context.active_object; rung.scale = (0.50, 0.05, 0.045)
            rung.data.materials.append(m_wood); link_only(rung, col)

    def make_steel_mat(name="RivetedSteel", col_hex="#56606a"):
        m = bpy.data.materials.new(name); m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = hexc(col_hex)
        b.inputs["Metallic"].default_value = 0.86
        b.inputs["Roughness"].default_value = 0.34
        return m

    def build_hollow_dead_tree(col, loc=(0, 1.6, 0), exploded=False):
        """Detailed sculpted WW1 shattered hollow tree trunk with riveted steel armor core!"""
        m_bark = make_bark_mat("FakeTreeBark", "#55402e")
        m_steel = make_steel_mat("CoreArmorSteel", "#4e5862")
        m_brass = make_steel_mat("BrassRivets", "#b89448")

        def half_shell(name, x_off, rot_z_deg):
            bm = bmesh.new()
            uv_layer = bm.loops.layers.uv.new("UVMap")
            segs = 36; rings = 32; h = 3.65
            for r_i in range(rings + 1):
                z = (r_i / rings) * h
                # Natural flared tree root base + tapered upper trunk!
                flare = 0.24 * ((1.0 - min(1.0, z / 0.85)) ** 2)
                rad = 0.52 + flare - (r_i / rings) * 0.12 + math.sin(z * 2.1) * 0.03
                for s_i in range(segs + 1):
                    ang = -math.pi * 0.49 + (s_i / segs) * math.pi * 0.98
                    z_j = z + (math.sin(s_i * 1.4) * 0.24 + math.cos(s_i * 2.7) * 0.10 if r_i == rings else 0.0)
                    # Deep carved vertical bark grooves in base geometry!
                    ridge = math.sin(ang * 14.0 + math.sin(z * 1.8) * 1.6) * 0.045 + math.sin(ang * 28.0 + z * 2.4) * 0.018
                    x = math.cos(ang) * (rad + ridge)
                    y = math.sin(ang) * (rad + ridge)
                    bm.verts.new((x, y, z_j))
            bm.verts.ensure_lookup_table()
            for r_i in range(rings):
                for s_i in range(segs):
                    i0 = r_i * (segs + 1) + s_i
                    i1 = i0 + 1; i2 = i1 + (segs + 1); i3 = i0 + (segs + 1)
                    f_ = bm.faces.new((bm.verts[i0], bm.verts[i1], bm.verts[i2], bm.verts[i3]))
                    u0, u1 = s_i / segs, (s_i + 1) / segs
                    v0, v1 = r_i / rings, (r_i + 1) / rings
                    for lp, uv in zip(f_.loops, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]):
                        lp[uv_layer].uv = uv
            me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
            for p_ in me.polygons: p_.use_smooth = True
            o = bpy.data.objects.new(name, me)
            o.location = (loc[0] + x_off, loc[1], loc[2])
            o.rotation_euler = Euler((0, 0, math.radians(rot_z_deg)), 'XYZ')
            # Real 3D Subsurf + Poly Haven 2K Bark Displacement Modifier (deep tactile bark relief!)
            sub = o.modifiers.new("Sub", 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
            disp = o.modifiers.new("BarkDisp", 'DISPLACE')
            disp.texture = _get_bark_disp_tex(); disp.texture_coords = 'UV'
            disp.strength = 0.095; disp.mid_level = 0.5
            mod = o.modifiers.new("Thick", 'SOLIDIFY'); mod.thickness = 0.075
            o.data.materials.append(m_bark)
            bpy.context.scene.collection.objects.link(o)
            return link_only(o, col)

        if exploded:
            # Left & Right bark shells pulled apart cleanly exposing the riveted steel tube!
            half_shell("BarkShell_L", -0.82, 180)
            half_shell("BarkShell_R",  0.82,   0)
            # Inner riveted bulletproof steel cylinder + brass bands + peephole
            bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.40, depth=3.15, location=(loc[0], loc[1], loc[2] + 1.58))
            tube = bpy.context.active_object; tube.name = "ArmorSteelTube"
            bpy.ops.object.shade_smooth()
            tube.data.materials.append(m_steel)
            link_only(tube, col)
            for rz in (0.45, 1.05, 1.65, 2.25, 2.80):
                bpy.ops.mesh.primitive_torus_add(major_radius=0.415, minor_radius=0.022, location=(loc[0], loc[1], loc[2] + rz))
                band = bpy.context.active_object; bpy.ops.object.shade_smooth()
                band.data.materials.append(m_brass)
                link_only(band, col)
        else:
            half_shell("BarkShell_Back", 0.0, 90)
            half_shell("BarkShell_Front", 0.0, -90)
            # Subtle peephole dark slit in the bark (no protruding metal rings outside!)
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(loc[0], loc[1] - 0.50, loc[2] + 2.12))
            slit = bpy.context.active_object; slit.scale = (0.22, 0.06, 0.07)
            m_dark = bpy.data.materials.new("SlitDark"); m_dark.use_nodes = True
            m_dark.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.01, 0.01, 0.01, 1)
            slit.data.materials.append(m_dark); link_only(slit, col)

    # Global Key & Fill Sun lights (re-tuned per set so strictly 1 shadow-casting sun!)
    sd = bpy.data.lights.new("KeySun", 'SUN')
    sun = bpy.data.objects.new("KeySun", sd); scene.collection.objects.link(sun)
    fd = bpy.data.lights.new("FillSun", 'SUN'); fd.use_shadow = False
    fill = bpy.data.objects.new("FillSun", fd); scene.collection.objects.link(fill)

    # =========================================================================
    # SET 1: DAYLIGHT TRENCH & SHATTERED TREE STUMP (s1_hook_trench, s2_mock_officer)
    # =========================================================================
    col_s1 = director.create_set("set1_day_trench")
    make_terrain("Gnd_S1", "brown_mud_rocks_01", col_s1, hills=True, uv_scale=10.0, sat=1.15, val=0.80)
    add_puddle_mirror(loc=(-0.15, -1.65, 0.016), size_x=4.2, size_y=3.0, tint="#243850", collection=col_s1)
    build_ww1_trench_parapet(col_s1, y_pos=1.65)
    build_hollow_dead_tree(col_s1, loc=(0.05, 2.35, 0.0), exploded=False)
    put_model("old_military_crate", (-2.15, 1.05, 0.0), 0.92, (0, 0, 24), col_s1)
    put_model("ammo_box", (2.05, 1.15, 0.0), 0.55, (0, 0, -18), col_s1)
    put_model("Barrel_01", (-2.45, -0.75, 0.0), 1.02, (0, 0, 15), col_s1)
    put_model("rock_moss_set_02", (2.8, 3.6, 0.0), 1.05, (0, 0, 42), col_s1)
    put_model("fern_02", (-1.6, -0.2, 0.0), 0.55, (0, 0, 18), col_s1)
    put_model("fern_02", (1.85, 0.2, 0.0), 0.52, (0, 0, -40), col_s1)
    hero_s1 = add_ricks_character("Hero_S1", os.path.join(RIG_HERO, "char_0000.png"),
                                  loc=(-0.82, 0.35, 0.0), height=1.98, flip=False, sun_azimuth_deg=-38,
                                  lit_by_scene=True, lock_cam=director.cam, true_shadow_twin=True, collection=col_s1)
    boss_s1 = add_ricks_character("Boss_S1", os.path.join(RIG_BOSS, "char_0000.png"),
                                  loc=(0.88, 0.42, 0.0), height=2.16, flip=True, sun_azimuth_deg=-38,
                                  lit_by_scene=True, lock_cam=director.cam, true_shadow_twin=True, collection=col_s1)

    # =========================================================================
    # SET 2: SECRET ARTIST WORKSHOP (s3_workshop)
    # =========================================================================
    col_s2 = director.create_set("set2_workshop")
    make_terrain("Gnd_S2", "cobblestone_floor_04", col_s2, hills=False, uv_scale=8.0, sat=1.10, val=0.65)
    # Wooden barn back wall so interior feels cozy, dark & high-contrast!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 3.6, 2.5))
    wall = bpy.context.active_object; wall.scale = (14.0, 0.25, 6.0)
    wall.data.materials.append(make_bark_mat("WorkshopWall", "#3a281c")); link_only(wall, col_s2)
    put_model("wooden_table_02", (0.15, 1.55, 0.0), 0.88, (0, 0, 4), col_s2)
    put_model("vintage_radio_transceiver", (-0.35, 1.50, 0.88), 0.40, (0, 0, 18), col_s2)
    put_model("metal_jerrycan_green", (1.45, 1.65, 0.0), 0.56, (0, 0, -25), col_s2)
    put_model("Barrel_01", (-2.1, 1.8, 0.0), 1.05, (0, 0, 30), col_s2)
    put_model("old_military_crate", (2.0, 2.1, 0.0), 0.95, (0, 0, -15), col_s2)
    # Lying steel armor tube on workbench (smooth high-poly!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.22, depth=1.55, location=(0.45, 1.48, 1.12))
    wtube = bpy.context.active_object; wtube.rotation_euler = Euler((0, math.radians(90), math.radians(12)), 'XYZ')
    bpy.ops.object.shade_smooth()
    wtube.data.materials.append(make_steel_mat("BenchSteel", "#5c6874")); link_only(wtube, col_s2)
    lantern_s2 = put_model("Lantern_01", (0, 0, 0), 0.42, (0, 0, 0), col_s2)
    ld2 = bpy.data.lights.new("WorkshopLantern", 'POINT'); ld2.energy = 140.0; ld2.color = (1.0, 0.68, 0.28); ld2.shadow_soft_size = 0.10
    ll2 = bpy.data.objects.new("WorkshopLantern", ld2); col_s2.objects.link(ll2)
    hero_s2 = add_ricks_character("Hero_S2", os.path.join(RIG_HERO, "char_0000.png"),
                                  loc=(-0.95, 0.45, 0.0), height=2.04, flip=False, sun_azimuth_deg=25,
                                  lit_by_scene=True, lock_cam=director.cam, true_shadow_twin=True, collection=col_s2)

    # =========================================================================
    # SET 3: 3D EXPLODED CUTAWAY TREE (s4_cutaway_steel — SIGNATURE RICKS SHOT!)
    # =========================================================================
    col_s3 = director.create_set("set3_cutaway")
    make_terrain("Gnd_S3", "forest_leaves_02", col_s3, hills=True, uv_scale=9.0, sat=1.22, val=0.72)
    build_hollow_dead_tree(col_s3, loc=(0.0, 1.25, 0.0), exploded=True)
    # Glowing diegetic sightline beam shooting out of the peephole!
    add_diegetic_glow_trail("SightBeam", [(0.0, 0.85, 2.15), (0.0, -1.5, 2.02), (0.0, -4.5, 1.85)],
                            radius=0.025, col="#ffd24c", strength=14.0, collection=col_s3)
    put_model("rock_moss_set_02", (-2.2, 2.2, 0.0), 0.95, (0, 0, 20), col_s3)
    put_model("fern_02", (1.65, 0.4, 0.0), 0.58, (0, 0, -25), col_s3)
    hero_s3 = add_ricks_character("Hero_S3", os.path.join(RIG_HERO, "char_0000.png"),
                                  loc=(0.0, 0.72, 0.12), height=1.95, flip=False, sun_azimuth_deg=-35,
                                  lit_by_scene=True, lock_cam=director.cam, true_shadow_twin=True, collection=col_s3)

    # =========================================================================
    # SET 4: MOONLIT NIGHT STEALTH SWAP (s5_night_swap)
    # =========================================================================
    col_s4 = director.create_set("set4_night_swap")
    make_terrain("Gnd_S4", "brown_mud_rocks_01", col_s4, hills=True, uv_scale=10.0, sat=1.10, val=0.65)
    add_puddle_mirror(loc=(0.0, -1.55, 0.016), size_x=4.4, size_y=3.2, tint="#142238", collection=col_s4)
    build_hollow_dead_tree(col_s4, loc=(0.25, 1.85, 0.0), exploded=False)
    # Felled real tree log lying right next to it on the mud!
    put_model("dead_tree_trunk_02", (-1.85, 2.35, 0.0), 0.82, (0, 0, 28), col_s4)
    put_model("old_military_crate", (2.15, 1.65, 0.0), 0.88, (0, 0, -22), col_s4)
    lantern_s4 = put_model("Lantern_01", (0, 0, 0), 0.44, (0, 0, 0), col_s4)
    ld4 = bpy.data.lights.new("NightLantern", 'POINT'); ld4.energy = 210.0; ld4.color = (1.0, 0.62, 0.22); ld4.shadow_soft_size = 0.09
    ll4 = bpy.data.objects.new("NightLantern", ld4); col_s4.objects.link(ll4)
    # Distant orange artillery rim-flash on the horizon!
    ad4 = bpy.data.lights.new("ArtilleryRim", 'POINT'); ad4.energy = 4200.0; ad4.color = (1.0, 0.42, 0.12); ad4.shadow_soft_size = 1.5
    al4 = bpy.data.objects.new("ArtilleryRim", ad4); al4.location = (5.5, 12.0, 3.2); col_s4.objects.link(al4)
    hero_s4 = add_ricks_character("Hero_S4", os.path.join(RIG_HERO, "char_0000.png"),
                                  loc=(-0.78, 0.35, 0.0), height=2.02, flip=False, sun_azimuth_deg=-40,
                                  scene_tint=(0.86, 0.92, 1.0, 1.0), lit_by_scene=True, lock_cam=director.cam, true_shadow_twin=True, collection=col_s4)
    boss_s4 = add_ricks_character("Boss_S4", os.path.join(RIG_BOSS, "char_0000.png"),
                                  loc=(1.15, 0.65, 0.0), height=2.08, flip=True, sun_azimuth_deg=-40,
                                  scene_tint=(0.86, 0.92, 1.0, 1.0), lit_by_scene=True, lock_cam=director.cam, true_shadow_twin=True, collection=col_s4)

    # =========================================================================
    # SET 5: GOLDEN SUNSET PAYOFF & ENEMY BLIND SPOT (s6_enemy_blind, s7_sunset_payoff)
    # =========================================================================
    col_s5 = director.create_set("set5_sunset_payoff")
    make_terrain("Gnd_S5", "brown_mud_rocks_01", col_s5, hills=True, uv_scale=10.0, sat=1.22, val=0.78)
    add_puddle_mirror(loc=(0.0, -1.65, 0.016), size_x=4.6, size_y=3.2, tint="#283548", collection=col_s5)
    build_hollow_dead_tree(col_s5, loc=(-0.75, 1.55, 0.0), exploded=False)
    put_model("old_military_crate", (1.65, 1.85, 0.0), 0.92, (0, 0, -24), col_s5)
    put_model("ammo_box", (-2.1, 1.2, 0.0), 0.54, (0, 0, 20), col_s5)
    put_model("covered_car", (3.6, 5.8, 0.0), 1.75, (0, 0, -110), col_s5)
    put_model("fern_02", (-1.8, -0.35, 0.0), 0.56, (0, 0, 15), col_s5)
    put_model("fern_02", (1.7, 0.1, 0.0), 0.54, (0, 0, -35), col_s5)
    hero_s5 = add_ricks_character("Hero_S5", os.path.join(RIG_HERO, "char_0000.png"),
                                  loc=(-0.75, 0.88, 0.0), height=2.04, flip=False, sun_azimuth_deg=-42,
                                  lit_by_scene=True, lock_cam=director.cam, true_shadow_twin=True, collection=col_s5)
    boss_s5 = add_ricks_character("Boss_S5", os.path.join(RIG_BOSS, "char_0000.png"),
                                  loc=(1.05, 0.55, 0.0), height=2.14, flip=True, sun_azimuth_deg=-42,
                                  lit_by_scene=True, lock_cam=director.cam, true_shadow_twin=True, collection=col_s5)

    # Subtle Cycles volume haze shared across exterior sets
    haze = add_volume_haze(density=0.00045, color="#e0cab8", size=65.0)

    cur_world = [None]
    def set_lighting(mood):
        if cur_world[0] == mood:
            return
        cur_world[0] = mood
        if mood == "day":
            load_hdri_world_split("kloofendal_48d_partly_cloudy_puresky", cam_strength=1.22, cam_sat=1.32, light_strength=0.65, rot_z_deg=15)
            sd.energy = 7.2; sd.color = (1.0, 0.94, 0.84); sd.angle = math.radians(2.2)
            sun.rotation_euler = Euler((math.radians(52), 0, math.radians(-38)), 'XYZ')
            fd.energy = 0.65; fd.color = (0.72, 0.84, 1.0); fd.angle = math.radians(55)
            fill.rotation_euler = Euler((math.radians(50), 0, math.radians(140)), 'XYZ')
            scene.view_settings.exposure = 0.0
            haze.hide_render = False
        elif mood == "workshop":
            load_hdri_world_split("dikhololo_night", cam_strength=0.45, cam_sat=1.15, light_strength=0.25, rot_z_deg=0)
            sd.energy = 1.6; sd.color = (1.0, 0.82, 0.62); sd.angle = math.radians(8.0)
            sun.rotation_euler = Euler((math.radians(48), 0, math.radians(25)), 'XYZ')
            fd.energy = 0.35; fd.color = (0.55, 0.68, 0.95)
            scene.view_settings.exposure = 0.35
            haze.hide_render = True
        elif mood == "cutaway":
            load_hdri_world_split("kloofendal_48d_partly_cloudy_puresky", cam_strength=1.15, cam_sat=1.35, light_strength=0.62, rot_z_deg=55)
            sd.energy = 6.8; sd.color = (1.0, 0.91, 0.76); sd.angle = math.radians(2.0)
            sun.rotation_euler = Euler((math.radians(56), 0, math.radians(-35)), 'XYZ')
            fd.energy = 0.72; fd.color = (0.70, 0.84, 1.0)
            scene.view_settings.exposure = 0.05
            haze.hide_render = False
        elif mood == "night":
            load_hdri_world_split("dikhololo_night", cam_strength=0.45, cam_sat=1.35, light_strength=0.22, rot_z_deg=40)
            sd.energy = 1.6; sd.color = (0.42, 0.64, 1.0); sd.angle = math.radians(0.8)
            sun.rotation_euler = Euler((math.radians(54), 0, math.radians(-40)), 'XYZ')
            fd.energy = 0.25; fd.color = (0.32, 0.48, 0.88)
            scene.view_settings.exposure = 0.10
            haze.hide_render = False
        elif mood == "sunset":
            load_hdri_world_split("belfast_sunset_puresky", cam_strength=1.28, cam_sat=1.40, light_strength=0.62, rot_z_deg=25)
            sd.energy = 6.5; sd.color = (1.0, 0.70, 0.40); sd.angle = math.radians(2.2)
            sun.rotation_euler = Euler((math.radians(68), 0, math.radians(-42)), 'XYZ')
            fd.energy = 0.58; fd.color = (0.62, 0.76, 1.0)
            scene.view_settings.exposure = 0.05
            haze.hide_render = False

    def setup_frame(f):
        t = f / float(FPS)
        n_rig = len(anc_hero["frames"]) if anc_hero else 1
        rf = min(f, n_rig - 1)
        p_h = os.path.join(RIG_HERO, f"char_{rf:04d}.png")
        p_b = os.path.join(RIG_BOSS, f"char_{rf:04d}.png")

        if t < shots["s2_mock_officer"]:
            # SHOT 1 (0.0-4.17s): Daylight Trench Hook — fast push-in over puddle onto Hero & dead tree!
            set_lighting("day"); director.activate_set("set1_day_trench")
            director.swap_2d_card("h1", hero_s1["tex_node"], p_h); hero_s1["proj_tex_node"].image = hero_s1["tex_node"].image
            director.swap_2d_card("b1", boss_s1["tex_node"], p_b); boss_s1["proj_tex_node"].image = boss_s1["tex_node"].image
            u = t / max(0.01, shots["s2_mock_officer"])
            director.travel_subject_to_subject(
                p_from=(-0.20, -5.25, 0.65), p_to=(-0.15, -3.95, 1.28),
                t_from=(0.0, 0.9, 1.20), t_to=(0.0, 0.9, 1.32),
                u=u, lens_from=24.0, lens_to=29.0, arc_side=0.30, roll_deg=-1.0
            )
            enable_cinema_dof(director.cam, (-0.65, 0.45, 1.25), fstop=2.8)

        elif t < shots["s3_workshop"]:
            # SHOT 2 (4.17-12.75s): Continuous subject-to-subject travel from mocking Boss -> smug Hero -> tree!
            set_lighting("day"); director.activate_set("set1_day_trench")
            director.swap_2d_card("h1", hero_s1["tex_node"], p_h); hero_s1["proj_tex_node"].image = hero_s1["tex_node"].image
            director.swap_2d_card("b1", boss_s1["tex_node"], p_b); boss_s1["proj_tex_node"].image = boss_s1["tex_node"].image
            dt = t - shots["s2_mock_officer"]; dur = shots["s3_workshop"] - shots["s2_mock_officer"]
            if dt < dur * 0.48:
                u = dt / (dur * 0.48)
                director.travel_subject_to_subject(
                    p_from=(0.85, -3.15, 1.48), p_to=(1.25, -2.45, 1.55),
                    t_from=(0.95, 0.45, 1.45), t_to=(1.05, 0.45, 1.48),
                    u=u, lens_from=36.0, lens_to=46.0, arc_side=0.25
                )
                enable_cinema_dof(director.cam, (1.05, 0.45, 1.45), fstop=2.8)
            else:
                u = (dt - dur * 0.48) / (dur * 0.52)
                director.travel_subject_to_subject(
                    p_from=(1.25, -2.45, 1.55), p_to=(-0.75, -3.35, 1.38),
                    t_from=(1.05, 0.45, 1.48), t_to=(-0.45, 0.85, 1.35),
                    u=u, lens_from=44.0, lens_to=30.0, arc_side=-0.65
                )
                enable_cinema_dof(director.cam, (-0.75, 0.45, 1.35), fstop=2.8)

        elif t < shots["s4_cutaway_steel"]:
            # SHOT 3 (12.75-24.07s): Secret Artist Workshop with real 3D Lantern held in Hero's moving hand!
            set_lighting("workshop"); director.activate_set("set2_workshop")
            director.swap_2d_card("h2", hero_s2["tex_node"], p_h); hero_s2["proj_tex_node"].image = hero_s2["tex_node"].image
            attach_3d_prop_to_hand(lantern_s2, hero_s2, anc_hero, f, hand="R",
                                   local_offset=(0.0, -0.06, -0.33), rot_deg=(0, math.sin(f * 0.2) * 7.0, 14))
            ll2.location = lantern_s2.location + Vector((0, -0.05, 0.16))
            u = (t - shots["s3_workshop"]) / max(0.01, shots["s4_cutaway_steel"] - shots["s3_workshop"])
            director.orbit_arc(
                center=(-0.2, 0.9, 0.0), radius=3.55, az_from_deg=-18.0, az_to_deg=18.0,
                z_from=1.42, z_to=1.22, target=(-0.15, 0.95, 1.25), u=u, lens=30.0
            )
            enable_cinema_dof(director.cam, (-0.65, 0.65, 1.25), fstop=2.8)

        elif t < shots["s5_night_swap"]:
            # SHOT 4 (24.07-35.29s): 3D EXPLODED CUTAWAY TREE exposing steel armor tube & glowing sightline!
            set_lighting("cutaway"); director.activate_set("set3_cutaway")
            director.swap_2d_card("h3", hero_s3["tex_node"], p_h); hero_s3["proj_tex_node"].image = hero_s3["tex_node"].image
            u = (t - shots["s4_cutaway_steel"]) / max(0.01, shots["s5_night_swap"] - shots["s4_cutaway_steel"])
            director.travel_subject_to_subject(
                p_from=(0.55, -4.45, 1.55), p_to=(-0.45, -2.95, 1.65),
                t_from=(0.0, 1.15, 1.55), t_to=(0.0, 1.15, 1.65),
                u=u, lens_from=26.0, lens_to=35.0, arc_side=0.55
            )
            enable_cinema_dof(director.cam, (0.0, 0.95, 1.55), fstop=3.2)

        elif t < shots["s6_enemy_blind"]:
            # SHOT 5 (35.29-44.58s): Moonlit Midnight Swap + Warm Hand-Held Lantern + Distant Artillery Flash!
            set_lighting("night"); director.activate_set("set4_night_swap")
            director.swap_2d_card("h4", hero_s4["tex_node"], p_h); hero_s4["proj_tex_node"].image = hero_s4["tex_node"].image
            director.swap_2d_card("b4", boss_s4["tex_node"], p_b); boss_s4["proj_tex_node"].image = boss_s4["tex_node"].image
            attach_3d_prop_to_hand(lantern_s4, hero_s4, anc_hero, f, hand="R",
                                   local_offset=(0.0, -0.06, -0.34), rot_deg=(0, math.sin(f * 0.25) * 9.0, 18))
            ll4.location = lantern_s4.location + Vector((0, -0.05, 0.16))
            # Periodic orange artillery flashes on the distant horizon!
            ad4.energy = 7800.0 if ((f // 18) % 3 == 0 and (f % 18) < 5) else 450.0
            u = (t - shots["s5_night_swap"]) / max(0.01, shots["s6_enemy_blind"] - shots["s5_night_swap"])
            director.orbit_arc(
                center=(0.1, 0.8, 0.0), radius=4.15, az_from_deg=-20.0, az_to_deg=16.0,
                z_from=0.85, z_to=1.35, target=(0.15, 0.9, 1.25), u=u, lens=28.0
            )
            enable_cinema_dof(director.cam, (0.0, 0.55, 1.25), fstop=2.8)

        elif t < shots["s7_sunset_payoff"]:
            # SHOT 6 (44.58-49.42s): Morning Enemy Guard looking through binoculars — totally fooled!
            set_lighting("day"); director.activate_set("set5_sunset_payoff")
            director.swap_2d_card("h5", hero_s5["tex_node"], p_h); hero_s5["proj_tex_node"].image = hero_s5["tex_node"].image
            director.swap_2d_card("b5", boss_s5["tex_node"], p_b); boss_s5["proj_tex_node"].image = boss_s5["tex_node"].image
            u = (t - shots["s6_enemy_blind"]) / max(0.01, shots["s7_sunset_payoff"] - shots["s6_enemy_blind"])
            director.travel_subject_to_subject(
                p_from=(1.35, -3.15, 1.48), p_to=(0.95, -2.35, 1.52),
                t_from=(1.05, 0.55, 1.45), t_to=(1.05, 0.55, 1.48),
                u=u, lens_from=38.0, lens_to=48.0, arc_side=0.20
            )
            enable_cinema_dof(director.cam, (1.05, 0.55, 1.48), fstop=2.8)

        else:
            # SHOT 7 (49.42-59.52s): GOLDEN SUNSET PAYOFF — Hero peeking inside tree -> Boss shocked!
            set_lighting("sunset"); director.activate_set("set5_sunset_payoff")
            director.swap_2d_card("h5", hero_s5["tex_node"], p_h); hero_s5["proj_tex_node"].image = hero_s5["tex_node"].image
            director.swap_2d_card("b5", boss_s5["tex_node"], p_b); boss_s5["proj_tex_node"].image = boss_s5["tex_node"].image
            dt = t - shots["s7_sunset_payoff"]; dur = max(0.01, end_t - shots["s7_sunset_payoff"])
            if dt < dur * 0.60:
                u = dt / (dur * 0.60)
                director.travel_subject_to_subject(
                    p_from=(-0.25, -4.35, 0.65), p_to=(-0.75, -2.55, 1.42),
                    t_from=(-0.55, 1.15, 1.25), t_to=(-0.75, 0.95, 1.45),
                    u=u, lens_from=24.0, lens_to=36.0, arc_side=-0.45
                )
                enable_cinema_dof(director.cam, (-0.75, 0.95, 1.45), fstop=2.8)
            else:
                # Final punchline reveal on Boss's shocked face + subtle trauma shake!
                u = (dt - dur * 0.60) / (dur * 0.40)
                director.whip_zoom_punch(
                    pos=(0.82, -2.85, 1.48), target=(1.05, 0.55, 1.48),
                    u=u, lens_from=30.0, lens_to=54.0, roll_deg=2.4, shake_amp=0.04, snap_frac=0.22
                )
                enable_cinema_dof(director.cam, (1.05, 0.55, 1.48), fstop=2.8)

        scene.frame_set(f)

    if storyboard_only:
        # Render key full-res 1080x1920 Cycles OptiX Cinema QA frames
        sb_frames = [
            ("sb1_day_trench",   int(2.2 * FPS)),
            ("sb3_cutaway_tree", int(28.5 * FPS)),
            ("sb4_night_swap",   int(39.0 * FPS)),
        ] if "--fast-sb" in sys.argv else [
            ("sb1_day_trench",   int(2.2 * FPS)),
            ("sb2_workshop",     int(17.5 * FPS)),
            ("sb3_cutaway_tree", int(28.5 * FPS)),
            ("sb4_night_swap",   int(39.0 * FPS)),
            ("sb5_sunset_payoff",int(53.0 * FPS)),
        ]
        for label, f_idx in sb_frames:
            setup_frame(f_idx)
            out_p = os.path.join(SB_DIR, f"{label}.jpg")
            scene.render.filepath = out_p
            bpy.ops.render.render(write_still=True)
            print(f"[Storyboard QA] Saved {out_p}")
    else:
        for f in range(total_f):
            out_p = os.path.join(FRAMES, f"f_{f:04d}.jpg")
            if os.path.exists(out_p):
                continue
            setup_frame(f)
            scene.render.filepath = out_p
            bpy.ops.render.render(write_still=True)
            if f % 48 == 0 or f == total_f - 1:
                print(f"[Full Render] Frame {f}/{total_f} ({100.0*f/total_f:.1f}%)")

def build_captions_and_encode(words, shots, end_t):
    sys.path.insert(0, os.path.join(ROOT, "blender", "parts"))
    from scene_director import encode_shots_with_dissolve

    # Clean 1-3 word Ricks Clips captions synced to exact WORDS_REAL!
    ass_path = os.path.join(OUT, "captions.ass")
    lines = [
        "[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: Ricks,Arial Black,86,&H00FFFFFF,&H0000FFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,10,0,2,60,60,415,1",
        "", "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    def ts(sec):
        m = int(sec // 60); s = sec - m * 60
        return f"0:{m:02d}:{s:05.2f}"
    i = 0
    while i < len(words):
        chunk = words[i:i+3]
        if len(chunk) == 3 and chunk[0][0].endswith((".", ",", "?", "!")):
            chunk = words[i:i+1]
        elif len(chunk) >= 2 and chunk[1][0].endswith((".", ",", "?", "!")):
            chunk = words[i:i+2]
        text = " ".join(w[0] for w in chunk)
        s_t = chunk[0][1]; e_t = chunk[-1][2] + 0.04
        lines.append(f"Dialogue: 0,{ts(s_t)},{ts(e_t)},Ricks,,0,0,0,,{text}")
        i += len(chunk)
    open(ass_path, "w", encoding="utf-8").write("\n".join(lines))

    # Build shot list with 4-frame cross-dissolves at location/time jumps & 1 hard cut at climax!
    total_f = int(math.ceil(end_t * FPS))
    boundaries = [
        int(shots["s1_hook_trench"] * FPS),
        int(shots["s2_mock_officer"] * FPS),
        int(shots["s3_workshop"] * FPS),
        int(shots["s4_cutaway_steel"] * FPS),
        int(shots["s5_night_swap"] * FPS),
        int(shots["s6_enemy_blind"] * FPS),
        int(shots["s7_sunset_payoff"] * FPS),
        total_f,
    ]
    shot_specs = [
        {"start": boundaries[0], "end": boundaries[1]},
        {"start": boundaries[1], "end": boundaries[2], "transition": "dissolve", "frames": 4},
        {"start": boundaries[2], "end": boundaries[3], "transition": "dissolve", "frames": 5},
        {"start": boundaries[3], "end": boundaries[4], "transition": "dissolve", "frames": 5},
        {"start": boundaries[4], "end": boundaries[5], "transition": "dissolve", "frames": 5},
        {"start": boundaries[5], "end": boundaries[6], "transition": "dissolve", "frames": 4},
        {"start": boundaries[6], "end": boundaries[7], "transition": "hard",     "frames": 0},
    ]
    audio_p = os.path.join(PUB, "bed.wav") if os.path.exists(os.path.join(PUB, "bed.wav")) else os.path.join(PUB, "voice.wav")
    out_mp4 = os.path.join(OUT, "s06_fake_tree_cycles.mp4")
    encode_shots_with_dissolve(shot_specs, FRAMES, out_mp4, audio_path=audio_p, ass_path=ass_path, fps=FPS)
    print("[DONE] Encoded:", out_mp4)

if "--in-blender" in sys.argv:
    run_blender(storyboard_only="--storyboard" in sys.argv, preview_mode="--preview" in sys.argv)
else:
    words, shots, end_t = parse_timeline()
    generate_rigs(words, shots, end_t, fast_sb="--fast-sb" in sys.argv)
    blender_exe = r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
    extra = ["--in-blender"]
    if "--storyboard" in sys.argv: extra.append("--storyboard")
    if "--fast-sb" in sys.argv: extra.append("--fast-sb")
    if "--preview" in sys.argv: extra.append("--preview")
    subprocess.run([blender_exe, "--background", "--python", __file__, "--"] + extra, check=True)
    if "--full" in sys.argv:
        build_captions_and_encode(words, shots, end_t)
