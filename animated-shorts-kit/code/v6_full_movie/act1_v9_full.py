"""ACT 1 V9 DYNAMIC ANIMATION CINEMA (f0000-f0299, 10.0s @ 30fps):
- PART 1 (f0000-f0175): Continuous 1-Take Battlefield Sequence!
  * Shot 1A (f0000-f0037): V9 Dynamic-Rigged British Soldier executing full 2-Chop Axe Choreography!
    - Intact tree (f0000-f0007) -> Overhead Chop #1 + 3D Smear Fan + Instant V-Notch Carve + 22 Tumbling Chips (f0008)
    - Low Backswing Recovery Arc w/ Wide Smear Fan (f0013-f0015) -> Wind-Up #2 (f0016-f0022)
    - Exertion Chop #2 (`face_angry_exert`, eyes squeezed shut) + Diagonal Bark Crack + 28 Chips (f0025-f0031)
    - Tree Severance & End-Over-End Cartoon Sky Launch (f0032-f0046)
  * Shot 1B (f0038-f0109): ZERO POP-SWAP! Exact same soldier plants his axe blade straight into mud (f0040-f0044),
    watches 16-gore blimp lower hollow riveted fake tree onto stump (f0046-f0069), flinches on f0070 heavy touchdown
    dust ring + 6f impact shake, looks wide-eyed UP at exact f0079 J-hook/V-sling detachment, rests BOTH hands on
    planted axe handle, and holds iconic smug smirk with 2-frame blink (f0098)!
  * Shot 1C (f0110-f0175): High-speed Reverse Crane Pullback revealing symmetrical No Man's Land (near barbed-wire
    pickets, wooden X-barricades, crater puddles, lone fake tree dead center, far sandbag trench & telegraph poles)!
- PART 2 (f0176-f0299): RESTORED MISSING SHOT 2 — Hard Cut Into Sunlit German Trench!
  * Two V9 Dynamic-Rigged German Stahlhelm soldiers standing squarely on 2-high stacked CC0 olive ammo crates!
  * Turn-taking micro-acting (NO narrator lip-sync): Left soldier gestures & chats (f0176-f0208) -> Right soldier
    gestures back (f0211-f0225) -> 3-frame comedic wide-eyed `OO` beat + helmet pop (f0226-f0228) -> deadpan arm drop
    + synchronized 2-frame blink (f0239)!
  * Smooth S-curve lateral pan right past both soldiers, wooden loophole firing-box & CC0 wooden trench ladder,
    centering ominously on the lone dead fake tree across No Man's Land (f0235-f0299)!

Usage:
  blender -b --factory-startup --python-exit-code 1 --python act1_v9_full.py -- audit10fps
  blender -b --factory-startup --python-exit-code 1 --python act1_v9_full.py -- full
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler, Matrix

MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
if MOVIE_DIR not in sys.path:
    sys.path.insert(0, MOVIE_DIR)

import v6_core as v6
import v7_studio_engine as v7
import v8_density_dressing as v8
import v8_smart_director as sd
import v9_anim_rig as v9
import v9_env_lookdev as v9env

RAW_AUDIT_DIR = r"E:\remotion-tmp\v9_act1_audit_raw"
RAW_FULL_DIR = r"E:\remotion-tmp\v9_act1_full_raw"
os.makedirs(RAW_AUDIT_DIR, exist_ok=True)
os.makedirs(RAW_FULL_DIR, exist_ok=True)


# ==================== SHARED HELPERS FOR ACT 1 V9 ====================

def _make_animated_smoke_column(name, loc, scale_base, smoke_mat, f_start, f_end, drift_x=0.9, drift_z=0.55):
    """Distant battlefield smoke column with gentle continuous rising/drifting billow motion."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    for pi in range(5):
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=16, ring_count=12, radius=scale_base * (0.72 + pi * 0.26),
            location=(pi * 0.68, pi * 0.18, pi * 0.58)
        )
        sp = bpy.context.active_object
        sp.name = f"{name}_Puff_{pi}"
        sp.parent = root
        sp.visible_shadow = False
        sp.scale = (1.32, 0.88, 0.72)
        for p in sp.data.polygons:
            p.use_smooth = True
        sp.data.materials.append(smoke_mat)
        # Subtle upward-right billow drift over shot duration
        p0 = Vector((pi * 0.68, pi * 0.18, pi * 0.58))
        p1 = p0 + Vector((drift_x * (0.6 + 0.15 * pi), 0.0, drift_z * (0.6 + 0.12 * pi)))
        v6.key_loc(sp, f_start, p0)
        v6.key_loc(sp, f_end, p1)
    return root


def _make_gnarled_hero_tree_v9(name, bark_mat, pale_cut_mat=None, loc=(0, 0, 0), height=4.75, mode="intact"):
    """Sculpted Organic Ricks-Clips Dead Battlefield Tree matching 1080p `act1_chop_f0008.png` & `act1_blimp_f0062.png`:
    - Wide fluted root flare (`r=0.72m`) -> slender organic waist (`r=0.37m`) -> flaring gnarled knot crown (`r=0.56m`)
      topped by 5 sculpted jagged broken limb stubs pointing upward/outward at natural angles!
    - `mode="intact"`: solid trunk (`f0000..f0007`)
    - `mode="v_notch"`: TRUE deep 72% triangular V-notch carved cleanly out of right side (`z=0.78..1.24`),
      with flat bright wood horizontal floor & angled roof so sky is clearly visible through the cut!
    - `mode="upper_launch"`: starts cleanly at cylindrical cut waist (`r=0.39m`, ZERO root flare at bottom!)
      capped with bright circular sawn wood underside for `f0032..f0047` sky launch!
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    bm = bmesh.new()
    uv_l = bm.loops.layers.uv.new("UVMap")
    n_u, n_v = 96, 52
    rings = []

    is_upper = (mode == "upper_launch")
    is_notch = (mode == "v_notch")

    for iv in range(n_v + 1):
        v = iv / float(n_v)  # 0..1
        z = v * height

        if is_upper:
            r_base = 0.40 - 0.05 * math.sin(v * math.pi * 0.72) + 0.16 * (max(0.0, (v - 0.74) / 0.26) ** 1.6)
        else:
            flare_bot = 0.34 * ((1.0 - min(1.0, v / 0.24)) ** 2.15)
            flare_top = 0.17 * (max(0.0, (v - 0.76) / 0.24) ** 1.65)
            waist = 0.38 - 0.03 * math.sin(v * math.pi)
            r_base = waist + flare_bot + flare_top

        bend_x = 0.09 * math.sin(v * math.pi * 0.95) - (0.04 * v if not is_upper else 0.0)
        bend_y = 0.04 * math.cos(v * math.pi * 1.1)

        notch_x_cap = 9.9
        if is_notch and 0.76 <= z <= 1.30:
            if z < 0.80:
                u_n = (z - 0.76) / 0.04
                notch_x_cap = 0.50 * (1.0 - u_n) + (-0.22) * u_n
            else:
                u_n = (z - 0.80) / 0.50
                notch_x_cap = -0.22 + 0.72 * (u_n ** 0.92)

        ring = []
        for iu in range(n_u):
            th = iu / float(n_u) * math.tau
            # 28 SHARP V-CREVICE BRAIDED BARK FURROWS (`abs(sin)^0.55` -> crisp dark grooves + sunlit flat bark strips!)
            twist = th + v * 0.72
            ridge_a = (abs(math.sin(twist * 14.0)) ** 0.55 - 0.52) * 0.078
            ridge_b = (abs(math.cos(twist * 23.0 - v * 2.6)) ** 0.65 - 0.50) * 0.036
            ridge_c = math.sin(twist * 37.0 + v * 4.2) * 0.014
            furrow = (ridge_a + ridge_b + ridge_c) * (1.22 - 0.28 * v)
            r = max(0.18, r_base + furrow)
            vx = bend_x + r * math.cos(th)
            vy = bend_y + r * math.sin(th)
            if is_notch and vx > notch_x_cap:
                vx = notch_x_cap
            ring.append(bm.verts.new((vx, vy, z)))
        rings.append(ring)

    for iv in range(n_v):
        z_mid = ((iv + 0.5) / float(n_v)) * height
        for iu in range(n_u):
            iu2 = (iu + 1) % n_u
            vs = (rings[iv][iu], rings[iv][iu2], rings[iv + 1][iu2], rings[iv + 1][iu])
            fc = bm.faces.new(vs)
            # Assign pale cut timber material cleanly to interior V-notch faces (ZERO poking-out cube edges!)
            if is_notch and pale_cut_mat is not None and 0.76 <= z_mid <= 1.28:
                avg_x = sum(vv.co.x for vv in vs) * 0.25
                if avg_x >= -0.23 and all(abs(vv.co.x - vs[0].co.x) < 0.08 for vv in vs) and vs[0].co.x < 0.42:
                    fc.material_index = 1
            for lp in fc.loops:
                co = lp.vert.co
                ang = math.atan2(co.y, co.x)
                lp[uv_l].uv = ((ang / math.tau) + 0.5, co.z * 0.55)

    bm.faces.new(rings[-1])
    if is_upper:
        bm.faces.new(list(reversed(rings[0])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(f"{name}_Mesh"); bm.to_mesh(me); bm.free()
    tr_o = bpy.data.objects.new(f"{name}_Trunk", me); bpy.context.collection.objects.link(tr_o)
    tr_o.parent = root
    for p in tr_o.data.polygons: p.use_smooth = True
    tr_o.data.materials.append(bark_mat)
    if pale_cut_mat is not None:
        tr_o.data.materials.append(pale_cut_mat)

    # 5 Sculpted Jagged Broken Crown Limb Stubs sticking organically upward/outward (`act1_chop_f0008.png`!)
    stub_specs = [
        ((-0.34, 0.08, height - 0.12), (0.14, -0.44, 0.20), 0.14, 0.065, 0.72),
        ((0.36, -0.06, height - 0.16), (-0.12, 0.48, -0.18), 0.13, 0.058, 0.66),
        ((-0.10, -0.24, height - 0.06), (0.36, -0.14, 0.10), 0.15, 0.072, 0.78),
        ((0.18, 0.24, height - 0.08), (-0.34, 0.22, -0.10), 0.14, 0.062, 0.68),
        ((-0.04, 0.04, height - 0.02), (0.06, -0.08, 0.0), 0.17, 0.085, 0.56),
    ]
    for si, (sloc, srot, r1, r2, sh) in enumerate(stub_specs):
        bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=r1, radius2=r2, depth=sh, location=(sloc[0], sloc[1], sloc[2] + sh * 0.42))
        st = bpy.context.active_object; st.name = f"{name}_Stub_{si}"; st.parent = root
        st.rotation_euler = Euler(srot, 'XYZ')
        for p in st.data.polygons: p.use_smooth = True
        st.data.materials.append(bark_mat)

    # Clean circular flat sawn bottom ledge tucked strictly INSIDE trunk radius (ZERO poking edges!)
    if is_notch and pale_cut_mat is not None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.40, depth=0.024, location=(0.04, 0.0, 0.782))
        nfl = bpy.context.active_object; nfl.parent = root; nfl.data.materials.append(pale_cut_mat)

    if is_upper and pale_cut_mat is not None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.39, depth=0.032, location=(0.0, 0.0, 0.015))
        cap_b = bpy.context.active_object; cap_b.parent = root; cap_b.data.materials.append(pale_cut_mat)
    return root


def _make_hollow_fake_tree_v9(name, bark_mat, steel_mat, iron_mat, loc, height=4.75):
    """Hero V9v3 Hollow Fake Tree matching ALL 4 Ricks Clips details (`act1_blimp_f0062.png` & `f0098 REF`!):
      1. Sculpted organic tapered silhouette + 5 broken crown limb stubs
      2. Recessed dark hollow underside cavity + bold bolted gunmetal iron base flange w/ 14 rivets
      3. Bold clearly legible horizontal iron seam strap at ~42% height (`z=1.95m`)
      4. Vertical riveted hinged-door seam strip running up right side + 2 dark circular peepholes!"""
    tree = _make_gnarled_hero_tree_v9(name, bark_mat, loc=loc, height=height, mode="intact")
    black_void = v6.a.make_matte_mat(f"{name}_HollowVoid", (0.015, 0.012, 0.016), (0.005, 0.004, 0.006), rough=0.95)

    # 1. Recessed dark hollow underside + sleek flush dark-patina base lip (tucked cleanly under bark flare, ZERO clunky tire!)
    seam_bark_m = v6.a.make_matte_mat(f"{name}_BarkSeam", (0.12, 0.088, 0.065), (0.04, 0.03, 0.02), rough=0.82)
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.58, depth=0.10, location=(0, 0, 0.04))
    cav = bpy.context.active_object; cav.parent = tree; cav.data.materials.append(black_void)
    bpy.ops.mesh.primitive_torus_add(major_segments=32, minor_segments=10, major_radius=0.61, minor_radius=0.016, location=(0, 0, 0.025))
    flange = bpy.context.active_object; flange.parent = tree; flange.data.materials.append(seam_bark_m)
    for p in flange.data.polygons: p.use_smooth = True

    # 2. Razor-fine flush horizontal waist seam (~40% height, convincingly disguised matching `REF f0098`!)
    bpy.ops.mesh.primitive_torus_add(major_segments=36, minor_segments=8, major_radius=0.398, minor_radius=0.0085, location=(0.06, 0.0, 1.92))
    hband = bpy.context.active_object; hband.parent = tree; hband.data.materials.append(seam_bark_m)
    for ri in range(10):
        ang = ri / 10.0 * math.tau
        bpy.ops.mesh.primitive_uv_sphere_add(segments=6, ring_count=4, radius=0.008,
                                             location=(0.06 + 0.405 * math.cos(ang), 0.405 * math.sin(ang), 1.92))
        rv = bpy.context.active_object; rv.parent = tree; rv.data.materials.append(iron_mat)

    # 3. Subtle narrow vertical hinged door seam strip running up front-right face of trunk
    ang_s = math.radians(-52.0)
    sx, sy = 0.06 + 0.395 * math.cos(ang_s), 0.395 * math.sin(ang_s)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx, sy, 1.95))
    vstrip = bpy.context.active_object; vstrip.parent = tree
    vstrip.scale = (0.018, 0.012, 3.25)
    vstrip.rotation_euler = Euler((0, 0, ang_s + math.pi / 2), 'XYZ')
    vstrip.data.materials.append(seam_bark_m)
    for rz in (0.65, 1.25, 2.45, 3.05):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=6, ring_count=4, radius=0.008,
                                             location=(0.06 + 0.403 * math.cos(ang_s), 0.403 * math.sin(ang_s), rz))
        rv = bpy.context.active_object; rv.parent = tree; rv.data.materials.append(iron_mat)

    # 4. Two dark circular observation peepholes near upper throat (`z ≈ 3.35m`)
    for ph_ang, ph_z in [(math.radians(-74.0), 3.32), (math.radians(-38.0), 3.42)]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.046, depth=0.06,
                                            location=(0.05 + 0.41 * math.cos(ph_ang), 0.41 * math.sin(ph_ang), ph_z))
        ph = bpy.context.active_object; ph.parent = tree
        ph.rotation_euler = Euler((math.pi / 2, 0, ph_ang + math.pi / 2), 'XYZ')
        ph.data.materials.append(black_void)
    return tree


def _make_ww1_olive_ammo_crate(name, loc, rot_deg=(0, 0, 0), w=0.52, d=0.42, h=0.54):
    """V11.2 100% Real-GLTF WW1 Olive-Drab Wooden Ammo Crate (`wooden_crate_01`) + Clean Stylized Matte-Toon Olive Shader!"""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler(tuple(math.radians(v) for v in rot_deg), 'XYZ')
    olive_m = v6.make_pbr_planks_mat(f"{name}_ToonOlive", tint=(0.24, 0.24, 0.14))
    cr = v10.spawn_v11_glb_instance(
        "wooden_crate_01", f"{name}_GLTF", loc=(0.0, 0.0, 0.0), rot_deg=(0, 0, 0),
        target_dims=(w, d, h), parent=root, override_mat=olive_m,
    )
    if cr:
        v6.add_solidify_ink(cr, thickness=0.005)
    return root


def _make_smooth_concrete_trench_wall(name, loc, length=18.0, height=2.12, concrete_mat=None):
    """V11 100% Real-GLTF/GLB Concrete Trench Retaining Wall (`concrete_road_barrier` + `pf_trench_plate` coping — ZERO giant flat slab cubes!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    coping_m = v6.make_hazed_matte(f"{name}_Coping", (0.14, 0.12, 0.12), rough=0.78, haze_amt=0.03)
    # Tile sculpted real Poly Haven `concrete_road_barrier` blocks cleanly edge-to-edge along `length`!
    n_blk = max(4, int(round(length / 2.2)))
    bw = length / float(n_blk)
    for bi in range(n_blk):
        bx = -length * 0.5 + (bi + 0.5) * bw
        v10.spawn_v11_glb_instance(
            "concrete_road_barrier", f"{name}_Block_{bi}", loc=(bx, 0.0, 0.0), rot_deg=(0, 0, 0),
            target_dims=(bw + 0.04, 0.44, height), parent=root, override_mat=concrete_mat,
        )
    # Real `pf_trench_plate` parapet coping beam crowning top edge
    for ci in range(max(4, int(round(length / 2.8)))):
        cw = length / float(max(4, int(round(length / 2.8))))
        cx = -length * 0.5 + (ci + 0.5) * cw
        v10.spawn_v11_glb_instance(
            "pf_trench_plate", f"{name}_Coping_{ci}", loc=(cx, -0.02, height + 0.02),
            rot_deg=(0, 0, 0), target_dims=(cw + 0.04, 0.30, 0.075),
            parent=root, center_z=True, override_mat=coping_m,
        )
    return root


def _make_flat_cut_stump_v9(name, bark_mat, pale_cut_mat, loc, height=0.78):
    """Crisp flat-sawn flared tree stump (f0032..f0070 REF!): fluted roots flaring to ground,
    cleanly bisected at `height` with a concentric bright sawn-timber top disc (ZERO spiky crown twigs!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    bm = bmesh.new()
    uv_l = bm.loops.layers.uv.new("UVMap")
    n_u, n_v = 48, 14
    rings = []
    for iv in range(n_v + 1):
        v = iv / float(n_v)
        z = v * height
        # Wide root flare at bottom tapering cleanly to solid trunk waist at cut plane
        base_r = 0.46 + 0.30 * ((1.0 - v) ** 2.1)
        ring = []
        for iu in range(n_u):
            th = iu / float(n_u) * math.tau
            flute = (0.065 * math.sin(th * 9.0 + v * 1.4) +
                     0.038 * math.cos(th * 15.0 - v * 2.2) +
                     0.022 * math.sin(th * 23.0)) * (1.25 - 0.55 * v)
            r = base_r + flute
            ring.append(bm.verts.new((r * math.cos(th), r * math.sin(th), z)))
        rings.append(ring)
    for iv in range(n_v):
        for iu in range(n_u):
            iu2 = (iu + 1) % n_u
            fc = bm.faces.new((rings[iv][iu], rings[iv][iu2], rings[iv + 1][iu2], rings[iv + 1][iu]))
            for lp in fc.loops:
                co = lp.vert.co
                ang = math.atan2(co.y, co.x)
                lp[uv_l].uv = ((ang / math.tau) + 0.5, co.z * 0.65)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(f"{name}_Mesh"); bm.to_mesh(me); bm.free()
    st = bpy.data.objects.new(f"{name}_Bark", me); bpy.context.collection.objects.link(st)
    st.parent = root
    for p in st.data.polygons: p.use_smooth = True
    st.data.materials.append(bark_mat)

    # Crisp flat-sawn golden wood top cap with subtle concentric ring bump
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.47, depth=0.024, location=(0.0, 0.0, height - 0.008))
    cap = bpy.context.active_object; cap.name = f"{name}_SawnTop"; cap.parent = root
    cap.data.materials.append(pale_cut_mat)
    return root


def _make_hero_axe_v9(name, steel_mat=None, axe_wood_mat=None):
    """High-Poly Sculpted Studio 3D Felling Axe matching 1080p Ricks Clips (`crop_char_chop.png` & `crop_bark_vnotch.png`):
    - ZERO chunky black Solidify ink outline (pure sleek 3D studio prop!)
    - Slender elliptical S-curved hickory handle (`1.64m` long, `r=0.014..0.021m`) w/ ergonomic fawn's-foot butt swell
      textured with real CC0 Poly Haven `wooden_axe` wood grain + normal bump!
    - Subsurf-smoothed forged dark blued-steel felling head: rounded eye collar, concave swept cheeks,
      gracefully flared curved crescent bit, gleaming honed-steel bevel edge, and protruding top wood eye-wedge!
    Local axis: Z = -0.78 (butt palm swell) .. +0.74 (head eye center) .. +0.86 (top wood wedge).
    Blade cutting edge faces `-X` (bit tip at `x = -0.225, z = 0.72`).
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)

    # 1. CLEAN STYLIZED GOLDEN-HICKORY WOOD HANDLE (pure procedural painterly grain — ZERO photo-PBR scan!)
    wood_m = bpy.data.materials.new(f"{name}_HickoryStylized")
    wood_m.use_nodes = True; nt = wood_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (12.0, 12.0, 1.4)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    n_grain = nt.nodes.new("ShaderNodeTexNoise")
    n_grain.inputs["Scale"].default_value = 2.6; n_grain.inputs["Detail"].default_value = 3.0; n_grain.inputs["Distortion"].default_value = 0.55
    nt.links.new(mp.outputs["Vector"], n_grain.inputs["Vector"])
    mix_w = nt.nodes.new("ShaderNodeMix"); mix_w.data_type = 'RGBA'
    mix_w.inputs["A"].default_value = (0.64, 0.38, 0.14, 1.0)
    mix_w.inputs["B"].default_value = (0.88, 0.60, 0.24, 1.0)
    nt.links.new(n_grain.outputs["Fac"], mix_w.inputs["Factor"])
    nt.links.new(mix_w.outputs["Result"], bsdf.inputs["Base Color"])
    bmp_w = nt.nodes.new("ShaderNodeBump"); bmp_w.inputs["Strength"].default_value = 0.06; bmp_w.inputs["Distance"].default_value = 0.004
    nt.links.new(n_grain.outputs["Fac"], bmp_w.inputs["Height"])
    nt.links.new(bmp_w.outputs["Normal"], bsdf.inputs["Normal"])
    bsdf.inputs["Roughness"].default_value = 0.52
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.24
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # 2. FORGED DARK BLUED-STEEL CHEEKS + GLEAMING HONED SILVER BEVEL EDGE!
    forged_m = bpy.data.materials.new(f"{name}_ForgedSteel")
    forged_m.use_nodes = True; ntf = forged_m.node_tree; ntf.nodes.clear()
    of = ntf.nodes.new("ShaderNodeOutputMaterial"); bf = ntf.nodes.new("ShaderNodeBsdfPrincipled")
    tcf = ntf.nodes.new("ShaderNodeTexCoord")
    nf = ntf.nodes.new("ShaderNodeTexNoise"); nf.inputs["Scale"].default_value = 32.0; nf.inputs["Detail"].default_value = 6.0
    ntf.links.new(tcf.outputs["Object"], nf.inputs["Vector"])
    mf_mix = ntf.nodes.new("ShaderNodeMix"); mf_mix.data_type = 'RGBA'
    mf_mix.inputs["A"].default_value = (0.045, 0.052, 0.072, 1.0)
    mf_mix.inputs["B"].default_value = (0.115, 0.128, 0.160, 1.0)
    ntf.links.new(nf.outputs["Fac"], mf_mix.inputs["Factor"])
    ntf.links.new(mf_mix.outputs["Result"], bf.inputs["Base Color"])
    bf.inputs["Metallic"].default_value = 0.84; bf.inputs["Roughness"].default_value = 0.34
    if "Coat Weight" in bf.inputs:
        bf.inputs["Coat Weight"].default_value = 0.25; bf.inputs["Coat Roughness"].default_value = 0.18
    bmpf = ntf.nodes.new("ShaderNodeBump"); bmpf.inputs["Strength"].default_value = 0.06
    ntf.links.new(nf.outputs["Fac"], bmpf.inputs["Height"]); ntf.links.new(bmpf.outputs["Normal"], bf.inputs["Normal"])
    ntf.links.new(bf.outputs["BSDF"], of.inputs["Surface"])

    honed_m = v6.a.make_metal_mat(f"{name}_HonedEdge", (0.72, 0.76, 0.82), 0.95, 0.16)

    # 3. LOFTED SLIM ELLIPTICAL S-CURVED HICKORY HANDLE (`Z = -0.64 .. +0.76`, 1.40m exact Ricks ratio!)
    bm_h = bmesh.new()
    uv_h = bm_h.loops.layers.uv.new("UVMap")
    n_z, n_r = 36, 18
    h_rings = []
    for iz in range(n_z + 1):
        u = iz / float(n_z)  # 0=butt(-0.64) .. 1=top eye(+0.76)
        z = -0.64 + u * 1.40
        # Classic American felling axe S-curve in X + fawn's-foot butt swell at bottom!
        curve_x = (
            0.022 * math.sin((u - 0.18) * math.pi * 1.65) * (1.0 - max(0.0, (u - 0.72) / 0.28))
            + (0.020 * ((1.0 - min(1.0, u / 0.12)) ** 2.0))
        )
        swell_butt = 1.0 + 0.42 * ((1.0 - min(1.0, u / 0.11)) ** 2.0)
        swell_eye = 1.0 + 0.24 * max(0.0, (u - 0.82) / 0.18)
        rx = 0.020 * swell_butt * swell_eye
        ry = 0.013 * (1.0 + 0.18 * ((1.0 - min(1.0, u / 0.11)) ** 2.0))
        ring = []
        for ir in range(n_r):
            th = ir / float(n_r) * math.tau
            ring.append(bm_h.verts.new((curve_x + rx * math.cos(th), ry * math.sin(th), z)))
        h_rings.append(ring)
    for iz in range(n_z):
        for ir in range(n_r):
            ir2 = (ir + 1) % n_r
            fc = bm_h.faces.new((h_rings[iz][ir], h_rings[iz][ir2], h_rings[iz + 1][ir2], h_rings[iz + 1][ir]))
            u0, u1 = iz / float(n_z), (iz + 1) / float(n_z)
            v0, v1 = ir / float(n_r), (ir + 1) / float(n_r)
            for lp, uv in zip(fc.loops, [(v0, u0), (v1, u0), (v1, u1), (v0, u1)]):
                lp[uv_h].uv = uv
    bm_h.faces.new(list(reversed(h_rings[0])))
    bm_h.faces.new(h_rings[-1])
    bmesh.ops.recalc_face_normals(bm_h, faces=bm_h.faces)
    me_h = bpy.data.meshes.new(f"{name}_HandleMesh"); bm_h.to_mesh(me_h); bm_h.free()
    hdl = bpy.data.objects.new(f"{name}_Handle", me_h); bpy.context.collection.objects.link(hdl)
    hdl.parent = root
    for p in hdl.data.polygons: p.use_smooth = True
    hdl.data.materials.append(wood_m)

    # 4. HIGH-POLY SCULPTED FORGED-STEEL FELLING AXE HEAD (Centered around eye Z=+0.66!)
    bm_b = bmesh.new()
    stations = [
        (0.042,  0.614, 0.706, 0.019, 0),   # Poll back face
        (0.034,  0.610, 0.710, 0.023, 0),   # Poll shoulder bevel
        (0.006,  0.606, 0.714, 0.026, 0),   # Eye socket widest cheeks (hugs wooden handle!)
        (-0.024, 0.604, 0.716, 0.023, 0),   # Front of eye collar
        (-0.060, 0.594, 0.724, 0.016, 0),   # Concave cheek taper
        (-0.104, 0.572, 0.736, 0.012, 0),   # Flaring beard & toe
        (-0.150, 0.542, 0.748, 0.0088, 0),  # Wide blade flare
        (-0.186, 0.522, 0.756, 0.0056, 1),  # Start of gleaming honed bevel strip!
        (-0.214, 0.526, 0.752, 0.0020, 1),  # Curved crescent cutting bit apex!
    ]
    n_z_prof = 12
    b_rings = []
    for sx, zb, zt, hy, _ in stations:
        # Cross-section loop around blade height: right cheek up -> top spine -> left cheek down -> bottom beard
        # For curved crescent edge at the cutting tip, bow `x` slightly forward near mid-blade!
        ring = []
        # Front-to-back cheek ellipse profile along Z (n_z_prof points on +Y side, then n_z_prof on -Y side)
        pts_ring = []
        for k in range(n_z_prof + 1):
            v = k / float(n_z_prof)  # 0=bottom .. 1=top
            z = zb + (zt - zb) * v
            # Convex crescent arc stronger near blade edge (`sx < -0.10`)
            bow_factor = max(0.0, (-sx - 0.06) / 0.16)
            x_cur = sx - 0.024 * bow_factor * math.sin(v * math.pi)
            # Subtle convex cheek profile (slightly thicker at mid-height, sleekly beveled top/bottom!)
            cy_f = 0.65 + 0.35 * math.sin(v * math.pi)
            pts_ring.append((x_cur, hy * cy_f, z))
        for k in range(n_z_prof, -1, -1):
            v = k / float(n_z_prof)
            z = zb + (zt - zb) * v
            bow_factor = max(0.0, (-sx - 0.06) / 0.16)
            x_cur = sx - 0.024 * bow_factor * math.sin(v * math.pi)
            cy_f = 0.65 + 0.35 * math.sin(v * math.pi)
            pts_ring.append((x_cur, -hy * cy_f, z))
        for pt in pts_ring:
            ring.append(bm_b.verts.new(pt))
        b_rings.append(ring)

    n_loop = len(b_rings[0])
    for si in range(len(b_rings) - 1):
        mat_i = 1 if stations[si + 1][4] == 1 else 0
        for ki in range(n_loop):
            ki2 = (ki + 1) % n_loop
            fc = bm_b.faces.new((b_rings[si][ki], b_rings[si][ki2], b_rings[si + 1][ki2], b_rings[si + 1][ki]))
            fc.material_index = mat_i
    # Cap poll back and razor cutting edge cleanly
    f_poll = bm_b.faces.new(list(reversed(b_rings[0])))
    f_poll.material_index = 0
    f_bit = bm_b.faces.new(b_rings[-1])
    f_bit.material_index = 1
    bmesh.ops.recalc_face_normals(bm_b, faces=bm_b.faces)

    me_b = bpy.data.meshes.new(f"{name}_BladeMesh"); bm_b.to_mesh(me_b); bm_b.free()
    bld = bpy.data.objects.new(f"{name}_Head", me_b); bpy.context.collection.objects.link(bld)
    bld.parent = root
    for p in bld.data.polygons: p.use_smooth = True
    bld.data.materials.append(forged_m)
    bld.data.materials.append(honed_m)
    sub = bld.modifiers.new("SmoothSubsurf", 'SUBSURF')
    sub.levels = 2; sub.render_levels = 2
    return root


def _make_straight_trench_ladder(name, loc, height=2.35, width=0.52, num_rungs=8, rot_deg=(-12, 0, 0), wood_mat=None):
    """Authentic WW1 straight timber leaning trench ladder matching `act1_trench_f0195.png` (NOT splayed step-ladder!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler(tuple(math.radians(v) for v in rot_deg), 'XYZ')
    for sx in (-width * 0.5, width * 0.5):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx, 0.0, height * 0.5))
        rail = bpy.context.active_object; rail.parent = root; rail.scale = (0.048, 0.068, height)
        bv = rail.modifiers.new("Bevel", 'BEVEL'); bv.width = 0.008; bv.segments = 2
        rail.data.materials.append(wood_mat)
    for ri in range(num_rungs):
        rz = 0.20 + (ri / float(max(1, num_rungs - 1))) * (height - 0.36)
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.020, depth=width - 0.02, location=(0.0, 0.0, rz))
        rg = bpy.context.active_object; rg.parent = root; rg.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
        for p in rg.data.polygons: p.use_smooth = True
        rg.data.materials.append(wood_mat)
    return root


def _make_j_hook_and_sling(name, iron_mat, rope_mat):
    """3D Black Iron J-Hook + separate dynamic cable (never pierces blimp hull!) + detachable V-sling (`f0079`)."""
    hook_root = bpy.data.objects.new(f"{name}_JHook", None)
    bpy.context.collection.objects.link(hook_root)

    cd = bpy.data.curves.new(f"{name}_HookCurve", 'CURVE')
    cd.dimensions = '3D'; cd.bevel_depth = 0.024; cd.bevel_resolution = 5; cd.use_fill_caps = True
    sp = cd.splines.new('NURBS')
    pts = [(0.0, 0.0, 0.32), (0.0, 0.0, 0.10), (0.02, 0.0, -0.04),
           (-0.08, 0.0, -0.14), (-0.17, 0.0, -0.06), (-0.16, 0.0, 0.05)]
    sp.points.add(len(pts) - 1)
    for i, pt in enumerate(pts):
        sp.points[i].co = (*pt, 1.0)
    sp.use_endpoint_u = True; sp.order_u = 3
    ho = bpy.data.objects.new(f"{name}_HookMesh", cd)
    bpy.context.collection.objects.link(ho); ho.parent = hook_root
    ho.data.materials.append(iron_mat)

    # Independent dynamic cable cylinder (unit height=1.0, scaled exactly between gondola pulley & J-hook every frame!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.015, depth=1.0, location=(0.0, 0.0, 0.0))
    cab = bpy.context.active_object; cab.name = f"{name}_DynCable"
    cab.data.materials.append(rope_mat)

    sling_root = bpy.data.objects.new(f"{name}_VSling", None)
    bpy.context.collection.objects.link(sling_root)
    cd_v = bpy.data.curves.new(f"{name}_SlingCurve", 'CURVE')
    cd_v.dimensions = '3D'; cd_v.bevel_depth = 0.014; cd_v.resolution_u = 6
    for sx in (-0.36, 0.36):
        spv = cd_v.splines.new('POLY'); spv.points.add(1)
        spv.points[0].co = (0.0, 0.0, 0.72, 1.0)
        spv.points[1].co = (sx, 0.0, -0.08, 1.0)
    vo = bpy.data.objects.new(f"{name}_SlingMesh", cd_v)
    bpy.context.collection.objects.link(vo); vo.parent = sling_root
    vo.data.materials.append(rope_mat)
    return hook_root, sling_root, cab


# ==================== PART 1: SHOT 1A + 1B + 1C (f0000..f0175) ====================

def build_act1_part1(w=720, h=1280, samples=28, motion_blur=True):
    """V9 Continuous 1-Take Battlefield (f0000..f0175): 2 Chops -> Tree Launch -> Axe Plant ->
    Blimp Drop -> f0070 Slam Dust -> f0079 J-Hook Release -> Hero Smug Hold -> Grand Aerial Pullback!"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 0
    sc.frame_end = 175

    v9env.setup_v9_day_world(glossy_reflects_sky=True, env_strength=0.36, vivid_cobalt=True)
    # Front-left sunlit golden-hour key illuminating BOTH hero tree bark & British soldier cleanly (`REF f0004..f0034`!)
    sun_day = v6.add_sun("V9_Act1Sun", rot_deg=(54, 10, -52), energy=6.8, col_rgb=(1.0, 0.84, 0.52), angle_deg=3.2)

    haze_day = (0.74, 0.79, 0.90)
    bark_mat = v9env.make_v9_crisp_bark_mat("V9_Act1Bark", ridge_col=(0.88, 0.75, 0.50),
                                            crevice_col=(0.032, 0.025, 0.030), haze_col=haze_day)
    mud_mat = v9env.make_v9_wet_clay_puddle_mat("V9_Act1UnifiedClayMud", puddle_z=-0.145,
                                                dry_col=(0.185, 0.095, 0.058), wet_col=(0.048, 0.030, 0.032),
                                                water_col=(0.040, 0.056, 0.088), haze_col=haze_day, haze_amt=0.38,
                                                water_rough=0.14, coat_weight=0.42, coat_rough=0.14)
    dark_wood = v6.make_hazed_matte("V9_Act1DarkWood", (0.20, 0.13, 0.08), 0.88, haze_day, 12, 55, 0.42)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V9_Act1Bags", tint=(0.76, 0.66, 0.48), haze_col=haze_day, haze_amt=0.38)
    steel_mat = v6.a.make_metal_mat("V9_Act1Steel", (0.24, 0.28, 0.34), 0.82, 0.26)
    iron_mat = v6.a.make_metal_mat("V9_Act1Iron", (0.12, 0.14, 0.18), 0.86, 0.30)
    pale_cut = v9env.make_v9_wood_rings_mat("V9_FreshCut", light_col=(0.94, 0.80, 0.50), dark_col=(0.56, 0.38, 0.18))
    axe_wood = v6.a.make_matte_mat("V9_AxeWood", (0.90, 0.66, 0.28), (0.52, 0.34, 0.14), rough=0.66)

    fg_list, mg_list, bg_list = [], [], []

    # 1. UNIFIED HEIGHT-BLENDED FLANDERS VELVETY CLAY & SCATTERED ORGANIC CRATER PUDDLES (`REF f0052/f0126/f0155`!)
    terrain = v8.make_cratered_battlefield_terrain(
        "V9_Act1CraterMud", mat=mud_mat, size_x=78.0, size_y=78.0, center=(0.0, 8.0), nx=128, ny=128,
        flat_zone_xy=(-2.6, 2.8, -1.6, 2.8),
        craters=[
            (0.6, -3.1, 2.1, 0.23),    # Recessed organic mirror puddle in front of hero (`f0052/f0072`!)
            (-3.8, -5.0, 1.85, 0.22), (3.8, -4.6, 2.0, 0.22), (-1.4, -7.8, 1.9, 0.22),
            (2.2, -8.4, 1.75, 0.21), (-5.8, -9.2, 2.1, 0.23), (5.6, -9.6, 2.0, 0.22),
            (-4.2, 5.2, 2.2, 0.23), (4.0, 5.8, 2.3, 0.23), (-1.2, 9.2, 2.4, 0.23),
            (5.8, 12.0, 2.5, 0.24), (-6.8, 12.8, 2.6, 0.24), (0.8, 16.0, 2.4, 0.23),
        ],
        ridge_y=26.0, ridge_amp=0.20, seed=1916
    )
    # Sculpted curved wheel-rut tracks + organic irregular mud-sheet breakup so puddles are jagged WWI pools (ZERO round bowls!)
    for v in terrain.data.vertices:
        if not (-2.6 <= v.co.x <= 2.8 and -1.6 <= v.co.y <= 2.8):
            vx, vy = v.co.x, v.co.y
            v.co.z += (0.068 * math.sin(vx * 0.72 + vy * 0.48) * math.cos(vx * 0.42 - vy * 0.86)
                       + 0.042 * math.sin(vx * 1.45 - vy * 1.15))
        if -12.0 < v.co.y < -3.0:
            rut_d = abs((v.co.x + 2.4) - 0.18 * (v.co.y + 7.5) ** 2)
            if rut_d < 0.38:
                v.co.z -= 0.065 * (1.0 - rut_d / 0.38)
            elif rut_d < 0.72:
                v.co.z += 0.055 * math.sin((rut_d - 0.38) / 0.34 * math.pi)
    terrain.data.update()
    mg_list.append(terrain)

    # CINEMATIC FOREGROUND CLOUD-SHADOW GOBO (Active strictly during `f0036..f0089` Blimp Wide Shot — OFF for `f0098/f0126/f0155`!)
    bpy.context.view_layer.update()
    sun_to_sky = (sun_day.matrix_world.to_3x3() @ Vector((0.0, 0.0, 1.0))).normalized()
    fg_gobo = v9env.add_v9_shadow_gobo("V9_FgCloudShadowGobo",
                                       loc=Vector((0.0, -7.8, 0.0)) + sun_to_sky * 18.0,
                                       scale=(52.0, 12.4, 1.0))
    v6.key_vis_tree(fg_gobo, 0, False)
    v6.key_vis_tree(fg_gobo, 36, True)
    v6.key_vis_tree(fg_gobo, 90, False)

    # 2. DELICATE LOW HAZY FARMLAND HORIZON + WAR-TORN SKYLINE SILHOUETTE + DISTANT FARMHOUSES + SOFT MISTY WAR SMOKE (`REF f0004..f0155`!)
    bg_list.append(v9env.make_v9_farmland_horizon_band("V9_Act1FarmlandHorizon", y_start=44.0, y_end=250.0, x_half=240.0, z_base=0.18, z_rise=1.45, side=1, haze_col=haze_day, albedo_mult=0.66))
    bg_list.append(v9env.make_v9_distant_war_skyline("V9_Act1WarSkyline", y_dist=54.0, z_base=0.12, haze_col=haze_day, seed=1916, x_range=(-28.0, 28.0)))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_Act1EuroVillageL", loc=(-19.0, 76.0, 0.35), rot_z_deg=12.0, scale=0.38, include_church=True, haze_col=haze_day))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_Act1EuroVillageR", loc=(18.5,  78.0, 0.38), rot_z_deg=-14.0, scale=0.36, include_church=True, haze_col=haze_day))
    bg_list.append(v9env.make_v9_diagonal_smoke_plume("V9_DiagSmokeL", (-12.5, 64.0, 4.0), length=9.5, radius=1.75,
                                                      tilt_deg=38.0, col_rgb=(0.68, 0.68, 0.78), density=0.48, f_start=0, f_end=175))
    bg_list.append(v9env.make_v9_diagonal_smoke_plume("V9_DiagSmokeR", (13.8, 68.0, 4.8), length=11.5, radius=2.10,
                                                      tilt_deg=29.0, col_rgb=(0.72, 0.72, 0.82), density=0.40, f_start=0, f_end=175))

    # Dense multi-row wooden barbed-wire pickets + X-barricades across No Man's Land!
    bg_list.append(v9env.make_v9_dense_wire_field("V9_Act1WireField", y_rows=[6.0, 9.2, 13.0],
                                                  x_range=(-16.0, 18.0), base_z=0.0, haze_col=haze_day, seed=1916))

    # Near trench perimeter placed cleanly BEHIND the f0060 wide blimp camera (y=-12.8) so it ONLY enters during f0140..f0175 crane-up!
    for bx in (-8.4, -5.2, -2.0, 1.4, 4.6, 7.8):
        fg_list.append(v8.make_chevaux_de_frise(f"V9_NearX_{bx:.1f}", loc=(bx, -13.6, 0.0), length=2.6, rot_z_deg=4, wood_mat=dark_wood))
    fg_list.append(v6.make_concertina_barbed_wire("V9_NearWireL", loc=(-5.2, -16.2, 0.02), length=9.5, n_coils=22, radius=0.36))
    fg_list.append(v6.make_concertina_barbed_wire("V9_NearWireR", loc=(4.8, -16.2, 0.02), length=9.5, n_coils=22, radius=0.36))

    # Far opposing trench parapet spanning edge-to-edge + far X-fences + CONNECTED CC0 TELEGRAPH POLE LINE!
    for bx in (-8.5, -5.2, -2.0, 1.8, 5.0, 8.2):
        mg_list.append(v8.make_chevaux_de_frise(f"V9_FarX_{bx:.1f}", loc=(bx, 7.2, 0.0), length=2.5, rot_z_deg=-6, wood_mat=dark_wood))
    bg_list.append(v6.make_highpoly_sandbag_wall("V9_FarTrenchParapet", loc=(0.0, 12.6, 0.0),
                                                 cols_range=range(-26, 27), rows_count=3, bag_mat=bag_mat,
                                                 step_x=0.60, step_z=0.185, jitter_seed=1916, subsurf_lvl=1))
    bg_list.append(v9env.make_v9_connected_telegraph_line(
        "V9_Act1CC0TeleLine",
        pts_xyz=[(-20.0, 19.5, 0.05), (-10.0, 20.0, 0.08), (0.0, 20.2, 0.10), (10.0, 19.8, 0.08), (20.0, 19.4, 0.05)],
        height=4.4, darken_mult=0.55
    ))
    # V10 Real CC0 Poly Haven Battlefield Props (`old_military_crate`, `dead_tree_trunk_02`, `dead_quiver_trunk`, `tree_stump_01`, `namaqualand_boulder_02`!)
    import v10_real3d_kit as v10
    for aid, nm, loc_p, rot_p, th_p, dk_p, keep_s in [
        ("old_military_crate",     "V10_Act1Crate1",   (2.15,  5.6,  0.0),  (0, 0,  22), 0.44, 0.66, ["_a"]),
        ("ammo_box",               "V9_Act1Ammo1",     (2.95,  5.2,  0.0),  (0, 0, -14), 0.38, 0.72, None),
        ("metal_jerrycan_green",   "V10_Act1JerryL",   (-2.85, 6.0,  0.0),  (0, 0, -28), 0.46, 0.64, None),
        ("bark_debris_01",         "V9_Act1BarkDeb",   (-2.6,  2.2,  0.0),  (0, 0,  18), 0.24, 0.68, None),
        ("namaqualand_boulder_02", "V10_Act1Rock1",    (4.8,   4.5, -0.06), (0, 0,  42), 0.56, 0.58, None),
        ("tree_stump_01",          "V10_Act1BgStump",  (-5.2, 10.2,  0.0),  (0, 0,  34), 0.68, 0.60, None),
    ]:
        o = v10.load_v10_isolated_asset(aid, nm, loc=loc_p, rot_deg=rot_p, keep_submeshes=keep_s, target_height=th_p, darken_mult=dk_p)
        if o: mg_list.append(o)
    for aid, nm, loc_p, rot_p, md_p in [
        ("dead_tree_trunk_02", "V10_Act1DeadTrL", (-11.5, 22.0, 0.1), (0,  8,  24), 4.6),
        ("dead_quiver_trunk",  "V10_Act1DeadTrR", ( 12.8, 24.0, 0.1), (0, -6, -18), 4.0),
    ]:
        o = v10.load_v10_isolated_asset(aid, nm, loc=loc_p, rot_deg=rot_p, target_max_dim=md_p, darken_mult=0.56)
        if o: bg_list.append(o)

    # 3. TREE TRANSFORMATION PIPELINE (Gnarled Crown Intact -> Deep 72% V-Notch -> Clean Waist Launch + Flat Stump -> Fake Tree!)
    tree_loc = (-0.82, 0.85, -0.05)

    # 3A. Intact Gnarled Real Tree (f0000..f0007 — ZERO V-notch before Chop #1!)
    tree_intact = _make_gnarled_hero_tree_v9("V9_RealTreeIntact", bark_mat, loc=tree_loc, height=4.75, mode="intact")
    v6.key_vis_tree(tree_intact, 0, True)
    v6.key_vis_tree(tree_intact, 8, False)

    # 3B. Deep 72% V-Notched Gnarled Tree (f0008..f0031 — Instant dramatic V-notch carve on f0008 + shudder!)
    tree_notched = _make_gnarled_hero_tree_v9("V9_RealTreeNotched", bark_mat, pale_cut_mat=pale_cut, loc=tree_loc, height=4.75, mode="v_notch")
    v6.key_vis_tree(tree_notched, 0, False); v6.key_vis_tree(tree_notched, 8, True); v6.key_vis_tree(tree_notched, 32, False)
    for fi, ry in [(8, -0.025), (9, 0.018), (10, -0.008), (11, 0.0), (24, 0.0), (25, -0.045), (26, 0.025), (27, -0.018), (30, -0.055), (31, -0.085)]:
        v6.key_rot(tree_notched, fi, (0.0, ry, 0.0))

    # Diagonal jagged dark bark fracture crack splitting upward-left above V-notch on Chop #2 (`f0025..f0031`!)
    cd_crk = bpy.data.curves.new("V9_Chop2Crack", 'CURVE'); cd_crk.dimensions = '3D'; cd_crk.bevel_depth = 0.020
    sp_crk = cd_crk.splines.new('POLY')
    cpts = [(0.12, -0.40, 1.05), (-0.04, -0.42, 1.24), (-0.18, -0.41, 1.40), (-0.34, -0.36, 1.58)]
    sp_crk.points.add(len(cpts) - 1)
    for ci, pt in enumerate(cpts): sp_crk.points[ci].co = (*pt, 1.0)
    crack_o = bpy.data.objects.new("V9_Chop2CrackObj", cd_crk); bpy.context.collection.objects.link(crack_o)
    crack_o.parent = tree_notched; crack_o.data.materials.append(v6.get_limb_ink_mat())
    v6.key_vis_tree(crack_o, 0, False); v6.key_vis_tree(crack_o, 25, True); v6.key_vis_tree(crack_o, 32, False)

    # 3C. Crisp Flat-Sawn Cut Stump (f0032..f0070 — ZERO spiky twigs, swallowed cleanly at f0070!)
    stump = _make_flat_cut_stump_v9("V9_CutStump", bark_mat, pale_cut, loc=tree_loc, height=0.78)
    v6.key_vis_tree(stump, 0, False); v6.key_vis_tree(stump, 32, True); v6.key_vis_tree(stump, 71, False)

    # 3D. Cleanly Severed Upper Launching Trunk (f0032..f0046 — rockets NEARLY UPRIGHT w/ gnarled crown UP matching `REF f0034`!)
    launch_trunk = _make_gnarled_hero_tree_v9("V9_LaunchingTrunk", bark_mat, pale_cut_mat=pale_cut,
                                              loc=(tree_loc[0], tree_loc[1], 1.25), height=3.85, mode="upper_launch")
    v6.key_vis_tree(launch_trunk, 0, False); v6.key_vis_tree(launch_trunk, 32, True); v6.key_vis_tree(launch_trunk, 47, False)
    for fi in range(32, 47):
        u = (fi - 32) / 14.0
        lx = tree_loc[0] + 0.08 - 0.30 * u
        ly = tree_loc[1] + 0.55 + 14.8 * (u ** 1.15)
        lz = 1.48 + 10.6 * u - 1.5 * (u * u)
        rx = -0.10 - u * 0.62
        ry = -0.05 - u * 0.28
        v6.key_loc(launch_trunk, fi, (lx, ly, lz))
        v6.key_rot(launch_trunk, fi, (rx, ry, 0.0))

    # 3E. HOLLOW MECHANICAL FAKE TREE + DIAGONAL NOSE-UP BLIMP + J-HOOK + EXACT-LENGTH WINCH CABLE + V-SLING!
    fake_tree = _make_hollow_fake_tree_v9("V9_FakeTree", bark_mat, steel_mat, iron_mat,
                                          loc=(tree_loc[0], tree_loc[1], 11.4), height=4.75)
    hook_root, sling_root, dyn_cable = _make_j_hook_and_sling("V9_Winch", iron_mat, v6.get_limb_ink_mat())
    sling_root.parent = fake_tree
    sling_root.location = (0.0, 0.0, 4.68)

    v6.key_vis_tree(fake_tree, 0, False); v6.key_vis_tree(fake_tree, 34, True)
    v6.key_vis_tree(sling_root, 0, False); v6.key_vis_tree(sling_root, 34, True)
    v6.key_vis_tree(sling_root, 79, False)   # EXACT f0079 V-sling detachment!
    v6.key_vis_tree(hook_root, 0, False); v6.key_vis_tree(hook_root, 34, True); v6.key_vis_tree(hook_root, 93, False)
    v6.key_vis_tree(dyn_cable, 0, False); v6.key_vis_tree(dyn_cable, 35, True); v6.key_vis_tree(dyn_cable, 93, False)

    # Sleek Diagonal Nose-Up Observation Blimp matching `act1_blimp_f0062.png` (`rot_y=-24°`, rich caramel-ochre, cleats + white scoop!)
    blimp = v6.make_v6_blimp("V9_Act1Blimp", loc=(-1.35, 2.2, 16.0), scale=0.92, rot_deg=(0, -24, -18))
    v9env.upgrade_v9_blimp_look(blimp)
    # Add signature curved white belly air-scoop vent visible on right underside in `act1_blimp_f0062.png`!
    scoop_m = v6.a.make_matte_mat("V9_BlimpScoop", (0.94, 0.93, 0.92), (0.68, 0.70, 0.76), rough=0.55)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.22, depth=1.15, location=(2.2, -1.25, -1.45))
    sc_o = bpy.context.active_object; sc_o.parent = blimp; sc_o.rotation_euler = Euler((0.4, 0.7, 0.2), 'XYZ')
    for p in sc_o.data.polygons: p.use_smooth = True
    sc_o.data.materials.append(scoop_m)
    v6.key_vis_tree(blimp, 0, False); v6.key_vis_tree(blimp, 35, True); v6.key_vis_tree(blimp, 93, False)

    for fi in range(34, 176):
        if fi <= 70:
            u = (fi - 34) / 36.0
            fz = 11.4 * (1.0 - u) + tree_loc[2] * u
            sway_x = 0.05 * math.sin(u * math.pi * 2.5) * (1.0 - u)
            v6.key_loc(fake_tree, fi, (tree_loc[0] + sway_x, tree_loc[1], fz))
            v6.key_rot(fake_tree, fi, (0.0, 0.014 * math.sin(u * math.pi * 2.5) * (1.0 - u), 0.0))
        elif fi <= 74:
            dz = {71: 0.04, 72: 0.015, 73: 0.0, 74: 0.0}[fi]
            v6.key_loc(fake_tree, fi, (tree_loc[0], tree_loc[1], tree_loc[2] + dz))
            v6.key_rot(fake_tree, fi, (0.0, 0.0, 0.0))
        else:
            if fi == 75 or fi == 175:
                v6.key_loc(fake_tree, fi, tree_loc)
                v6.key_rot(fake_tree, fi, (0.0, 0.0, 0.0))

        # Blimp position + exact gondola pulley bottom
        if 35 <= fi <= 92:
            if fi <= 78:
                ub = (fi - 35) / 43.0
                bx = -1.55 + 0.50 * v9.smootherstep(ub)
                bz = 15.8 + 0.14 * math.sin(fi * 0.18)
            else:
                ur = (fi - 78) / 14.0
                bx = -1.05 + 0.65 * ur
                bz = 15.8 + 4.8 * (ur ** 1.4)
            v6.key_loc(blimp, fi, (bx, 2.2, bz))
            # Exact transformed gondola pulley bottom (`local (0,0,-3.65)` rotated by `(0,-24,-18)` * 0.92)
            b_mat = Matrix.Translation((bx, 2.2, bz)) @ Euler((0.0, math.radians(-24), math.radians(-18)), 'XYZ').to_matrix().to_4x4()
            pulley_w = b_mat @ Vector((0.0, 0.0, -3.65 * 0.92))

        if fi <= 78:
            u_h = min(1.0, (fi - 34) / 36.0)
            ft_z = 11.4 * (1.0 - u_h) + tree_loc[2] * u_h
            sway_x = 0.05 * math.sin(u_h * math.pi * 2.5) * (1.0 - u_h)
            hk_pos = Vector((tree_loc[0] + sway_x, tree_loc[1], ft_z + 5.38))
            v6.key_loc(hook_root, fi, hk_pos)
        elif fi <= 92:
            ur = (fi - 78) / 14.0
            hk_pos = Vector((tree_loc[0], tree_loc[1], (tree_loc[2] + 5.38) + 8.6 * (ur ** 1.35)))
            v6.key_loc(hook_root, fi, hk_pos)

        if 35 <= fi <= 92:
            p_bot = hk_pos + Vector((0.0, 0.0, 0.28))
            p_top = Vector((pulley_w.x, pulley_w.y, max(p_bot.z + 0.25, pulley_w.z)))
            c_vec = p_top - p_bot
            c_len = max(0.15, c_vec.length)
            v6.key_loc(dyn_cable, fi, (p_bot + p_top) * 0.5)
            v6.key_rot(dyn_cable, fi, c_vec.to_track_quat('Z', 'Y').to_euler())
            v6.key_scale(dyn_cable, fi, (1.0, 1.0, c_len))

    # 4. IMPACT VFX: GOLDEN SPARK BURSTS + BILLOWING TOUCHDOWN DUST + 50 BALLISTIC TUMBLING WOOD CHIPS!
    # 4A. Crisp 2-frame translucent golden impact spark slivers at Chop #1 (f0008..f0009) & Chop #2 (f0025..f0026) — ZERO giant opaque blobs on f0030!
    spark_m = bpy.data.materials.new("V9_ChopSparkSoft")
    spark_m.use_nodes = True; nts = spark_m.node_tree; nts.nodes.clear()
    os_s = nts.nodes.new("ShaderNodeOutputMaterial")
    ems_s = nts.nodes.new("ShaderNodeEmission"); ems_s.inputs["Color"].default_value = (1.0, 0.78, 0.30, 1.0); ems_s.inputs["Strength"].default_value = 4.2
    trs_s = nts.nodes.new("ShaderNodeBsdfTransparent")
    mxs_s = nts.nodes.new("ShaderNodeMixShader"); mxs_s.inputs["Fac"].default_value = 0.55
    nts.links.new(trs_s.outputs["BSDF"], mxs_s.inputs[1]); nts.links.new(ems_s.outputs["Emission"], mxs_s.inputs[2])
    nts.links.new(mxs_s.outputs["Shader"], os_s.inputs["Surface"])
    for tag, f_hit in [("Chop1Flash", 8), ("Chop2Flash", 25)]:
        fl_root = bpy.data.objects.new(f"V9_{tag}", None); bpy.context.collection.objects.link(fl_root)
        fl_root.location = (tree_loc[0] + 0.42, tree_loc[1] - 0.14, 0.96)
        for pi in range(4):
            ang = pi / 4.0 * math.tau + 0.35
            bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.042, radius2=0.004, depth=0.34,
                                            location=(0.14 * math.cos(ang), -0.04, 0.12 * math.sin(ang)))
            po = bpy.context.active_object; po.parent = fl_root; po.visible_shadow = False
            po.rotation_euler = Euler((0.0, math.pi / 2 - ang, 0.0), 'XYZ')
            po.data.materials.append(spark_m)
        v6.key_vis_tree(fl_root, 0, False); v6.key_vis_tree(fl_root, f_hit, True); v6.key_vis_tree(fl_root, f_hit + 2, False)
        v6.key_scale(fl_root, f_hit, (0.85, 0.85, 0.85))
        v6.key_scale(fl_root, f_hit + 1, (1.15, 1.05, 1.15))

    # 4B. TRUE LOCALIZED 3D VOLUMETRIC TOUCHDOWN DUST CLOUD RING (f0070..f0088 — vivid warm golden landing dust `REF f0072`!)
    td_vol_m = bpy.data.materials.new("V9_TouchdownDustVol")
    td_vol_m.use_nodes = True; ntd = td_vol_m.node_tree; ntd.nodes.clear()
    otd = ntd.nodes.new("ShaderNodeOutputMaterial")
    tcd = ntd.nodes.new("ShaderNodeTexCoord")
    vlen = ntd.nodes.new("ShaderNodeVectorMath"); vlen.operation = 'LENGTH'
    ntd.links.new(tcd.outputs["Object"], vlen.inputs[0])
    rmr = ntd.nodes.new("ShaderNodeMapRange"); rmr.interpolation_type = 'SMOOTHSTEP'
    rmr.inputs["From Min"].default_value = 0.10; rmr.inputs["From Max"].default_value = 0.48
    rmr.inputs["To Min"].default_value = 1.0; rmr.inputs["To Max"].default_value = 0.0; rmr.clamp = True
    ntd.links.new(vlen.outputs["Value"], rmr.inputs["Value"])
    nd = ntd.nodes.new("ShaderNodeTexNoise")
    nd.inputs["Scale"].default_value = 3.8; nd.inputs["Detail"].default_value = 7.0
    nd.inputs["Roughness"].default_value = 0.62; nd.inputs["Distortion"].default_value = 0.72
    ntd.links.new(tcd.outputs["Object"], nd.inputs["Vector"])
    nmr = ntd.nodes.new("ShaderNodeMapRange"); nmr.interpolation_type = 'SMOOTHSTEP'
    nmr.inputs["From Min"].default_value = 0.30; nmr.inputs["From Max"].default_value = 0.68; nmr.clamp = True
    ntd.links.new(nd.outputs["Fac"], nmr.inputs["Value"])
    dm1 = ntd.nodes.new("ShaderNodeMath"); dm1.operation = 'MULTIPLY'
    ntd.links.new(rmr.outputs["Result"], dm1.inputs[0]); ntd.links.new(nmr.outputs["Result"], dm1.inputs[1])
    dm2 = ntd.nodes.new("ShaderNodeMath"); dm2.operation = 'MULTIPLY'; dm2.inputs[1].default_value = 0.0
    ntd.links.new(dm1.outputs["Value"], dm2.inputs[0])
    em_mul = ntd.nodes.new("ShaderNodeMath"); em_mul.operation = 'MULTIPLY'; em_mul.inputs[1].default_value = 0.14
    ntd.links.new(dm2.outputs["Value"], em_mul.inputs[0])
    v_dust = ntd.nodes.new("ShaderNodeVolumePrincipled")
    v_dust.inputs["Color"].default_value = (0.94, 0.78, 0.56, 1.0)
    v_dust.inputs["Anisotropy"].default_value = 0.35
    v_dust.inputs["Emission Color"].default_value = (0.96, 0.78, 0.50, 1.0)
    ntd.links.new(dm2.outputs["Value"], v_dust.inputs["Density"])
    ntd.links.new(em_mul.outputs["Value"], v_dust.inputs["Emission Strength"])
    ntd.links.new(v_dust.outputs["Volume"], otd.inputs["Volume"])
    for fi, dv in [(69, 0.0), (70, 4.2), (72, 5.2), (76, 3.6), (82, 1.4), (89, 0.0)]:
        dm2.inputs[1].default_value = dv; dm2.inputs[1].keyframe_insert(data_path="default_value", frame=fi)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tree_loc[0], tree_loc[1] - 0.10, 0.42))
    td_dust = bpy.context.active_object; td_dust.name = "V9_TouchdownDustVolBox"
    td_dust.visible_shadow = False; td_dust.data.materials.append(td_vol_m)
    v6.key_vis_tree(td_dust, 0, False); v6.key_vis_tree(td_dust, 70, True); v6.key_vis_tree(td_dust, 90, False)
    v6.key_scale(td_dust, 70, (2.6, 2.2, 0.95))
    v6.key_scale(td_dust, 77, (5.4, 4.4, 1.65))
    v6.key_scale(td_dust, 89, (6.8, 5.4, 1.85))
    v6.key_loc(td_dust, 70, (tree_loc[0], tree_loc[1] - 0.10, 0.42))
    v6.key_loc(td_dust, 89, (tree_loc[0], tree_loc[1] - 0.10, 0.85))

    # 4B2. DRAMATIC GOLDEN VOLUMETRIC SAWDUST EXPLOSION ON TREE LAUNCH (`f0032..f0043` — peaking bright golden at `REF f0034`!)
    sw_vol_m = bpy.data.materials.new("V9_LaunchSawdustVol")
    sw_vol_m.use_nodes = True; nsw = sw_vol_m.node_tree; nsw.nodes.clear()
    osw = nsw.nodes.new("ShaderNodeOutputMaterial")
    tcw = nsw.nodes.new("ShaderNodeTexCoord")
    vlw = nsw.nodes.new("ShaderNodeVectorMath"); vlw.operation = 'LENGTH'
    nsw.links.new(tcw.outputs["Object"], vlw.inputs[0])
    rmw = nsw.nodes.new("ShaderNodeMapRange"); rmw.interpolation_type = 'SMOOTHSTEP'
    rmw.inputs["From Min"].default_value = 0.08; rmw.inputs["From Max"].default_value = 0.48
    rmw.inputs["To Min"].default_value = 1.0; rmw.inputs["To Max"].default_value = 0.0; rmw.clamp = True
    nsw.links.new(vlw.outputs["Value"], rmw.inputs["Value"])
    nw = nsw.nodes.new("ShaderNodeTexNoise")
    nw.inputs["Scale"].default_value = 3.6; nw.inputs["Detail"].default_value = 6.0; nw.inputs["Distortion"].default_value = 0.65
    nsw.links.new(tcw.outputs["Object"], nw.inputs["Vector"])
    nmw = nsw.nodes.new("ShaderNodeMapRange"); nmw.interpolation_type = 'SMOOTHSTEP'
    nmw.inputs["From Min"].default_value = 0.28; nmw.inputs["From Max"].default_value = 0.68; nmw.clamp = True
    nsw.links.new(nw.outputs["Fac"], nmw.inputs["Value"])
    mw1 = nsw.nodes.new("ShaderNodeMath"); mw1.operation = 'MULTIPLY'
    nsw.links.new(rmw.outputs["Result"], mw1.inputs[0]); nsw.links.new(nmw.outputs["Result"], mw1.inputs[1])
    mw2 = nsw.nodes.new("ShaderNodeMath"); mw2.operation = 'MULTIPLY'; mw2.inputs[1].default_value = 0.0
    nsw.links.new(mw1.outputs["Value"], mw2.inputs[0])
    emw = nsw.nodes.new("ShaderNodeMath"); emw.operation = 'MULTIPLY'; emw.inputs[1].default_value = 0.34
    nsw.links.new(mw2.outputs["Value"], emw.inputs[0])
    v_sw = nsw.nodes.new("ShaderNodeVolumePrincipled")
    v_sw.inputs["Color"].default_value = (1.0, 0.78, 0.46, 1.0)
    v_sw.inputs["Anisotropy"].default_value = 0.40
    v_sw.inputs["Emission Color"].default_value = (1.0, 0.72, 0.36, 1.0)
    nsw.links.new(mw2.outputs["Value"], v_sw.inputs["Density"])
    nsw.links.new(emw.outputs["Value"], v_sw.inputs["Emission Strength"])
    nsw.links.new(v_sw.outputs["Volume"], osw.inputs["Volume"])
    for fi, dv in [(31, 0.0), (32, 3.8), (34, 4.6), (37, 2.2), (42, 0.0)]:
        mw2.inputs[1].default_value = dv; mw2.inputs[1].keyframe_insert(data_path="default_value", frame=fi)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tree_loc[0] + 0.42, tree_loc[1] - 0.12, 1.08))
    sw_box = bpy.context.active_object; sw_box.name = "V9_LaunchSawdustVolBox"
    sw_box.visible_shadow = False; sw_box.data.materials.append(sw_vol_m)
    v6.key_vis_tree(sw_box, 0, False); v6.key_vis_tree(sw_box, 32, True); v6.key_vis_tree(sw_box, 43, False)
    v6.key_scale(sw_box, 32, (1.8, 1.4, 1.1))
    v6.key_scale(sw_box, 34, (3.6, 2.2, 1.75))
    v6.key_scale(sw_box, 42, (4.8, 2.8, 2.2))

    # 4C. 76 Chunky Ballistic Tumbling 3D Wood Chips (22 Chop #1 f0008 + 20 Chop #2 f0025 + 34 Explosion Burst f0032!)
    rng_c = random.Random(1917)
    chip_dark = v6.a.make_matte_mat("V9_ChipDark", (0.28, 0.18, 0.09), (0.10, 0.06, 0.03))
    chips_parent = bpy.data.objects.new("V9_BallisticChips", None); bpy.context.collection.objects.link(chips_parent)
    for ci in range(76):
        is_wave1 = (ci < 22)
        is_launch_burst = (ci >= 42)
        f_spawn = 8 if is_wave1 else (25 if not is_launch_burst else 32)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tree_loc[0] + 0.38, tree_loc[1] - 0.14, 0.92))
        cp = bpy.context.active_object; cp.parent = chips_parent
        cp.scale = (rng_c.uniform(0.065, 0.155), rng_c.uniform(0.038, 0.082), rng_c.uniform(0.028, 0.058))
        cp.rotation_euler = Euler((rng_c.uniform(0, 3), rng_c.uniform(0, 3), rng_c.uniform(0, 3)), 'XYZ')
        cp.data.materials.append(pale_cut if ci % 3 != 0 else chip_dark)
        if is_launch_burst:
            p0 = (tree_loc[0] + rng_c.uniform(-0.35, 0.72), tree_loc[1] + rng_c.uniform(-0.35, 0.25), rng_c.uniform(0.80, 1.45))
            vel0 = (rng_c.uniform(-2.6, 4.4), rng_c.uniform(-2.4, 1.2), rng_c.uniform(2.4, 6.8))
        else:
            p0 = (tree_loc[0] + rng_c.uniform(0.22, 0.46), tree_loc[1] + rng_c.uniform(-0.26, 0.12), rng_c.uniform(0.84, 1.15))
            vel0 = (rng_c.uniform(0.8, 3.6), rng_c.uniform(-1.9, 0.8), rng_c.uniform(1.8, 5.2))
        spin = (rng_c.uniform(-0.45, 0.45), rng_c.uniform(-0.55, 0.55), rng_c.uniform(-0.45, 0.45))
        v9.animate_parabolic_tumble(cp, f_spawn, min(175, f_spawn + 32), p0, vel0,
                                    gravity=-15.0, ground_z=0.025, bounce=0.28, spin_vel=spin,
                                    hide_before=True, hide_after=False)
    fg_list.append(chips_parent)

    # 4D. SILKY FEATHERED 3D CURVED RADIAL SWING SMEAR FANS (ZERO wire tubes — matches `REF f0008/f0013/f0024`!)
    smear_c1 = v9.make_swing_smear_fan("V9_SmearChop1", (0.78, 0.52, 1.25), 1.02, 1.50, 32.0, 146.0,
                                       plane_y=0.44, strength=1.45, peak_alpha=0.38, with_arc_lines=False)
    v6.key_vis_tree(smear_c1, 0, False); v6.key_vis_tree(smear_c1, 6, True); v6.key_vis_tree(smear_c1, 8, False)

    smear_c1_hit = v9.make_swing_smear_fan("V9_SmearChop1Hit", (0.72, 0.52, 1.22), 1.04, 1.50, 102.0, 194.0,
                                           plane_y=0.44, strength=1.35, peak_alpha=0.26, with_arc_lines=False)
    v6.key_vis_tree(smear_c1_hit, 0, False); v6.key_vis_tree(smear_c1_hit, 8, True); v6.key_vis_tree(smear_c1_hit, 10, False)

    smear_low = v9.make_swing_smear_fan("V9_SmearLowBack", (0.72, 0.50, 1.30), 0.78, 1.28, 212.0, 312.0,
                                        plane_y=0.40, strength=1.40, peak_alpha=0.32, with_arc_lines=False)
    v6.key_vis_tree(smear_low, 0, False); v6.key_vis_tree(smear_low, 13, True); v6.key_vis_tree(smear_low, 15, False)

    smear_c2 = v9.make_swing_smear_fan("V9_SmearChop2", (0.78, 0.52, 1.28), 1.02, 1.52, 28.0, 158.0,
                                       plane_y=0.44, strength=1.45, peak_alpha=0.38, with_arc_lines=False)
    v6.key_vis_tree(smear_c2, 0, False); v6.key_vis_tree(smear_c2, 23, True); v6.key_vis_tree(smear_c2, 25, False)

    smear_c2_hit = v9.make_swing_smear_fan("V9_SmearChop2Hit", (0.72, 0.52, 1.24), 1.04, 1.50, 105.0, 196.0,
                                           plane_y=0.44, strength=1.35, peak_alpha=0.24, with_arc_lines=False)
    v6.key_vis_tree(smear_c2_hit, 0, False); v6.key_vis_tree(smear_c2_hit, 25, True); v6.key_vis_tree(smear_c2_hit, 27, False)

    # 5. SINGLE CONTINUOUS V9 DYNAMIC-RIGGED BRITISH SOLDIER + SINGLE 3D HERO AXE (f0000..f0175!)
    soldier = v9.build_v9_char(
        "V9_BritishHero", loc=(0.94, 0.62, 0.0), uniform_png="uni_british.png",
        face_png="face_angry.png", helmet_style="brodie", scale=0.98,
        ambient_floor=(0.24, 0.25, 0.32), rim_col=(1.0, 0.78, 0.42), rim_str=0.14,
        extra_faces=[
            "face_angry_exert.png", "face_smug.png", "face_smug_blink.png",
            "face_flinch_squint.png", "face_look_up_wide.png", "face_blink.png",
        ],
        foot_l_default=(-0.26, 0.0, 0.015), foot_r_default=(0.30, 0.0, 0.015),
        toe_dir_l=(-0.12, -0.02, 0.0), toe_dir_r=(0.12, -0.02, 0.0),
    )

    axe = _make_hero_axe_v9("V9_HeroAxe", steel_mat, axe_wood)
    fg_list.append(axe)

    # Exact World-Space Axe Keyframe Track for our NEW sleek 1.64m Sculpted Felling Axe!
    # Local handle runs Z=-0.78 (fawn's-foot butt grip) .. +0.74 (eye center) .. +0.86 (top tongue).
    # Blade edge faces -X (curved crescent tip at X=-0.225, Z=+0.72).
    # Both hands grip CLOSE TOGETHER near the butt end (Z=-0.64 & Z=-0.46) matching `crop_char_chop.png` 1:1!
    axe_loc_track = [
        (0,   Vector((1.20, 0.46, 1.40)), "smooth"),    # Wind-up #1: compact sleek blade right beside right helmet rim (`REF f0000`!)
        (5,   Vector((1.24, 0.46, 1.46)), "expo_in"),   # Peak anticipation coil
        (6,   Vector((0.88, 0.44, 1.62)), "linear"),    # Overhead whip
        (7,   Vector((0.58, 0.46, 1.26)), "linear"),    # Mid downswing
        (8,   Vector((0.24, 0.50, 1.02)), "hold"),      # CHOP #1 IMPACT! Sleek blade deep in V-notch, hands compact at chest!
        (11,  Vector((0.24, 0.50, 1.02)), "ease_in"),   # Hold in V-notch
        (12,  Vector((0.58, 0.46, 0.90)), "linear"),    # Yank out
        (13,  Vector((1.20, 0.40, 0.80)), "linear"),    # Low backswing sweep cleanly outside RIGHT shin (`REF f0013`!)
        (15,  Vector((1.26, 0.42, 1.02)), "smooth"),    # Behind right hip
        (18,  Vector((1.22, 0.45, 1.34)), "smooth"),    # Raising up for Wind-up #2
        (22,  Vector((1.26, 0.45, 1.48)), "expo_in"),   # Peak Wind-up #2
        (23,  Vector((0.88, 0.44, 1.64)), "linear"),    # Overhead whip #2
        (24,  Vector((0.56, 0.46, 1.26)), "linear"),    # Downswing #2
        (25,  Vector((0.22, 0.50, 1.06)), "linear"),    # CHOP #2 IMPACT!
        (31,  Vector((0.18, 0.52, 1.00)), "smooth"),    # Driving through fibers
        (33,  Vector((0.22, 0.52, 1.02)), "smooth"),    # Severance follow-through
        (37,  Vector((0.68, 0.44, 1.08)), "smooth"),    # Relaxing upright with axe diagonal
        (41,  Vector((0.78, 0.36, 0.94)), "expo_in"),   # Turning axe vertical downward right ahead of stance
        (44,  Vector((0.86, 0.34, 0.68)), "out_back"),  # PLANT BLADE IN MUD: steel head visible at z=0.02..0.15, butt knob @ z=1.32!
        (175, Vector((0.86, 0.34, 0.68)), "hold"),
    ]

    axe_rot_track = [
        (0,   Vector((0.0,  0.14, -0.08)), "smooth"),
        (5,   Vector((0.0,  0.26, -0.08)), "expo_in"),
        (6,   Vector((0.0, -0.45, -0.10)), "linear"),
        (7,   Vector((0.0, -1.16, -0.12)), "linear"),
        (8,   Vector((0.0, -1.78, -0.14)), "hold"),      # Blade deep in V-notch, handle sloping slightly UP to soldier's hands (`crop_char_chop.png`!)
        (11,  Vector((0.0, -1.78, -0.14)), "ease_in"),
        (12,  Vector((0.0, -2.18, -0.12)), "linear"),
        (13,  Vector((0.0, -3.22, -0.08)), "linear"),    # Low swing past knees!
        (15,  Vector((0.0, -4.52, -0.06)), "smooth"),    # Wraps around right hip
        (18,  Vector((0.0, -5.80, -0.08)), "smooth"),    # Rising up back
        (22,  Vector((0.0, -6.02, -0.08)), "expo_in"),   # Cocked high (+0.26 rad!)
        (23,  Vector((0.0, -6.78, -0.10)), "linear"),    # Overhead #2
        (24,  Vector((0.0, -7.46, -0.12)), "linear"),
        (25,  Vector((0.0, -8.06, -0.14)), "linear"),    # CHOP #2 IMPACT!
        (31,  Vector((0.0, -8.20, -0.16)), "smooth"),
        (33,  Vector((0.0, -8.16, -0.14)), "smooth"),
        (37,  Vector((0.0, -7.35, -0.08)), "smooth"),    # Relaxing diagonal
        (41,  Vector((0.0, -8.65, -0.04)), "expo_in"),   # Swinging blade down toward mud
        (44,  Vector((0.0, -9.42,  0.04)), "out_back"),  # Vertical blade planted cleanly half-deep in mud!
        (175, Vector((0.0, -9.42,  0.04)), "hold"),
    ]

    # Hip lean, squash/stretch, head lag, helmet bounce & foot stance tracks!
    hip_lean_track = [
        (0,   0.10, "smooth"), (5,  0.19, "expo_in"), (8, -0.26, "out_back"),
        (11, -0.26, "smooth"), (14, 0.08, "smooth"),  (22, 0.22, "expo_in"),
        (25, -0.29, "out_back"), (32, -0.28, "smooth"), (37, 0.02, "smooth"),
        (42, -0.08, "smooth"), (44, -0.04, "out_back"), (70, -0.04, "linear"),
        (71, -0.12, "out_back"), (76, -0.04, "smooth"), (84, -0.06, "smooth"),
        (175, -0.06, "hold"),
    ]
    hip_dx_track = [
        (0,   0.04, "smooth"), (5,  0.08, "expo_in"), (8, -0.14, "out_back"),
        (11, -0.14, "smooth"), (15, 0.04, "smooth"),  (22, 0.09, "expo_in"),
        (25, -0.16, "out_back"), (32, -0.15, "smooth"), (38, 0.0, "smooth"),
        (44, -0.05, "smooth"), (84, -0.07, "smooth"), (175, -0.07, "hold"),
    ]
    hip_dz_track = [
        (0,   0.00, "smooth"), (5, -0.05, "expo_in"), (6,  0.04, "linear"),
        (8,  -0.06, "out_back"), (11, -0.05, "smooth"), (15, 0.01, "smooth"),
        (22, -0.06, "expo_in"), (23,  0.05, "linear"), (25, -0.08, "out_back"),
        (33, -0.06, "smooth"), (38,  0.00, "smooth"), (44, -0.03, "out_back"),
        (46,  0.00, "smooth"), (70,  0.00, "linear"), (71, -0.07, "out_back"),
        (76,  0.00, "smooth"), (175, 0.00, "hold"),
    ]
    squash_z_track = [
        (0,  1.00, "smooth"), (5,  0.93, "expo_in"), (6,  1.09, "linear"),
        (8,  0.89, "out_back"), (11, 0.96, "smooth"), (15, 1.01, "smooth"),
        (22, 0.92, "expo_in"), (23, 1.11, "linear"), (25, 0.87, "out_back"),
        (33, 0.96, "smooth"), (38, 1.00, "smooth"), (44, 0.94, "out_back"),
        (47, 1.00, "smooth"), (70, 1.00, "linear"), (71, 0.88, "out_back"),
        (76, 1.00, "smooth"), (175, 1.00, "hold"),
    ]
    head_pitch_track = [
        (0,  0.0, "smooth"), (46, 0.0, "smooth"), (56, 0.16, "smooth"),
        (69, 0.06, "smooth"), (71, -0.10, "out_back"), (77, 0.0, "smooth"),
        (79, 0.24, "out_back"), (83, 0.04, "smooth"), (175, 0.04, "hold"),
    ]
    foot_l_x_track = [
        (0, -0.26, "smooth"), (8, -0.32, "smooth"), (34, -0.30, "smooth"),
        (44, -0.20, "smooth"), (175, -0.20, "hold"),
    ]
    foot_r_x_track = [
        (0, 0.30, "smooth"), (8, 0.36, "smooth"), (34, 0.34, "smooth"),
        (44, 0.22, "smooth"), (175, 0.22, "hold"),
    ]

    # Bake EVERY single frame (f0000..f0175) so hands stay 100% locked onto the swinging/planted axe!
    for f in range(0, 176):
        aloc = v9.interp_track(f, axe_loc_track)
        arot = v9.interp_track(f, axe_rot_track)
        v6.key_loc(axe, f, aloc)
        v6.key_rot(axe, f, arot)

        axe_mat = Matrix.Translation(aloc) @ Euler(arot, 'XYZ').to_matrix().to_4x4()
        # Handle grip points on our NEW sleek 1.40m felling axe (`Z=-0.64` butt .. `Z=+0.66` eye)!
        # Both hands grip CLOSE TOGETHER near the butt end (`Z=-0.38` & `Z=-0.54`, matching `crop_char_chop.png` 1:1!)
        # Once planted vertically at f>=44: flipped upside down so fawn's-foot butt knob is at local `Z=-0.60` (`z=1.28`)!
        if f < 42:
            grip_l_w = axe_mat @ Vector((0.0, -0.015, -0.38))
            grip_r_w = axe_mat @ Vector((0.0, -0.015, -0.54))
            hl_w, hr_w = grip_l_w, grip_r_w
            hl_loc, hr_loc = None, None
        elif f < 46:
            u_tr = (f - 42) / 4.0
            knob_w = axe_mat @ Vector((0.0, -0.015, -0.58))
            g_l0 = axe_mat @ Vector((0.0, -0.015, -0.40))
            relax_l_w = Vector((0.94 - 0.30, 0.56, 0.90))
            hl_w = g_l0.lerp(relax_l_w, v9.smootherstep(u_tr))
            hr_w = knob_w
            hl_loc, hr_loc = None, None
        elif f < 78:
            knob_w = axe_mat @ Vector((0.0, -0.015, -0.58))
            hr_w = knob_w
            hl_w = None
            hl_loc = (-0.28, -0.05, 0.88 + 0.015 * math.sin(f * 0.14))
            hr_loc = None
        elif f < 85:
            u_j = v9.ease_out_back((f - 78) / 7.0, 1.1)
            knob_w = axe_mat @ Vector((0.0, -0.015, -0.58))
            start_l_w = Vector((0.94 - 0.28, 0.57, 0.88))
            hl_w = start_l_w.lerp(knob_w + Vector((-0.03, 0.0, 0.015)), u_j)
            hr_w = knob_w + Vector((0.03, -0.01, -0.015))
            hl_loc, hr_loc = None, None
        else:
            knob_w = axe_mat @ Vector((0.0, -0.015, -0.58))
            hl_w = knob_w + Vector((-0.03, 0.0, 0.015))
            hr_w = knob_w + Vector((0.03, -0.01, -0.015))
            hl_loc, hr_loc = None, None

        # Subtle living idle breath on holds
        breath = 0.012 * math.sin(f * 0.16) if f >= 45 else 0.0
        lean = v9.interp_track(f, hip_lean_track)
        hdx = v9.interp_track(f, hip_dx_track)
        hdz = v9.interp_track(f, hip_dz_track) + breath
        sz = v9.interp_track(f, squash_z_track) + breath * 0.6
        sxy = 1.0 / math.sqrt(max(0.75, sz))

        # Head follow-through lag (1f behind hip lean!) + upward pitch watching blimp/hook
        lean_prev = v9.interp_track(max(0, f - 2), hip_lean_track)
        h_pitch = v9.interp_track(f, head_pitch_track)
        h_roll = (lean - lean_prev) * 0.55 + (0.06 if f >= 84 else 0.0)

        # Brodie helmet secondary impact bounce on Chop #1 (f8), Chop #2 (f25) & Tree Slam (f70)!
        helm_dz = 0.0
        helm_ry = 0.0
        for f_imp, amp in [(8, 0.038), (25, 0.045), (70, 0.048)]:
            if f_imp <= f <= f_imp + 6:
                dt_i = f - f_imp
                helm_dz = max(helm_dz, amp * math.exp(-dt_i * 0.55) * abs(math.sin((dt_i + 0.7) * 1.15)))
                helm_ry += -0.08 * math.exp(-dt_i * 0.6) * math.cos(dt_i * 1.3)

        fl_x = v9.interp_track(f, foot_l_x_track)
        fr_x = v9.interp_track(f, foot_r_x_track)

        v9.set_v9_pose(
            soldier, f,
            hip_offset=(hdx, 0.0, hdz),
            hip_rot=(0.0, lean, 0.0),
            hip_scale=(sxy, sxy, sz),
            head_rot=(h_pitch, h_roll, -0.08 if f >= 84 else 0.0),
            helmet_offset=(0.0, 0.0, helm_dz),
            helmet_rot=(0.0, helm_ry, 0.0),
            hand_l_world=hl_w, hand_r_world=hr_w,
            hand_l_local=hl_loc, hand_r_local=hr_loc,
            # Compact natural forward-down elbows during chops (ZERO chicken-wing elbows — matches `crop_char_chop.png`!)
            elbow_pole_l=Vector((-0.38, -0.85, -0.30 if f < 42 else -0.35)),
            elbow_pole_r=Vector((0.42, -0.85, -0.22 if f < 42 else -0.30)),
            arm_seg_len=0.37 if f < 42 else 0.38,
            foot_l_local=(fl_x, 0.0, 0.015),
            foot_r_local=(fr_x, 0.0, 0.015),
            expected_ground_z=0.0,
        )

    # Crisp 1-frame story expression swaps + 2-frame natural eye blinks (f0103 so f0098 holds iconic smug open eyes!)
    v9.schedule_faces_with_blinks(
        soldier,
        base_schedule=[
            (0,  "face_angry.png"),
            (23, "face_angry_exert.png"),
            (35, "face_smug.png"),
            (70, "face_flinch_squint.png"),
            (78, "face_look_up_wide.png"),
            (83, "face_smug.png"),
        ],
        blink_frames=[56, 103, 138],
        blink_map={"face_smug.png": "face_smug_blink.png"},
        default_blink="face_blink.png",
    )

    # 6. SMART RICKS CAMERA (Exact 15fps Blueprint Rail + Impact Kicks at f8, f25, f70 + Auto Rack-Focus DOF!)
    smart_cam = sd.SmartRicksCamera("Cam_Act1_V9", f_start=0, f_end=175)
    smart_cam.add_segment(0,   33,  (0.24, -4.95, 1.32),  (0.22, -4.95, 1.32), (0.04, 0.85, 1.88),  (0.04, 0.85, 1.88),  29.5, 29.5, curve="linear")
    smart_cam.add_segment(33,  55,  (0.22, -4.95, 1.32),  (0.08, -12.6, 2.02), (0.04, 0.85, 1.88),  (-0.35, 0.85, 5.60), 29.5, 24.0, curve="smootherstep")
    smart_cam.add_segment(55,  75,  (0.08, -12.6, 2.02),  (0.06, -12.6, 2.02), (-0.35, 0.85, 5.60), (-0.35, 0.85, 5.45), 24.0, 24.0, curve="linear")
    smart_cam.add_segment(75,  96,  (0.06, -12.6, 2.02),  (0.32, -4.45, 1.48), (-0.35, 0.85, 5.45), (-0.02, 0.85, 1.78), 24.0, 31.2, curve="smootherstep")
    smart_cam.add_segment(96,  106, (0.32, -4.45, 1.48),  (0.36, -4.58, 1.52), (-0.02, 0.85, 1.78), (-0.02, 0.85, 1.80), 31.2, 31.5, curve="linear", creep_hold=True)
    smart_cam.add_segment(106, 132, (0.36, -4.58, 1.52),  (-0.35, -16.2, 7.20),(-0.02, 0.85, 1.80), (-0.35, 1.20, 1.25), 31.5, 25.0, curve="ease_out")
    smart_cam.add_segment(132, 162, (-0.35, -16.2, 7.20), (-0.45, -24.5, 10.6),(-0.35, 1.20, 1.25), (-0.55, 1.80, 0.65), 25.0, 24.0, curve="smootherstep")
    smart_cam.add_segment(162, 175, (-0.45, -24.5, 10.6), (-0.45, -24.8, 10.7),(-0.55, 1.80, 0.65), (-0.55, 1.80, 0.65), 24.0, 24.0, curve="ease_out")

    # Signature Ricks Impact Kicks!
    smart_cam.add_impact_kick(8,  amp_xy=0.024, amp_z=0.018, roll_deg=0.22, duration=5)
    smart_cam.add_impact_kick(25, amp_xy=0.032, amp_z=0.024, roll_deg=0.30, duration=6)
    smart_cam.add_impact_kick(70, amp_xy=0.042, amp_z=0.056, roll_deg=0.45, duration=7)

    smart_cam.set_auto_rack_focus(lambda f: Vector((-0.15, 0.72, 1.55)) if f < 120 else Vector((-0.65, 1.5, 1.2)), fstop=3.2)
    cam = smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    # Automated Gates P4, P5, P6! (Aerial crane uses max_step_m=1.15m/f for brisk Ricks pullback!)
    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act1_V9_Part1")
    smart_cam.audit_camera_path(sc, obstacle_names=["V9_FakeTree", "V9_RealTree"], max_step_m=1.15, step_f=8)
    v9.audit_v9_animation_integrity([soldier], label="Act1_V9_Part1")
    return sc


# ==================== PART 2: RESTORED SHOT 2 GERMAN TRENCH (f0176..f0299) ====================

def build_act1_part2_trench(w=720, h=1280, samples=28, motion_blur=True):
    """V9 Restored Shot 2 (f0176..f0299): Hard Cut into Sunlit German Trench!
    - 2 V9 Dynamic-Rigged German Stahlhelm soldiers standing on twin stacked olive CC0 crates
    - Conversational turn-taking gestures -> 3-frame comedic wide-eyed `OO` beat -> synchronized blink
    - Riveted concrete trench wall, 2 wooden sniper loophole boxes, 2 CC0 wooden ladders, glowing trench lantern
    - Smooth S-curve pan right past soldiers onto lone pale fake tree standing in muddy No Man's Land!
    """
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 176
    sc.frame_end = 299

    v9env.setup_v9_day_world(glossy_reflects_sky=True, env_strength=0.40, vivid_cobalt=True)
    # Front-left sunlit golden key (`rot_deg=(48, 0, -48)`) illuminating BOTH the lone pale fake tree (`REF f0275`)
    # AND warm cream sandbags while keeping the trench interior cool-shaded!
    sun_s2 = v6.add_sun("V9_Shot2Sun", rot_deg=(48, 0, -48), energy=6.6, col_rgb=(1.0, 0.87, 0.60), angle_deg=3.0)
    v6.add_point_light("V9_S2TrenchBounce", (-0.15, -2.4, 2.35), energy=50.0, col_rgb=(0.88, 0.90, 1.0), radius=1.8)

    haze = (0.74, 0.79, 0.90)
    bark_mat = v9env.make_v9_crisp_bark_mat("V9_S2Bark", ridge_col=(0.98, 0.86, 0.62),
                                            crevice_col=(0.22, 0.17, 0.14), haze_col=haze, haze_start=18.0, haze_end=60.0, haze_amt=0.14)
    mud_mat = v9env.make_v9_wet_clay_puddle_mat("V9_S2UnifiedClayMud", puddle_z=1.64,
                                                dry_col=(0.135, 0.044, 0.026), wet_col=(0.048, 0.022, 0.020),
                                                water_col=(0.032, 0.052, 0.092), haze_col=haze, haze_start=20.0, haze_end=68.0, haze_amt=0.14)
    bag_cream = v6.make_pbr_linen_sandbag_mat("V9_S2CreamBags", tint=(0.94, 0.89, 0.76), haze_col=haze, haze_amt=0.06)
    bag_fg = v9env.make_v9_coarse_burlap_mat("V9_S2CoarseFgBurlap", tint=(0.64, 0.63, 0.68))
    dark_wood = v6.make_hazed_matte("V9_S2DarkWood", (0.22, 0.12, 0.08), 0.86, haze, 10, 50, 0.24)
    box_wood = v6.make_pbr_planks_mat("V9_S2BoxWood", tint=(0.64, 0.46, 0.25))
    # V9.12 Weathered Stylized Concrete Trench Wall (moisture grime at floor base + painterly blotches + AO shadow under parapet!)
    concrete_m = bpy.data.materials.new("V9_S2ConcreteWall")
    concrete_m.use_nodes = True; cnt = concrete_m.node_tree; cnt.nodes.clear()
    cout = cnt.nodes.new("ShaderNodeOutputMaterial"); cbsdf = cnt.nodes.new("ShaderNodeBsdfPrincipled")
    cg = cnt.nodes.new("ShaderNodeNewGeometry"); csep = cnt.nodes.new("ShaderNodeSeparateXYZ")
    cnt.links.new(cg.outputs["Position"], csep.inputs["Vector"])
    cn = cnt.nodes.new("ShaderNodeTexNoise"); cn.inputs["Scale"].default_value = 1.8; cn.inputs["Detail"].default_value = 3.5; cn.inputs["Roughness"].default_value = 0.48
    cnt.links.new(cg.outputs["Position"], cn.inputs["Vector"])
    cz_mr = cnt.nodes.new("ShaderNodeMapRange"); cz_mr.interpolation_type = 'SMOOTHSTEP'
    cz_mr.inputs["From Min"].default_value = 0.05; cz_mr.inputs["From Max"].default_value = 1.25; cz_mr.clamp = True
    cnt.links.new(csep.outputs["Z"], cz_mr.inputs["Value"])
    c_grime = cnt.nodes.new("ShaderNodeMix"); c_grime.data_type = 'RGBA'
    c_grime.inputs["A"].default_value = (0.18, 0.19, 0.22, 1.0)
    c_grime.inputs["B"].default_value = (0.35, 0.37, 0.41, 1.0)
    cnt.links.new(cz_mr.outputs["Result"], c_grime.inputs["Factor"])
    c_var = cnt.nodes.new("ShaderNodeMix"); c_var.data_type = 'RGBA'; c_var.blend_type = 'MULTIPLY'; c_var.inputs["Factor"].default_value = 0.28
    cnt.links.new(c_grime.outputs["Result"], c_var.inputs["A"]); cnt.links.new(cn.outputs["Color"], c_var.inputs["B"])
    cao = cnt.nodes.new("ShaderNodeAmbientOcclusion"); cao.samples = 2; cao.inputs["Distance"].default_value = 0.48
    c_ao = cnt.nodes.new("ShaderNodeMix"); c_ao.data_type = 'RGBA'; c_ao.blend_type = 'MULTIPLY'; c_ao.inputs["Factor"].default_value = 0.62
    cnt.links.new(c_var.outputs["Result"], c_ao.inputs["A"]); cnt.links.new(cao.outputs["Color"], c_ao.inputs["B"])
    cnt.links.new(c_ao.outputs["Result"], cbsdf.inputs["Base Color"])
    cbsdf.inputs["Roughness"].default_value = 0.86
    cbmp = cnt.nodes.new("ShaderNodeBump"); cbmp.inputs["Strength"].default_value = 0.06; cbmp.inputs["Distance"].default_value = 0.012
    cnt.links.new(cn.outputs["Fac"], cbmp.inputs["Height"]); cnt.links.new(cbmp.outputs["Normal"], cbsdf.inputs["Normal"])
    cnt.links.new(cbsdf.outputs["BSDF"], cout.inputs["Surface"])
    black_in = v6.a.make_matte_mat("V9_S2LoopholeDark", (0.03, 0.025, 0.03), (0.01, 0.01, 0.01), rough=0.95)

    fg_list, mg_list, bg_list = [], [], []

    # 1. SOLID TRENCH INTERIOR FLOOR (Natural parapet overhang shadow — ZERO opaque gobo darkening soldiers/sandbags!)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(2.2, -1.2, 0.0))
    tfloor = bpy.context.active_object; tfloor.name = "V9_S2TrenchFloor"; tfloor.scale = (26.0, 8.0, 1.0)
    tfloor.data.materials.append(v6.make_hazed_matte("V9_S2FloorCool", (0.34, 0.36, 0.42), 0.88, haze, 14, 60, 0.08))

    # Solid rear earthen/concrete trench bank behind foreground sandbags (`concrete_road_barrier` real GLTF!)
    import v10_real3d_kit as v10
    v10.spawn_v11_glb_instance("concrete_road_barrier", "V9_S2RearBank", loc=(2.2, -2.55, 0.0),
                               rot_deg=(0, 0, 0), target_dims=(26.0, 2.2, 0.92), override_mat=concrete_m)

    # Prominent foreground off-white burlap sandbags framing bottom edge cleanly (`REF f0185..f0275`!)
    fg_bags = v6.make_highpoly_sandbag_wall("V9_S2FgLipBags", loc=(1.6, -1.45, 1.18),
                                            cols_range=range(-10, 12), rows_count=3, bag_mat=bag_fg,
                                            step_x=0.64, step_z=0.22, jitter_seed=1918, subsurf_lvl=2)
    fg_list.append(fg_bags)

    # 2. REAL-GLTF CONCRETE TRENCH WALL (Lowered to `1.84m` so wall stays cleanly in bottom ~34% matching `REF f0248/f0275`!)
    trench_wall = _make_smooth_concrete_trench_wall("V9_S2ConcreteWall", loc=(2.4, 0.92, 0.0),
                                                    length=22.0, height=1.84, concrete_mat=concrete_m)
    mg_list.append(trench_wall)

    # Continuous cream-beige sandbag parapet atop the grey wall (z = 1.80m -> top 2.36m)
    parapet = v6.make_highpoly_sandbag_wall("V9_S2ParapetBags", loc=(2.4, 0.96, 1.80),
                                            cols_range=range(-16, 17), rows_count=3, bag_mat=bag_cream,
                                            step_x=0.56, step_z=0.185, jitter_seed=1917, subsurf_lvl=2)
    mg_list.append(parapet)

    # TWO Real-GLB Sniper Loophole Boxes (`pf_trench_plate` timber-framed openings + sandbag caps — ZERO flat cubes!)
    for ltag, lx in [("LoopholeL", -1.95), ("LoopholeR", 3.25)]:
        lroot = bpy.data.objects.new(f"V9_S2{ltag}", None); bpy.context.collection.objects.link(lroot)
        lroot.location = (lx, 0.94, 2.12)
        for sx, sz, dx, dz in [(0.74, 0.09, 0.0, 0.24), (0.74, 0.09, 0.0, -0.24),
                               (0.10, 0.56, -0.34, 0.0), (0.10, 0.56, 0.34, 0.0)]:
            v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"V9_S2{ltag}_Fr_{dx:+.2f}_{dz:+.2f}",
                                       loc=(dx, 0.0, dz), rot_deg=(0, 0, 0),
                                       target_dims=(sx, 0.58, sz), parent=lroot,
                                       center_z=True, override_mat=box_wood)
        v10.spawn_v11_glb_instance("pf_trench_plate", f"V9_S2{ltag}_Slit",
                                   loc=(0.0, 0.14, 0.0), rot_deg=(90, 0, 0),
                                   target_dims=(0.62, 0.40, 0.32), parent=lroot,
                                   center_z=True, override_mat=black_in)
        v6.make_highpoly_sandbag_wall(f"V9_S2{ltag}CapBags", loc=(lx, 0.94, 2.40),
                                      cols_range=range(-1, 1), rows_count=1, bag_mat=bag_cream,
                                      step_x=0.46, step_z=0.18, jitter_seed=1916, subsurf_lvl=2)
        mg_list.append(lroot)

    # TWO Real High-Poly CC0 Leaning Trench Ladders (`ladder_sectioned_01` single rail section, 8.5k verts!) + CC0 trench props!
    for ltag, lx in [("V9_S2LadderL", -1.32), ("V9_S2LadderR", 3.88)]:
        lad = v7.load_v7_asset("ladder_sectioned_01", ltag, loc=(lx, 0.44, 0.0), rot_deg=(-12, 0, 0), target_height=2.12, darken_mult=0.62)
        if lad:
            off_p = lad.children[0] if lad.children else lad
            for o in list(off_p.children):
                for sub in ([o] + list(o.children)):
                    if any(k in sub.name.lower() for k in ("ribbon", "section_02", "section_03")):
                        bpy.data.objects.remove(sub, do_unlink=True)
            mg_list.append(lad)
    for aid, nm, lp, rz, th, keep_s in [
        ("rusted_spade_01",      "V9_S2Spade",    ( 1.65,  0.45, 0.0),   18, 0.96, None),
        ("wooden_barrels_01",    "V9_S2Barrel",   ( 2.45,  0.35, 0.0),  -12, 0.78, None),
        ("old_military_crate",   "V10_S2Crate",   (-2.25,  0.15, 0.0),   14, 0.42, ["_a"]),
        ("metal_jerrycan_green", "V10_S2Jerry",   ( 1.15,  0.48, 0.0),  -26, 0.46, None),
        ("old_gas_mask",         "V10_S2GasMask", ( 2.02,  0.42, 0.0),   32, 0.30, None),
        ("pot_enamel_01",        "V10_S2EnamPot", ( 1.45,  0.22, 0.0),   15, 0.18, None),
        ("stick_grenade",        "V10_S2Grenade", (-0.15, -0.35, 0.02),  40, 0.28, None),
    ]:
        pr = v10.load_v10_isolated_asset(aid, nm, loc=lp, rot_deg=(0, 0, rz), keep_submeshes=keep_s, target_height=th, darken_mult=0.65)
        if pr:
            if aid == "stick_grenade":
                pr.rotation_euler = Euler((math.radians(84), 0.0, math.radians(rz)), 'XYZ')
            fg_list.append(pr)
    for aid, nm, lp, rp, md in [
        ("concrete_road_barrier_02", "V10_S2ConcBarrier", (-4.8, 12.2, 1.74), (0, 0,  18), 1.75),
        ("dead_tree_trunk_02",       "V10_S2DeadLog",     ( 9.5, 19.0, 1.78), (0, 6, -28), 4.2),
    ]:
        bo = v10.load_v10_isolated_asset(aid, nm, loc=lp, rot_deg=rp, target_max_dim=md, darken_mult=0.58)
        if bo: bg_list.append(bo)

    # Glowing Warm Trench Lantern (`wooden_lantern_01` / `Lantern_01`) mounted on real `pf_oak_plank_tile` timber post!
    lpost = v10.spawn_v11_glb_instance("pf_oak_plank_tile", "V9_S2LanPost",
                                       loc=(-1.55, 0.55, 1.25), rot_deg=(0, 90, 0),
                                       target_dims=(2.50, 0.09, 0.09), center_z=True, override_mat=dark_wood)
    v6.make_v6_oil_lantern("V9_S2Lantern", loc=(-1.38, 0.42, 1.98), light_energy=95.0, scale=0.95)
    if lpost: mg_list.append(lpost)

    # 3. TWO SEPARATE NARROW OLIVE WW1 AMMO CRATE TOWERS (`act1_trench_f0195.png`: clear gap between stacks!)
    crate_top_z = 1.08
    for ctag, cx, cy in [("TowerL", -0.68, 0.16), ("TowerR", 0.38, 0.02)]:
        c_bot = _make_ww1_olive_ammo_crate(f"V9_S2CrateBot_{ctag}", loc=(cx, cy, 0.0), rot_deg=(0, 0, 8 if cx < 0 else -6), w=0.52, d=0.40, h=0.54)
        c_top = _make_ww1_olive_ammo_crate(f"V9_S2CrateTop_{ctag}", loc=(cx, cy, 0.54), rot_deg=(0, 0, 2 if cx < 0 else -12), w=0.52, d=0.40, h=0.54)
        fg_list.extend([c_bot, c_top])

    # 4. RICH WET REDDISH-TERRACOTTA NO MAN'S LAND + GLEAMING SCATTERED PUDDLES + LOW WIRE FIELD!
    terrain = v8.make_cratered_battlefield_terrain(
        "V9_S2NoMansMud", mat=mud_mat, size_x=84.0, size_y=32.0, center=(4.0, 17.5), nx=112, ny=76,
        flat_zone_xy=(-10.0, 18.0, 1.5, 4.0),
        craters=[
            (-3.0, 9.5, 2.6, 0.28), (1.8, 8.6, 2.4, 0.27), (5.8, 9.8, 2.8, 0.29), (9.6, 11.0, 2.6, 0.28),
            (-1.2, 14.5, 3.0, 0.29), (3.8, 15.2, 3.2, 0.30), (8.4, 16.0, 3.0, 0.29),
            (0.8, 20.5, 3.4, 0.28), (6.8, 21.2, 3.2, 0.28), (-5.5, 19.8, 3.4, 0.28),
        ],
        ridge_y=32.0, ridge_amp=0.10, seed=1918
    )
    terrain.location.z = 1.78
    bg_list.append(terrain)

    # Low Hazy French Countryside Horizon Band + distant bombed-out skyline silhouette (`REF f0215/f0275`!)
    bg_list.append(v9env.make_v9_farmland_horizon_band("V9_S2FarmlandHorizon", y_start=34.0, y_end=250.0, x_half=240.0, z_base=1.80, z_rise=1.45, side=1, haze_col=haze, albedo_mult=0.68))
    bg_list.append(v9env.make_v9_distant_war_skyline("V9_S2WarSkyline", y_dist=48.0, z_base=1.82, haze_col=haze, seed=1917, x_range=(-22.0, 26.0)))

    # Wide seamless golden sunlit dust haze behind parapet (spans x=-5..+12 so ZERO vertical box edge seam on `f0248/f0275`!)
    bg_list.append(v9env.add_v9_golden_parapet_haze("V9_S2GoldenHaze", loc=(3.2, 3.6, 2.48), scale=(17.0, 2.6, 1.35), density=0.14))

    # 4 staggered depth rows of compact reddish-brown barbed wire pickets + horizontal wire + X-barricades + FAR TELEGRAPH LINE!
    bg_list.append(v9env.make_v9_dense_wire_field("V9_S2DenseWireField", y_rows=[5.8, 8.8, 12.6, 16.8],
                                                  x_range=(-14.0, 18.0), base_z=1.78, haze_col=haze, seed=1917))
    for bx in (-6.5, -3.2, 0.2, 3.6, 7.0, 10.4):
        bg_list.append(v8.make_chevaux_de_frise(f"V9_S2XBar_{bx:.1f}", loc=(bx, 11.2, 1.80), length=2.8, rot_z_deg=5, wood_mat=dark_wood))
    bg_list.append(v9env.make_v9_connected_telegraph_line(
        "V9_S2CC0Tele",
        pts_xyz=[(-14.0, 33.0, 1.82), (-4.0, 33.2, 1.84), (6.0, 33.0, 1.84), (16.0, 32.8, 1.82), (26.0, 32.5, 1.80)],
        height=4.0, darken_mult=0.62
    ))

    # Distant European Farmhouse Village + Soft Misty War Smoke on far-left horizon
    bg_list.append(v9env.make_v9_european_horizon_village("V9_S2EuroVillageL", loc=(-14.5, 56.0, 1.98), rot_z_deg=14.0, scale=0.52, include_church=True, haze_col=haze))
    bg_list.append(v9env.make_v9_diagonal_smoke_plume("V9_S2DiagSmokeL", (-8.6, 48.0, 5.8), length=10.5, radius=1.65,
                                                      tilt_deg=32.0, col_rgb=(0.56, 0.55, 0.64), density=0.95, f_start=176, f_end=299))
    dt_s2 = v7.load_v7_asset("dead_tree_trunk", "V9_S2DeadTreeL", loc=(-6.5, 22.0, 1.80), rot_deg=(0, 86, 22), target_max_dim=3.8, darken_mult=0.58)
    if dt_s2: bg_list.append(dt_s2)

    # HERO LONE DEAD FAKE TREE gleaming pale sunlit oat-cream against vivid cobalt sky (`REF f0248/f0275`!)
    lone_tree = _make_gnarled_hero_tree_v9("V9_S2LoneFakeTree", bark_mat, loc=(5.95, 24.5, 1.80), height=5.35, mode="intact")
    bg_list.append(lone_tree)

    # 5. TWO SLEEKER V9 GERMAN STAHLHELM SOLDIERS PERCHED SQUARELY ON SEPARATE OLIVE CRATE TOWERS (`scale=0.84`!)
    ger_l = v9.build_v9_char(
        "V9_GermanLeft", loc=(-0.68, 0.16, crate_top_z), uniform_png="uni_german.png",
        face_png="face_chat_left.png", helmet_style="stahlhelm", scale=0.84,
        ambient_floor=(0.24, 0.26, 0.34), rim_col=(1.0, 0.84, 0.54), rim_str=0.14,
        extra_faces=["face_officer_deadpan.png", "face_deadpan_blink.png", "face_blink.png"],
        foot_l_default=(-0.14, 0.0, 0.015), foot_r_default=(0.14, 0.0, 0.015),
    )
    ger_r = v9.build_v9_char(
        "V9_GermanRight", loc=(0.38, 0.02, crate_top_z), uniform_png="uni_german.png",
        face_png="face_skeptical_listen.png", helmet_style="stahlhelm", scale=0.84,
        ambient_floor=(0.24, 0.26, 0.34), rim_col=(1.0, 0.84, 0.54), rim_str=0.14,
        extra_faces=["face_chat_right.png", "face_comedic_ooo.png", "face_officer_deadpan.png",
                     "face_deadpan_blink.png", "face_blink.png"],
        foot_l_default=(-0.14, 0.0, 0.015), foot_r_default=(0.14, 0.0, 0.015),
    )

    # Animate EVERY frame (f0176..f0299): Left chats & gestures -> handoff -> Right gestures ->
    # 3-frame comedic wide-eyed OO beat (f0226..f0228) -> deadpan arm drop + synchronized blink!
    l_arm_lift = [(176, 1.0, "linear"), (208, 1.0, "ease_out"), (214, 0.0, "hold"), (299, 0.0, "hold")]
    r_arm_lift = [(176, 0.0, "hold"), (211, 0.0, "out_back"), (217, 1.0, "linear"),
                  (229, 1.0, "ease_out"), (236, 0.0, "hold"), (299, 0.0, "hold")]

    for f in range(176, 300):
        # --- LEFT GERMAN SOLDIER ---
        al = v9.interp_track(f, l_arm_lift)
        gest_l = 0.065 * math.sin((f - 176) * 0.42) * al
        gest_lx = 0.04 * math.cos((f - 176) * 0.28) * al
        # Left arm relaxed down; Right arm (viewer's right, buddy side!) or Left outer arm raised gesturing!
        # Match Shot 2 REF (f0176..f0208): Left soldier raises his outer-left arm bent upward-left gesturing!
        hl_down = Vector((-0.27, -0.06, 0.88))
        hl_up = Vector((-0.44 + gest_lx, -0.14, 1.38 + gest_l))
        hl_cur = hl_down.lerp(hl_up, al)
        hr_cur = Vector((0.26, -0.05, 0.88 + 0.012 * math.sin(f * 0.14)))
        breath_l = 0.010 * math.sin(f * 0.15)
        lean_l = 0.06 * al + 0.025 * math.sin((f - 176) * 0.35) * al
        head_nod_l = -0.06 * math.sin((f - 176) * 0.42) * al

        v9.set_v9_pose(
            ger_l, f,
            hip_offset=(0.0, 0.0, breath_l),
            hip_rot=(0.0, lean_l, 0.04 * al),
            hip_scale=(1.0 - breath_l * 0.4, 1.0, 1.0 + breath_l * 0.8),
            head_rot=(head_nod_l, -0.04 * al, 0.10 if f < 210 else 0.04),
            hand_l_local=hl_cur, hand_r_local=hr_cur,
            elbow_pole_l=Vector((-0.95, -0.55, -0.20)),
            elbow_pole_r=Vector((0.85, -0.55, -0.25)),
            expected_ground_z=crate_top_z,
        )

        # --- RIGHT GERMAN SOLDIER ---
        ar = v9.interp_track(f, r_arm_lift)
        # Freeze gesture mid-air during comedic OO beat (f0226..f0228)!
        is_ooo = (226 <= f <= 228)
        gest_r = (0.0 if is_ooo else 0.07 * math.sin((f - 212) * 0.46)) * ar
        # Right soldier raises his outer-right arm outward-right gesturing! (f0212..f0228 REF!)
        hr_down = Vector((0.27, -0.06, 0.88))
        hr_up = Vector((0.46, -0.14, 1.34 + gest_r))
        hr_r_cur = hr_down.lerp(hr_up, ar)
        hl_r_cur = Vector((-0.26, -0.05, 0.88 + 0.012 * math.sin(f * 0.14 + 1.2)))
        breath_r = 0.010 * math.sin(f * 0.15 + 1.4)

        # Comedic 3-frame pop on f0226..f0228 (subtle stretch + Stahlhelm +3cm hop!)
        ooo_pop = 0.045 if f == 226 else (0.025 if f == 227 else (0.010 if f == 228 else 0.0))
        helm_hop = 0.036 if f == 226 else (0.022 if f == 227 else (0.008 if f == 228 else 0.0))
        lean_r = -0.05 * ar + (0.04 if f < 210 else 0.0)
        head_nod_r = -0.06 * math.sin((f - 212) * 0.46) * ar if not is_ooo else 0.08

        v9.set_v9_pose(
            ger_r, f,
            hip_offset=(0.0, 0.0, breath_r + ooo_pop * 0.45),
            hip_rot=(0.0, lean_r, -0.04 * ar),
            hip_scale=(1.0 - ooo_pop * 0.6, 1.0, 1.0 + ooo_pop * 1.4),
            head_rot=(head_nod_r, 0.04 * ar, -0.10 if f < 210 else (-0.04 if not is_ooo else 0.0)),
            head_scale=(1.0 + ooo_pop * 0.7, 1.0, 1.0 + ooo_pop * 0.9),
            helmet_offset=(0.0, 0.0, helm_hop),
            hand_l_local=hl_r_cur, hand_r_local=hr_r_cur,
            elbow_pole_l=Vector((-0.85, -0.55, -0.25)),
            elbow_pole_r=Vector((0.95, -0.55, -0.20)),
            expected_ground_z=crate_top_z,
        )

    # Crisp 1-frame expression schedules + synchronized 2-frame blinks (f0239!)
    v9.schedule_faces_with_blinks(
        ger_l,
        base_schedule=[(176, "face_chat_left.png"), (210, "face_officer_deadpan.png")],
        blink_frames=[192, 239],
        blink_map={"face_officer_deadpan.png": "face_deadpan_blink.png"},
        default_blink="face_blink.png",
    )
    v9.schedule_faces_with_blinks(
        ger_r,
        base_schedule=[
            (176, "face_skeptical_listen.png"),
            (212, "face_chat_right.png"),
            (226, "face_comedic_ooo.png"),
            (229, "face_officer_deadpan.png"),
        ],
        blink_frames=[198, 239],
        blink_map={"face_officer_deadpan.png": "face_deadpan_blink.png"},
        default_blink="face_blink.png",
    )

    # 6. SMART RICKS CAMERA (True 3/4 Diagonal Trench Perspective matching `REF f0185..f0275`: wall in bottom 35%, vast sky + lone tree above!)
    smart_cam = sd.SmartRicksCamera("Cam_Act1_S2_V9", f_start=176, f_end=299)
    smart_cam.add_segment(176, 234, (-1.68, -3.12, 3.30), (-1.08, -3.12, 3.32), (0.75, 2.20, 2.52), (1.35, 2.20, 2.54), 24.5, 25.0, curve="linear")
    smart_cam.add_segment(234, 258, (-1.08, -3.12, 3.32), (2.82, -3.05, 3.38),  (1.35, 2.20, 2.54), (4.35, 2.60, 2.88), 25.0, 27.5, curve="smootherstep")
    smart_cam.add_segment(258, 299, (2.82, -3.05, 3.38),  (3.12, -2.95, 3.40),  (4.35, 2.60, 2.88), (4.55, 2.60, 2.92), 27.5, 28.2, curve="ease_out")

    smart_cam.set_auto_rack_focus(lambda f: Vector((0.0, 0.15, 2.40)) if f < 244 else Vector((5.2, 16.0, 2.65)), fstop=3.4)
    cam = smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    # Automated Gates P2, P4, P5, P6!
    v7.audit_character_anatomy([ger_l, ger_r], cam)
    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act1_V9_Part2_Trench")
    smart_cam.audit_camera_path(sc, obstacle_names=["V9_S2RivetedWall", "V9_S2ParapetBags"], step_f=8)
    v9.audit_v9_animation_integrity([ger_l, ger_r], label="Act1_V9_Part2_Trench")
    return sc


if __name__ == "__main__":
    mode = sys.argv[-1] if len(sys.argv) > 1 and sys.argv[-1] in ("audit10fps", "full") else "audit10fps"
    if mode == "audit10fps":
        # Fast forensic 10fps/hero-beat verification (24 key choreography frames across f0000..f0299!)
        p1_frames = [0, 6, 8, 13, 21, 24, 25, 32, 36, 40, 44, 60, 70, 79, 86, 98, 118, 162]
        p2_frames = [176, 195, 218, 227, 239, 246, 275]
        sc1 = build_act1_part1(w=540, h=960, samples=24, motion_blur=True)
        v6.render_frames_batch(sc1, {f: (f"f_{f:04d}", "day") for f in p1_frames}, RAW_AUDIT_DIR, RAW_AUDIT_DIR)
        sc2 = build_act1_part2_trench(w=540, h=960, samples=24, motion_blur=True)
        v6.render_frames_batch(sc2, {f: (f"f_{f:04d}", "day") for f in p2_frames}, RAW_AUDIT_DIR, RAW_AUDIT_DIR)
        print("V9_ACT1_AUDIT10FPS_DONE:", len(p1_frames) + len(p2_frames), "frames rendered!")
    else:
        # Full silky 30fps Zero-Grain RTX HD render (300 frames: f0000..f0299 @ 720x1280, 24 samples OIDN ACCURATE!)
        sc1 = build_act1_part1(w=720, h=1280, samples=24, motion_blur=True)
        sc1.cycles.adaptive_threshold = 0.016
        v6.render_frames_batch(sc1, {f: (f"f_{f:04d}", "day") for f in range(0, 176)}, RAW_FULL_DIR, RAW_FULL_DIR)
        sc2 = build_act1_part2_trench(w=720, h=1280, samples=24, motion_blur=True)
        sc2.cycles.adaptive_threshold = 0.016
        v6.render_frames_batch(sc2, {f: (f"f_{f:04d}", "day") for f in range(176, 300)}, RAW_FULL_DIR, RAW_FULL_DIR)
        print("V9_ACT1_FULL_30FPS_DONE: 300 frames rendered!")
