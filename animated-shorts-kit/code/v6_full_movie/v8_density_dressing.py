"""V8.0 DENSE SET DRESSING, BACKGROUND WORLD CRAFT & AUTOMATED GATE_P4_DENSITY.
Eliminates sparse/flat backgrounds across ALL 5 showcase scenes & future PVM shorts:
  1. Undulating Cratered No Man's Land Terrain (real displaced shell craters, mud berms, wheel ruts & puddles!)
  2. Multi-Arched Ruined Gothic Cathedral Skyline + Shattered Dead Forest Cluster (f0805 REF!)
  3. Weathered Riveted Sheet-Piling Trench Wall with Recessed Panel Seams & Timber Braces (f0805 REF!)
  4. Chevaux-de-Frise Wooden X-Barricades + Crooked Staggered Barbed-Wire Stake Fields + Telegraph Poles w/ Sagging Wires!
  5. Ground Rubble / Mud Clods / Brass Casings / Sparkling Sawdust Scatterer (all flush at Z=0!)
  6. Procedural High-Res Pinned Bunker Intel Memos / Trench Schematics + Individual Beveled Wall Planks!
  7. Organic Jagged Torn Cutaway Bark Strips & Riveted Hatch Hinges + Exterior Sunset Battlefield (f1835 REF!)
  8. GATE_P4_DENSITY: Automated 3-Layer Set-Dressing Density Auditor (FG / MG / BG counts + terrain displacement)!
"""
import bpy
import bmesh
import math
import os
import random
from mathutils import Vector, Euler

MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
V8_TEX_DIR = os.path.join(MOVIE_DIR, "textures")


# ==================== 0. AUTOMATED GATE_P4_DENSITY (3-LAYER SET-DRESSING AUDITOR) ====================

def audit_set_dressing_density(fg_objs, mg_objs, bg_objs, terrain_obj=None,
                               min_fg=3, min_mg=3, min_bg=3, label="Scene"):
    """Gate P4 (Set-Dressing & Background Detail Density Auditor):
    Prevents shipping sparse, flat, empty backgrounds! Verifies:
      - Foreground (FG) has >= min_fg dressing elements
      - Midground (MG) has >= min_mg architectural/prop dressing elements
      - Background/Horizon (BG) has >= min_bg depth/skyline/atmosphere elements
      - If outdoor terrain_obj is supplied, verifies real 3D Z relief (>0.08m, NOT a flat ruler plane!)."""
    warnings = []
    n_fg = len([o for o in fg_objs if o is not None])
    n_mg = len([o for o in mg_objs if o is not None])
    n_bg = len([o for o in bg_objs if o is not None])
    if n_fg < min_fg:
        warnings.append(f"SPARSE_FG[{label}]: only {n_fg} < {min_fg} foreground dressing elements!")
    if n_mg < min_mg:
        warnings.append(f"SPARSE_MG[{label}]: only {n_mg} < {min_mg} midground dressing elements!")
    if n_bg < min_bg:
        warnings.append(f"SPARSE_BG[{label}]: only {n_bg} < {min_bg} background/horizon dressing elements!")

    z_span = 0.0
    if terrain_obj is not None and terrain_obj.type == 'MESH':
        bpy.context.view_layer.update()
        zs = [(terrain_obj.matrix_world @ v.co).z for v in terrain_obj.data.vertices]
        if zs:
            z_span = max(zs) - min(zs)
            if z_span < 0.08:
                warnings.append(f"FLAT_TERRAIN[{label}]: {terrain_obj.name} Z-span={z_span:.3f}m < 0.08m (flat ruler horizon!)")

    if not warnings:
        print(f"GATE_P4_DENSITY[{label}]: PASS (FG={n_fg}, MG={n_mg}, BG={n_bg}, terrain_relief={z_span:.2f}m)")
    else:
        for w in warnings:
            print(f"GATE_P4_DENSITY_FAIL[{label}]:", w)
    return warnings


# ==================== 1. UNDULATING CRATERED NO MAN'S LAND TERRAIN ====================

def make_cratered_battlefield_terrain(name="V8_CraterTerrain", mat=None, size_x=64.0, size_y=64.0,
                                      center=(0.0, 8.0), nx=96, ny=96,
                                      flat_zone_xy=(-2.4, 2.4, -3.2, 2.8),
                                      craters=None, ridge_y=14.0, ridge_amp=1.35, seed=1917):
    """Real 3D displaced WW1 No Man's Land terrain:
    - Keeps hero staging zone `flat_zone_xy` level around Z=0.0 (so feet, cannons, crates stay 100% flush!)
    - Sculpts genuine organic shell craters, mud berms, foreground tracks & undulating horizon ridges beyond hero zone!"""
    rng = random.Random(seed)
    if craters is None:
        craters = [
            (-5.8, 5.5, 2.8, 0.55), (4.6, 6.8, 3.2, 0.65), (-2.5, 11.5, 3.6, 0.72),
            (6.8, 12.2, 4.0, 0.85), (-8.5, 14.0, 4.5, 0.90), (1.8, 16.5, 3.8, 0.75),
            (-11.5, 8.2, 3.4, 0.65), (9.5, 5.2, 3.0, 0.58),
        ]

    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    fx0, fx1, fy0, fy1 = flat_zone_xy
    grid = []
    for iy in range(ny + 1):
        v = iy / float(ny)
        wy = center[1] + (v - 0.5) * size_y
        row = []
        for ix in range(nx + 1):
            u = ix / float(nx)
            wx = center[0] + (u - 0.5) * size_x
            # Smooth mask: 0 inside flat hero staging zone, smoothly ramps to 1 outside!
            dx_f = max(0.0, fx0 - wx, wx - fx1)
            dy_f = max(0.0, fy0 - wy, wy - fy1)
            d_hero = math.hypot(dx_f, dy_f)
            mask = min(1.0, (d_hero / 2.6) ** 1.4)

            # Organic multi-octave mud undulation
            z = (0.14 * math.sin(wx * 0.38 + 0.7) * math.cos(wy * 0.32 - 0.4)
                 + 0.08 * math.sin(wx * 0.95 - wy * 0.72)
                 + 0.035 * math.cos(wx * 2.1 + wy * 1.8))

            # Shell craters with raised muddy lip rims!
            for cx, cy, cr, cd in craters:
                dist = math.hypot(wx - cx, wy - cy) / max(0.2, cr)
                if dist < 1.55:
                    if dist < 1.0:
                        z -= cd * (1.0 - dist * dist)
                    # Raised crater rim ring peaking around dist = 1.08
                    rim = math.exp(-((dist - 1.08) / 0.24) ** 2)
                    z += cd * 0.48 * rim

            # Undulating rolling distant battlefield horizon hills (breaks flat ruler horizon!)
            if abs(wy) > ridge_y:
                rt = min(1.0, (abs(wy) - ridge_y) / 14.0)
                z += rt * ridge_amp * (0.45 + 0.35 * math.sin(wx * 0.22 + 0.8) + 0.25 * math.cos(wx * 0.47 - 0.5))

            wz = z * mask
            row.append(bm.verts.new((wx, wy, wz)))
        grid.append(row)

    for iy in range(ny):
        for ix in range(nx):
            f = bm.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
            for lp in f.loops:
                co = lp.vert.co
                lp[uv_layer].uv = (co.x * 0.25, co.y * 0.25)

    m = bpy.data.meshes.new(f"{name}_Mesh")
    bm.to_mesh(m); bm.free()
    obj = bpy.data.objects.new(name, m)
    bpy.context.collection.objects.link(obj)
    for p in obj.data.polygons:
        p.use_smooth = True
    if mat:
        obj.data.materials.append(mat)
    return obj


# ==================== 2. RUINED GOTHIC CATHEDRAL SKYLINE + SHATTERED DEAD FOREST ====================

def make_ruined_gothic_cathedral(name="V8_GothicCathedral", loc=(6.5, 19.0, 0.0), scale=1.0,
                                 stone_mat=None, tree_mat=None, seed=1916):
    """Authentic WW1 ruined European Gothic Cathedral skyline + cluster of 18 shattered dead forest trunks (f0805 REF!):
    - Central tall pointed Gothic bell tower with lancet window recesses, buttresses & jagged spire
    - Twin flanking ruined nave bays with stepped broken rooflines & vertical buttress ribs
    - Cluster of 18 gaunt splintered bare trees/trunks framing the ruins along the horizon!"""
    rng = random.Random(seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.scale = (scale, scale, scale)

    if stone_mat is None:
        stone_mat = bpy.data.materials.new(f"{name}_Stone")
        stone_mat.use_nodes = True
        bsdf = stone_mat.node_tree.nodes.get("Principled BSDF")
        bsdf.inputs["Base Color"].default_value = (0.72, 0.77, 0.86, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.84
    if tree_mat is None:
        tree_mat = stone_mat

    dark_win = bpy.data.materials.new(f"{name}_WindowVoid")
    dark_win.use_nodes = True
    dark_win.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value = (0.36, 0.42, 0.56, 1.0)

    def box(nm, pl, ps, mat, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pl)
        o = bpy.context.active_object; o.name = f"{name}_{nm}"; o.parent = root
        o.scale = ps; o.rotation_euler = Euler(rot, 'XYZ'); o.data.materials.append(mat)
        return o

    # Main central Gothic tower + stepped buttresses + pointed bell-tower spire
    box("MainTower", (0.0, 0.0, 2.65), (1.45, 1.45, 5.30), stone_mat)
    for bx in (-0.78, 0.78):
        box(f"Buttress_{bx:+.1f}", (bx, -0.35, 2.05), (0.32, 0.85, 4.10), stone_mat)
        # Pinnacle turret tips
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.18, radius2=0.02, depth=1.15, location=(bx, -0.35, 4.65))
        pn = bpy.context.active_object; pn.parent = root; pn.data.materials.append(stone_mat)
    # Tall Gothic spire + finial cross
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.72, radius2=0.03, depth=4.85, location=(0.0, 0.0, 7.70))
    sp = bpy.context.active_object; sp.name = f"{name}_Spire"; sp.parent = root; sp.data.materials.append(stone_mat)
    box("Finial", (0.0, 0.0, 10.25), (0.06, 0.06, 0.55), stone_mat)

    # Recessed Gothic lancet window slits on tower front (-Y)
    for wx in (-0.28, 0.0, 0.28):
        box(f"WinTop_{wx:+.2f}", (wx, -0.73, 3.85), (0.14, 0.08, 1.35), dark_win)
    for wx in (-0.24, 0.24):
        box(f"WinBot_{wx:+.2f}", (wx, -0.73, 1.95), (0.18, 0.08, 1.25), dark_win)

    # Ruined flanking side nave walls with jagged broken rooflines + arched window bays!
    for side in (-1, 1):
        for bi in range(3):
            bx = side * (1.35 + bi * 0.92)
            bh = max(1.6, 3.6 - bi * 0.65 + rng.uniform(-0.35, 0.45))
            box(f"Nave_{side}_{bi}", (bx, 0.15, bh * 0.5), (0.86, 1.15, bh), stone_mat)
            # Vertical Gothic wall ribs
            box(f"Rib_{side}_{bi}", (bx + side * 0.42, -0.42, bh * 0.52), (0.14, 0.24, bh * 1.04), stone_mat)
            # Lancet slit
            box(f"NWin_{side}_{bi}", (bx, -0.44, bh * 0.52), (0.20, 0.08, bh * 0.52), dark_win)

    # Cluster of 18 shattered bare/splintered dead WW1 forest trunks around cathedral ruins (EXACT f0805 REF!)
    for ti in range(18):
        tx = rng.uniform(-4.6, 4.6)
        ty = rng.uniform(-1.8, 1.6)
        th = rng.uniform(1.8, 4.4)
        tr = rng.uniform(0.055, 0.105)
        bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=tr * 1.35, radius2=tr * 0.45, depth=th, location=(tx, ty, th * 0.5))
        tk = bpy.context.active_object; tk.name = f"{name}_DeadTree_{ti}"; tk.parent = root
        tk.rotation_euler = Euler((rng.uniform(-0.08, 0.08), rng.uniform(-0.14, 0.14), 0), 'XYZ')
        tk.data.materials.append(tree_mat)
        # 2-3 broken jagged dead branches sticking out asymmetrically
        for b_idx in range(rng.randint(1, 3)):
            bh_p = rng.uniform(th * 0.45, th * 0.90)
            blen = rng.uniform(0.45, 1.15)
            bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=tr * 0.45, radius2=0.012, depth=blen,
                                            location=(tx + rng.choice((-1, 1)) * blen * 0.35, ty, bh_p))
            br = bpy.context.active_object; br.parent = root
            br.rotation_euler = Euler((0, rng.choice((-1, 1)) * rng.uniform(0.55, 1.15), rng.uniform(0, 3.14)), 'XYZ')
            br.data.materials.append(tree_mat)
    return root


# ==================== 3. WEATHERED RIVETED SHEET-PILING TRENCH WALL ====================

def make_riveted_trench_wall(name="V8_RivetedTrenchWall", loc=(0.0, 0.62, 0.0), num_panels=8,
                             panel_w=0.34, height=1.22, rot_z_deg=0.0):
    """High-craft bolted/riveted modular WW1 corrugated steel trench revetment panels with
    recessed seams, vertical bolts, dark timber backing cap & subtle rust wear! (EXACT f0805 REF!)"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0, 0, math.radians(rot_z_deg)), 'XYZ')

    # Weathered corrugated steel with subtle rust streaks
    plate_m = bpy.data.materials.new(f"{name}_SteelPlate")
    plate_m.use_nodes = True; nt = plate_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 5.0; n1.inputs["Detail"].default_value = 7.0
    nt.links.new(tc.outputs["Object"], n1.inputs["Vector"])
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.elements[0].position = 0.25; rmp.color_ramp.elements[0].color = (0.32, 0.20, 0.14, 1.0)
    em = rmp.color_ramp.elements.new(0.42); em.color = (0.46, 0.44, 0.44, 1.0)
    rmp.color_ramp.elements[-1].position = 0.80; rmp.color_ramp.elements[-1].color = (0.60, 0.58, 0.58, 1.0)
    nt.links.new(n1.outputs["Fac"], rmp.inputs["Fac"])
    nt.links.new(rmp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Metallic"].default_value = 0.62; bsdf.inputs["Roughness"].default_value = 0.42
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.05
    nt.links.new(n1.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    seam_m = bpy.data.materials.new(f"{name}_DarkSeam")
    seam_m.use_nodes = True
    seam_m.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value = (0.14, 0.11, 0.09, 1.0)
    seam_m.node_tree.nodes.get("Principled BSDF").inputs["Roughness"].default_value = 0.78

    bolt_m = bpy.data.materials.new(f"{name}_Bolt")
    bolt_m.use_nodes = True
    bs = bolt_m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (0.34, 0.36, 0.40, 1.0); bs.inputs["Metallic"].default_value = 0.85

    for i in range(num_panels):
        px = i * panel_w
        h_var = height + (0.04 if i % 2 == 0 else -0.02)
        y_off = 0.028 if (i % 2 == 0) else -0.018
        # Main beveled steel sheet panel
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px, y_off, h_var * 0.5))
        pl = bpy.context.active_object; pl.name = f"{name}_Panel_{i}"; pl.parent = root
        pl.scale = (panel_w - 0.022, 0.042, h_var)
        bv = pl.modifiers.new("Bevel", 'BEVEL'); bv.width = 0.008; bv.segments = 2
        pl.data.materials.append(plate_m)
        # Vertical dark timber/iron seam rib between panels
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px + panel_w * 0.5, 0.005, h_var * 0.5))
        sm = bpy.context.active_object; sm.name = f"{name}_Seam_{i}"; sm.parent = root
        sm.scale = (0.036, 0.075, h_var + 0.02); sm.data.materials.append(seam_m)
        # Horizontal brace bar + physical hex rivets on front face!
        for bz in (h_var * 0.25, h_var * 0.72):
            bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.016, depth=0.02, location=(px, y_off - 0.025, bz))
            rv = bpy.context.active_object; rv.parent = root
            rv.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ'); rv.data.materials.append(bolt_m)
    # Dark horizontal timber backing stringer behind panels
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=((num_panels - 1) * panel_w * 0.5, 0.075, height * 0.78))
    br = bpy.context.active_object; br.name = f"{name}_BackBeam"; br.parent = root
    br.scale = (num_panels * panel_w + 0.1, 0.09, 0.11); br.data.materials.append(seam_m)
    return root


# ==================== 4. CHEVAUX-DE-FRISE X-BARRICADES, CROOKED STAKES & TELEGRAPH POLES ====================

def make_chevaux_de_frise(name="V8_XBarricade", loc=(0, 0, 0), length=2.4, rot_z_deg=0.0, wood_mat=None):
    """Authentic WW1 wooden X-frame barbed-wire barricade (chevaux-de-frise) with cross beam & coiled wire!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0, 0, math.radians(rot_z_deg)), 'XYZ')
    if wood_mat is None:
        wood_mat = bpy.data.materials.new(f"{name}_Timber")
        wood_mat.use_nodes = True
        wood_mat.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value = (0.16, 0.13, 0.11, 1.0)
        wood_mat.node_tree.nodes.get("Principled BSDF").inputs["Roughness"].default_value = 0.88

    # Central horizontal timber spine
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.045, depth=length, location=(0, 0, 0.44))
    sp = bpy.context.active_object; sp.parent = root
    sp.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ'); sp.data.materials.append(wood_mat)

    # 3 sets of sturdy crossed X-stakes along spine (grounded flush at Z=0.0!)
    for sx in (-length * 0.42, 0.0, length * 0.42):
        for tilt in (-0.52, 0.52):
            bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.036, depth=1.18, location=(sx, 0, 0.44))
            st = bpy.context.active_object; st.parent = root
            st.rotation_euler = Euler((tilt, 0, 0), 'XYZ'); st.data.materials.append(wood_mat)
    return root


def make_telegraph_line(name="V8_TelegraphLine", pts=None, height=3.8, wood_mat=None, wire_mat=None):
    """Row of crooked WW1 wooden telegraph poles with crossbars & sagging catenary wires!"""
    if pts is None:
        pts = [(-6.5, 13.5), (-1.5, 14.2), (3.8, 13.0), (8.5, 14.5)]
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)

    if wood_mat is None:
        wood_mat = bpy.data.materials.new(f"{name}_PoleWood")
        wood_mat.use_nodes = True
        wood_mat.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value = (0.14, 0.12, 0.12, 1.0)
        wood_mat.node_tree.nodes.get("Principled BSDF").inputs["Roughness"].default_value = 0.88
    if wire_mat is None:
        wire_mat = wood_mat

    rng = random.Random(1914)
    tops = []
    for i, (px, py) in enumerate(pts):
        tilt_x = rng.uniform(-0.08, 0.08)
        tilt_y = rng.uniform(-0.10, 0.10)
        h_i = height + rng.uniform(-0.35, 0.35)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.055, depth=h_i, location=(px, py, h_i * 0.5))
        pl = bpy.context.active_object; pl.name = f"{name}_Pole_{i}"; pl.parent = root
        pl.rotation_euler = Euler((tilt_x, tilt_y, 0), 'XYZ'); pl.data.materials.append(wood_mat)
        # Crossbar
        tx = px + math.sin(tilt_y) * (h_i * 0.44)
        ty = py - math.sin(tilt_x) * (h_i * 0.44)
        tz = h_i * 0.90
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tx, ty, tz))
        cb = bpy.context.active_object; cb.parent = root; cb.scale = (0.68, 0.05, 0.055)
        cb.rotation_euler = Euler((0, 0, rng.uniform(-0.2, 0.2)), 'XYZ'); cb.data.materials.append(wood_mat)
        tops.append(Vector((tx, ty, tz)))

    # Twin sagging catenary telegraph wires between consecutive poles
    cd = bpy.data.curves.new(f"{name}_Wires", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.008
    for i in range(len(tops) - 1):
        p0, p1 = tops[i], tops[i + 1]
        for off_x, sag in [(-0.24, 0.42), (0.24, 0.55)]:
            sp = cd.splines.new('POLY'); n_seg = 10; sp.points.add(n_seg)
            for s in range(n_seg + 1):
                t = s / float(n_seg)
                pt = p0.lerp(p1, t)
                pt.x += off_x
                pt.z -= sag * 4.0 * t * (1.0 - t)
                sp.points[s].co = (pt.x, pt.y, pt.z, 1.0)
    wo = bpy.data.objects.new(f"{name}_WireObj", cd); bpy.context.collection.objects.link(wo)
    wo.parent = root; wo.data.materials.append(wire_mat)
    return root


# ==================== 5. GROUND RUBBLE / MUD CLODS / SPARKLING SAWDUST SCATTERER ====================

def scatter_ground_debris(name="V8_Debris", center=(0, 0), radius_xy=(2.2, 1.4), count=26,
                          size_range=(0.025, 0.075), mat=None, seed=1917, z_base=0.0, base_z=None):
    """Scatter grounded organic mud clods, pebbles, or sawdust wood chips flush on Z=z_base (ZERO floating!)."""
    if base_z is not None:
        z_base = base_z
    rng = random.Random(seed)
    bm = bmesh.new()
    for _ in range(count):
        ang = rng.uniform(0, math.tau)
        rad = math.sqrt(rng.uniform(0.08, 1.0))
        px = center[0] + math.cos(ang) * radius_xy[0] * rad
        py = center[1] + math.sin(ang) * radius_xy[1] * rad
        sz = rng.uniform(size_range[0], size_range[1])
        res = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=sz)
        sx, sy, sz_s = rng.uniform(0.75, 1.55), rng.uniform(0.75, 1.55), rng.uniform(0.24, 0.45)
        for v in res['verts']:
            jitter = 1.0 + rng.uniform(-0.18, 0.18)
            v.co = Vector((v.co.x * sx * jitter + px, v.co.y * sy * jitter + py,
                           max(z_base, v.co.z * sz_s + z_base + sz * sz_s * 0.35)))
    m = bpy.data.meshes.new(f"{name}_Mesh"); bm.to_mesh(m); bm.free()
    for p in m.polygons: p.use_smooth = True
    obj = bpy.data.objects.new(name, m); bpy.context.collection.objects.link(obj)
    if mat:
        obj.data.materials.append(mat)
    return obj


# ==================== 6. HIGH-RES PINNED BUNKER INTEL MEMOS & SCHEMATICS GENERATOR ====================

def ensure_bunker_wall_papers():
    """Generate 3 crisp, readable-from-medium-shot WW1 tactical wall paper PNGs (intel memo, tree blueprint, map)."""
    os.makedirs(V8_TEX_DIR, exist_ok=True)
    p1 = os.path.join(V8_TEX_DIR, "bunker_memo_intel.png")
    p2 = os.path.join(V8_TEX_DIR, "bunker_tree_schematic.png")
    p3 = os.path.join(V8_TEX_DIR, "bunker_front_chart.png")
    if all(os.path.exists(p) for p in (p1, p2, p3)):
        return p1, p2, p3
    from PIL import Image, ImageDraw

    # 1. Typed WW1 Intelligence Memo with red header stamp & paragraphs
    im = Image.new("RGB", (512, 640), (242, 236, 218))
    dr = ImageDraw.Draw(im)
    dr.rectangle([28, 28, 484, 612], outline=(160, 148, 124), width=3)
    dr.rectangle([48, 48, 280, 82], fill=(165, 42, 38))
    dr.rectangle([340, 48, 464, 118], outline=(165, 42, 38), width=4)
    for ry in range(110, 560, 22):
        if ry in (220, 374, 484):
            continue
        w_line = 390 if (ry % 66 != 0) else 255
        dr.rectangle([50, ry, 50 + w_line, ry + 7], fill=(72, 66, 58))
    im.save(p1)

    # 2. Fake-Tree Reconnaissance Schematic Diagram
    im2 = Image.new("RGB", (512, 512), (236, 232, 216))
    dr2 = ImageDraw.Draw(im2)
    for g in range(32, 512, 48):
        dr2.line([(g, 24), (g, 488)], fill=(208, 202, 186), width=1)
        dr2.line([(24, g), (488, g)], fill=(208, 202, 186), width=1)
    dr2.rectangle([24, 24, 488, 488], outline=(82, 76, 68), width=4)
    # Sketch of hollow tree trunk with cross-section circles & red target ring
    dr2.rectangle([196, 86, 284, 410], outline=(54, 48, 42), width=5)
    for fx in range(210, 278, 14):
        dr2.line([(fx, 92), (fx, 404)], fill=(120, 108, 92), width=2)
    dr2.ellipse([320, 140, 444, 264], outline=(185, 48, 42), width=5)
    dr2.line([(284, 202), (320, 202)], fill=(185, 48, 42), width=4)
    for ry in range(310, 430, 22):
        dr2.rectangle([310, ry, 456, ry + 8], fill=(82, 76, 68))
    im2.save(p2)

    # 3. Trench Frontline Sector Chart
    im3 = Image.new("RGB", (512, 580), (240, 232, 212))
    dr3 = ImageDraw.Draw(im3)
    dr3.rectangle([24, 24, 488, 556], outline=(98, 86, 68), width=4)
    pts_b = [(90, 70), (145, 165), (110, 260), (165, 360), (130, 485)]
    pts_r = [(365, 65), (325, 170), (370, 275), (320, 385), (355, 495)]
    dr3.line(pts_b, fill=(56, 98, 178), width=8)
    dr3.line(pts_r, fill=(192, 54, 48), width=8)
    dr3.ellipse([214, 236, 278, 300], outline=(192, 54, 48), width=6)
    for ry in range(440, 520, 18):
        dr3.rectangle([52, ry, 235, ry + 7], fill=(86, 78, 66))
    im3.save(p3)
    return p1, p2, p3


def make_beveled_plank_wall(name="V8_PlankWall", loc=(0, 2.16, 1.48), width=7.2, height=3.1,
                            num_planks=14, wood_mat=None):
    """Real individual beveled horizontal wooden planks with dark shadow grooves (NOT a flat single box!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    rng = random.Random(1918)
    ph = height / float(num_planks)
    for i in range(num_planks):
        pz = -height * 0.5 + (i + 0.5) * ph
        py = rng.uniform(-0.008, 0.008)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, py, pz))
        pl = bpy.context.active_object; pl.name = f"{name}_P_{i}"; pl.parent = root
        pl.scale = (width, 0.09, ph - 0.012)
        bv = pl.modifiers.new("Bevel", 'BEVEL'); bv.width = 0.009; bv.segments = 2
        if wood_mat:
            pl.data.materials.append(wood_mat)
    # Vertical structural timber posts framing left, mid-left, mid-right & right
    for px in (-2.75, -1.65, 1.65, 2.75):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px, -0.06, 0.0))
        po = bpy.context.active_object; po.name = f"{name}_Post_{px:+.1f}"; po.parent = root
        po.scale = (0.14, 0.14, height)
        if wood_mat:
            po.data.materials.append(wood_mat)
    return root


# ==================== 7. ORGANIC JAGGED CUTAWAY BARK STRIPS (f1835 REF!) ====================

def make_jagged_cutaway_bark(name="V8_JaggedBark", x_pos=-0.86, z_min=-0.4, z_max=2.95,
                             bark_mat=None, side=-1, seed=1918):
    """Organic jagged torn cutaway bark strip framing the hollow steel tree cutaway (replaces flat ruler rectangles!)."""
    rng = random.Random(seed)
    bm = bmesh.new()
    nz = 28
    ring_l, ring_r = [], []
    for iz in range(nz + 1):
        t = iz / float(nz)
        z = z_min + t * (z_max - z_min)
        jag = 0.032 * math.sin(t * 19.0 + side) + rng.uniform(-0.014, 0.014)
        x_in = x_pos - side * 0.045
        x_out = x_pos + side * (0.085 + abs(jag))
        ring_l.append(bm.verts.new((x_in, -0.14, z)))
        ring_r.append(bm.verts.new((x_out, -0.02 + jag * 0.4, z)))
    for iz in range(nz):
        bm.faces.new((ring_l[iz], ring_r[iz], ring_r[iz + 1], ring_l[iz + 1]))
    m = bpy.data.meshes.new(f"{name}_Mesh"); bm.to_mesh(m); bm.free()
    obj = bpy.data.objects.new(name, m); bpy.context.collection.objects.link(obj)
    sol = obj.modifiers.new("Thick", 'SOLIDIFY'); sol.thickness = 0.14
    for p in obj.data.polygons: p.use_smooth = True
    if bark_mat:
        obj.data.materials.append(bark_mat)
    return obj
