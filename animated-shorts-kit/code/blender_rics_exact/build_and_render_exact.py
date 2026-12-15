"""V2 Cinema-Detailed 16-Scene / 6-Set Articulated Blender 5.3 EEVEE Engine.
Upgraded from deep high-res frame analysis (r01..r17c) of The Strangest Tree of WWI:
- REAL physical axe-into-tree contact + deep diagonal V-notch chop cavity + camera impact kick
- Multi-limb articulated character rigs (independent torso lean, striding legs, arms holding real 3D tools)
- Full rich 3D sets: crashed biplane, crow on helmet post, 24-building bombed town + Gothic church +
  smoke plumes, ribbed Zeppelin with 4 fins & gondola, wattle/corrugated trenches with periscopes &
  steaming mug, toilet plunger gag with 5 queued soldiers, stratified 3-layer Voronoi earth cutaway
  bunker with bunk beds & map wall, bandage sniper nest with tents & fire brazier, metallic ogive
  bullet-time with speed lines, riveted hollow steel tree with leather seat/ladder/binoculars, and
  cannon haul with taut ropes + furious steam-ears general with distant glowing tree peephole glint!
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from v2_assets import (
    WATER_Z, mud_height,
    make_matte_mat, make_metal_mat, make_emis_mat, make_smoke_mat,
    make_mud_terrain_mat, make_water_mat, make_bark_mat,
    make_stratified_earth_mat, make_corrugated_mat, make_char_mat,
    make_jagged_tree_section, make_giant_zeppelin, make_smoke_plume,
    make_battlefield_props,
    make_3d_axe, make_3d_plunger, make_3d_frame_saw, make_3d_oil_lantern,
    make_3d_sniper_rifle, make_3d_brass_bullet, make_3d_coffee_mug, make_3d_binoculars,
    make_3d_front_binoculars, make_3d_paintbrush, make_3d_wooden_ladder,
    make_3d_bullet_hole_steel, make_3d_muzzle_shockwave,
    make_part_plane, build_articulated_rig,
)

SKY_IMG = r"e:\Animation\animated-shorts-kit\code\blender_bench\ricks_sky_backdrop.png"
PREVIEW_DIR = r"e:\Animation\animated-shorts-kit\code\out\rics_v2_preview"
FRAMES_DIR = r"E:\remotion-tmp\rics_v2_frames"


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def setup_render(w=720, h=1280, samples=18):
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.resolution_x = w
    sc.render.resolution_y = h
    sc.render.resolution_percentage = 100
    sc.render.fps = 30
    sc.frame_start = 0
    sc.frame_end = 1999
    sc.render.image_settings.file_format = 'JPEG'
    sc.render.image_settings.quality = 92
    if hasattr(sc, "eevee"):
        sc.eevee.taa_render_samples = samples
        if hasattr(sc.eevee, "use_gtao"):
            sc.eevee.use_gtao = True
        if hasattr(sc.eevee, "use_raytracing"):
            sc.eevee.use_raytracing = True
    sc.view_settings.view_transform = 'AgX'
    try:
        sc.view_settings.look = 'AgX - Punchy'
    except Exception:
        sc.view_settings.look = 'None'
    sc.view_settings.exposure = 0.08

    world = bpy.data.worlds.new("RicksV2World")
    sc.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (0.30, 0.44, 0.78, 1.0)
    bg.inputs["Strength"].default_value = 0.60
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])
    return bg


def make_sky_material():
    m = bpy.data.materials.new("V2_SkyBackdrop")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = 1.24
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(SKY_IMG, check_existing=True)
    tint = nt.nodes.new("ShaderNodeMix")
    tint.data_type = 'RGBA'
    tint.blend_type = 'MULTIPLY'
    tint.inputs["Factor"].default_value = 1.0
    tint.inputs["B"].default_value = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], tx.inputs["Vector"])
    nt.links.new(tx.outputs["Color"], tint.inputs["A"])
    nt.links.new(tint.outputs["Result"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m, tint, em, mp


def build_sky_plane(name, loc, scale, rot_x, mat):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc)
    p = bpy.context.active_object
    p.name = name
    p.scale = scale
    p.rotation_euler = Euler((rot_x, 0.0, 0.0), 'XYZ')
    p.data.materials.append(mat)
    return p


def key_vis(obj, visible_ranges):
    """Hide/show entire object hierarchy across frame intervals."""
    targets = [obj] + list(obj.children_recursive)
    for t in targets:
        t.hide_render = True
        t.hide_viewport = True
        t.keyframe_insert("hide_render", frame=0)
    for f0, f1 in visible_ranges:
        for t in targets:
            if f0 > 0:
                t.hide_render = True
                t.keyframe_insert("hide_render", frame=f0 - 1)
            t.hide_render = False
            t.keyframe_insert("hide_render", frame=f0)
            t.hide_render = False
            t.keyframe_insert("hide_render", frame=f1)
            if f1 < 1999:
                t.hide_render = True
                t.keyframe_insert("hide_render", frame=f1 + 1)


def anim_walk_stride(rig, p0, p1, f0, f1, stride_rad=0.45, lean_rad=0.14, step_f=7):
    """Animate REAL walking / marching with alternating left-right leg swing & vertical bob!"""
    root, hip, lL, lR = rig["root"], rig["hip"], rig["leg_L"], rig["leg_R"]
    v0, v1 = Vector(p0), Vector(p1)
    hip.rotation_euler = Euler((0, lean_rad, 0), 'XYZ')
    hip.keyframe_insert("rotation_euler", frame=f0)
    hip.keyframe_insert("rotation_euler", frame=f1)
    n = max(2, int((f1 - f0) / step_f))
    for i in range(n + 1):
        u = i / n
        f = int(f0 + (f1 - f0) * u)
        pos = v0.lerp(v1, u)
        pos.z += abs(math.sin(i * math.pi * 0.5)) * 0.055
        root.location = pos
        root.keyframe_insert("location", frame=f)
        sw = stride_rad if (i % 2 == 0) else -stride_rad
        lL.rotation_euler = Euler((0, sw, 0), 'XYZ')
        lR.rotation_euler = Euler((0, -sw, 0), 'XYZ')
        lL.keyframe_insert("rotation_euler", frame=f)
        lR.keyframe_insert("rotation_euler", frame=f)


def anim_idle_bob(rig, base_loc, f0, f1, amp_z=0.035, tilt=0.04, period=12):
    root, hip = rig["root"], rig["hip"]
    bx, by, bz = base_loc
    for f in range(f0, f1 + 1, 4):
        ph = (f - f0) / max(1, period) * math.tau
        root.location = (bx, by, bz + abs(math.sin(ph)) * amp_z)
        hip.rotation_euler = Euler((0.0, math.sin(ph) * tilt, 0.0), 'XYZ')
        root.keyframe_insert("location", frame=f)
        hip.keyframe_insert("rotation_euler", frame=f)


def make_cannon(name, loc, rot_z, steel_mat, wood_mat, brass_mat, flash_mat):
    """Detailed WW1 Spoked Field Artillery Piece with gun shield, breech, trail & wheel hubs."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0, 0, rot_z), 'XYZ')
    # Barrel + recoil recuperator cylinder
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.11, depth=2.35, location=(0, 0.55, 1.02))
    br = bpy.context.active_object
    br.parent = root
    br.rotation_euler = Euler((math.pi / 2 - 0.08, 0, 0), 'XYZ')
    br.data.materials.append(steel_mat)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.065, depth=1.55, location=(0, 0.25, 0.85))
    rc = bpy.context.active_object
    rc.parent = root
    rc.rotation_euler = Euler((math.pi / 2 - 0.08, 0, 0), 'XYZ')
    rc.data.materials.append(steel_mat)
    # Armored gun shield
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0.25, 1.08))
    sh = bpy.context.active_object
    sh.parent = root
    sh.scale = (1.55, 0.07, 1.18)
    sh.data.materials.append(make_matte_mat("CannonShieldV2", (0.34, 0.38, 0.24), (0.14, 0.16, 0.10)))
    # Heavy trail beam extending backward
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, -1.05, 0.44))
    tr = bpy.context.active_object
    tr.parent = root
    tr.scale = (0.20, 2.25, 0.16)
    tr.rotation_euler = Euler((-0.26, 0, 0), 'XYZ')
    tr.data.materials.append(steel_mat)
    # Two large 10-spoked wooden artillery wheels + brass hubs!
    for wx in (-0.84, 0.84):
        wroot = bpy.data.objects.new(f"{name}_Wh_{wx}", None)
        bpy.context.collection.objects.link(wroot)
        wroot.parent = root
        wroot.location = (wx, 0.15, 0.68)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.66, minor_radius=0.065, location=(0, 0, 0))
        rim = bpy.context.active_object
        rim.parent = wroot
        rim.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
        rim.data.materials.append(wood_mat)
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.11, depth=0.18, location=(0, 0, 0))
        hub = bpy.context.active_object
        hub.parent = wroot
        hub.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
        hub.data.materials.append(brass_mat)
        for sp_i in range(10):
            ang = sp_i * math.pi / 5
            bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.024, depth=1.28, location=(0, 0, 0))
            sp = bpy.context.active_object
            sp.parent = wroot
            sp.rotation_euler = Euler((ang, 0, 0), 'XYZ')
            sp.data.materials.append(wood_mat)
    # Muzzle flash burst
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.62, location=(0, 1.95, 1.14))
    fl = bpy.context.active_object
    fl.parent = root
    fl.scale = (0.9, 1.5, 0.9)
    fl.data.materials.append(flash_mat)
    return root, fl


# ==================== BUILD ALL 6 CINEMA-DETAILED SETS ====================

def build_all_sets():
    objs = {}
    mud_mat = make_mud_terrain_mat()
    water_mat = make_water_mat()
    bark_mat = make_bark_mat()
    earth_cut_mat = make_stratified_earth_mat()
    steel_mat = make_metal_mat("V2_ArmoredSteel", (0.44, 0.48, 0.56), 0.78, 0.34)
    brass_mat = make_metal_mat("V2_PolishedBrass", (0.94, 0.72, 0.24), 0.92, 0.20)
    bag_mat = make_matte_mat("V2_Sandbag", (0.68, 0.62, 0.46), (0.30, 0.27, 0.20), bump_scale=22.0, bump_str=0.08)
    dark_wood = make_matte_mat("V2_DarkWood", (0.28, 0.16, 0.08), (0.10, 0.05, 0.03))
    pine_wood = make_matte_mat("V2_PineWood", (0.66, 0.44, 0.22), (0.28, 0.18, 0.09))
    crate_mat = make_matte_mat("V2_Crate", (0.76, 0.46, 0.14), (0.34, 0.18, 0.06))
    leather_m = make_matte_mat("V2_Leather", (0.52, 0.24, 0.10), (0.20, 0.09, 0.04), rough=0.55)
    blimp_gold = make_matte_mat("V2_ZeppelinGold", (0.86, 0.66, 0.30), (0.44, 0.30, 0.14), rough=0.68)
    wattle_m = make_corrugated_mat("V2_WattleWall", (0.62, 0.42, 0.22), (0.30, 0.18, 0.09), scale=36.0)
    corrug_m = make_corrugated_mat("V2_CorrugSteel", (0.50, 0.54, 0.60), (0.24, 0.28, 0.34), scale=30.0)
    wood_chip_m = make_matte_mat("V2_WoodChip", (0.84, 0.66, 0.38), (0.38, 0.24, 0.12))
    spark_m = make_emis_mat("V2_Spark", (1.0, 0.84, 0.30), 6.0)
    smoke_m = make_smoke_mat("V2_TownSmoke", (0.66, 0.66, 0.72), 0.62)
    white_smoke_m = make_smoke_mat("V2_CannonSmoke", (0.94, 0.96, 1.0), 0.72)
    ember_m = make_emis_mat("V2_FireEmber", (1.0, 0.44, 0.08), 5.5)

    smat, stint, semis, smap = make_sky_material()
    objs["sky_tint"], objs["sky_emis"], objs["sky_map"] = stint, semis, smap

    # ==================== SET 1: NO MAN'S LAND & HERO TREE (x = 0, y = 0) ====================
    # Huge oversized sky backdrop (320x240 at z=48) -> ZERO edge clipping on ANY upward tilt!
    objs["sky_s1"] = build_sky_plane("Sky_S1", (0.0, 56.0, 48.0), (320.0, 240.0, 1.0), math.pi / 2 + 0.08, smat)

    # Moon disc visible in Night Scene 8 (r07_night_saw.jpg!)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=1.65, location=(-3.8, 36.0, 10.5))
    moon = bpy.context.active_object
    moon.name = "NightFullMoon"
    moon.data.materials.append(make_emis_mat("FullMoonGlow", (0.94, 0.97, 1.0), 6.5))
    objs["moon"] = moon

    # Sculpted Mud Battlefield Terrain
    bm = bmesh.new()
    nx, ny = 86, 86
    x0, x1, y0, y1 = -24.0, 24.0, -16.0, 38.0
    g = [[bm.verts.new((x0 + (x1 - x0) * ix / (nx - 1), y0 + (y1 - y0) * iy / (ny - 1),
                        mud_height(x0 + (x1 - x0) * ix / (nx - 1), y0 + (y1 - y0) * iy / (ny - 1))))
          for ix in range(nx)] for iy in range(ny)]
    for iy in range(ny - 1):
        for ix in range(nx - 1):
            bm.faces.new((g[iy][ix], g[iy][ix + 1], g[iy + 1][ix + 1], g[iy + 1][ix]))
    tm = bpy.data.meshes.new("V2_MudMesh")
    bm.to_mesh(tm)
    bm.free()
    terr = bpy.data.objects.new("V2_MudTerrain", tm)
    bpy.context.collection.objects.link(terr)
    for p in terr.data.polygons:
        p.use_smooth = True
    terr.data.materials.append(mud_mat)
    objs["terrain_s1"] = terr

    # Puddle Water Plane (HIDDEN during underground tunnel cutaway f1575..1715 -> zero upside-down reflection!)
    bpy.ops.mesh.primitive_plane_add(size=54.0, location=(0.0, 11.0, WATER_Z))
    wp = bpy.context.active_object
    wp.name = "V2_CraterWaterPlane"
    wp.data.materials.append(water_mat)
    objs["water_s1"] = wp

    # Hero Dead Tree Position
    tx, ty, tz = -0.85, 0.85, mud_height(-0.85, 0.85) - 0.04
    objs["tree_pos"] = (tx, ty, tz)

    # 1a. Flared Stump (0..0.92m) + Fresh Pale Sawn Top Ring
    objs["stump"] = make_jagged_tree_section("HeroStump", 0.0, 0.92, 0.0, math.tau, bark_mat, loc=(tx, ty, tz))
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.52, depth=0.04, location=(tx, ty, tz + 0.91))
    scap = bpy.context.active_object
    scap.parent = objs["stump"]
    scap.data.materials.append(pine_wood)

    # 1b. Upper Real Tree (Intact version f0..10) AND Deep V-Notched Chop Version (f11..46 & f492..565!)
    objs["real_top_intact"] = make_jagged_tree_section(
        "RealTop_Intact", 0.92, 5.05, 0.0, math.tau, bark_mat, loc=(tx, ty, tz), jagged_crown=True, v_notch=False
    )
    objs["real_top_notched"] = make_jagged_tree_section(
        "RealTop_Notched", 0.92, 5.05, 0.0, math.tau, bark_mat, loc=(tx, ty, tz), jagged_crown=True, v_notch=True
    )
    # Pale wood V-wedge highlight slab inside the chop notch (r01_chop_windup.jpg!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.30, -0.05, 0.98))
    nw = bpy.context.active_object
    nw.parent = objs["real_top_notched"]
    nw.scale = (0.48, 0.42, 0.05)
    nw.rotation_euler = Euler((0, -0.34, 0), 'XYZ')
    nw.data.materials.append(wood_chip_m)

    # 1c. 4 Explodable Fake Bark Panels + Lifted Jagged Crown with Wire Struts (r14_cutaway_steel.jpg!)
    panels = []
    for k in range(4):
        p = make_jagged_tree_section(f"FakeBarkPanel_{k}", 0.0, 4.15, k * math.pi / 2, (k + 1) * math.pi / 2,
                                     bark_mat, loc=(tx, ty, tz), jagged_crown=False)
        panels.append(p)
    objs["bark_panels"] = panels

    crown = make_jagged_tree_section("FakeBarkCrown", 4.05, 5.05, 0.0, math.tau, bark_mat,
                                     loc=(tx, ty, tz), jagged_crown=True)
    # Thin metal wire attachment loops beneath lifted crown (r14!)
    for wx in (-0.22, 0.0, 0.22):
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.014, depth=0.95, location=(wx, 0, 3.72))
        st = bpy.context.active_object
        st.parent = crown
        st.data.materials.append(steel_mat)
    objs["bark_crown"] = crown

    # Iron hoop collar around base of fake tree (r02!)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.68, minor_radius=0.04, location=(tx, ty, tz + 0.56))
    hoop = bpy.context.active_object
    hoop.data.materials.append(steel_mat)
    objs["base_hoop"] = hoop

    # 1d. Detailed Armored Hollow Steel Core with Flared Skirt, Riveted Rings & Ladder Rungs (r14!)
    sc_root = bpy.data.objects.new("ArmoredSteelCoreV2", None)
    bpy.context.collection.objects.link(sc_root)
    sc_root.location = (tx, ty, tz)
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.40, depth=4.15, location=(0, 0, 2.12))
    cy = bpy.context.active_object
    cy.parent = sc_root
    for p in cy.data.polygons:
        p.use_smooth = True
    cy.data.materials.append(steel_mat)
    # Flared armored base skirt
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.58, radius2=0.40, depth=0.55, location=(0, 0, 0.28))
    sk = bpy.context.active_object
    sk.parent = sc_root
    sk.data.materials.append(steel_mat)
    # 4 horizontal riveted collar rings
    for rz in (0.95, 1.95, 2.95, 3.95):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.415, minor_radius=0.022, location=(0, 0, rz))
        rg = bpy.context.active_object
        rg.parent = sc_root
        rg.data.materials.append(steel_mat)
    # Welded steel ladder rungs on left side
    for lz in (0.7, 1.15, 1.60, 2.05, 2.50, 2.95, 3.40):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.44, 0, lz))
        rn = bpy.context.active_object
        rn.parent = sc_root
        rn.scale = (0.14, 0.24, 0.03)
        rn.data.materials.append(steel_mat)
    objs["steel_core"] = sc_root

    # 1e. Interior Hollow Observation Chamber (Concave Steel Wall, Overhead Dome Hatch, Leather Seat, Ladder Rungs & Mounted 3D Binoculars at Peephole — r16!)
    int_root = bpy.data.objects.new("InteriorSteelChamberV2", None)
    bpy.context.collection.objects.link(int_root)
    int_root.location = (tx, ty, tz)
    ibm = bmesh.new()
    irad, ih = 0.62, 4.35
    isegs = 20
    ivs = []
    for iz in range(2):
        row = []
        for ia in range(isegs + 1):
            th = -0.15 + (math.pi + 0.30) * (ia / isegs)  # Back half open toward camera (-Y)
            row.append(ibm.verts.new((irad * math.cos(th), irad * math.sin(th), iz * ih)))
        ivs.append(row)
    for ia in range(isegs):
        ibm.faces.new((ivs[0][ia], ivs[0][ia + 1], ivs[1][ia + 1], ivs[1][ia]))
    im = bpy.data.meshes.new("InteriorBackWallMesh")
    ibm.to_mesh(im)
    ibm.free()
    io = bpy.data.objects.new("InteriorBackWall", im)
    bpy.context.collection.objects.link(io)
    io.parent = int_root
    for p in io.data.polygons:
        p.use_smooth = True
    io.data.materials.append(steel_mat)
    # Riveted curved steel hatch dome overhead (r16 top!)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=18, ring_count=10, radius=0.60, location=(0, 0.05, 4.18))
    dm = bpy.context.active_object
    dm.parent = int_root
    dm.scale = (1.0, 0.9, 0.38)
    dm.data.materials.append(make_metal_mat("HatchDome", (0.58, 0.44, 0.32), 0.72, 0.36))
    # Bolted steel wall bracket + curved brown leather tractor seat!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.24, 0.15, 2.24))
    brk = bpy.context.active_object
    brk.parent = int_root
    brk.scale = (0.35, 0.14, 0.28)
    brk.data.materials.append(steel_mat)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=0.28, location=(0.20, 0.02, 2.42))
    st = bpy.context.active_object
    st.parent = int_root
    st.scale = (1.15, 0.85, 0.24)
    for p in st.data.polygons:
        p.use_smooth = True
    st.data.materials.append(leather_m)
    # Bent interior steel ladder rungs for scout's feet!
    for rz in (1.25, 1.65, 2.02):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.38, -0.05, rz))
        rg = bpy.context.active_object
        rg.parent = int_root
        rg.scale = (0.34, 0.05, 0.045)
        rg.data.materials.append(steel_mat)
    # Glowing daylight peephole slit on left wall + mounted 3D brass binoculars!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.58, -0.06, 3.22))
    ph = bpy.context.active_object
    ph.parent = int_root
    ph.scale = (0.06, 0.16, 0.12)
    ph.data.materials.append(make_emis_mat("PeepholeLight", (1.0, 0.94, 0.72), 6.0))
    make_3d_binoculars(int_root, (-0.34, -0.08, 3.22), brass_mat, steel_mat)
    objs["interior_chamber"] = int_root

    # 1f. Giant Detailed Ribbed Zeppelin lowering Fake Tree (Scene 2 — r02!)
    objs["giant_blimp"] = make_giant_zeppelin((tx - 0.15, ty + 0.1, tz + 10.6), blimp_gold, dark_wood, crate_mat, steel_mat)

    # 1g. 32 Ballistic Wood Splinters & Bright Sparks (Axe Chop & 20 Sniper Rounds!)
    rng_c = random.Random(77)
    chips = []
    for idx in range(32):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tx + 0.4, ty, tz + 1.0))
        ch = bpy.context.active_object
        ch.scale = (rng_c.uniform(0.08, 0.24), rng_c.uniform(0.03, 0.09), rng_c.uniform(0.08, 0.20))
        ch.data.materials.append(spark_m if idx % 3 == 0 else wood_chip_m)
        chips.append(ch)
    objs["chips"] = chips

    # Dust puff landing cloud under fake tree (Scene 2!)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.85, location=(tx + 0.05, ty - 0.2, tz + 0.42))
    dust = bpy.context.active_object
    dust.scale = (1.5, 1.2, 0.65)
    dust.data.materials.append(make_smoke_mat("LandingDust", (0.94, 0.80, 0.56), 0.72))
    objs["dust_puff"] = dust

    # Fallen Real Log on mud for Scene 8 Match-Cut
    flog = make_jagged_tree_section("FallenRealLog", 0.5, 4.2, 0.0, math.tau, bark_mat,
                                    loc=(1.8, 3.2, mud_height(1.8, 3.2) + 0.35))
    flog.rotation_euler = Euler((1.48, 0.0, 0.65), 'XYZ')
    objs["fallen_log"] = flog

    # 1h. 3-LAYER STRATIFIED EARTH CUTAWAY + VERTICAL LADDER SHAFT + WARM TIMBER TUNNEL (r15_tunnel_walk.jpg!)
    tun_root = bpy.data.objects.new("UndergroundTunnelV2", None)
    bpy.context.collection.objects.link(tun_root)
    tun_root.location = (tx, ty - 0.45, tz - 1.38)
    # Stratified geological cross-section slab
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(1.4, 0.92, -0.35))
    ec = bpy.context.active_object
    ec.parent = tun_root
    ec.scale = (18.0, 0.4, 4.8)
    ec.data.materials.append(earth_cut_mat)
    # Top earth brow lip cleanly framing ceiling
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(2.6, 0.22, 0.96))
    elip = bpy.context.active_object
    elip.parent = tun_root
    elip.scale = (11.5, 1.35, 0.38)
    elip.data.materials.append(earth_cut_mat)
    # Open-front timber tunnel floor with batched slatted wooden duckboards (fast!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(2.2, 0.28, -0.82))
    tfl = bpy.context.active_object
    tfl.parent = tun_root
    tfl.scale = (10.5, 1.4, 0.14)
    tfl.data.materials.append(dark_wood)
    bm_td = bmesh.new()
    for d_i in range(32):
        res = bmesh.ops.create_cube(bm_td, size=1.0)
        for v in res['verts']:
            v.co = Vector((v.co.x * 0.14 - 0.5 + d_i * 0.24, v.co.y * 1.05 + 0.02, v.co.z * 0.04 - 0.73))
    m_td = bpy.data.meshes.new("TunDuckMesh")
    bm_td.to_mesh(m_td)
    bm_td.free()
    o_td = bpy.data.objects.new("TunDuckObj", m_td)
    bpy.context.collection.objects.link(o_td)
    o_td.parent = tun_root
    o_td.data.materials.append(pine_wood)
    # Back plank wall & vertical timber frames
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(2.2, 0.72, 0.02))
    tbk = bpy.context.active_object
    tbk.parent = tun_root
    tbk.scale = (10.5, 0.16, 1.72)
    tbk.data.materials.append(wattle_m)
    for bx in (-0.8, 0.6, 2.0, 3.4, 4.8, 6.2):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(bx, 0.58, 0.02))
        pst = bpy.context.active_object
        pst.parent = tun_root
        pst.scale = (0.16, 0.16, 1.72)
        pst.data.materials.append(dark_wood)
    # Vertical wooden ladder shaft right under tree roots (x=0.0 in tun_root space — r15!)
    for lx in (-0.28, 0.28):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(lx, 0.35, 0.22))
        rl = bpy.context.active_object
        rl.parent = tun_root
        rl.scale = (0.07, 0.07, 2.05)
        rl.data.materials.append(pine_wood)
    for lz in (-0.55, -0.25, 0.05, 0.35, 0.65, 0.95):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.35, lz))
        rg = bpy.context.active_object
        rg.parent = tun_root
        rg.scale = (0.58, 0.05, 0.05)
        rg.data.materials.append(pine_wood)
    # Hanging warm glowing tunnel bulbs!
    for lx in (0.9, 3.6):
        tl_d = bpy.data.lights.new(f"TunnelLamp_{lx}", type='POINT')
        tl_d.color = (1.0, 0.74, 0.30)
        tl_d.energy = 1250.0
        tl = bpy.data.objects.new(f"TunnelLamp_{lx}", tl_d)
        bpy.context.collection.objects.link(tl)
        tl.parent = tun_root
        tl.location = (lx, -0.25, 0.52)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.09, location=(lx, 0.25, 0.62))
        blb = bpy.context.active_object
        blb.parent = tun_root
        blb.data.materials.append(make_emis_mat("TunBulb", (1.0, 0.88, 0.50), 7.0))
    objs["tunnel"] = tun_root

    # 1i. Populate FULL rich WW1 battlefield props (crashed plane, crow on helmet, 24 ruined town buildings, smoke plumes, etc.)
    bf_props = make_battlefield_props(bark_mat, dark_wood, pine_wood, crate_mat, bag_mat, steel_mat, smoke_m, ember_m)
    objs.update(bf_props)

    # Small patrol sandbag cover beside tree (Scene 13)
    pbag = bpy.data.objects.new("PatrolBagsV2", None)
    bpy.context.collection.objects.link(pbag)
    pbag.location = (0.65, -0.35, mud_height(0.65, -0.35))
    for rz in range(2):
        for bx in (-0.48, 0.0, 0.48):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.0, location=(bx, 0, 0.14 + rz * 0.20))
            sb = bpy.context.active_object
            sb.parent = pbag
            sb.scale = (0.30, 0.22, 0.12)
            for p in sb.data.polygons:
                p.use_smooth = True
            sb.data.materials.append(bag_mat)
    objs["patrol_bags"] = pbag

    # Peephole Golden 4-Point Star Glint on distant fake tree for Finale Shot (r17c_end2.jpg!)
    glint_root = bpy.data.objects.new("FinaleTreeGlint", None)
    bpy.context.collection.objects.link(glint_root)
    glint_root.location = (tx + 0.15, ty - 0.62, tz + 3.45)
    glint_m = make_emis_mat("PeepholeGlintStar", (1.0, 0.94, 0.64), 10.0)
    for rot_y in (0.0, math.pi / 2):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=1.0, location=(0, 0, 0))
        sp = bpy.context.active_object
        sp.parent = glint_root
        sp.scale = (0.48, 0.04, 0.09)
        sp.rotation_euler = Euler((0, rot_y, 0), 'XYZ')
        sp.data.materials.append(glint_m)
    objs["finale_glint"] = glint_root

    # V3 NEW PROPS ON SET 1:
    # 1) Upright 3D Axe planted in mud right under smug soldier's left hand (03s!)
    axe_planted = make_3d_axe(bpy.data.objects.new("AxeGroundAnchor", None), (0, 0, 0), pine_wood, steel_mat)
    ax_anc = axe_planted.parent
    bpy.context.collection.objects.link(ax_anc)
    ax_anc.location = (tx + 1.62, ty - 0.10, mud_height(tx + 1.62, ty - 0.10) + 1.38)
    axe_planted.rotation_euler = Euler((0, -math.pi / 2, 0), 'XYZ')
    objs["axe_planted"] = ax_anc
    # 2) Macro Splintered Bullet-Hole Steel Reveal right on fake tree front (49s!)
    objs["bullet_hole_steel"] = make_3d_bullet_hole_steel((tx + 0.05, ty - 0.56, tz + 2.25), bark_mat, steel_mat)
    # 3) Painted jagged dark crack strip on bark for Scene 8b Paintbrush shot (20s!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tx + 0.44, ty - 0.25, tz + 1.42))
    crk_l = bpy.context.active_object
    crk_l.scale = (0.04, 0.04, 0.72)
    crk_l.rotation_euler = Euler((0, 0.12, 0), 'XYZ')
    crk_l.data.materials.append(make_matte_mat("PaintedCrackBlack", (0.04, 0.03, 0.03), (0.01, 0.01, 0.01)))
    objs["painted_crack"] = crk_l

    # Foreground sandbag trench parapet in Set 1 for Finale Furious General Shot (batched single bmesh!)
    bm_fb = bmesh.new()
    for rz in range(4):
        for sx in range(-9, 10):
            r = bmesh.ops.create_icosphere(bm_fb, subdivisions=2, radius=1.0)
            for v in r['verts']:
                v.co = Vector((v.co.x * 0.32 + sx * 0.56 + (rz % 2) * 0.25, v.co.y * 0.24, v.co.z * 0.13 + 0.16 + rz * 0.21))
    m_fb = bpy.data.meshes.new("FinaleBagsMesh")
    bm_fb.to_mesh(m_fb)
    bm_fb.free()
    fin_bags = bpy.data.objects.new("FinaleSandbagWall", m_fb)
    bpy.context.collection.objects.link(fin_bags)
    fin_bags.location = (-1.1, -6.5, mud_height(-1.1, -6.5))
    for p in fin_bags.data.polygons:
        p.use_smooth = True
    fin_bags.data.materials.append(bag_mat)
    objs["finale_bags"] = fin_bags

    # ==================== SET 2: RICH WATTLE & CORRUGATED TRENCHES (x = 60, y = 0) ====================
    OX = 60.0
    objs["sky_s2"] = build_sky_plane("Sky_S2", (OX, 44.0, 26.0), (200.0, 140.0, 1.0), math.pi / 2 + 0.10, smat)
    # Trench floor + batched slatted duckboards!
    bpy.ops.mesh.primitive_plane_add(size=24.0, location=(OX, 0.0, 0.0))
    bpy.context.active_object.data.materials.append(dark_wood)
    bm_s2d = bmesh.new()
    for d_i in range(36):
        r = bmesh.ops.create_cube(bm_s2d, size=1.0)
        for v in r['verts']:
            v.co = Vector((v.co.x * 0.34 + OX - 9.0 + d_i * 0.52, v.co.y * 1.25 - 0.35, v.co.z * 0.05 + 0.04))
    m_s2d = bpy.data.meshes.new("S2_DuckMesh")
    bm_s2d.to_mesh(m_s2d)
    bm_s2d.free()
    o_s2d = bpy.data.objects.new("S2_DuckObj", m_s2d)
    bpy.context.collection.objects.link(o_s2d)
    o_s2d.data.materials.append(pine_wood)
    # Woven wattle plank wall (left/center) + vertical wooden posts (r05!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(OX - 2.0, 2.2, 0.88))
    bpy.context.active_object.scale = (13.0, 0.24, 1.76)
    bpy.context.active_object.data.materials.append(wattle_m)
    # Corrugated steel wall on right (for Plunger BONK gag — r10b!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(OX + 6.5, 2.2, 0.88))
    bpy.context.active_object.scale = (6.5, 0.24, 1.76)
    bpy.context.active_object.data.materials.append(corrug_m)
    for px in range(-8, 10, 2):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.08, depth=1.95, location=(OX + px, 2.02, 0.95))
        bpy.context.active_object.data.materials.append(pine_wood)
    # Wooden trench ladder leaning against wall (r04!)
    for lx in (OX - 0.8, OX - 0.1):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(lx, 1.85, 0.95))
        bpy.context.active_object.scale = (0.07, 0.07, 1.95)
        bpy.context.active_object.data.materials.append(pine_wood)
    for lz in (0.35, 0.72, 1.08, 1.45):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(OX - 0.45, 1.85, lz))
        bpy.context.active_object.scale = (0.72, 0.06, 0.06)
        bpy.context.active_object.data.materials.append(pine_wood)
    # Thick plump stacked pillow sandbag parapet (4 rows!)
    sbm = bmesh.new()
    for rz in range(4):
        for sx in range(-14, 17):
            r = bmesh.ops.create_icosphere(sbm, subdivisions=2, radius=1.0)
            for v in r['verts']:
                v.co.x = v.co.x * 0.34 + OX + sx * 0.58 + (rz % 2) * 0.25
                v.co.y = v.co.y * 0.26 + 2.28
                v.co.z = v.co.z * 0.14 + 1.66 + rz * 0.21
    sm = bpy.data.meshes.new("S2_BackBags")
    sbm.to_mesh(sm)
    sbm.free()
    so = bpy.data.objects.new("S2_BackBags", sm)
    bpy.context.collection.objects.link(so)
    for p in so.data.polygons:
        p.use_smooth = True
    so.data.materials.append(bag_mat)
    # Batched Foreground bottom-edge framing sandbags (r05 & r10b!)
    bm_f2 = bmesh.new()
    for sx in range(-12, 14):
        r = bmesh.ops.create_icosphere(bm_f2, subdivisions=2, radius=1.0)
        for v in r['verts']:
            v.co = Vector((v.co.x * 0.36 + OX + sx * 0.62, v.co.y * 0.28 - 1.05, v.co.z * 0.16 + 0.45))
    m_f2 = bpy.data.meshes.new("S2_FrontBags")
    bm_f2.to_mesh(m_f2)
    bm_f2.free()
    o_f2 = bpy.data.objects.new("S2_FrontBags", m_f2)
    bpy.context.collection.objects.link(o_f2)
    for p in o_f2.data.polygons:
        p.use_smooth = True
    o_f2.data.materials.append(bag_mat)
    # Distant jagged dead trees & smooth white observation blimp visible over parapet (r05 & r08!)
    make_jagged_tree_section("S2_DistTreeMain", 0.0, 5.05, 0.0, math.tau, bark_mat, loc=(OX - 3.0, 14.5, -0.2), jagged_crown=True)
    make_jagged_tree_section("S2_DistTreeR", 0.0, 4.4, 0.0, math.tau, bark_mat, loc=(OX + 3.8, 16.0, -0.3), jagged_crown=True)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=0.95, location=(OX + 0.3, 22.0, 6.2))
    wbl = bpy.context.active_object
    wbl.scale = (1.65, 1.0, 1.05)
    for p in wbl.data.polygons:
        p.use_smooth = True
    wbl.data.materials.append(make_matte_mat("WhiteBlimp", (0.94, 0.95, 0.98), (0.66, 0.70, 0.78)))

    # 2 Tall Vertical Metal Trench Periscopes wrapped with beige canvas bands + Angled Top Mirror Hood (25s & 26s!)
    for idx_p, px in enumerate((OX + 2.48, OX + 3.58)):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px, 1.72, 2.02))
        pt = bpy.context.active_object
        pt.scale = (0.28, 0.24, 1.55)
        pt.data.materials.append(steel_mat)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px, 1.72, 2.22))
        bw = bpy.context.active_object
        bw.scale = (0.31, 0.27, 0.36)
        bw.data.materials.append(bag_mat)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px - 0.16, 1.66, 1.96))
        ep = bpy.context.active_object
        ep.scale = (0.22, 0.18, 0.18)
        ep.data.materials.append(make_matte_mat("PeriEye", (0.14, 0.16, 0.20), (0.06, 0.07, 0.10)))
        # Top Angled 45-deg Mirror Hood reflecting the fake dead tree across No Man's Land (26s macro!)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px + 0.04, 1.72, 2.86))
        hd = bpy.context.active_object
        hd.scale = (0.42, 0.30, 0.36)
        hd.data.materials.append(steel_mat)
        bpy.ops.mesh.primitive_plane_add(size=0.30, location=(px + 0.04, 1.56, 2.84), rotation=(math.pi / 2 + 0.25, 0, 0))
        mir = bpy.context.active_object
        m_mir = bpy.data.materials.new(f"PeriMirrorRefl_{idx_p}")
        m_mir.use_nodes = True
        nt_m = m_mir.node_tree
        nt_m.nodes.clear()
        o_m = nt_m.nodes.new("ShaderNodeOutputMaterial")
        e_m = nt_m.nodes.new("ShaderNodeEmission")
        e_m.inputs["Strength"].default_value = 1.25
        t_m = nt_m.nodes.new("ShaderNodeTexImage")
        refl_path = os.path.join(PREVIEW_DIR, "p03_two_trenches.jpg")
        if os.path.exists(refl_path):
            t_m.image = bpy.data.images.load(refl_path, check_existing=True)
            nt_m.links.new(t_m.outputs["Color"], e_m.inputs["Color"])
        else:
            e_m.inputs["Color"].default_value = (0.64, 0.80, 0.98, 1.0)
        nt_m.links.new(e_m.outputs["Emission"], o_m.inputs["Surface"])
        mir.data.materials.append(m_mir)

    # V3 NEW: Stacked Green Olive Ammo Crates for Scene 5 German Trench Scouts (06s-07s!)
    olive_crate_m = make_matte_mat("S2_OliveCrate", (0.26, 0.34, 0.18), (0.10, 0.14, 0.07))
    for cx_c in (OX - 1.2, OX + 0.1):
        for cz_c in (0.22, 0.64):
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx_c, 1.35, cz_c))
            oc = bpy.context.active_object
            oc.scale = (0.68, 0.56, 0.42)
            oc.data.materials.append(olive_crate_m)

    # V3 NEW: OUTSIDE-TRENCH CLOSE-UP SET (OX - 13.0) for 24s 3-German REAL 3D BINOCULARS Shot (r08_sunrise_coffee.jpg!)
    BX2 = OX - 13.0
    # Warm sunlit mud foreground with barbed-wire posts
    bpy.ops.mesh.primitive_plane_add(size=12.0, location=(BX2, -1.5, 0.0))
    bpy.context.active_object.data.materials.append(mud_mat)
    # Thick 6-row foreground sandbag parapet from ground z=0.14 up to chest height (ZERO feet poking out below!)
    bm_b2 = bmesh.new()
    for rz in range(6):
        for sx in range(-7, 8):
            r = bmesh.ops.create_icosphere(bm_b2, subdivisions=2, radius=1.0)
            for v in r['verts']:
                v.co = Vector((v.co.x * 0.34 + BX2 + sx * 0.56 + (rz % 2) * 0.24, v.co.y * 0.26 + 0.45, v.co.z * 0.14 + 0.12 + rz * 0.20))
    m_b2 = bpy.data.meshes.new("S2B_OutsideBags")
    bm_b2.to_mesh(m_b2)
    bm_b2.free()
    o_b2 = bpy.data.objects.new("S2B_OutsideBags", m_b2)
    bpy.context.collection.objects.link(o_b2)
    for p in o_b2.data.polygons:
        p.use_smooth = True
    o_b2.data.materials.append(bag_mat)
    # Splintered dead trees + smooth white observation blimp behind them in bright blue sky!
    make_jagged_tree_section("S2B_TreeL", 0.0, 4.6, 0.0, math.tau, bark_mat, loc=(BX2 - 2.4, 9.5, -0.2), jagged_crown=True)
    make_jagged_tree_section("S2B_TreeR", 0.0, 4.8, 0.0, math.tau, bark_mat, loc=(BX2 + 2.6, 8.8, -0.2), jagged_crown=True)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=1.05, location=(BX2 + 0.4, 16.0, 4.6))
    wb2 = bpy.context.active_object
    wb2.scale = (1.55, 1.0, 1.05)
    for p in wb2.data.polygons:
        p.use_smooth = True
    wb2.data.materials.append(make_matte_mat("WhiteBlimp2", (0.95, 0.96, 0.99), (0.68, 0.72, 0.80)))

    # Compact Cartoon Dirt/Smoke Impact Puff for Plunger BONK gag (34s! Small crisp cluster!)
    bp = make_smoke_plume("PlungerBonkPuff", (OX + 4.45, 2.25, 2.38), 0.55, 0.08,
                          make_smoke_mat("BonkDirtCloud", (0.28, 0.24, 0.22), 0.85))
    bp.scale = (0.26, 0.26, 0.26)
    objs["bonk_puff"] = bp

    # Decoy Wooden Dummy Head on Stick (Stick placed BEHIND head y=+0.05!) + Sleek Brass Sniper Bullet (r05!)
    dum_root = bpy.data.objects.new("DummyOnStickV2", None)
    bpy.context.collection.objects.link(dum_root)
    dum_root.location = (OX - 4.05, 1.48, 1.45)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.032, depth=1.35, location=(0, 0.06, -0.52))
    st = bpy.context.active_object
    st.parent = dum_root
    st.data.materials.append(pine_wood)
    make_part_plane("DummyHeadCardV2", "head_dummy.png", dum_root, (0, 0.0, 0.16), 0.90, 0.90)
    objs["dummy_stick"] = dum_root
    objs["dummy_bullet"] = make_3d_brass_bullet((OX - 11.0, 1.42, 2.52), brass_mat)

    # ==================== SET 3: NIGHT ARTILLERY BATTERY (x = -60, y = 0) ====================
    BX = -60.0
    objs["sky_s3"] = build_sky_plane("Sky_S3", (BX, 44.0, 26.0), (200.0, 140.0, 1.0), math.pi / 2 + 0.10, smat)
    bpy.ops.mesh.primitive_plane_add(size=44.0, location=(BX, 6.0, 0.0))
    bpy.context.active_object.data.materials.append(mud_mat)
    # Curved sandbag artillery pit ring batched into 1 bmesh (super fast!)
    bm_pit = bmesh.new()
    for idx in range(28):
        ang = -0.35 + (idx / 27.0) * (math.pi + 0.70)
        rm = Euler((0, 0, ang), 'XYZ').to_matrix()
        for rz in range(3):
            sx = BX - 1.5 + 3.6 * math.cos(ang)
            sy = 1.6 + 2.4 * math.sin(ang)
            r = bmesh.ops.create_icosphere(bm_pit, subdivisions=2, radius=1.0)
            for v in r['verts']:
                v.co = (rm @ Vector((v.co.x * 0.34, v.co.y * 0.24, v.co.z * 0.12))) + Vector((sx, sy, 0.14 + rz * 0.19))
    m_pit = bpy.data.meshes.new("S3_PitBags")
    bm_pit.to_mesh(m_pit)
    bm_pit.free()
    o_pit = bpy.data.objects.new("S3_PitBags", m_pit)
    bpy.context.collection.objects.link(o_pit)
    for p in o_pit.data.polygons:
        p.use_smooth = True
    o_pit.data.materials.append(bag_mat)
    # 24 Spent Shiny Brass Artillery Shell Casings batched into 1 bmesh!
    rng_sh = random.Random(1917)
    bm_sh = bmesh.new()
    for _ in range(24):
        shx = BX + rng_sh.uniform(-4.2, 2.5)
        shy = rng_sh.uniform(-1.5, 1.4)
        rm = Euler((math.pi / 2, 0, rng_sh.uniform(0, math.tau)), 'XYZ').to_matrix()
        r = bmesh.ops.create_cone(bm_sh, cap_ends=True, cap_tris=False, segments=10, radius1=0.055, radius2=0.055, depth=0.38)
        for v in r['verts']:
            v.co = (rm @ v.co) + Vector((shx, shy, 0.06))
    m_sh = bpy.data.meshes.new("S3_Shells")
    bm_sh.to_mesh(m_sh)
    bm_sh.free()
    o_sh = bpy.data.objects.new("S3_Shells", m_sh)
    bpy.context.collection.objects.link(o_sh)
    o_sh.data.materials.append(brass_mat)
    # Hanging Warm Glowing Oil Lantern on Wooden Post behind gun + Commander Sitting Ammo Crate (15s-16s!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.05, depth=1.65, location=(BX - 2.6, 2.4, 0.82))
    bpy.context.active_object.data.materials.append(dark_wood)
    make_3d_oil_lantern(bpy.context.active_object, (0.28, 0.0, 0.62), brass_mat)
    # Commander sitting ammo crate + overhead warm lantern right beside him (15s-16s!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(BX + 1.55, 0.55, 0.34))
    cmd_cr = bpy.context.active_object
    cmd_cr.scale = (0.76, 0.60, 0.68)
    cmd_cr.data.materials.append(make_matte_mat("CmdBlackCrate", (0.18, 0.20, 0.22), (0.06, 0.07, 0.08)))
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.04, depth=1.85, location=(BX + 0.95, 0.60, 0.92))
    bpy.context.active_object.data.materials.append(dark_wood)
    make_3d_oil_lantern(bpy.context.active_object, (0.22, 0.0, 0.72), brass_mat)
    nl_art_d = bpy.data.lights.new("ArtLanternGlow", type='POINT')
    nl_art_d.color = (1.0, 0.76, 0.30)
    nl_art_d.energy = 650.0
    nl_art = bpy.data.objects.new("ArtLanternGlow", nl_art_d)
    bpy.context.collection.objects.link(nl_art)
    nl_art.location = (BX - 2.3, 2.2, 1.45)
    # Overhead diagonal telephone wire cutting across night sky (r06!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.018, depth=18.0, location=(BX, 1.0, 3.6))
    ow = bpy.context.active_object
    ow.rotation_euler = Euler((0.0, math.pi / 2 - 0.18, 0.10), 'XYZ')
    ow.data.materials.append(dark_wood)
    # 3 Detailed Spoked Cannons + Massive Billowing Cannon Blast Smoke Cloud!
    cannons = []
    for idx, cx in enumerate([BX - 3.2, BX - 0.6, BX + 2.2]):
        cannons.append(make_cannon(f"NightCannon_{idx}", (cx, 1.8, 0.0), 0.15, steel_mat, dark_wood, brass_mat, spark_m))
    objs["cannons"] = cannons
    objs["cannon_smoke"] = make_smoke_plume("CannonBlastSmoke", (BX - 0.5, 3.8, 1.1), 3.6, 1.2, white_smoke_m)

    # ==================== SET 4: STRATIFIED EARTH CUTAWAY & RICH UNDERGROUND BUNKER (x = 0, y = -60) ====================
    BY = -60.0
    # 3-Layer Stratified Voronoi-Cracked Geological Earth Wall (topsoil -> cracked golden clay -> pale bedrock — r09!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, BY + 0.0, 4.9))
    e_top = bpy.context.active_object
    e_top.scale = (24.0, 3.8, 4.4)
    e_top.data.materials.append(earth_cut_mat)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, BY + 0.0, -1.6))
    e_bot = bpy.context.active_object
    e_bot.scale = (24.0, 3.8, 3.2)
    e_bot.data.materials.append(earth_cut_mat)
    # Corrugated metal roof beam trim across bunker top (r09!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, BY - 0.05, 2.75))
    bpy.context.active_object.scale = (8.8, 0.35, 0.24)
    bpy.context.active_object.data.materials.append(corrug_m)
    # Fully sealed warm timber bunker room (NO sky gap!)
    bunk_w = make_matte_mat("V2_BunkerWood", (0.50, 0.34, 0.19), (0.18, 0.11, 0.06))
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, BY + 3.4, 1.65))
    bpy.context.active_object.scale = (9.6, 0.3, 3.8)
    bpy.context.active_object.data.materials.append(bunk_w)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, BY + 1.6, 0.0))
    bpy.context.active_object.scale = (9.6, 4.4, 0.2)
    bpy.context.active_object.data.materials.append(dark_wood)
    for sx in (-4.4, 4.4):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx, BY + 1.6, 1.5))
        bpy.context.active_object.scale = (0.3, 4.4, 3.6)
        bpy.context.active_object.data.materials.append(bunk_w)
    # Left Double-Decker Bunk Bed + Stacked Sandbags (r09 left!)
    for bz in (0.65, 1.55):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-3.3, BY + 2.2, bz))
        bpy.context.active_object.scale = (1.5, 0.85, 0.14)
        bpy.context.active_object.data.materials.append(dark_wood)
    for px in (-4.0, -2.6):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px, BY + 1.85, 1.15))
        bpy.context.active_object.scale = (0.08, 0.08, 2.25)
        bpy.context.active_object.data.materials.append(dark_wood)
    for rz in range(4):
        for sx in (-3.6, 3.6):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1.0, location=(sx, BY + 0.65, 0.18 + rz * 0.22))
            sb = bpy.context.active_object
            sb.scale = (0.38, 0.25, 0.13)
            sb.data.materials.append(bag_mat)
    # Wall Pinboard + White War Maps + Shelf with Colorful Ration Tins (r09 back wall!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, BY + 3.22, 1.62))
    bpy.context.active_object.scale = (2.8, 0.08, 1.75)
    bpy.context.active_object.data.materials.append(pine_wood)
    paper_m = make_matte_mat("WallMapPaper", (0.95, 0.93, 0.86), (0.72, 0.70, 0.64))
    for mx, mz in [(-0.45, 1.95), (0.48, 1.75), (-0.35, 1.25)]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(mx, BY + 3.16, mz))
        bpy.context.active_object.scale = (0.42, 0.03, 0.52)
        bpy.context.active_object.data.materials.append(paper_m)
    tin_cols = [(0.82, 0.20, 0.18), (0.22, 0.56, 0.28), (0.24, 0.44, 0.78), (0.86, 0.70, 0.20)]
    for ti, tc in enumerate(tin_cols):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.07, depth=0.20, location=(-1.0 + ti * 0.18, BY + 3.10, 2.58))
        bpy.context.active_object.data.materials.append(make_matte_mat(f"Tin_{ti}", tc, tc))
    # Wooden Strategy Table + Chairs + Miniature Jagged 3D Tree!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, BY + 1.55, 0.88))
    bpy.context.active_object.scale = (2.6, 1.15, 0.10)
    bpy.context.active_object.data.materials.append(dark_wood)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, BY + 1.55, 0.94))
    mp = bpy.context.active_object
    mp.scale = (2.3, 0.95, 1.0)
    mp.data.materials.append(paper_m)
    mt = make_jagged_tree_section("BunkerMiniTree", 0.0, 4.8, 0.0, math.tau, bark_mat,
                                  loc=(-0.15, BY + 1.62, 0.95), jagged_crown=True)
    mt.scale = (0.13, 0.13, 0.13)
    # Tiny sculpted 3D miniature toy soldiers on bunker war map (31s!)
    bm_toy = bmesh.new()
    for tx_m, ty_m in [(-0.78, 1.48), (-0.64, 1.55), (-0.52, 1.42), (0.45, 1.52), (0.62, 1.44), (0.78, 1.58)]:
        r = bmesh.ops.create_cone(bm_toy, cap_ends=True, cap_tris=False, segments=8, radius1=0.045, radius2=0.025, depth=0.14)
        for v in r['verts']:
            v.co = v.co + Vector((tx_m, BY + ty_m, 1.01))
    m_toy = bpy.data.meshes.new("MapToySoldiers")
    bm_toy.to_mesh(m_toy)
    bm_toy.free()
    o_toy = bpy.data.objects.new("MapToySoldiers", m_toy)
    bpy.context.collection.objects.link(o_toy)
    o_toy.data.materials.append(steel_mat)
    # Hanging bare incandescent bulb (shadow disabled so no giant black spot on back wall!) + warm pool light!
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.012, depth=0.55, location=(0.0, BY + 1.6, 2.48))
    cd_b = bpy.context.active_object
    cd_b.visible_shadow = False
    cd_b.data.materials.append(dark_wood)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=8, radius=0.08, location=(0.0, BY + 1.6, 2.20))
    blb = bpy.context.active_object
    blb.visible_shadow = False
    blb.data.materials.append(make_emis_mat("BunkBulb", (1.0, 0.92, 0.64), 8.0))
    bl_d = bpy.data.lights.new("BunkerWarmLight", type='POINT')
    bl_d.color = (1.0, 0.82, 0.48)
    bl_d.energy = 1150.0
    bl = bpy.data.objects.new("BunkerWarmLight", bl_d)
    bpy.context.collection.objects.link(bl)
    bl.location = (0.0, BY + 1.4, 2.02)

    # ==================== SET 5: SNIPER NEST, CONICAL TENTS & BULLET-TIME (x = 120, y = 0) ====================
    SX = 120.0
    objs["sky_s5"] = build_sky_plane("Sky_S5", (SX + 8.0, 44.0, 26.0), (220.0, 140.0, 1.0), math.pi / 2 + 0.10, smat)
    bpy.ops.mesh.primitive_plane_add(size=70.0, location=(SX + 12.0, 12.0, 0.0))
    bpy.context.active_object.data.materials.append(mud_mat)
    # Thick foreground sandbag sniper nest (r12_sniper_aim.jpg!)
    for rz in range(3):
        for sx in range(-4, 5):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.0,
                                                 location=(SX + sx * 0.56 + (rz % 2) * 0.22, -0.55, 0.24 + rz * 0.22))
            sb = bpy.context.active_object
            sb.scale = (0.34, 0.26, 0.14)
            for p in sb.data.polygons:
                p.use_smooth = True
            sb.data.materials.append(bag_mat)
    # Wooden duckboards + conical army tents + glowing fire brazier barrel + olive ammo crates behind sniper (r12!)
    tent_m = make_matte_mat("V2_CampTent", (0.58, 0.55, 0.46), (0.28, 0.26, 0.22))
    olive_m = make_matte_mat("V2_OliveCrate", (0.26, 0.34, 0.18), (0.10, 0.14, 0.07))
    for tx_t, ty_t, sc_t in [(SX + 3.2, 6.2, 1.3), (SX + 6.4, 7.6, 1.15), (SX - 3.6, 5.8, 1.25)]:
        bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=1.45 * sc_t, radius2=0.08, depth=2.45 * sc_t,
                                        location=(tx_t, ty_t, 1.22 * sc_t))
        bpy.context.active_object.data.materials.append(tent_m)
    # Glowing fire brazier barrel!
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.22, depth=0.45, location=(SX + 2.2, 3.2, 0.42))
    bpy.context.active_object.data.materials.append(steel_mat)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.20, location=(SX + 2.2, 3.2, 0.65))
    bpy.context.active_object.data.materials.append(ember_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(SX + 2.8, 2.2, 0.32))
    bpy.context.active_object.scale = (0.85, 0.55, 0.52)
    bpy.context.active_object.data.materials.append(olive_m)
    # Bullet-Time Metallic Brass Ogive Round + Muzzle Shockwave Blast (42s!) + Ejecting Casings!
    objs["bullet_round"] = make_3d_brass_bullet((SX + 2.0, 2.2, 1.35), brass_mat)
    objs["sniper_shockwave"] = make_3d_muzzle_shockwave((SX + 1.45, 2.2, 1.35), spark_m)
    eject_shells = []
    for k in range(8):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.025, depth=0.14, location=(SX + 0.15, -0.1, 1.25))
        ec_s = bpy.context.active_object
        ec_s.data.materials.append(brass_mat)
        eject_shells.append(ec_s)
    objs["eject_shells"] = eject_shells

    # ==================== SET 6: GOLDEN-HOUR CANNON HAUL CAMP (x = -120, y = 0) ====================
    CX = -120.0
    objs["sky_s6"] = build_sky_plane("Sky_S6", (CX, 44.0, 26.0), (220.0, 140.0, 1.0), math.pi / 2 + 0.10, smat)
    bpy.ops.mesh.primitive_plane_add(size=60.0, location=(CX, 8.0, 0.0))
    bpy.context.active_object.data.materials.append(mud_mat)
    # Distant billowing dark smoke column & telegraph poles (r17_camp_general.jpg!)
    make_smoke_plume("CampSmoke", (CX + 8.5, 22.0, 0.2), 8.2, -1.6, smoke_m)
    for tx_t in (-7.5, -2.5, 3.5, 9.0):
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.05, depth=2.6, location=(CX + tx_t, 16.0, 1.3))
        bpy.context.active_object.data.materials.append(dark_wood)
    # Hauling Artillery Cannon + TAUT 3D TOW ROPES attached straight from wheel hub to pulling soldiers (r17!)
    haul_can, haul_fl = make_cannon("HaulCannonV2", (CX + 1.8, 1.8, 0.0), math.pi / 2, steel_mat, dark_wood, brass_mat, spark_m)
    key_vis(haul_fl, [])
    # Attach 2 taut 3D tow ropes extending forward (-X) straight into the pulling soldiers' hands!
    for ry, rz in [(-0.84, 0.68), (0.84, 0.68)]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.026, depth=4.4, location=(-0.15, 2.25, 0.85))
        rp = bpy.context.active_object
        rp.parent = haul_can
        rp.rotation_euler = Euler((math.pi / 2 + 0.08, 0, 0), 'XYZ')
        rp.data.materials.append(pine_wood)
    # REAL 3D Wooden Assault Ladder carried horizontally by German soldiers (63s!) + Glowing Camp Brazier (65s!)
    objs["camp_ladder"] = make_3d_wooden_ladder((CX - 6.8, 1.6, 1.12), pine_wood)
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.22, depth=0.45, location=(CX - 9.2, 1.2, 0.35))
    bpy.context.active_object.data.materials.append(steel_mat)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.20, location=(CX - 9.2, 1.2, 0.58))
    bpy.context.active_object.data.materials.append(ember_m)
    objs["haul_cannon"] = haul_can

    return objs, (pine_wood, dark_wood, steel_mat, brass_mat)


# ==================== CHOREOGRAPH ALL 16 SCENES WITH REAL CONTACT PHYSICS ====================

def animate_movie(objs, mats, cam, cam_data, sun, spot, world_bg):
    pine_wood, dark_wood, steel_mat, brass_mat = mats
    tx, ty, tz = objs["tree_pos"]
    OX, BX, BY, SX, CX = 60.0, -60.0, -60.0, 120.0, -120.0

    # Strict Per-Set Sky Backdrop Isolation (zero overlap!)
    key_vis(objs["sky_s1"], [(0, 177), (492, 699), (1115, 1184), (1315, 1864), (1943, 1999)])
    key_vis(objs["sky_s2"], [(178, 374), (700, 819), (955, 1034)])
    key_vis(objs["sky_s3"], [(375, 491)])
    key_vis(objs["sky_s5"], [(1185, 1314)])
    key_vis(objs["sky_s6"], [(1865, 1942)])
    key_vis(objs["moon"], [(492, 669)])
    # Hide puddle water during underground tunnel cutaway (f1575..1715) so zero upside-down reflection!
    key_vis(objs["water_s1"], [(0, 1574), (1716, 1999)])

    # Subtle continuous sky cloud drift across whole video (keeps sky alive!)
    smap = objs["sky_map"]
    smap.inputs["Location"].default_value = (0.0, 0.0, 0.0)
    smap.inputs["Location"].keyframe_insert("default_value", frame=0)
    smap.inputs["Location"].default_value = (0.16, 0.0, 0.0)
    smap.inputs["Location"].keyframe_insert("default_value", frame=1999)

    # Distant tiny blimp slowly drifts across Scene 1-2 sky!
    db = objs["dist_blimp"]
    db.location = (-0.5, 22.0, 5.2)
    db.keyframe_insert("location", frame=0)
    db.location = (1.2, 22.0, 5.4)
    db.keyframe_insert("location", frame=125)

    # ---------- BUILD ARTICULATED CHARACTER CAST ----------
    sol_z = mud_height(1.05, 0.85)

    # 1. Scene 1 Chopping Brodie Soldier — standing CLOSE at x=1.05 with REAL 3D AXE in his hands!
    c_chop = build_articulated_rig("ChopBrodie", "torso_british.png", "head_brodie_angry.png",
                                   (1.05, 0.85, sol_z), scale=1.06, bent_left=True)
    axe_3d = make_3d_axe(c_chop["arm_R"], (-0.15, -0.02, 0.0), pine_wood, steel_mat)
    # 2. Scene 2-3 Smug Brodie leaning beside newly dropped fake tree with 3D AXE PLANTED IN MUD (03s!)
    c_smug = build_articulated_rig("SmugBrodie", "torso_british.png", "head_brodie_smug.png",
                                   (1.02, 0.85, sol_z), scale=1.02, arm_r_img="arm_hip.png")
    # 3. Scene 5 German Trench scouts STANDING ON STACKED OLIVE AMMO CRATES (06s-07s!)
    c_g1 = build_articulated_rig("GermTrench1", "torso_german.png", "head_german_deadpan.png", (OX - 1.2, 1.35, 0.86), 1.0)
    c_g2 = build_articulated_rig("GermTrench2", "torso_german.png", "head_german_deadpan.png", (OX + 0.1, 1.35, 0.86), 1.0)
    # 4. Scene 6 British Trench Decoy Duo (right soldier grins & holds dummy pole!)
    c_dec1 = build_articulated_rig("BritDec1", "torso_british_green.png", "head_brodie_deadpan.png", (OX - 5.3, 1.35, 0.28), 1.0)
    c_dec2 = build_articulated_rig("BritDec2", "torso_british.png", "head_brodie_grin.png", (OX - 4.25, 1.35, 0.28), 1.0,
                                   arm_r_img="arm_reach_up.png")
    c_dec1_shk = build_articulated_rig("BritDec1Shk", "torso_british_green.png", "head_brodie_shock.png", (OX - 5.3, 1.35, 0.28), 1.0)
    c_dec2_shk = build_articulated_rig("BritDec2Shk", "torso_british.png", "head_brodie_shock.png", (OX - 4.25, 1.35, 0.28), 1.0)
    # 5. Scene 7 Night Artillery Crew + Leader SITTING ON AMMO CRATE switching deadpan -> beaming happy smile (15s-16s!)
    c_art1 = build_articulated_rig("ArtCrew1", "torso_british_green.png", "head_brodie_squint.png",
                                   (BX - 1.15, 0.45, 0.0), 1.04, warm_rim=0.05, arm_r_img="arm_reach_up.png")
    c_art2_dead = build_articulated_rig("ArtCrateDead", "torso_british.png", "head_brodie_deadpan.png",
                                        (BX + 1.55, 0.42, 0.46), 1.04, warm_rim=0.14, bent_left=True, bent_right=True)
    c_art2_hap = build_articulated_rig("ArtCrateHappy", "torso_british.png", "head_brodie_happy.png",
                                       (BX + 1.55, 0.42, 0.46), 1.04, warm_rim=0.14, bent_left=True, bent_right=True)
    # 6. Scene 8 Night Two-Man Bow Saw Crew + Lantern Holder (17s-19s) + REAL 3D PAINTBRUSH PAINTER (20s!)
    c_saw_L = build_articulated_rig("NightSawL", "torso_british_green.png", "head_brodie_nervous.png",
                                    (tx - 1.32, ty - 0.15, mud_height(tx - 1.32, ty)), 1.04, warm_rim=0.22, bent_right=True)
    c_saw_R = build_articulated_rig("NightSawR", "torso_british.png", "head_brodie_squint.png",
                                    (tx + 1.28, ty - 0.15, mud_height(tx + 1.28, ty)), 1.04, warm_rim=0.22, bent_left=True)
    c_lantern = build_articulated_rig("NightLantern", "torso_british.png", "head_brodie_deadpan.png",
                                      (tx - 0.72, ty + 0.55, mud_height(tx - 0.72, ty + 0.55)), 0.92, warm_rim=0.24)
    make_3d_oil_lantern(c_lantern["arm_R"], (-0.28, -0.05, -0.12), brass_mat)
    saw_3d = make_3d_frame_saw((tx, ty - 0.42, tz + 1.12), pine_wood, steel_mat)
    # V3 NEW: Soldier holding REAL 3D PAINTBRUSH painting every crack on the fake bark (20s / f600..638!)
    c_paint = build_articulated_rig("BarkPainter", "torso_british.png", "head_brodie_smug.png",
                                    (tx + 0.96, ty - 0.22, mud_height(tx + 0.96, ty - 0.22)), 1.04, warm_rim=0.20,
                                    rest_arm_l=-0.10, rest_arm_r=-1.85)
    make_3d_paintbrush(c_paint["arm_L"], (-0.32, -0.04, 0.0), pine_wood, steel_mat)
    # 7. Scene 9a OUTSIDE-TRENCH 3-GERMAN CLOSE-UP (BX2 = OX - 13.0) with REAL 3D BINOCULARS gripped by BOTH raised arms! (24s!)
    BX2 = OX - 13.0
    c_s9_1 = build_articulated_rig("S9Germ1", "torso_german.png", "head_german_shock.png", (BX2 - 0.96, 0.92, 0.16), 1.12)
    c_s9_2 = build_articulated_rig("S9Germ2", "torso_german.png", "head_german_focus.png", (BX2 + 0.0, 0.92, 0.12), 1.12,
                                   arm_l_img="arm_reach_up.png", arm_r_img="arm_reach_up.png")
    # BOTH arms symmetrically raised up gripping the left & right barrels of the REAL 3D binoculars!
    c_s9_2["arm_L"].rotation_euler = Euler((0, 0.58, 0), 'XYZ')
    c_s9_2["arm_R"].rotation_euler = Euler((0, 0.58, math.pi), 'XYZ')
    bino3d = make_3d_front_binoculars(c_s9_2["head"], (0.0, -0.06, -0.02), brass_mat, steel_mat)
    bino3d.scale = (0.68, 0.68, 0.68)
    c_s9_3 = build_articulated_rig("S9Germ3", "torso_german.png", "head_german_shock.png", (BX2 + 0.96, 0.92, 0.10), 1.12)
    c_peri1 = build_articulated_rig("PeriGerm1", "torso_german.png", "head_german_deadpan.png", (OX + 1.98, 1.55, 0.56), 1.0)
    c_peri2 = build_articulated_rig("PeriGerm2", "torso_german.png", "head_german_deadpan.png", (OX + 3.08, 1.55, 0.56), 1.0)
    make_3d_coffee_mug(c_peri1["hip"], (-0.06, -0.22, 0.44))
    # 8. Scene 10 & 12 Underground Bunker General + 2 Visor-Cap Officers + Guard (r09!)
    c_gen = build_articulated_rig("BunkerGen", "torso_general.png", "head_general_stern.png", (0.0, BY + 2.35, 0.0), 1.02, warm_rim=0.06)
    c_off1 = build_articulated_rig("BunkerOff1", "torso_german.png", "head_visor_nervous.png", (-1.35, BY + 2.15, 0.0), 0.96, warm_rim=0.06)
    c_off2 = build_articulated_rig("BunkerOff2", "torso_german.png", "head_visor_nervous.png", (1.35, BY + 2.15, 0.0), 0.96, warm_rim=0.06)
    c_guard = build_articulated_rig("BunkerGuard", "torso_german.png", "head_german_deadpan.png", (2.65, BY + 2.35, 0.0), 0.94, warm_rim=0.06)
    # 9. Scene 11 Red Toilet Plunger BONK Gag + Queue of 5 British Soldiers (r10b!)
    c_pl_brit = build_articulated_rig("PlungerBrit", "torso_british.png", "head_brodie_smug.png",
                                      (OX + 5.75, 1.25, 0.35), 1.04, arm_r_img="arm_reach_up.png")
    make_3d_plunger(c_pl_brit["arm_R"], (-0.25, -0.05, 0.25), pine_wood)
    c_pl_queue = [
        build_articulated_rig(f"BritQueue_{i}", "torso_british_green.png", "head_brodie_deadpan.png",
                              (OX + 6.45 + i * 0.55, 1.35 + i * 0.15, 0.32), 0.98)
        for i in range(4)
    ]
    c_pl_germ = build_articulated_rig("PlungerGerm", "torso_german.png", "head_german_nervous.png", (OX + 4.45, 2.25, 1.08), 1.04)
    c_pl_ko = build_articulated_rig("PlungerGermKO", "torso_german.png", "head_german_ko.png", (OX + 4.45, 2.25, 1.08), 1.04)
    # 10. Scene 12b-13 German Patrol Checking Mud (front guy lifts leg checking for footprints — r11!)
    c_pat1 = build_articulated_rig("Patrol1", "torso_german.png", "head_german_shock.png", (0.35, 0.0, mud_height(0.35, 0.0)), 1.0, bent_left=True)
    c_pat2 = build_articulated_rig("Patrol2", "torso_german.png", "head_german_deadpan.png", (1.22, 0.15, mud_height(1.22, 0.15)), 1.0)
    # 11. Scene 13a White-Hooded Sniper with 3D Bandage-Wrapped Scoped Rifle (r12!)
    c_sniper = build_articulated_rig("SniperV2", "torso_sniper.png", "head_sniper_glow.png", (SX, 0.15, 0.0), 1.18)
    make_3d_sniper_rifle(c_sniper["hip"], (0.35, -0.18, 0.32), dark_wood, brass_mat, steel_mat)
    # 12. Scene 14c Underground Tunnel Walker carrying 3D Lantern (r15!)
    c_tun_walk = build_articulated_rig("TunnelWalker", "torso_british.png", "head_brodie_smug.png",
                                       (tx + 4.2, ty - 0.45, tz - 2.08), 0.80, warm_rim=0.14)
    make_3d_oil_lantern(c_tun_walk["arm_R"], (-0.28, -0.05, -0.10), brass_mat)
    # 13. Scene 15 Bareheaded Sweating Scout Seated ON Leather Seat Inside Hollow Steel Tree (r16!)
    c_in_sw = build_articulated_rig("InsideSweat", "torso_british.png", "head_bare_sweat.png",
                                    (tx + 0.16, ty - 0.10, tz + 1.98), 0.90, bent_left=True, bent_right=True,
                                    arm_l_img="arm_curved_bino.png", arm_r_img="arm_curved_bino.png",
                                    rest_arm_l=0.12, rest_arm_r=0.12)
    c_in_sm = build_articulated_rig("InsideSmug", "torso_british.png", "head_bare_smug.png",
                                    (tx + 0.16, ty - 0.10, tz + 1.98), 0.90, bent_left=True, bent_right=True,
                                    arm_l_img="arm_curved_bino.png", arm_r_img="arm_curved_bino.png",
                                    rest_arm_l=0.12, rest_arm_r=0.12)
    # 14. Scene 16a: 2 German Soldiers CARRYING 3D WOODEN LADDER with raised gripping arms (63s!) + 4 Leaning Cannon-Haulers (64s!)
    c_lad1 = build_articulated_rig("LadderCar1", "torso_german.png", "head_german_deadpan.png", (CX - 7.8, 1.65, 0.0), 1.04,
                                   rest_arm_l=-0.25, rest_arm_r=-2.85)
    c_lad2 = build_articulated_rig("LadderCar2", "torso_german.png", "head_german_deadpan.png", (CX - 5.8, 1.65, 0.0), 1.04,
                                   rest_arm_l=-0.25, rest_arm_r=-2.85)
    c_haulers = [
        build_articulated_rig(f"Hauler_{i}", "torso_german.png", "head_german_deadpan.png",
                              (CX - 2.2 + i * 1.1, 1.2 + (i % 2) * 1.1, 0.0), 1.04)
        for i in range(4)
    ]
    # 15. Scene 16b FURIOUS PICKELHAUBE GENERAL + 4 ANIMATED PUFFING STEAM CLOUDS BESIDE EARS (r17c!)
    c_gen_fin = build_articulated_rig("FinaleGeneral", "torso_general.png", "head_general_furious.png",
                                      (-1.1, -7.8, mud_height(-1.1, -7.8)), 1.12,
                                      arm_l_img="arm_reach_up.png", arm_r_img="arm_hip.png")
    steam_puffs = []
    for side in (-1, 1):
        for k in range(2):
            sp = make_part_plane(f"EarSteam_{side}_{k}", "steam_puff.png", c_gen_fin["head"],
                                 (side * (0.38 + k * 0.14), -0.02, 0.06 + k * 0.18), 0.28, 0.28, warm_rim=0.0)
            steam_puffs.append((sp, side, k))

    # ==================== ANIMATE EVERY ACTION BEAT WITH REAL CONTACT PHYSICS ====================

    # --- SCENE 1 (f0..44): REAL AXE SMASHING INTO TREE BARK + V-NOTCH CUT + CHIPS + TREE LAUNCH! ---
    key_vis(c_chop["root"], [(0, 46)])
    key_vis(objs["real_top_intact"], [(0, 11), (492, 520)])
    key_vis(objs["real_top_notched"], [(12, 46), (521, 565)])
    key_vis(objs["stump"], [(0, 96), (492, 600)])

    # Wide bracing stance for axe chop!
    c_chop["leg_L"].rotation_euler = Euler((0, 0.34, 0), 'XYZ')
    c_chop["leg_R"].rotation_euler = Euler((0, -0.36, 0), 'XYZ')
    c_chop["leg_L"].keyframe_insert("rotation_euler", frame=0)
    c_chop["leg_R"].keyframe_insert("rotation_euler", frame=0)

    # Full-body 2-strike chop cycle: +Y raises axe HIGH behind head; -0.14 slams steel blade DEAD-CENTER INTO V-NOTCH at z=0.96!
    chop_keys = [
        (0,   0.18,  1.22,  0.95),  # High wind-up!
        (8,   0.22,  1.32,  1.02),  # Peak anticipation
        (12, -0.22, -0.14, -0.14),  # STRIKE 1 IMPACT SMACK INTO V-NOTCH CUT AT z=0.96!!
        (15, -0.18, -0.12, -0.12),  # Hold impact embed
        (21,  0.22,  1.25,  0.96),  # Wind-up 2
        (25, -0.24, -0.15, -0.15),  # STRIKE 2 SEVERING BLOW!!
        (30, -0.12,  0.14,  0.10),  # Follow-through
        (44, -0.02,  0.40,  0.28),
    ]
    for f, h_r, aR, aL in chop_keys:
        c_chop["hip"].rotation_euler = Euler((0, h_r, 0), 'XYZ')
        c_chop["arm_R"].rotation_euler = Euler((0, aR, 0), 'XYZ')
        c_chop["arm_L"].rotation_euler = Euler((0, aL, 0), 'XYZ')
        c_chop["hip"].keyframe_insert("rotation_euler", frame=f)
        c_chop["arm_R"].keyframe_insert("rotation_euler", frame=f)
        c_chop["arm_L"].keyframe_insert("rotation_euler", frame=f)

    # Upper notched trunk shudders on Strike 1 (f12..15) then LAUNCHES SPINNING UPWARD on Strike 2 (f26..45)!
    rtn = objs["real_top_notched"]
    for f, lx, ly, lz, ry in [
        (12, tx, ty, tz, 0.0),
        (13, tx - 0.08, ty, tz, -0.04),
        (15, tx, ty, tz, 0.0),
        (25, tx, ty, tz, 0.0),
        (27, tx - 0.12, ty + 0.05, tz + 0.25, -0.08),
        (45, tx - 0.65, ty + 0.55, tz + 7.6, -1.65),
    ]:
        rtn.location = (lx, ly, lz)
        rtn.rotation_euler = Euler((0.0, ry, 0.0), 'XYZ')
        rtn.keyframe_insert("location", frame=f)
        rtn.keyframe_insert("rotation_euler", frame=f)
    # Night swap trunk launch (f542..564)
    rtn.location = (tx, ty, tz)
    rtn.rotation_euler = Euler((0, 0, 0), 'XYZ')
    rtn.keyframe_insert("location", frame=521)
    rtn.keyframe_insert("rotation_euler", frame=521)
    rtn.keyframe_insert("location", frame=542)
    rtn.keyframe_insert("rotation_euler", frame=542)
    rtn.location = (tx - 0.45, ty + 0.45, tz + 6.9)
    rtn.rotation_euler = Euler((0.3, -1.3, 0.5), 'XYZ')
    rtn.keyframe_insert("location", frame=564)
    rtn.keyframe_insert("rotation_euler", frame=564)

    # 32 Wood Splinters & Sparks exploding right out of the axe blade V-notch (f12..44 & Sniper 20 rounds f1315..1390)!
    rng_b = random.Random(101)
    for idx, ch in enumerate(objs["chips"]):
        key_vis(ch, [(12, 46), (1315, 1392)])
        vx = rng_b.uniform(-0.8, 2.6)
        vy = rng_b.uniform(-1.0, 1.0)
        vz = rng_b.uniform(0.6, 3.4)
        st1 = 12 if idx < 16 else 25
        ch.location = (tx + 0.42, ty - 0.12, tz + 0.96)
        ch.keyframe_insert("location", frame=st1)
        ch.location = (tx + 0.42 + vx, ty - 0.12 + vy, max(0.06, tz + 0.96 + vz - 1.35))
        ch.rotation_euler = Euler((vx * 2.5, vy * 3.0, vz * 2.2), 'XYZ')
        ch.keyframe_insert("location", frame=st1 + 20)
        ch.keyframe_insert("rotation_euler", frame=st1 + 20)
        # Sniper 20 rounds burst!
        st2 = 1315 + (idx % 12) * 4
        ch.location = (tx + 0.30, ty - 0.38, tz + 1.1 + (idx % 5) * 0.58)
        ch.keyframe_insert("location", frame=st2)
        ch.location = (tx + 0.30 + vx * 1.15, ty - 0.38 + vy, max(0.06, tz + 1.4 + vz - 1.6))
        ch.keyframe_insert("location", frame=st2 + 22)

    # --- SCENE 2-3 (f45..124): GIANT ZEPPELIN LOWERING FAKE TREE + AXE PLANTED IN MUD + SMUG SCOUT ---
    key_vis(objs["giant_blimp"], [(45, 96)])
    key_vis(objs["axe_planted"], [(78, 125)])
    key_vis(objs["painted_crack"], [(600, 645)])
    key_vis(objs["bullet_hole_steel"], [(1440, 1498)])
    key_vis(objs["bonk_puff"], [(1004, 1034)])
    key_vis(objs["sniper_shockwave"], [(1256, 1272)])
    key_vis(objs["camp_ladder"], [(1865, 1942)])
    key_vis(objs["base_hoop"], [(78, 125)])
    key_vis(objs["dust_puff"], [(78, 95)])
    objs["dust_puff"].scale = (0.3, 0.3, 0.2)
    objs["dust_puff"].keyframe_insert("scale", frame=78)
    objs["dust_puff"].scale = (2.2, 1.7, 0.85)
    objs["dust_puff"].keyframe_insert("scale", frame=90)
    key_vis(c_smug["root"], [(46, 125)])
    anim_idle_bob(c_smug, (1.02, 0.85, sol_z), 46, 124, 0.03, 0.03, 14)

    # 4 Explodable Bark Panels + Crown + Steel Core + Interior Chamber + Tunnel + Finale Props visibility!
    key_vis(objs["bark_crown"], [(45, 491), (564, 1999)])
    key_vis(objs["steel_core"], [(1450, 1709)])
    key_vis(objs["interior_chamber"], [(1708, 1868)])
    key_vis(objs["fallen_log"], [(638, 675)])
    key_vis(objs["patrol_bags"], [(1115, 1455)])
    key_vis(objs["cutaway_fg_bags"], [(1490, 1585)])
    key_vis(objs["night_duckboard"], [(490, 645)])
    key_vis(objs["tunnel"], [(1575, 1715)])
    key_vis(objs["finale_bags"], [(1942, 1999)])
    key_vis(objs["finale_glint"], [(1942, 1999)])

    panel_dirs = [(1.0, 0.8), (-1.0, 0.8), (-1.1, -0.7), (1.1, -0.7)]
    for k, p in enumerate(objs["bark_panels"]):
        # Hide ALL 4 bark panels during Interior Seat Shot (f1708..1866) so clean brushed steel interior wall shows!
        key_vis(p, [(45, 491), (564, 1707), (1867, 1999)])
        p.location = (tx, ty, tz + 5.2)
        p.keyframe_insert("location", frame=45)
        p.location = (tx, ty, tz)
        p.keyframe_insert("location", frame=82)
        p.keyframe_insert("location", frame=563)
        p.location = (tx, ty, tz + 4.4)
        p.keyframe_insert("location", frame=564)
        p.location = (tx, ty, tz)
        p.keyframe_insert("location", frame=600)
        p.keyframe_insert("location", frame=1495)
        dx, dy = panel_dirs[k]
        p.location = (tx + dx * 0.98, ty + dy * 0.65, tz)
        p.keyframe_insert("location", frame=1555)
        p.keyframe_insert("location", frame=1600)
        p.location = (tx, ty, tz)
        p.keyframe_insert("location", frame=1635)

    cr = objs["bark_crown"]
    cr.location = (tx, ty, tz + 5.2)
    cr.keyframe_insert("location", frame=45)
    cr.location = (tx, ty, tz)
    cr.keyframe_insert("location", frame=82)
    cr.keyframe_insert("location", frame=1495)
    cr.location = (tx, ty, tz + 1.25)
    cr.keyframe_insert("location", frame=1555)
    cr.keyframe_insert("location", frame=1600)
    cr.location = (tx, ty, tz)
    cr.keyframe_insert("location", frame=1635)

    # --- SCENE 5 (f178..284): GERMAN TRENCH SCOUTS ON STACKED OLIVE AMMO CRATES (06s-07s!) ---
    key_vis(c_g1["root"], [(178, 284)])
    key_vis(c_g2["root"], [(178, 284)])
    anim_idle_bob(c_g1, (OX - 1.2, 1.35, 0.86), 178, 284, 0.03, 0.03, 16)
    anim_idle_bob(c_g2, (OX + 0.1, 1.35, 0.86), 178, 284, 0.03, 0.04, 14)

    # --- SCENE 6 (f285..374): BRITISH DECOY DUMMY RAISED & SHATTERED BY BRASS BULLET ---
    key_vis(c_dec1["root"], [(285, 346)])
    key_vis(c_dec2["root"], [(285, 346)])
    key_vis(c_dec1_shk["root"], [(347, 374)])
    key_vis(c_dec2_shk["root"], [(347, 374)])
    key_vis(objs["dummy_stick"], [(285, 347)])
    key_vis(objs["dummy_bullet"], [(338, 350)])
    objs["dummy_stick"].location = (OX - 4.05, 1.48, 1.35)
    objs["dummy_stick"].keyframe_insert("location", frame=288)
    objs["dummy_stick"].location = (OX - 4.05, 1.48, 2.48)
    objs["dummy_stick"].keyframe_insert("location", frame=335)
    objs["dummy_bullet"].location = (OX - 10.5, 1.42, 2.52)
    objs["dummy_bullet"].keyframe_insert("location", frame=338)
    objs["dummy_bullet"].location = (OX - 3.8, 1.42, 2.52)
    objs["dummy_bullet"].keyframe_insert("location", frame=346)
    for crig, bx in [(c_dec1_shk, OX - 5.3), (c_dec2_shk, OX - 4.25)]:
        crig["root"].location = (bx, 1.35, 0.28)
        crig["root"].keyframe_insert("location", frame=347)
        crig["root"].location = (bx, 1.35, -0.35)
        crig["root"].keyframe_insert("location", frame=356)

    # --- SCENE 7 (f375..491): NIGHT ARTILLERY + LEADER SITTING ON CRATE DEADPAN (15s) -> BEAMING HAPPY SMILE (16s!) ---
    key_vis(c_art1["root"], [(375, 491)])
    key_vis(c_art2_dead["root"], [(375, 464)])
    key_vis(c_art2_hap["root"], [(465, 491)])
    key_vis(objs["cannon_smoke"], [(388, 491)])
    anim_idle_bob(c_art1, (BX - 1.15, 0.45, 0.0), 375, 491, 0.04, 0.05, 10)
    anim_idle_bob(c_art2_dead, (BX + 1.55, 0.42, 0.46), 375, 464, 0.025, 0.03, 14)
    anim_idle_bob(c_art2_hap, (BX + 1.55, 0.42, 0.46), 465, 491, 0.035, 0.04, 10)
    for idx, (c_root, c_fl) in enumerate(objs["cannons"]):
        f_list = [390 + idx * 18, 435 + idx * 14, 472]
        key_vis(c_fl, [(ff, ff + 4) for ff in f_list])
        by0 = c_root.location.y
        for ff in f_list:
            c_root.location.y = by0
            c_root.keyframe_insert("location", frame=ff - 1)
            c_root.location.y = by0 - 0.36
            c_root.keyframe_insert("location", frame=ff + 2)
            c_root.location.y = by0
            c_root.keyframe_insert("location", frame=ff + 10)

    # --- SCENE 8 (f492..699): NIGHT TWO-MAN BOW SAW (17-19s) + REAL 3D PAINTBRUSH PAINTING CRACK (20s!) ---
    key_vis(c_saw_L["root"], [(492, 599)])
    key_vis(c_saw_R["root"], [(492, 599)])
    key_vis(c_lantern["root"], [(492, 599)])
    key_vis(saw_3d, [(492, 545)])
    key_vis(c_paint["root"], [(600, 638)])
    for f in range(492, 546, 5):
        sw = 0.24 if ((f - 492) // 5) % 2 == 0 else -0.24
        saw_3d.location = (tx + sw, ty - 0.42, tz + 1.08)
        saw_3d.keyframe_insert("location", frame=f)
        c_saw_L["hip"].rotation_euler = Euler((0, sw * 0.7, 0), 'XYZ')
        c_saw_R["hip"].rotation_euler = Euler((0, sw * 0.7, 0), 'XYZ')
        c_saw_L["hip"].keyframe_insert("rotation_euler", frame=f)
        c_saw_R["hip"].keyframe_insert("rotation_euler", frame=f)
    anim_idle_bob(c_lantern, (tx - 0.72, ty + 0.55, mud_height(tx - 0.72, ty + 0.55)), 492, 599, 0.03, 0.03, 14)
    # Painting jagged crack up & down with REAL 3D Paintbrush (20s / f600..638!)
    for f in range(600, 639, 4):
        ang = -0.22 + 0.36 * math.sin((f - 600) * 0.45)
        c_paint["arm_L"].rotation_euler = Euler((0, ang, 0), 'XYZ')
        c_paint["arm_L"].keyframe_insert("rotation_euler", frame=f)

    # --- SCENE 9 (f700..819): OUTSIDE-TRENCH 3 GERMANS WITH REAL 3D BINOCULARS (24s) + PERISCOPE & MUG (25s) + MIRROR MACRO (26s)! ---
    key_vis(c_s9_1["root"], [(700, 748)])
    key_vis(c_s9_2["root"], [(700, 748)])
    key_vis(c_s9_3["root"], [(700, 748)])
    key_vis(c_peri1["root"], [(749, 819)])
    key_vis(c_peri2["root"], [(749, 819)])
    anim_idle_bob(c_s9_2, (BX2 + 0.0, 0.92, 0.12), 700, 748, 0.025, 0.03, 14)
    anim_idle_bob(c_peri1, (OX + 1.98, 1.55, 0.56), 749, 819, 0.02, 0.02, 16)

    # --- SCENE 10 & 12a (f820..954, 1035..1114): UNDERGROUND BUNKER GENERAL + VISOR OFFICERS ---
    for r in (c_gen, c_off1, c_off2, c_guard):
        key_vis(r["root"], [(820, 954), (1035, 1114)])
    anim_idle_bob(c_gen, (0.0, BY + 2.35, 0.0), 820, 954, 0.04, 0.05, 10)
    anim_idle_bob(c_gen, (0.0, BY + 2.35, 0.0), 1035, 1114, 0.06, 0.07, 8)

    # --- SCENE 11 (f955..1034): RED TOILET PLUNGER BONK GAG + QUEUE OF 5 BRITISH SOLDIERS! ---
    key_vis(c_pl_brit["root"], [(955, 1034)])
    for cq in c_pl_queue:
        key_vis(cq["root"], [(955, 1034)])
    key_vis(c_pl_germ["root"], [(955, 1003)])
    key_vis(c_pl_ko["root"], [(1004, 1034)])
    # German nervously peeks up -> British soldier swings RED PLUNGER overhead (+0.2) and WHACKS LEFT (-1.15) onto Stahlhelm!
    for f, gz in [(955, 0.55), (985, 1.15), (1003, 1.18)]:
        c_pl_germ["root"].location = (OX + 4.45, 2.25, gz)
        c_pl_germ["root"].keyframe_insert("location", frame=f)
    for f, ar, hr in [(960, 0.15, 0.05), (994, 0.45, 0.14), (1003, -0.92, -0.22), (1016, -0.72, -0.14)]:
        c_pl_brit["arm_R"].rotation_euler = Euler((0, ar, 0), 'XYZ')
        c_pl_brit["hip"].rotation_euler = Euler((0, hr, 0), 'XYZ')
        c_pl_brit["arm_R"].keyframe_insert("rotation_euler", frame=f)
        c_pl_brit["hip"].keyframe_insert("rotation_euler", frame=f)
    c_pl_ko["root"].location = (OX + 4.45, 2.25, 1.15)
    c_pl_ko["root"].keyframe_insert("location", frame=1004)
    c_pl_ko["root"].location = (OX + 4.45, 2.25, 0.35)
    c_pl_ko["root"].keyframe_insert("location", frame=1018)

    # --- SCENE 12b-13c: GERMAN PATROL CHECKING FOR FOOTPRINTS + SNIPER + BULLET-TIME! ---
    key_vis(c_pat1["root"], [(1115, 1455)])
    key_vis(c_pat2["root"], [(1115, 1455)])
    # Patrol1 lifts his bent leg up inspecting the mud for footprints (r11!), then both duck during 20 rounds!
    for f, lr in [(1115, 0.0), (1145, 0.72), (1178, 0.62), (1312, 0.0)]:
        c_pat1["leg_L"].rotation_euler = Euler((0, lr, 0), 'XYZ')
        c_pat1["leg_L"].keyframe_insert("rotation_euler", frame=f)
    for prig, px, py in [(c_pat1, 0.35, 0.0), (c_pat2, 1.22, 0.15)]:
        pz0 = mud_height(px, py)
        for f, dz in [(1115, 0.0), (1312, 0.0), (1322, -0.55), (1378, -0.55), (1395, 0.0)]:
            prig["root"].location = (px, py, pz0 + dz)
            prig["root"].keyframe_insert("location", frame=f)

    # White-hooded Sniper firing + spinning brass casings ejecting upward (40s-41s -> hides cleanly at 42s shockwave!)
    key_vis(c_sniper["root"], [(1185, 1255)])
    for k, sh in enumerate(objs["eject_shells"]):
        sf = 1200 + k * 7
        key_vis(sh, [(sf, sf + 12)])
        sh.location = (SX + 0.15, -0.15, 1.15)
        sh.keyframe_insert("location", frame=sf)
        sh.location = (SX - 0.55 - k * 0.04, -0.20, 1.85)
        sh.rotation_euler = Euler((4.0, 2.5, 5.0), 'XYZ')
        sh.keyframe_insert("location", frame=sf + 11)
        sh.keyframe_insert("rotation_euler", frame=sf + 11)

    # Metallic Bullet-Time Round launching straight through Sonic Shockwave Rings (42s!) then racing across mud (43s!)
    br = objs["bullet_round"]
    br.scale = (1.12, 1.12, 1.12)
    blt_l = bpy.data.lights.new("BulletRimLight", type='POINT')
    blt_l.color = (1.0, 0.88, 0.55)
    blt_l.energy = 1100.0
    blt_lo = bpy.data.objects.new("BulletRimLight", blt_l)
    bpy.context.collection.objects.link(blt_lo)
    blt_lo.parent = br
    blt_lo.location = (0.1, -0.9, 0.55)
    key_vis(br, [(1256, 1314)])
    for f, bx, rx in [(1256, SX + 1.55, 0.0), (1267, SX + 2.2, 2.0), (1291, SX + 9.35, 8.0), (1314, SX + 16.5, 14.0)]:
        br.location = (bx, 2.2, 1.35)
        br.rotation_euler = Euler((rx, 0, 0), 'XYZ')
        br.keyframe_insert("location", frame=f)
        br.keyframe_insert("rotation_euler", frame=f)

    # --- SCENE 14c-15: TUNNEL WALKER (REAL STRIDING LEGS!) & SEATED INTERIOR SCOUT ---
    key_vis(c_tun_walk["root"], [(1580, 1710)])
    anim_walk_stride(c_tun_walk, (tx + 4.4, ty - 0.45, tz - 2.08), (tx + 0.45, ty - 0.45, tz - 2.08),
                     1585, 1705, stride_rad=0.28, lean_rad=0.08, step_f=8)

    key_vis(c_in_sw["root"], [(1710, 1795)])
    key_vis(c_in_sm["root"], [(1795, 1866)])
    anim_idle_bob(c_in_sw, (tx + 0.16, ty - 0.10, tz + 1.98), 1710, 1794, 0.02, 0.02, 12)
    anim_idle_bob(c_in_sm, (tx + 0.16, ty - 0.10, tz + 1.98), 1795, 1865, 0.02, 0.025, 14)

    # --- SCENE 16a (f1865..1942): 2 SOLDIERS CARRYING 3D WOODEN LADDER (63s) -> 4 HAULERS PULLING CANNON WITH ROPES (64s!) ---
    key_vis(c_lad1["root"], [(1865, 1942)])
    key_vis(c_lad2["root"], [(1865, 1942)])
    objs["camp_ladder"].location = (CX - 6.8, 1.55, 1.08)
    objs["camp_ladder"].keyframe_insert("location", frame=1865)
    objs["camp_ladder"].location = (CX - 9.8, 1.55, 1.08)
    objs["camp_ladder"].keyframe_insert("location", frame=1942)
    anim_walk_stride(c_lad1, (CX - 7.8, 1.65, 0.0), (CX - 10.8, 1.65, 0.0), 1865, 1942, stride_rad=0.28, lean_rad=-0.10, step_f=7)
    anim_walk_stride(c_lad2, (CX - 5.8, 1.65, 0.0), (CX - 8.8, 1.65, 0.0), 1865, 1942, stride_rad=0.28, lean_rad=-0.10, step_f=7)

    objs["haul_cannon"].location = (CX + 2.2, 1.8, 0.0)
    objs["haul_cannon"].keyframe_insert("location", frame=1865)
    objs["haul_cannon"].location = (CX - 1.4, 1.8, 0.0)
    objs["haul_cannon"].keyframe_insert("location", frame=1942)
    for i, ch in enumerate(c_haulers):
        key_vis(ch["root"], [(1865, 1942)])
        x0 = CX - 2.4 + i * 0.95
        y0 = 1.15 + (i % 2) * 1.15
        anim_walk_stride(ch, (x0, y0, 0.0), (x0 - 3.6, y0, 0.0), 1865, 1942, stride_rad=0.26, lean_rad=-0.22, step_f=7)

    # --- SCENE 16b (f1943..1999): FURIOUS GENERAL WAVING FIST + PUFFING EAR STEAM + TREE PEEPHOLE GLINT! ---
    key_vis(c_gen_fin["root"], [(1943, 1999)])
    anim_idle_bob(c_gen_fin, (-1.1, -7.8, mud_height(-1.1, -7.8)), 1943, 1999, 0.09, 0.07, 6)
    # Fist waving angrily + 4 steam clouds puffing out rhythmically + glowing tree peephole star pulsing!
    for f in range(1943, 2000, 4):
        ph = (f - 1943) / 8.0 * math.tau
        c_gen_fin["arm_L"].rotation_euler = Euler((0, math.sin(ph) * 0.35, 0), 'XYZ')
        c_gen_fin["arm_L"].keyframe_insert("rotation_euler", frame=f)
        gsc = 0.85 + 0.55 * abs(math.sin(ph * 0.7))
        objs["finale_glint"].scale = (gsc, gsc, gsc)
        objs["finale_glint"].keyframe_insert("scale", frame=f)
        for sp, side, k in steam_puffs:
            sc = 0.78 + 0.36 * abs(math.sin(ph + k * 1.1))
            sp.scale = (0.28 * sc, 0.28 * sc, 1.0)
            sp.keyframe_insert("scale", frame=f)

    # ==================== 16-SCENE CONTINUOUS CAMERA CHOREOGRAPHY + IMPACT KICKS ====================
    tgt = bpy.data.objects.new("CamTargetV2", None)
    bpy.context.collection.objects.link(tgt)
    tr = cam.constraints.new('TRACK_TO')
    tr.target = tgt
    tr.track_axis = 'TRACK_NEGATIVE_Z'
    tr.up_axis = 'UP_Y'

    def shot(f0, f1, loc0, loc1, tgt0, tgt1, lens0=24.0, lens1=26.0):
        cam.location = loc0
        cam.keyframe_insert("location", frame=f0)
        cam.location = loc1
        cam.keyframe_insert("location", frame=f1)
        tgt.location = tgt0
        tgt.keyframe_insert("location", frame=f0)
        tgt.location = tgt1
        tgt.keyframe_insert("location", frame=f1)
        cam_data.lens = lens0
        cam_data.keyframe_insert("lens", frame=f0)
        cam_data.lens = lens1
        cam_data.keyframe_insert("lens", frame=f1)

    # Scene 1 (0..44): Worm's-eye Chop Shot + 2 Impact Camera Kicks on f12 & f25!
    shot(0, 44, (0.12, -4.15, 0.86), (0.06, -3.65, 0.92), (0.05, 3.2, 2.35), (0.05, 3.2, 2.15), 22.0, 23.5)
    for hit_f in (12, 25):
        for k, dz in enumerate([0.10, -0.08, 0.05, -0.03, 0.0]):
            cam.location = (0.10, -3.95, 0.88 + dz)
            cam.keyframe_insert("location", frame=hit_f + k)
    # Scene 2 (45..95): Pull back & tilt up to Giant Ribbed Zeppelin lowering Fake Tree -> follow landing!
    shot(45, 95, (0.0, -7.8, 1.25), (0.0, -6.2, 1.10), (-0.4, 1.0, 6.4), (-0.4, 1.0, 2.2), 21.0, 23.0)
    # Scene 3 (96..117): Smug Brodie beside fake tree
    shot(96, 117, (0.15, -3.9, 0.95), (0.28, -3.2, 1.02), (0.05, 1.0, 1.85), (0.20, 1.0, 1.75), 24.0, 26.5)
    # Scene 4 (118..177): Elevated wide fly-over across No Man's Land between two trenches (r03!)
    shot(118, 177, (-0.85, -13.2, 6.0), (-0.85, -9.5, 4.3), (-0.85, 6.5, 1.4), (-0.85, 5.2, 1.7), 27.0, 29.0)
    # Scene 5 (178..284): German trench glide past sandbags & ladder to dead tree (r04!)
    shot(178, 284, (OX - 1.5, -2.8, 1.65), (OX + 1.4, -2.5, 1.85), (OX - 0.5, 1.8, 1.55), (OX + 1.8, 6.5, 2.05), 28.0, 30.0)
    # Scene 6 (285..374): British wattle trench + grinning soldier raising wooden dummy head -> SHATTER! (r05!)
    shot(285, 374, (OX - 4.75, -2.7, 1.65), (OX - 4.55, -2.25, 1.78), (OX - 4.65, 1.35, 1.68), (OX - 4.55, 1.35, 1.88), 28.0, 31.0)
    # Scene 7 (375..491): Moonlit night artillery firing -> glide cleanly centered on smiling crate commander (15s-16s!)
    shot(375, 445, (BX - 2.4, -3.1, 1.35), (BX + 0.8, -2.7, 1.40), (BX - 1.2, 1.6, 1.15), (BX + 1.0, 1.0, 1.25), 24.0, 26.0)
    shot(446, 491, (BX + 1.1, -2.6, 1.42), (BX + 1.55, -2.25, 1.45), (BX + 1.45, 0.55, 1.28), (BX + 1.55, 0.55, 1.32), 26.0, 29.0)
    # Scene 8a (492..599): Moonlit Night Two-Man Frame Bow Saw Crew + Lantern + Full Moon! (17s-19s)
    shot(492, 599, (-0.75, -4.7, 1.15), (-0.85, -3.85, 1.30), (-0.85, 0.85, 2.05), (-0.85, 0.85, 2.35), 22.0, 25.0)
    # Scene 8b (600..638): Close-up on soldier PAINTING CRACK ON BARK with REAL 3D PAINTBRUSH! (20s!)
    shot(600, 638, (tx + 0.72, -2.45, 1.38), (tx + 0.62, -2.05, 1.42), (tx + 0.55, 0.65, 1.38), (tx + 0.50, 0.65, 1.42), 26.0, 30.0)
    # Scene 8c (639..699): Fallen real log -> Match-cut sunrise bark crack!
    shot(639, 669, (2.2, 0.2, 2.1), (1.9, 1.8, 1.3), (1.8, 3.2, 0.45), (1.8, 3.2, 0.45), 32.0, 42.0)
    shot(670, 699, (-0.55, -1.35, 2.2), (-0.70, -0.75, 2.25), (-0.88, 0.85, 2.2), (-0.88, 0.85, 2.25), 36.0, 44.0)
    # Scene 9a (700..748): OUTSIDE-TRENCH CLOSE-UP ON ALL 3 GERMAN SOLDIERS + REAL 3D BINOCULARS! (24s / r08!)
    shot(700, 748, (BX2, -3.25, 1.58), (BX2, -2.85, 1.60), (BX2, 0.88, 1.45), (BX2, 0.88, 1.48), 26.0, 29.0)
    # Scene 9b (749..789): Tall vertical trench periscopes + steaming coffee mug! (25s / r08b!)
    shot(749, 789, (OX + 1.65, -2.15, 1.72), (OX + 2.55, -1.55, 1.78), (OX + 2.25, 1.55, 1.68), (OX + 2.65, 1.65, 1.76), 27.0, 33.0)
    # Scene 9c (790..819): MACRO CLOSE-UP ON TOP MIRROR HOOD REFLECTING FAKE TREE + SKY! (26s!)
    shot(790, 819, (OX + 2.12, -0.15, 2.86), (OX + 2.32, 0.35, 2.86), (OX + 2.52, 1.62, 2.84), (OX + 2.52, 1.62, 2.84), 29.0, 36.0)
    # Scene 10 (820..954): EPIC 20ft STRATIFIED EARTH CUTAWAY DIVE into detailed Bunker Room (r09!)
    shot(820, 895, (0.0, BY - 8.2, 6.2), (0.0, BY - 7.0, 2.0), (0.0, BY + 1.8, 4.4), (0.0, BY + 1.8, 1.65), 28.0, 30.0)
    shot(896, 954, (0.0, BY - 6.8, 2.0), (0.0, BY - 3.6, 1.65), (0.0, BY + 1.8, 1.65), (0.0, BY + 2.2, 1.55), 30.0, 36.0)
    # Scene 11 (955..1034): RED TOILET PLUNGER BONK GAG framed clearly showing plunger + queued soldiers! (r10b!)
    shot(955, 1034, (OX + 5.20, -2.85, 2.02), (OX + 5.25, -2.25, 2.06), (OX + 5.15, 1.65, 1.92), (OX + 5.20, 1.65, 1.95), 25.0, 28.0)
    # Scene 12a (1035..1114): Bunker General zooming into miniature 3D tree on map!
    shot(1035, 1114, (0.0, BY - 3.4, 1.75), (-0.15, BY - 0.1, 2.25), (0.0, BY + 2.0, 1.45), (-0.15, BY + 1.62, 1.05), 30.0, 44.0)
    # Scene 12b (1115..1184): German patrol inspecting puddle mud (front soldier lifts foot checking for footprints! r11!)
    shot(1115, 1184, (0.40, -4.6, 1.15), (0.55, -3.5, 1.25), (0.35, 0.35, 1.05), (0.45, 0.35, 1.05), 25.0, 28.0)
    # Scene 13a (1185..1255): Bandage Sniper Nest -> extreme push-in to glowing cyan anime eye! (40s-41s)
    shot(1185, 1225, (SX - 0.3, -4.6, 1.60), (SX - 0.05, -2.0, 1.58), (SX + 0.15, 0.15, 1.45), (SX, 0.15, 1.58), 26.0, 36.0)
    shot(1226, 1255, (SX - 0.04, -1.45, 1.65), (SX - 0.02, -0.85, 1.68), (SX, 0.15, 1.66), (SX, 0.15, 1.68), 42.0, 62.0)
    # Scene 13a2 (1256..1267): BLINDING MUZZLE SHOCKWAVE BLAST + ANIME RINGS LAUNCHING BULLET! (42s!)
    shot(1256, 1267, (SX + 1.15, -0.85, 1.45), (SX + 1.95, -0.55, 1.42), (SX + 1.65, 2.2, 1.35), (SX + 2.15, 2.2, 1.35), 26.0, 32.0)
    # Scene 13b (1268..1314): METALLIC BULLET-TIME RACING DEAD-CENTER IN LOCKSTEP! (43s!)
    shot(1268, 1291, (SX + 2.2, 0.25, 1.42), (SX + 9.35, 0.28, 1.41), (SX + 2.2, 2.2, 1.35), (SX + 9.35, 2.2, 1.35), 34.0, 36.0)
    shot(1291, 1314, (SX + 9.35, 0.28, 1.41), (SX + 16.5, 0.32, 1.40), (SX + 9.35, 2.2, 1.35), (SX + 16.5, 2.2, 1.35), 36.0, 38.0)
    # Scene 13c (1315..1449): 20 rounds explode bark chips while patrol ducks & shrugs!
    shot(1315, 1449, (0.15, -4.8, 1.25), (0.35, -3.6, 1.35), (-0.15, 0.6, 1.75), (0.15, 0.6, 1.55), 24.0, 28.0)
    # Scene 14a (1450..1494): MACRO ZOOM INTO SPLINTERED BULLET HOLE SURROUNDED BY BRAIDED BARK REVEALING STEEL! (49s!)
    shot(1450, 1494, (tx + 0.05, -2.15, tz + 2.25), (tx + 0.05, -1.35, tz + 2.25), (tx + 0.05, ty - 0.56, tz + 2.25), (tx + 0.05, ty - 0.56, tz + 2.25), 32.0, 46.0)
    # Scene 14b (1495..1579): EPIC 4-PANEL BARK EXPLODED CUTAWAY + JAGGED CROWN + LADDER STEEL CORE! (50s-52s)
    shot(1495, 1579, (-0.65, -4.2, 2.15), (-0.55, -5.8, 2.25), (-0.85, 0.85, 2.45), (-0.85, 0.85, 2.45), 26.0, 23.0)
    # Scene 14c (1580..1709): STRATIFIED 3D EARTH CUTAWAY -> LADDER SHAFT -> WALKING SOLDIER IN GLOWING TUNNEL! (53s-56s)
    shot(1580, 1709, (0.2, -6.2, 1.35), (0.8, -5.6, -1.15), (0.2, 0.4, 0.45), (0.8, 0.4, -1.25), 25.0, 26.0)
    # Scene 15 (1710..1864): Pan UP split hollow steel tube -> bareheaded scout on leather seat with mounted brass binoculars! (57s-61s)
    shot(1710, 1775, (-0.80, -3.5, 1.45), (-0.80, -2.45, 3.10), (-0.80, 0.4, 1.95), (-0.80, 0.4, 3.10), 28.0, 34.0)
    shot(1776, 1864, (-0.80, -2.35, 3.10), (-1.15, -1.15, 3.22), (-0.80, 0.4, 3.10), (-1.35, 0.4, 3.22), 34.0, 56.0)
    # Scene 16a1 (1865..1905): 2 German soldiers CARRYING 3D WOODEN ASSAULT LADDER! (63s!)
    shot(1865, 1905, (CX - 6.8, -4.6, 1.55), (CX - 8.2, -4.4, 1.52), (CX - 6.8, 1.6, 1.15), (CX - 8.2, 1.6, 1.15), 25.0, 26.0)
    # Scene 16a2 (1906..1942): 4 German soldiers leaning & hauling spoked artillery cannon with taut ropes! (64s!)
    shot(1906, 1942, (CX + 0.4, -5.8, 1.65), (CX - 2.6, -5.4, 1.55), (CX - 0.2, 1.8, 1.15), (CX - 3.0, 1.8, 1.15), 24.0, 26.0)
    # Scene 16b (1943..1999): FINALE FURIOUS GENERAL + PUFFING EAR STEAM + CLEAR DISTANT GLINTING FAKE TREE! (66s!)
    shot(1943, 1999, (-1.45, -11.4, 1.62), (-1.42, -10.2, 1.68), (-1.05, -2.0, 1.82), (-1.05, -2.0, 1.88), 28.0, 34.0)

    # ==================== 4-STAGE ANIMATED LIGHTING & SKY COLOR ====================
    stint, semis = objs["sky_tint"], objs["sky_emis"]
    def light_stage(f, sun_e, sun_c, spot_e, wc, ws, sc, ss):
        sun.data.energy = sun_e
        sun.data.color = sun_c
        sun.data.keyframe_insert("energy", frame=f)
        sun.data.keyframe_insert("color", frame=f)
        spot.data.energy = spot_e
        spot.data.keyframe_insert("energy", frame=f)
        world_bg.inputs["Color"].default_value = (*wc, 1.0)
        world_bg.inputs["Strength"].default_value = ws
        world_bg.inputs["Color"].keyframe_insert("default_value", frame=f)
        world_bg.inputs["Strength"].keyframe_insert("default_value", frame=f)
        stint.inputs["B"].default_value = (*sc, 1.0)
        semis.inputs["Strength"].default_value = ss
        stint.inputs["B"].keyframe_insert("default_value", frame=f)
        semis.inputs["Strength"].keyframe_insert("default_value", frame=f)

    # Stage 1: Day Golden Afternoon (0..374)
    light_stage(0, 7.6, (1.0, 0.68, 0.22), 5400.0, (0.30, 0.44, 0.78), 0.60, (1.0, 1.0, 1.0), 1.24)
    light_stage(374, 7.6, (1.0, 0.68, 0.22), 5400.0, (0.30, 0.44, 0.78), 0.60, (1.0, 1.0, 1.0), 1.24)
    # Stage 2: Moonlit Night Artillery & Saw Swap (375..669)
    light_stage(375, 0.90, (0.44, 0.60, 1.0), 0.0, (0.05, 0.09, 0.22), 0.44, (0.16, 0.24, 0.48), 0.80)
    light_stage(669, 0.90, (0.44, 0.60, 1.0), 0.0, (0.05, 0.09, 0.22), 0.44, (0.16, 0.24, 0.48), 0.80)
    # Stage 3: Crisp Blue-Sky Sunrise & Bunker (670..1184)
    light_stage(670, 7.8, (1.0, 0.80, 0.42), 4200.0, (0.32, 0.50, 0.88), 0.64, (1.0, 1.0, 1.0), 1.30)
    light_stage(1184, 7.8, (1.0, 0.80, 0.42), 4200.0, (0.32, 0.50, 0.88), 0.64, (1.0, 1.0, 1.0), 1.30)
    # Stage 4: Warm Golden Sunset Sniper, Cutaway & Finale (1185..1999)
    light_stage(1185, 8.8, (1.0, 0.56, 0.20), 6200.0, (0.44, 0.30, 0.48), 0.66, (1.0, 0.78, 0.60), 1.20)
    light_stage(1999, 8.8, (1.0, 0.56, 0.20), 6200.0, (0.44, 0.30, 0.48), 0.66, (1.0, 0.78, 0.60), 1.20)

    # Warm Golden Lantern Point Light bathing the lower tree trunk during Night Saw Scene 8 (r07!)
    nl_d = bpy.data.lights.new("NightTreeLanternV2", type='POINT')
    nl_d.color = (1.0, 0.72, 0.26)
    nl = bpy.data.objects.new("NightTreeLanternV2", nl_d)
    bpy.context.collection.objects.link(nl)
    nl.location = (tx - 0.10, ty - 0.65, tz + 1.15)
    for f, e in [(0, 0.0), (491, 0.0), (492, 380.0), (669, 380.0), (670, 0.0)]:
        nl_d.energy = e
        nl_d.keyframe_insert("energy", frame=f)


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["--preview-16"]
    is_720 = "--full-720" in args
    is_1080 = "--full-1080" in args

    clear_scene()
    if is_1080:
        world_bg = setup_render(1080, 1920, samples=18)
    elif is_720:
        world_bg = setup_render(720, 1280, samples=16)
    else:
        world_bg = setup_render(720, 1280, samples=18)

    objs, mats = build_all_sets()

    # Main Lights
    sun_d = bpy.data.lights.new("GoldenSunKey", type='SUN')
    sun_d.energy = 7.6
    sun_d.color = (1.0, 0.68, 0.22)
    sun_d.angle = math.radians(2.2)
    sun = bpy.data.objects.new("GoldenSunKey", sun_d)
    bpy.context.collection.objects.link(sun)
    sun.rotation_euler = Euler((math.radians(66), math.radians(-10), math.radians(-80)), 'XYZ')

    spot_d = bpy.data.lights.new("GoldenBeamSpot", type='SPOT')
    spot_d.energy = 5400.0
    spot_d.color = (1.0, 0.66, 0.18)
    spot_d.spot_size = math.radians(52)
    spot_d.spot_blend = 0.55
    spot = bpy.data.objects.new("GoldenBeamSpot", spot_d)
    bpy.context.collection.objects.link(spot)
    spot.location = (-6.8, -1.8, 4.4)
    spot.rotation_euler = (Vector((0.2, 1.0, 1.6)) - spot.location).to_track_quat('-Z', 'Y').to_euler()

    fill_d = bpy.data.lights.new("SkyFill", type='SUN')
    fill_d.energy = 0.85
    fill_d.color = (0.36, 0.54, 1.0)
    fill_d.use_shadow = False
    fill = bpy.data.objects.new("SkyFill", fill_d)
    bpy.context.collection.objects.link(fill)
    fill.rotation_euler = Euler((math.radians(52), 0.0, math.radians(115)), 'XYZ')

    cd = bpy.data.cameras.new("MainExactCam")
    cd.sensor_fit = 'VERTICAL'
    cd.sensor_height = 36.0
    cd.clip_end = 280.0
    cam = bpy.data.objects.new("MainExactCam", cd)
    bpy.context.collection.objects.link(cam)
    bpy.context.scene.camera = cam

    animate_movie(objs, mats, cam, cd, sun, spot, world_bg)

    if is_720 or is_1080:
        os.makedirs(FRAMES_DIR, exist_ok=True)
        bpy.context.scene.render.filepath = os.path.join(FRAMES_DIR, "f_")
        bpy.ops.render.render(animation=True)
        print("EXACT_V2_ANIM_OK:", FRAMES_DIR)
    elif "--check-3" in args:
        os.makedirs(PREVIEW_DIR, exist_ok=True)
        for fnum, fname in [(12, "p01_axe_embed.jpg"), (725, "p07_bino_trio.jpg"), (1291, "p13_bullet_time.jpg")]:
            bpy.context.scene.frame_set(fnum)
            bpy.context.scene.render.filepath = os.path.join(PREVIEW_DIR, fname)
            bpy.ops.render.render(write_still=True)
            print("V2_CHECK3_OK:", fname)
    elif "--v3-audit" in args:
        os.makedirs(PREVIEW_DIR, exist_ok=True)
        # Render ALL 12 brand-new / upgraded V3 hero beats for side-by-side audit against real Ricks Clips!
        v3_stills = [
            (105, "v3_03s_axe_mud.jpg"),
            (205, "v3_06s_crates_trench.jpg"),
            (478, "v3_16s_crate_smile.jpg"),
            (618, "v3_20s_paintbrush.jpg"),
            (724, "v3_24s_3d_binos.jpg"),
            (805, "v3_26s_peri_mirror.jpg"),
            (928, "v3_31s_map_toys.jpg"),
            (1012, "v3_34s_plunger_puff.jpg"),
            (1262, "v3_42s_shockwave.jpg"),
            (1476, "v3_49s_bullet_hole.jpg"),
            (1884, "v3_63s_carry_ladder.jpg"),
            (1985, "v3_66s_finale_glint.jpg"),
        ]
        for fnum, fname in v3_stills:
            bpy.context.scene.frame_set(fnum)
            bpy.context.scene.render.filepath = os.path.join(PREVIEW_DIR, fname)
            bpy.ops.render.render(write_still=True)
            print("V3_AUDIT_OK:", fname)
    else:
        os.makedirs(PREVIEW_DIR, exist_ok=True)
        key_stills = [
            (12, "p01_axe_embed.jpg"),
            (28, "p01b_tree_fly.jpg"),
            (62, "p02_zeppelin.jpg"),
            (150, "p03_two_trenches.jpg"),
            (334, "p04_dummy_raise.jpg"),
            (436, "p05_night_cannons.jpg"),
            (516, "p06_night_bow_saw.jpg"),
            (725, "p07_bino_trio.jpg"),
            (780, "p08_periscope_mug.jpg"),
            (920, "p09_bunker_cutaway.jpg"),
            (1002, "p10_plunger_bonk.jpg"),
            (1148, "p11_patrol_foot.jpg"),
            (1218, "p12_sniper_nest.jpg"),
            (1290, "p13_bullet_time.jpg"),
            (1545, "p14_steel_cutaway.jpg"),
            (1660, "p15_strat_tunnel.jpg"),
            (1815, "p16_inside_seat.jpg"),
            (1900, "p17_cannon_haul.jpg"),
            (1985, "p18_finale_glint.jpg"),
        ]
        for fnum, fname in key_stills:
            bpy.context.scene.frame_set(fnum)
            bpy.context.scene.render.filepath = os.path.join(PREVIEW_DIR, fname)
            bpy.ops.render.render(write_still=True)
            print("V2_STILL_OK:", fname)


if __name__ == "__main__":
    main()
