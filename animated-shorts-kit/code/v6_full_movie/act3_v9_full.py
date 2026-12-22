"""ACT 3 V9 FULL RICKS-GRADE CONTINUOUS 1-TAKE (f0500-f0694, 6.5s @ 30fps):
- Nighttime Two-Man Wooden Frame/Bow Sawing (`f0500..f0553`, exact `f0535` REF!)
- Real Tree Hinged Topple Backward Exposing Fresh Sawn Wood Butt + Hollow Fake Tree Entering Top (`f0554..f0561`, exact `f0558` REF!)
- Hollow Fake Tree Descending on Steel Wire + 16 Mechanical Bark Skirt Flaps Flaring Over Stump + Bow Saw Dropped Flat on Mud (`f0562..f0598`, exact `f0582` REF!)
- Smooth Dolly Push-In onto British Bark Painter w/ Red-Handled Paintbrush, Sculpted Zigzag Crack & Red-Striped White Paint Tin (`f0599..f0632`, exact `f0626` REF!)
- Sweeping Rightward Orbit Past Standing Fake Trunk Unveiling Fallen Real Log in Cratered Moonlit Mud + Mist + Coiled Smoke Plume (`f0633..f0649`, exact `f0648` REF!)
- Aerial Track + Counterclockwise Roll Match-Cut Aligning Fallen Real Log's Identical Zigzag Crack Dead Vertical (`f0650..f0694`, exact `f0685` REF!)

Usage:
  blender -b --factory-startup --python-exit-code 1 --python act3_v9_full.py -- review6
  blender -b --factory-startup --python-exit-code 1 --python act3_v9_full.py -- range 500 694
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler, Matrix

MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
HYBRID_DIR = r"e:\Animation\animated-shorts-kit\code\blender_hybrid_v4"
EXACT_DIR = r"e:\Animation\animated-shorts-kit\code\blender_rics_exact"
for p in (MOVIE_DIR, HYBRID_DIR, EXACT_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import v6_core as v6
import v7_studio_engine as v7
import v8_density_dressing as v8
import v8_smart_director as sd
import v9_anim_rig as v9
import v9_env_lookdev as v9env


def _setup_cycles_safe(sc, samples=24, adaptive_thr=0.016, motion_blur=False):
    sc.render.use_persistent_data = False
    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = adaptive_thr
    sc.cycles.use_animated_seed = False
    sc.cycles.seed = 0
    sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 1.6
    sc.cycles.sample_clamp_direct = 10.0
    sc.cycles.sample_clamp_indirect = 3.0
    sc.cycles.use_denoising = True
    sc.cycles.denoising_use_gpu = True
    try:
        sc.cycles.denoiser = 'OPENIMAGEDENOISE'
        sc.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
        sc.cycles.denoising_prefilter = 'ACCURATE'
    except Exception:
        pass
    sc.render.use_motion_blur = motion_blur
    if motion_blur:
        sc.render.motion_blur_shutter = 0.16


def _mute_british_khaki(ch, sat=0.58, val=0.72):
    hip = ch.get("hip")
    if hip is None:
        return
    for o in [hip] + list(hip.children):
        if o.type == 'MESH' and o.data and o.data.materials:
            for m in o.data.materials:
                if m and m.use_nodes and ("Uniform" in m.name or "Body" in m.name or "Torso" in m.name):
                    nt = m.node_tree
                    bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
                    if bsdf and bsdf.inputs["Base Color"].is_linked:
                        src = bsdf.inputs["Base Color"].links[0].from_socket
                        hsv = nt.nodes.new("ShaderNodeHueSaturation")
                        hsv.inputs["Hue"].default_value = 0.495
                        hsv.inputs["Saturation"].default_value = sat
                        hsv.inputs["Value"].default_value = val
                        nt.links.new(src, hsv.inputs["Color"])
                        nt.links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])


def _zigzag_crack_offset_ang(z, z0=1.04, z1=1.64):
    """Exact 7-tooth jagged lightning-bolt azimuth offset (radians) along height z in [z0, z1]."""
    u = max(0.0, min(1.0, (z - z0) / max(1e-5, z1 - z0)))
    # Piecewise linear sawtooth vertices (u from bottom=0 -> top=1) matching REF `f0626` jagged bark crack!
    pts = [
        (0.00,  0.00),
        (0.14, -0.09),
        (0.28,  0.07),
        (0.45, -0.10),
        (0.60,  0.08),
        (0.76, -0.08),
        (0.90,  0.05),
        (1.00,  0.00),
    ]
    for i in range(len(pts) - 1):
        u0, a0 = pts[i]
        u1, a1 = pts[i + 1]
        if u0 <= u <= u1:
            t = (u - u0) / max(1e-5, u1 - u0)
            return a0 + (a1 - a0) * t
    return 0.0


def _make_fluted_trunk_mesh(name, height=4.4, r_bot=0.52, r_mid=0.42, r_top=0.50,
                            n_u=72, n_v=36, n_flutes=24, hollow=False, cut_cap_bottom=False,
                            cut_cap_top=False, bark_mat=None, cut_mat=None, inner_mat=None,
                            with_crown_stubs=True, carved_crack_ang=None,
                            carved_crack_z=(1.04, 1.64), seed=1917):
    """High-Craft 24-Furrow Sculpted WWI Dead Tree Trunk (solid w/ fresh sawn cap OR hollow fake shell!)
    with OPTIONAL REAL PHYSICALLY CARVED 3D V-SHAPED ZIGZAG CRACK GROOVE indented directly into the bark mesh!"""
    rng = random.Random(seed)
    bm = bmesh.new()
    rings = []
    ring_is_groove = []
    z_c0, z_c1 = carved_crack_z
    for iv in range(n_v + 1):
        t = iv / float(n_v)
        z = t * height
        if t < 0.25:
            u = t / 0.25
            r_base = r_bot * (1.0 - u) + r_mid * u
        elif t < 0.78:
            u = (t - 0.25) / 0.53
            r_base = r_mid * (1.0 + 0.06 * math.sin(u * math.pi))
        else:
            u = (t - 0.78) / 0.22
            r_base = r_mid + (r_top - r_mid) * (u ** 1.4)
        ring = []
        g_row = []
        for iu in range(n_u):
            ang = (iu / float(n_u)) * math.tau
            twist = ang + 0.22 * math.sin(t * 3.2)
            flute = math.sin(twist * n_flutes) * 0.048 + math.cos(twist * (n_flutes // 2) + 0.7) * 0.024
            z_cur = z
            if with_crown_stubs and iv == n_v:
                z_cur += 0.22 * max(0.0, math.sin(ang * 5.0 + 0.4)) + 0.14 * max(0.0, math.cos(ang * 7.0))
            flute_scale = (0.12 + 0.88 * min(1.0, t / 0.14)) if cut_cap_bottom else 1.0
            r = r_base + flute * flute_scale * (1.0 + 0.22 * (1.0 - t))

            # REAL PHYSICAL 3D CARVED ZIGZAG GROOVE indented deeply into bark mesh (`f0610..f0636`!)
            in_groove = 0
            if carved_crack_ang is not None and (z_c0 - 0.03) <= z <= (z_c1 + 0.03):
                # Smooth fade at very top/bottom tips of crack
                z_env = min(1.0, max(0.0, min((z - (z_c0 - 0.03)) / 0.055, ((z_c1 + 0.03) - z) / 0.055)))
                c_ang = carved_crack_ang + _zigzag_crack_offset_ang(z, z_c0, z_c1)
                da = math.atan2(math.sin(ang - c_ang), math.cos(ang - c_ang))
                ada = abs(da)
                if ada < 0.068:
                    # Deep V-carved fissure cleft indented -0.125m straight into trunk!
                    depth = (1.0 - ada / 0.068) * 0.125 * z_env
                    r = r_base + 0.012 - depth
                    if ada < 0.045 and z_env > 0.35:
                        in_groove = 1
                elif ada < 0.135:
                    # Crisp slightly raised splintered bark lip flanking both sides of the carved groove!
                    lip_u = (ada - 0.068) / (0.135 - 0.068)
                    r = max(r, r_base + 0.026 * math.sin(lip_u * math.pi) * z_env)

            ring.append(bm.verts.new((r * math.cos(ang), r * math.sin(ang), z_cur)))
            g_row.append(in_groove)
        rings.append(ring)
        ring_is_groove.append(g_row)

    # Outer bark faces (mat index 0; carved wood groove inner walls get mat index 1 for fresh splintered wood bevel!)
    for iv in range(n_v):
        r0, r1 = rings[iv], rings[iv + 1]
        g0, g1 = ring_is_groove[iv], ring_is_groove[iv + 1]
        for iu in range(n_u):
            iu2 = (iu + 1) % n_u
            f = bm.faces.new((r0[iu], r0[iu2], r1[iu2], r1[iu]))
            if (g0[iu] + g0[iu2] + g1[iu2] + g1[iu]) >= 2:
                f.material_index = 1
                f.smooth = False
            else:
                f.material_index = 0
                f.smooth = True

    if hollow:
        # Hollow dark interior cylinder + crisp thick bottom rim (`f0558` exact dark hollow cavity!)
        in_rings = []
        for iv in (0, 2, 10, n_v - 4):
            t = iv / float(n_v)
            z = t * height
            r_in = (r_bot * 0.80) if iv == 0 else (r_mid * 0.76)
            in_rings.append([bm.verts.new((r_in * math.cos(iu * math.tau / n_u),
                                           r_in * math.sin(iu * math.tau / n_u), z)) for iu in range(n_u)])
        # Bottom rim lip connecting outer rings[0] -> inner in_rings[0]
        for iu in range(n_u):
            iu2 = (iu + 1) % n_u
            f = bm.faces.new((rings[0][iu], in_rings[0][iu], in_rings[0][iu2], rings[0][iu2]))
            f.material_index = 2; f.smooth = True
        for k in range(len(in_rings) - 1):
            a, b = in_rings[k], in_rings[k + 1]
            for iu in range(n_u):
                iu2 = (iu + 1) % n_u
                f = bm.faces.new((a[iu], b[iu], b[iu2], a[iu2]))
                f.material_index = 2; f.smooth = True
        # Dark top inner cap closing the hollow cave
        f_in_top = bm.faces.new(in_rings[-1])
        f_in_top.material_index = 2
    elif cut_cap_bottom:
        c_bot = bm.verts.new((0.0, 0.0, 0.0))
        for iu in range(n_u):
            iu2 = (iu + 1) % n_u
            f = bm.faces.new((c_bot, rings[0][iu2], rings[0][iu]))
            f.material_index = 1; f.smooth = False

    if cut_cap_top:
        c_top = bm.verts.new((0.0, 0.0, height))
        for iu in range(n_u):
            iu2 = (iu + 1) % n_u
            f = bm.faces.new((c_top, rings[-1][iu], rings[-1][iu2]))
            f.material_index = 1; f.smooth = False
    else:
        c_top = bm.verts.new((0.0, 0.0, height - 0.10))
        for iu in range(n_u):
            iu2 = (iu + 1) % n_u
            f = bm.faces.new((c_top, rings[-1][iu], rings[-1][iu2]))
            f.material_index = 0; f.smooth = True

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(f"{name}_M"); bm.to_mesh(me); bm.free()
    obj = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(obj)
    obj.data.materials.append(bark_mat)
    obj.data.materials.append(cut_mat if cut_mat else bark_mat)
    obj.data.materials.append(inner_mat if inner_mat else bark_mat)

    # Shattered stubby dead crown branches (`f0535/f0558/f0582` exact crown silhouette!)
    if with_crown_stubs:
        for bi in range(6):
            ang = bi * (math.tau / 6.0) + rng.uniform(-0.25, 0.25)
            blen = rng.uniform(0.32, 0.62)
            bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.11, radius2=0.05, depth=blen,
                                            location=(math.cos(ang) * r_top * 0.78, math.sin(ang) * r_top * 0.78, height - 0.15 + rng.uniform(-0.1, 0.2)))
            br = bpy.context.active_object; br.parent = obj
            br.rotation_euler = Euler((math.sin(ang) * 0.55, -math.cos(ang) * 0.55, 0.0), 'XYZ')
            br.data.materials.append(bark_mat)
    return obj


def _make_progressive_painted_crack(name, parent, crack_ang, r_surf=0.455, z0=1.04, z1=1.64, f_start_paint=604, f_end_paint=636):
    """Build 7 progressive wet-black paint fissure segments sitting INSIDE the real carved 3D groove on `fake_shell`,
    turning jet-black segment-by-segment FROM TOP TO BOTTOM right behind the moving red paintbrush tip (`f0604..f0636`)!
    Also returns a helper `eval_crack_pt(u_top_to_bot)` returning exact local (x, y, z) on the zigzag centerline!"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.parent = parent

    ink_m = bpy.data.materials.new(f"{name}_WetBlackInk")
    ink_m.use_nodes = True; nt = ink_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.010, 0.009, 0.012, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.94   # Velvety matte charcoal bark fissure (ZERO glossy white plastic glare on f0685!)
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.04
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.0
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # Carve subtle dark-shaded recessed raw wood bevel inside the real trunk groove (ZERO bright floating macaroni rim wires!)
    u_nodes = [1.00, 0.90, 0.76, 0.60, 0.45, 0.28, 0.14, 0.00]
    def _pt_at_u(u_bot):
        z = z0 + (z1 - z0) * u_bot
        ang = crack_ang + _zigzag_crack_offset_ang(z, z0, z1)
        return Vector((r_surf * math.cos(ang), r_surf * math.sin(ang), z)), ang

    # 7 progressive jet-black painted inner fissure wedges tucked cleanly INSIDE the real carved V-groove mouth!
    n_seg = len(u_nodes) - 1
    for si in range(n_seg):
        p0, a0 = _pt_at_u(u_nodes[si])
        p1, a1 = _pt_at_u(u_nodes[si + 1])
        cd = bpy.data.curves.new(f"{name}_InkSeg_{si}C", 'CURVE'); cd.dimensions = '3D'
        cd.bevel_depth = 0.015 if (1 <= si <= 5) else 0.010
        cd.bevel_resolution = 3; cd.use_fill_caps = True
        sp = cd.splines.new('POLY'); sp.points.add(1)
        # Recessed cleanly inside the physically carved V-groove so real bark ridges frame the dark painted fissure naturally!
        sp.points[0].co = (p0.x * 0.945, p0.y * 0.945, p0.z, 1.0)
        sp.points[1].co = (p1.x * 0.945, p1.y * 0.945, p1.z, 1.0)
        so = bpy.data.objects.new(f"{name}_InkSeg_{si}", cd); bpy.context.collection.objects.link(so)
        so.parent = root; so.data.materials.append(ink_m)
        f_reveal = int(round(f_start_paint + (f_end_paint - f_start_paint) * ((si + 0.5) / float(n_seg))))
        v6.key_vis_tree(so, 500, False)
        v6.key_vis_tree(so, f_reveal, True)

    def eval_top_to_bot(u_prog):
        """u_prog in [0..1] (0=top of crack z1, 1=bottom of crack z0) -> exact local (x,y,z) on trunk surface!"""
        u_bot = 1.0 - max(0.0, min(1.0, u_prog))
        pt, _ = _pt_at_u(u_bot)
        return pt

    return root, eval_top_to_bot


def _make_v9_bow_saw(name="V9_BowSaw"):
    """Exact `act3_night_saw_f0535.png` Two-Man Wooden Frame/Bow Saw:
    - Twin vertical golden-orange wooden uprights (`x = ±0.78m`)
    - Middle horizontal wooden stretcher bar + taut golden top tension cord + dark steel serrated blade!"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    wood_m = v6.a.make_matte_mat(f"{name}_Wood", (0.82, 0.56, 0.22), (0.42, 0.26, 0.08), rough=0.58)
    blade_m = v6.a.make_metal_mat(f"{name}_Blade", (0.09, 0.11, 0.15), 0.85, 0.30)
    wire_m = v6.a.make_matte_mat(f"{name}_Wire", (0.86, 0.74, 0.42), (0.45, 0.36, 0.18), rough=0.48)

    # Vertical wooden handle uprights (origin at bottom edge so dropping forward onto mud hinges cleanly!)
    for sx in (-0.78, 0.78):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx, 0.0, 0.44))
        u = bpy.context.active_object; u.parent = root; u.scale = (0.055, 0.048, 0.88)
        bv = u.modifiers.new("Bv", 'BEVEL'); bv.width = 0.008; bv.segments = 2
        u.data.materials.append(wood_m)
    # Horizontal stretcher bar
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.48))
    st = bpy.context.active_object; st.parent = root; st.scale = (1.58, 0.040, 0.046); st.data.materials.append(wood_m)
    # Taut top tension cord
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.008, depth=1.56, location=(0.0, 0.0, 0.82))
    cw = bpy.context.active_object; cw.parent = root; cw.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ'); cw.data.materials.append(wire_m)
    # Dark steel serrated blade at z=0.18m (biting into stump kerf!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.16))
    bl = bpy.context.active_object; bl.parent = root; bl.scale = (1.56, 0.012, 0.068); bl.data.materials.append(blade_m)
    return root


def _make_red_striped_paint_tin(name="V9_PaintTin", loc=(0, 0, 0)):
    """V11 Real-GLTF Paint Tin (`pot_enamel_01` / `oil_tin` — ZERO bare primitive cylinders, `REF f0626`!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    aid = "pot_enamel_01" if v10.has_3d_asset("pot_enamel_01") else "oil_tin"
    tin = v10.load_v10_isolated_asset(aid, f"{name}_GLTF", loc=(0, 0, 0), rot_deg=(0, 0, 18),
                                      target_height=0.24, darken_mult=0.95, tint_rgb=(1.05, 0.96, 0.92))
    if tin:
        tin.parent = root
    return root


def build_act3_v9(w=540, h=960, samples=24, motion_blur=False):
    F_START, F_END = 500, 694
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START
    sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    # 1. V9 STORMY MOONLIT NIGHT WORLD + HIGH FULL MOON UPPER-LEFT + COOL MOON KEY!
    v9env.setup_v9_night_storm_world(env_strength=0.22, moon_dir_xyz=(-0.44, 0.82, 0.34))
    v6.add_sun("V9_Act3MoonKey", rot_deg=(46, 18, -28), energy=1.35, col_rgb=(0.64, 0.76, 1.0), angle_deg=5.0)
    # Dedicated macro key + warm ochre side rim active ONLY during f0655..f0694 (`f0685` pale-blue & warm-ochre Luma~124 relief!)
    m_key = v6.add_sun("V9_Act3MacroKey", rot_deg=(34, -22, 132), energy=0.0, col_rgb=(0.84, 0.90, 1.0), angle_deg=16.0)
    m_rim = v6.add_sun("V9_Act3MacroOchreRim", rot_deg=(62, 28, -42), energy=0.0, col_rgb=(1.0, 0.80, 0.50), angle_deg=16.0)
    for fi, ek, er in [(F_START, 0.0, 0.0), (654, 0.0, 0.0), (668, 9.2, 5.2), (F_END, 9.2, 5.2)]:
        m_key.data.energy = ek; m_key.data.keyframe_insert("energy", frame=fi)
        m_rim.data.energy = er; m_rim.data.keyframe_insert("energy", frame=fi)

    # High Crisp Glowing Full Moon cleanly high in upper-left night sky (NEVER blasting behind soldier's shoulder on `f0582`!)
    moon_o = v6.add_full_moon("V9_Act3FullMoon", loc=(-4.6, 24.0, 12.6), radius=0.52)
    for mc in moon_o.children:
        if "Halo" in mc.name and mc.data.materials:
            for nd in mc.data.materials[0].node_tree.nodes:
                if nd.type == 'MATH' and nd.operation == 'MULTIPLY':
                    nd.inputs[1].default_value = 0.16

    # 2. V9.13 MIDNIGHT CRATERED NO-MAN'S-LAND W/ SHIMMERING MOONLIT PUDDLES (`REF f0582` cool slate-violet + `REF f0650` gleaming night pools!)
    wet_m = v9env.make_v9_wet_clay_puddle_mat(
        "V9_Act3WetMud", puddle_z=-0.16,
        dry_col=(0.024, 0.022, 0.042), wet_col=(0.012, 0.015, 0.032),
        water_col=(0.08, 0.12, 0.22), haze_col=(0.14, 0.20, 0.34), haze_start=12.0, haze_end=48.0, haze_amt=0.45
    )
    terrain = v8.make_cratered_battlefield_terrain(
        "V9_Act3Terrain", mat=wet_m, size_x=64.0, size_y=64.0, center=(0.0, 10.0), nx=96, ny=72,
        flat_zone_xy=(-2.6, 4.2, -4.5, 4.0),
        craters=[(-3.6, 5.8, 2.8, 0.48), (4.6, 6.8, 3.0, 0.55), (1.8, 7.6, 2.4, 0.38),
                 (3.4, 10.2, 2.8, 0.48), (-1.4, 9.8, 2.6, 0.44), (-6.2, 11.5, 3.6, 0.72),
                 (6.2, 12.2, 3.8, 0.75), (1.2, 14.5, 3.4, 0.65)],
        ridge_y=15.0, ridge_amp=1.05, seed=1918
    )
    # Glowing moonlit puddle pool on left (`f0535/f0558` bright white-blue moonlit water sheen on left!)
    pool_m = bpy.data.materials.new("V9_MoonPuddleSheen")
    pool_m.use_nodes = True; ntp = pool_m.node_tree
    bp = ntp.nodes.get("Principled BSDF")
    bp.inputs["Base Color"].default_value = (0.16, 0.22, 0.34, 1.0)
    bp.inputs["Roughness"].default_value = 0.04; bp.inputs["Metallic"].default_value = 0.22
    if "Emission Color" in bp.inputs:
        bp.inputs["Emission Color"].default_value = (0.52, 0.62, 0.82, 1.0); bp.inputs["Emission Strength"].default_value = 0.28
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(-2.4, 2.6, 0.012))
    puddle_l = bpy.context.active_object; puddle_l.name = "V9_LeftMoonPuddle"
    puddle_l.scale = (3.4, 3.8, 1.0); puddle_l.data.materials.append(pool_m)

    # Slatted wooden duckboard protruding from bottom-right (`f0535/f0558/f0582` exact orange-tan duckboard!)
    duck_wood = v6.make_pbr_planks_mat("V9_Act3DuckWood", tint=(0.62, 0.38, 0.16))
    duck = v6.make_slatted_duckboard("V9_Act3Duckboard", loc=(1.72, -1.25, 0.0), rot_z_deg=4, length=1.95, width=0.84, num_slats=10, wood_mat=duck_wood)

    # Sparkling golden sawdust flakes around trunk base (`f0535/f0558`!)
    sawdust_m = v6.a.make_emis_mat("V9_SparklingSawdustM", (0.98, 0.86, 0.56), strength=1.4)
    sawdust = v8.scatter_ground_debris("V9_Act3Sawdust", center=(0.0, 0.42), radius_xy=(1.25, 0.45), count=48,
                                       size_range=(0.012, 0.026), mat=sawdust_m, seed=1918)

    # Distant barbed-wire X-stakes, CONNECTED CC0 TELEGRAPH LINE, moonlit European village & rolling night countryside horizon (`f0535/f0648`!)
    stake_m = v6.make_hazed_matte("V9_Act3Stake", (0.12, 0.11, 0.14), rough=0.86, haze_col=(0.24, 0.30, 0.44), start_m=6, end_m=28, haze_amt=0.40)
    bg_list = []
    for bx, by, rz in [(-4.2, 8.2, 14), (2.4, 7.2, -12), (4.6, 8.4, 10), (7.5, 9.2, -8)]:
        bg_list.append(v8.make_chevaux_de_frise(f"V9_Act3XBar_{bx:.1f}", loc=(bx, by, 0.0), length=2.4, rot_z_deg=rz, wood_mat=stake_m))
    bg_list.append(v9env.make_v9_connected_telegraph_line(
        "V9_Act3CC0Tele", pts_xyz=[(-10.0, 14.5, 0.0), (-2.0, 14.8, 0.0), (6.0, 14.4, 0.0), (14.0, 14.6, 0.0)],
        height=4.0, darken_mult=0.42
    ))
    bg_list.append(v9env.make_v9_farmland_horizon_band("V9_Act3NightHorizon", y_start=26.0, y_end=210.0, x_half=200.0, z_base=0.15, z_rise=3.8, side=1, haze_col=(0.05, 0.08, 0.15), albedo_mult=0.16))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_Act3NightVillage", loc=(-12.5, 58.0, 0.25), rot_z_deg=-10.0, scale=0.45, include_church=True, haze_col=(0.05, 0.08, 0.15), albedo_mult=0.10))
    import v10_real3d_kit as v10
    for aid, nm, lp, rp, th, keep_s in [
        ("old_military_crate",   "V10_Act3Crate",    (2.6,  0.25, 0.0), (0, 0, -24), 0.44, ["_a"]),
        ("metal_jerrycan_green", "V10_Act3Jerry",    (2.95, 0.80, 0.0), (0, 0,  18), 0.46, None),
        ("wooden_bucket_01",     "V10_Act3Bucket",   (-1.95,-0.55,0.0), (0, 0,  12), 0.36, None),
        ("rusted_spade_01",      "V9_Act3Spade",     (2.15, 0.55, 0.0), (0, 0,  18), 0.92, None),
        ("bark_debris_01",       "V9_Act3BarkDeb",   (-1.35,1.45, 0.0), (0, 0,  32), 0.22, None),
        ("tree_stump_02",        "V10_Act3BgStump",  (-4.4, 9.8,  0.0), (0, 0,  42), 0.72, None),
        ("namaqualand_boulder_02","V10_Act3Boulder", (4.8,  5.6, -0.08),(0, 0, -35), 0.58, None),
    ]:
        pr = v10.load_v10_isolated_asset(aid, nm, loc=lp, rot_deg=rp, keep_submeshes=keep_s, target_height=th, darken_mult=0.50)
        if pr: bg_list.append(pr)
    for aid, nm, lp, rp, md in [
        ("dead_tree_trunk_02", "V10_Act3DeadLog", (-6.2, 14.5, 0.0), (0, 8, 22), 4.2),
        ("dead_quiver_trunk",  "V10_Act3DeadTr2", ( 7.4, 15.2, 0.0), (0, 4, -18), 3.6),
    ]:
        pr = v10.load_v10_isolated_asset(aid, nm, loc=lp, rot_deg=rp, target_max_dim=md, darken_mult=0.48)
        if pr: bg_list.append(pr)
    # Crisp slim coiled dark-slate smoke plume + soft radial moonlit battle-mist (ZERO rectangular cube glow bar on `f0650`!)
    bg_list.append(v9env.make_v9_diagonal_smoke_plume(
        "V9_Act3CoiledSmoke", loc=(3.2, 14.5, 3.8), length=8.5, radius=1.22, tilt_deg=-22.0,
        col_rgb=(0.18, 0.21, 0.28), density=1.95, f_start=F_START, f_end=F_END
    ))
    mist_o = v9env.add_v9_golden_parapet_haze("V9_Act3NightMist", loc=(3.4, 11.5, 1.45), scale=(7.5, 4.8, 3.4), density=0.18)
    for nd in mist_o.data.materials[0].node_tree.nodes:
        if nd.type == 'PRINCIPLED_VOLUME':
            nd.inputs["Color"].default_value = (0.58, 0.68, 0.88, 1.0)
            nd.inputs["Emission Color"].default_value = (0.48, 0.58, 0.80, 1.0)
            nd.inputs["Emission Strength"].default_value = 0.045
    bg_list.append(mist_o)
    # Tiny glowing red-orange crater embers flanking the fallen log (`f0648` exact detail!)
    ember_m = v6.a.make_emis_mat("V9_CraterEmber", (1.0, 0.22, 0.06), strength=14.0)
    for ex, ey in [(0.75, 3.85), (3.85, 5.10)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.065, location=(ex, ey, 0.08))
        em_o = bpy.context.active_object; em_o.data.materials.append(ember_m)

    # 3. HERO TREES: REAL STUMP + HINGED TOPPLING REAL TRUNK + DESCENDING HOLLOW FAKE TREE w/ 16 FLARING SKIRT FLAPS!
    bark_m = v9env.make_v9_crisp_bark_mat("V9_Act3CrispBark", ridge_col=(0.56, 0.48, 0.38),
                                          crevice_col=(0.015, 0.014, 0.022), haze_col=(0.30, 0.36, 0.50),
                                          haze_start=12.0, haze_end=42.0, haze_amt=0.28)
    cut_wood_m = v9env.make_v9_wood_rings_mat("V9_FreshCutWood", light_col=(0.82, 0.78, 0.74), dark_col=(0.64, 0.58, 0.54))
    hollow_in_m = v6.a.make_matte_mat("V9_HollowInner", (0.78, 0.44, 0.14), (0.06, 0.035, 0.02), rough=0.72)

    tree_xy = Vector((0.0, 0.90, 0.0))

    # 3A. Rooted Real Stump (`z = 0..0.46m`) with bright sawn top cap!
    real_stump = _make_fluted_trunk_mesh(
        "V9_RealStump", height=0.46, r_bot=0.64, r_mid=0.52, r_top=0.48,
        n_u=64, n_v=10, n_flutes=24, hollow=False, cut_cap_top=True,
        bark_mat=bark_m, cut_mat=cut_wood_m, with_crown_stubs=False, seed=1917
    )
    real_stump.location = tree_xy

    # 3B. Real Upper Trunk hinged at `(0, 0.90, 0.46)` -> topples straight back (`f0554..f0561`) -> lies diagonally (`f0648/f0685`)!
    real_piv = bpy.data.objects.new("V9_RealTrunkPiv", None); bpy.context.collection.objects.link(real_piv)
    real_trunk = _make_fluted_trunk_mesh(
        "V9_RealUpperTrunk", height=4.40, r_bot=0.48, r_mid=0.42, r_top=0.54,
        n_u=96, n_v=48, n_flutes=24, hollow=False, cut_cap_bottom=True,
        bark_mat=bark_m, cut_mat=cut_wood_m, with_crown_stubs=True,
        carved_crack_ang=-math.pi * 0.5, carved_crack_z=(1.76, 2.34), seed=1917
    )
    real_trunk.parent = real_piv
    # Matching carved + black-inked zigzag crack on the real fallen log (`f0685` macro match-cut!)
    _make_progressive_painted_crack("V9_RealLogZigzag", real_trunk, crack_ang=-math.pi * 0.5, r_surf=0.445,
                                    z0=1.76, z1=2.34, f_start_paint=500, f_end_paint=501)

    # Animate Real Trunk Topple (`f0500..f0553` upright -> `f0554..f0561` pitches straight back exposing bright circular butt @ f0558!)
    for f in range(F_START, F_END + 1):
        if f <= 553:
            p_loc = Vector((0.0, 0.90, 0.46))
            p_rot = (0.0, 0.0, 0.0)
        elif f <= 562:
            # Explicit mid-fall angle `-52°` at `f0558` so entire toppling trunk + bright glowing round cut butt face show cleanly!
            u = (f - 553) / 9.0
            ang_x = v9.interp_track(f, [(553, 0.0, "ease_in"), (558, -54.0, "smooth"), (562, -88.0, "ease_out")])
            p_loc = Vector((0.0 + 0.85 * (u ** 1.4), 0.90 + 1.05 * (u ** 1.3), 0.46 - 0.02 * u))
            p_rot = (math.radians(ang_x), 0.0, math.radians(-26.0 * (u ** 1.6)))
        elif f <= 598:
            # Tuck fallen log cleanly behind right soldier during `f0582` skirt reveal so ZERO bright cut butt peeks beside skirt!
            p_loc = Vector((1.78, 2.55, 0.42))
            p_rot = (math.radians(-88.0), 0.0, math.radians(-26.0))
        elif f <= 620:
            u_b = (f - 598) / 22.0
            p_loc = Vector((1.78, 2.55, 0.42)).lerp(Vector((0.85, 1.95, 0.44)), u_b)
            p_rot = (math.radians(-88.0), 0.0, math.radians(-26.0))
        else:
            p_loc = Vector((0.85, 1.95, 0.44))
            p_rot = (math.radians(-88.0), 0.0, math.radians(-26.0))
        real_piv.location = p_loc; real_piv.rotation_euler = Euler(p_rot, 'XYZ')
        real_piv.keyframe_insert("location", frame=f); real_piv.keyframe_insert("rotation_euler", frame=f)

    # 3C. Hollow Fake Tree Descending on Vertical Steel Cable + REAL CARVED 3D ZIGZAG CRACK GROOVE AT `-132°` (faces camera & painter!)
    fake_root = bpy.data.objects.new("V9_FakeTreeRoot", None); bpy.context.collection.objects.link(fake_root)
    FAKE_CRACK_ANG = math.radians(-132.0)
    fake_shell = _make_fluted_trunk_mesh(
        "V9_FakeHollowShell", height=3.35, r_bot=0.60, r_mid=0.43, r_top=0.52,
        n_u=112, n_v=56, n_flutes=24, hollow=True,
        bark_mat=bark_m, cut_mat=cut_wood_m, inner_mat=hollow_in_m, with_crown_stubs=True,
        carved_crack_ang=FAKE_CRACK_ANG, carved_crack_z=(1.04, 1.64), seed=1918
    )
    fake_shell.parent = fake_root; fake_shell.location = (0.0, 0.0, 0.0)
    _, eval_fake_crack_local = _make_progressive_painted_crack(
        "V9_FakeTreeZigzag", fake_shell, crack_ang=FAKE_CRACK_ANG, r_surf=0.450,
        z0=1.04, z1=1.64, f_start_paint=604, f_end_paint=636
    )

    # Thin taut vertical steel suspension cable attached cleanly to crown top (`z=3.35 -> 12.35`)!
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.011, depth=9.0, location=(0.0, 0.0, 7.8))
    cable = bpy.context.active_object; cable.name = "V9_FakeTreeWire"; cable.parent = fake_root
    cable.data.materials.append(v6.a.make_metal_mat("V9_SteelWireM", (0.58, 0.62, 0.70), 0.85, 0.28))

    # 24 Sleek Sculpted Bark Skirt Petals + Warm Amber Inner Stump Glow active during flare (`REF f0582`!)
    flaps_grp = bpy.data.objects.new("V9_SkirtFlapsGrp", None); bpy.context.collection.objects.link(flaps_grp)
    flaps_grp.parent = fake_root
    flaps = []
    n_flaps = 24
    for fi in range(n_flaps):
        ang = fi * (math.tau / n_flaps)
        fpiv = bpy.data.objects.new(f"V9_SkirtFlapPiv_{fi:02d}", None); bpy.context.collection.objects.link(fpiv)
        fpiv.parent = flaps_grp
        fpiv.location = (math.cos(ang) * 0.56, math.sin(ang) * 0.56, 0.85)
        fpiv.rotation_euler = Euler((0.0, 0.0, ang), 'XYZ')
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.015, 0.0, -0.40))
        fl = bpy.context.active_object; fl.parent = fpiv; fl.scale = (0.032, 0.125, 0.80)
        fl.data.materials.append(bark_m)
        flaps.append((fpiv, ang))
    # Glowing warm amber-gold inner cavity core tucked tightly INSIDE flared wooden skirt slats (`REF f0582`!)
    sk_glow_m = v6.a.make_emis_mat("V9_SkirtAmberCoreM", (1.0, 0.52, 0.08), strength=3.6)
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.45, depth=0.42, location=(0.0, 0.0, 0.24))
    sk_core = bpy.context.active_object; sk_core.name = "V9_SkirtInnerGlow"; sk_core.parent = flaps_grp
    sk_core.visible_shadow = False; sk_core.data.materials.append(sk_glow_m)
    v6.key_vis_tree(flaps_grp, F_START, False); v6.key_vis_tree(flaps_grp, 578, True); v6.key_vis_tree(flaps_grp, 586, False)
    # Focused warm amber-gold interior cavity light centered INSIDE tree skirt `(0, 0.90, 0.44)` so outer midnight mud stays cool slate-violet!
    skirt_pt = v6.add_point_light("V9_Act3SkirtInnerPt", (0.0, 0.90, 0.44), energy=0.0, col_rgb=(1.0, 0.48, 0.08), radius=0.10)
    for fi, en in [(577, 0.0), (578, 120.0), (582, 185.0), (585, 85.0), (586, 0.0)]:
        skirt_pt.data.energy = en; skirt_pt.data.keyframe_insert("energy", frame=fi)

    # Animate Fake Tree Descent & Mechanical Skirt Flare (`f0558` dark hollow rim peeks top 15% -> `f0582` hovers & flares glowing golden over stump -> `f0586` seated!)
    for f in range(F_START, F_END + 1):
        z_drop = v9.interp_track(f, [
            (F_START, 5.80, "hold"), (555, 5.80, "linear"),
            (558, 3.82, "linear"),   # Only circular dark hollow bottom rim peeks at top-center (`f0558` exact!)
            (578, 1.05, "smooth"),
            (582, 0.68, "smooth"),   # Hovers cleanly over stump revealing blazing golden gap inside flared wooden skirt (`REF f0582`!)
            (586, 0.00, "ease_out"), # Snaps flush onto mud!
            (F_END, 0.00)
        ])
        flare_deg = v9.interp_track(f, [
            (F_START, 0.0, "hold"), (578, 0.0, "ease_out"),
            (582, 26.0, "smooth"),
            (584, 20.0, "expo_in"),
            (586, 0.0, "hold"),
            (F_END, 0.0)
        ])
        fake_root.location = (0.0, 0.90, z_drop)
        fake_root.keyframe_insert("location", frame=f)
        for fpiv, ang in flaps:
            fpiv.rotation_euler = Euler((0.0, math.radians(-flare_deg), ang), 'XYZ')
            fpiv.keyframe_insert("rotation_euler", frame=f)
    v6.key_vis_tree(fake_root, F_START, False); v6.key_vis_tree(fake_root, 557, True)
    # Re-lock `flaps_grp` & `V9_SkirtInnerGlow` hidden until `f0578` AFTER keying parent `fake_root` (`REF f0565` pure dark hollow!)
    v6.key_vis_tree(flaps_grp, F_START, False); v6.key_vis_tree(flaps_grp, 557, False); v6.key_vis_tree(flaps_grp, 578, True); v6.key_vis_tree(flaps_grp, 586, False)

    # Landing dust puff around tree base (`f0586..f0597`)!
    land_dust = v9env.add_v9_golden_parapet_haze("V9_TreeLandDust", loc=(0.0, 0.90, 0.32), scale=(2.2, 2.2, 0.65), density=0.42)
    v6.key_vis_tree(land_dust, F_START, False); v6.key_vis_tree(land_dust, 586, True); v6.key_vis_tree(land_dust, 598, False)
    v6.key_scale(land_dust, 586, (1.2, 1.2, 0.45)); v6.key_scale(land_dust, 592, (2.6, 2.6, 0.75)); v6.key_scale(land_dust, 597, (3.2, 3.2, 0.85))

    # 4. PRACTICAL OIL LANTERN + TWO-MAN BOW SAW + RED-HANDLED PAINTBRUSH + RED-STRIPED PAINT TIN!
    lan_pos = Vector((-0.88, 0.16, 0.42))
    lan = v7.load_v7_asset("Lantern_01", "V9_Act3Lantern", loc=tuple(lan_pos), rot_deg=(0, 0, 18), target_height=0.38)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.058, location=lan_pos + Vector((0, 0, 0.15)))
    lc = bpy.context.active_object; lc.visible_shadow = False
    lc.data.materials.append(v6.a.make_emis_mat("V9_Act3LanCore", (1.0, 0.84, 0.38), strength=30.0))
    lan_pt = v6.add_point_light("V9_Act3LanternPt", tuple(lan_pos + Vector((0.0, -0.06, 0.18))), energy=78.0, col_rgb=(1.0, 0.66, 0.20), radius=0.10)
    # Soft warm painter rim light active during f0600..f0640!
    paint_pt = v6.add_point_light("V9_Act3PainterPt", (-0.65, -0.45, 1.25), energy=0.0, col_rgb=(1.0, 0.78, 0.42), radius=0.28)
    for fi, en in [(598, 0.0), (608, 44.0), (636, 44.0), (644, 0.0)]:
        paint_pt.data.energy = en; paint_pt.data.keyframe_insert("energy", frame=fi)
    # Keep foreground lantern pool tight & moody so deep cool midnight-slate ground dominates (`REF f0505..f0582`!)
    for fi, en in [(500, 78.0), (576, 68.0), (582, 38.0), (598, 56.0), (608, 26.0), (636, 26.0), (645, 12.0)]:
        lan_pt.data.energy = en; lan_pt.data.keyframe_insert("energy", frame=fi)

    # Bow saw: prominent waist-high H-frame (`sz=0.38`) -> pitches forward FLAT onto mud (`f0574..f0580`, exact `f0582`!)
    saw = _make_v9_bow_saw("V9_Act3BowSaw")
    saw_l_grip = {}
    saw_r_grip = {}
    for f in range(F_START, F_END + 1):
        if f <= 553:
            sx = 0.20 * math.sin((f - 500) * (math.tau / 6.5))
            sy, sz, rx = 0.24, 0.36, 0.0
        elif f <= 573:
            sx, sy, sz, rx = 0.04, 0.24, 0.36, 0.0
        elif f <= 580:
            u = v9.ease_out_cubic((f - 573) / 7.0)
            sx, sy, sz = 0.04, 0.24 - 0.58 * u, 0.36 - 0.32 * u
            rx = math.radians(-88.0 * u)  # Tips straight forward flat onto mud!
        else:
            sx, sy, sz, rx = 0.04, -0.34, 0.04, math.radians(-88.0)
        saw.location = (sx, sy, sz); saw.rotation_euler = Euler((rx, 0.0, 0.0), 'XYZ')
        saw.keyframe_insert("location", frame=f); saw.keyframe_insert("rotation_euler", frame=f)
        rm_s = Euler((rx, 0.0, 0.0), 'XYZ').to_matrix()
        saw_l_grip[f] = Vector((sx, sy, sz)) + rm_s @ Vector((-0.78, 0.0, 0.58))
        saw_r_grip[f] = Vector((sx, sy, sz)) + rm_s @ Vector((0.78, 0.0, 0.58))

    # Red-handled artist paintbrush (`f0600..f0642`, exact `f0626`!) + White Red-Striped Paint Tin visible behind painter's waist!
    paint_tin = _make_red_striped_paint_tin("V9_Act3PaintTin", loc=(-0.72, 1.42, 0.45))
    v6.key_vis_tree(paint_tin, F_START, False); v6.key_vis_tree(paint_tin, 598, True)

    brush = bpy.data.objects.new("V9_Act3PaintBrush", None); bpy.context.collection.objects.link(brush)
    red_hdl = v6.a.make_matte_mat("V9_BrushRed", (0.82, 0.16, 0.12), (0.40, 0.07, 0.05), rough=0.45)
    ferr_m = v6.a.make_metal_mat("V9_BrushFerrule", (0.14, 0.16, 0.22), 0.85, 0.30)
    bris_m = v6.a.make_matte_mat("V9_BrushBristle", (0.94, 0.92, 0.84), (0.60, 0.58, 0.52), rough=0.65)
    ink_tip_m = v6.a.make_matte_mat("V9_BrushInkTip", (0.015, 0.015, 0.022), (0.005, 0.005, 0.008), rough=0.25)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.013, depth=0.28, location=(0, 0, -0.06))
    bh = bpy.context.active_object; bh.parent = brush; bh.data.materials.append(red_hdl)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.015, depth=0.06, location=(0, 0, 0.11))
    bf = bpy.context.active_object; bf.parent = brush; bf.data.materials.append(ferr_m)
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.017, radius2=0.008, depth=0.05, location=(0, 0, 0.165))
    bt = bpy.context.active_object; bt.parent = brush; bt.data.materials.append(bris_m)
    # Dark wet-black ink loaded on the very tip of the bristles!
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.009, radius2=0.002, depth=0.042, location=(0, 0, 0.210))
    bt2 = bpy.context.active_object; bt2.parent = brush; bt2.data.materials.append(ink_tip_m)
    v6.key_vis_tree(brush, F_START, False); v6.key_vis_tree(brush, 598, True); v6.key_vis_tree(brush, 644, False)

    # 5. THREE V9DynamicRig BRITISH SOLDIERS (ZERO teleporting swap — Mid-Left Sawyer smoothly becomes Bark Painter!)
    lan_faces = ["face_angry_exert.png", "face_deadpan_blink.png", "face_look_up_wavy.png", "face_happy_proud_v9.png"]
    saw_r_faces = ["face_angry_exert.png", "face_deadpan_blink.png", "face_shock_sweat_teeth.png", "face_look_up_wavy.png", "face_happy_proud_v9.png"]
    paint_faces = ["face_angry_exert.png", "face_deadpan_blink.png", "face_look_up_wavy.png", "face_painter_smug.png", "face_smug_blink.png"]

    sl = v9.build_v9_char(
        "V9_LanternMan", loc=(-1.32, -0.02, 0.0), uniform_png="uni_british_olive.png",
        face_png="face_angry_exert.png", helmet_style="brodie", scale=0.96, rot_z=0.14,
        ambient_floor=(0.14, 0.14, 0.20), rim_col=(1.0, 0.72, 0.30), rim_str=0.12,
        extra_faces=lan_faces,
    )
    sr = v9.build_v9_char(
        "V9_SawManR", loc=(1.18, 0.14, 0.0), uniform_png="uni_british.png",
        face_png="face_angry_exert.png", helmet_style="brodie", scale=0.94, rot_z=-0.16,
        ambient_floor=(0.14, 0.14, 0.20), rim_col=(1.0, 0.72, 0.30), rim_str=0.12,
        extra_faces=saw_r_faces,
    )
    _mute_british_khaki(sr, sat=0.58, val=0.72)

    sp = v9.build_v9_char(
        "V9_PainterMan", loc=(-0.92, 0.72, 0.0), uniform_png="uni_british.png",
        face_png="face_angry_exert.png", helmet_style="brodie", scale=0.94, rot_z=0.22,
        ambient_floor=(0.16, 0.16, 0.22), rim_col=(1.0, 0.76, 0.38), rim_str=0.14,
        extra_faces=paint_faces,
    )
    _mute_british_khaki(sp, sat=0.58, val=0.72)

    # Exact Ricks synchronized triple blink @ f0547, wide-eyed upward look @ f0558-f0584, proud grin @ f0594, painter smug @ f0600-f0642!
    v9.schedule_faces_with_blinks(sl, [(500, "face_angry_exert.png"), (556, "face_look_up_wavy.png"), (592, "face_happy_proud_v9.png")],
                                  blink_frames=(547,), default_blink="face_deadpan_blink.png")
    v9.schedule_faces_with_blinks(sr, [(500, "face_angry_exert.png"), (556, "face_look_up_wavy.png"), (592, "face_happy_proud_v9.png")],
                                  blink_frames=(547, 585), default_blink="face_deadpan_blink.png")
    v9.schedule_faces_with_blinks(sp, [(500, "face_angry_exert.png"), (558, "face_look_up_wavy.png"), (598, "face_painter_smug.png")],
                                  blink_frames=(547, 609), blink_map={"face_painter_smug.png": "face_smug_blink.png"}, default_blink="face_deadpan_blink.png")

    # Keyframe all 3 V9DynamicRigs across f0500..f0645 (plus clean painter brush-tip lock onto zigzag crack!)
    crack_target_w = Vector((-0.46, 0.74, 1.34))
    for f in range(F_START, F_END + 1):
        saw_wave = math.sin((f - 500) * (math.tau / 6.5)) if f <= 553 else 0.0
        # Transfer load through hips, then shoulders and head. Preserve the
        # independent world-space grips and the planted feet on both rigs.
        effort = 1.0 - v9.smootherstep(max(0., min(1., (f - 549) / 9.)))
        phase = (f - 500) * (math.tau / 6.5)
        lean = math.sin(phase - .48) * effort
        lag = math.sin(phase - 1.07) * effort
        listen = v9.smootherstep(max(0.,min(1.,(f-502)/19.))) * (1.-v9.smootherstep(max(0.,min(1.,(f-550)/12.))))
        recoil = math.exp(-((f - 578) / 5.)**2)
        drop_u = v9.smootherstep((f - 573) / 6.0) if f >= 573 else 0.0
        look_up = v9.interp_track(f, [(500, 0.0, "hold"), (555, 0.0, "smooth"), (562, 1.0, "hold"), (586, 1.0, "smooth"), (592, 0.0, "hold"), (F_END, 0.0)])

        # --- 1. Foreground-Left Lantern-Bearer (`sl`): right hand akimbo on hip, left hand holding lit lantern! ---
        v9.set_v9_pose(
            sl, f,
            hip_offset=(0.0, 0.0, 0.012 * math.sin(f * 0.14)),
            hip_rot=(-0.05 * look_up, 0.07 + .22*listen - .14*recoil, .018*lean),
            head_rot=(-0.14 * look_up, .04+.08*listen+.02*lag, -.06+.18*listen),
            hand_l_local=(-0.22, -0.04, 0.94),  # Right arm (screen-left) akimbo on hip (`f0535/f0582`!)
            hand_r_world=lan_pos + Vector((0.0, 0.0, 0.36)),  # Gripping oil lantern bail handle!
            elbow_pole_l=Vector((-1.35, -0.15, 0.20)),
            elbow_pole_r=Vector((0.85, -0.55, -0.25)),
            expected_ground_z=0.0,
        )

        # --- 2. Foreground-Right Sawyer (`sr`): leans vigorously left-right locked onto right saw upright -> drops saw -> steps back! ---
        if f <= 573:
            hr_grip_l = saw_r_grip[f]
            hr_grip_r = saw_r_grip[f] + Vector((0.0, -0.02, -0.18))
            v9.set_v9_pose(
                sr, f,
                hip_offset=(0.06 * saw_wave, 0.0, -0.02 * abs(saw_wave)),
                hip_rot=(.05+.073*effort, -.08-.23*effort+.138*lean, .065*lean),
                head_rot=(-0.12 * look_up, -.021-.052*lag, .10-.09*effort),
                hand_l_world=hr_grip_l,
                hand_r_world=hr_grip_r,
                elbow_pole_l=Vector((-0.55, -0.65, -0.25)),
                elbow_pole_r=Vector((0.85, -0.55, -0.25)),
                expected_ground_z=0.0,
            )
        else:
            v9.set_v9_pose(
                sr, f,
                hip_offset=(0.06 * drop_u, 0.0, 0.01 * math.sin(f * 0.15)),
                hip_rot=(-.04 * look_up, -.07+.19*recoil, 0.),
                head_rot=(-0.14 * look_up, 0.0, 0.08),
                hand_l_local=(-0.24, -0.08, 0.90),
                hand_r_local=(0.24, -0.08, 0.90),
                elbow_pole_l=Vector((-0.90, -0.45, -0.15)),
                elbow_pole_r=Vector((0.90, -0.45, -0.15)),
                expected_ground_z=0.0,
            )

        # --- 3. Midground-Left Sawyer -> Bark Painter (`sp`)! ---
        paint_u = v9.smootherstep((f - 594) / 10.0) if f >= 594 else 0.0
        sp_loc = Vector((-0.92, 0.72, 0.0)).lerp(Vector((-0.94, 0.62, 0.0)), paint_u)
        sp_rz = 0.22 + 0.12 * paint_u
        if f <= 573:
            v9.set_v9_pose(
                sp, f,
                root_loc=sp_loc, root_rot_z=sp_rz,
                hip_offset=(0.05 * saw_wave, 0.0, 0.0),
                hip_rot=(.04+.06*effort, .09+.13*effort+.123*lean, -.065*lean),
                head_rot=(-.10*look_up, -.04*lag, -.12+.11*effort),
                hand_l_world=saw_l_grip[f] + Vector((0.0, 0.02, -0.14)),
                hand_r_world=saw_l_grip[f],
                elbow_pole_l=Vector((-0.85, -0.50, -0.20)),
                elbow_pole_r=Vector((0.55, -0.60, -0.20)),
                expected_ground_z=0.0,
            )
        else:
            # PROGRESSIVE TOP-TO-BOTTOM PAINTING ALONG THE EXACT CARVED 3D ZIGZAG GROOVE (`f0604..f0636`!)
            paint_prog = max(0.0, min(1.0, (f - 604) / 32.0))
            crack_local = eval_fake_crack_local(paint_prog)
            # World position right on the leading edge of the carved zigzag crack (fake_root seated at (0, 0.90, 0) for f>=586!)
            brush_tip = Vector((0.0, 0.90, 0.0)) + crack_local + Vector((-0.02, -0.02, 0.0))
            # Brush shaft extends cleanly back-left toward painter's hand so brush tip kisses the exact active zigzag groove!
            brush_dir = Vector((0.88, 0.34, -0.14)).normalized()  # Slight downward-right artist angle matching REF `f0626`!
            brush_grip = brush_tip - brush_dir * 0.255
            brush.location = brush_grip
            brush.scale = (1.15, 1.15, 1.15)
            brush.rotation_euler = brush_dir.to_track_quat('Z', 'Y').to_euler('XYZ')
            brush.keyframe_insert("location", frame=f); brush.keyframe_insert("rotation_euler", frame=f)

            v9.set_v9_pose(
                sp, f,
                root_loc=sp_loc, root_rot_z=sp_rz,
                hip_offset=(0.0, 0.0, 0.01 * math.sin(f * 0.12)),
                hip_rot=(0.02, 0.06 * paint_u, 0.0),
                head_rot=(0.04 * paint_u - 0.12 * look_up, 0.03 * paint_u, -0.18 * paint_u),
                hand_l_local=(-0.24, -0.08, 0.88),
                hand_r_world=brush_grip if f >= 598 else (sp_loc + Vector((0.26, -0.08, 0.90))),
                elbow_pole_l=Vector((-0.85, -0.45, -0.20)),
                elbow_pole_r=Vector((0.70, -0.95, -0.65)),
                expected_ground_z=0.0,
            )

    # Hide foreground lantern-bearer & right sawyer cleanly once camera pushes past them at f0604!
    for ch_fg in (sl, sr):
        v6.key_vis_tree(ch_fg["root"], F_START, True); v6.key_vis_tree(ch_fg["root"], 604, False)
    if lan:
        v6.key_vis_tree(lan, F_START, True); v6.key_vis_tree(lan, 604, False)
    v6.key_vis_tree(lc, F_START, True); v6.key_vis_tree(lc, 604, False)

    # 6. CONTINUOUS 1-TAKE CAMERA + COUNTERCLOCKWISE ROLL MATCH-CUT (`f0500..f0694`)!
    # Compute exact world position & orientation of the fallen real log's zigzag crack (`f0650..f0694`)!
    log_m = Matrix.Translation((0.85, 1.95, 0.44)) @ Euler((math.radians(-88.0), 0.0, math.radians(-26.0)), 'XYZ').to_matrix().to_4x4()
    log_crack_w = log_m @ Vector((0.0, -0.44, 2.05))
    log_axis_w = (log_m.to_3x3() @ Vector((0.0, 0.0, 1.0))).normalized()   # Points along fallen log (up-right in `f0648`!)
    log_up_w = (log_m.to_3x3() @ Vector((0.0, -1.0, 0.0))).normalized()    # Outward normal from crack face (+Z skyward!)

    # Macro camera sitting cleanly `1.22m` above the fallen log's fluted bark + zigzag crack, rolled dead vertical (`f0685`!)
    cam_macro_loc = log_crack_w + log_up_w * 1.24
    cam_macro_tgt = log_crack_w

    cam_d = bpy.data.cameras.new("Cam_Act3V9")
    cam_d.sensor_width = 36.0; cam_d.clip_start = 0.08; cam_d.clip_end = 200.0
    cam_o = bpy.data.objects.new("Cam_Act3V9", cam_d); bpy.context.collection.objects.link(cam_o)
    sc.camera = cam_o

    def _look_quat(cloc, ctgt, up_vec):
        fwd = (ctgt - cloc).normalized()
        right = fwd.cross(up_vec).normalized()
        true_up = right.cross(fwd).normalized()
        rot_m = Matrix((right, true_up, -fwd)).transposed()
        return rot_m.to_quaternion()

    for f in range(F_START, F_END + 1):
        if f <= 598:
            u = (f - 500) / 98.0
            cloc = Vector((0.0, -4.62 + 0.14 * u, 1.24 + 0.02 * u))
            ctgt = Vector((0.0, 0.90, 1.56 - 0.04 * u))
            lens = 27.2 + 0.8 * u
            up_v = Vector((0.0, 0.0, 1.0))
        elif f <= 631:
            u = v9.smootherstep((f - 598) / 22.0) if f <= 620 else 1.0
            creep = max(0.0, (f - 620) / 11.0)
            cloc = Vector((0.0, -4.48, 1.26)).lerp(Vector((-0.82, -1.48, 1.38)), u) + Vector((0.04, 0.10, -0.02)) * creep
            ctgt = Vector((0.0, 0.90, 1.52)).lerp(Vector((-0.56, 0.68, 1.32)), u) + Vector((0.03, 0.0, -0.01)) * creep
            lens = 28.0 + 7.5 * u + 1.0 * creep
            up_v = Vector((0.0, 0.0, 1.0))
        elif f <= 650:
            # Sweeping rightward orbit keeping vertical standing fake trunk along LEFT 18% & unveiling fallen real log (`f0648` exact!)
            u = v9.smootherstep((f - 631) / 19.0)
            cloc = Vector((-0.78, -1.38, 1.36)).lerp(Vector((0.76, -0.82, 1.56)), u)
            ctgt = Vector((-0.53, 0.68, 1.31)).lerp(Vector((0.92, 2.38, 0.62)), u)
            lens = 36.5 - 8.5 * u
            up_v = Vector((0.0, 0.0, 1.0))
        else:
            # Aerial glide forward along fallen log + smooth counterclockwise Dutch roll aligning log dead vertical (`f0685`!)
            u = v9.smootherstep((f - 650) / 34.0) if f <= 684 else 1.0
            cloc = Vector((0.76, -0.82, 1.56)).lerp(cam_macro_loc, u)
            ctgt = Vector((0.92, 2.38, 0.62)).lerp(cam_macro_tgt, u)
            lens = 28.0 + 10.0 * u
            up_v = Vector((0.0, 0.0, 1.0)).lerp(log_axis_w, u).normalized()

        cam_o.location = cloc
        cam_o.rotation_mode = 'QUATERNION'
        cam_o.rotation_quaternion = _look_quat(cloc, ctgt, up_v)
        cam_d.lens = lens
        cam_o.keyframe_insert("location", frame=f)
        cam_o.keyframe_insert("rotation_quaternion", frame=f)
        cam_d.keyframe_insert("lens", frame=f)

    # Automated Quality Gates
    sc.frame_set(535)
    bpy.context.view_layer.update()
    errs = []
    errs += v8.audit_set_dressing_density([duck, sawdust, saw], [real_stump, real_trunk, fake_root, puddle_l], bg_list, terrain_obj=terrain, label="Act3_V9")
    errs += v9.audit_v9_animation_integrity([sl, sr, sp], label="Act3_V9")
    print("=" * 64)
    if not errs:
        print("ACT3_V9_ALL_GATES: 100% PASS!")
    else:
        print(f"ACT3_V9_GATES_WARN ({len(errs)}):")
        for e in errs: print("  -", e)
    return sc


if __name__ == "__main__":
    mode = "review6"
    f_rng = None
    if "--" in sys.argv:
        extra = sys.argv[sys.argv.index("--") + 1:]
        if extra:
            mode = extra[0]
        if len(extra) >= 3:
            f_rng = (int(extra[1]), int(extra[2]))

    raw_rev = r"E:\remotion-tmp\v9_act3_review_raw"
    out_rev = r"e:\Animation\animated-shorts-kit\code\out\v9_act3_review"
    os.makedirs(raw_rev, exist_ok=True)
    os.makedirs(out_rev, exist_ok=True)

    if mode == "review6":
        sc = build_act3_v9(w=540, h=960, samples=24, motion_blur=False)
        frames = {
            535: ("v9_a3_f0535", "night"),
            558: ("v9_a3_f0558", "night"),
            582: ("v9_a3_f0582", "night"),
            626: ("v9_a3_f0626", "night"),
            648: ("v9_a3_f0648", "night"),
            685: ("v9_a3_f0685", "night"),
        }
        v6.render_frames_batch(sc, frames, raw_rev, out_rev)
        print("ACT3_V9_REVIEW6_DONE")
    elif mode == "range" and f_rng:
        sc = build_act3_v9(w=540, h=960, samples=24, motion_blur=True)
        v6.render_frames_batch(sc, {f: (f"f_{f:04d}", "night") for f in range(f_rng[0], f_rng[1] + 1)},
                               r"E:\remotion-tmp\v9_act3_full_raw", r"e:\Animation\animated-shorts-kit\code\out\v9_act3_full")
