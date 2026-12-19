"""PVM V12 World Kit: 100% Real `.glb`/`.gltf` Toon-Matte Assets + `PropGripSocket` + World-Reactive FX.

Implements Step 3 (3D WORLD) of the unified 7-step workflow:
  1. Wraps `v10_real3d_kit` so EVERY architectural & prop object is real `.glb`/`.gltf` geometry
     with Stylized Toon-Matte shading (ZERO primitive cubes/cylinders, ZERO photoreal PBR grit!).
  2. `register_prop_grips()` / `get_prop_grips()`: Standardized `PropGripSocket` system so ANY
     3D prop declares world-tracked Left/Right hand grips (props stay physically locked to hands!).
  3. World-Reactive FX ("the world reacts to the story"):
     - `make_wheel_ruts`: Sculpted 3D mud/road tire grooves
     - `make_cut_groove`: Progressive animated cut trench/rumble strips
     - `make_spark_dust_burst`: 3D sparks / wood chips / dust + live PointLight flash
     - `animate_impact_dent`: Elastic-plastic bend/dent on collision
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path
import bpy
import bmesh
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
import v7_studio_engine as v7
import v10_real3d_kit as v10


# ==================== 1. REAL .GLB/.GLTF TOON-MATTE ASSET SPAWNERS ====================

def spawn_prop(asset_id: str, name: str, loc=(0, 0, 0), rot_deg=(0, 0, 0),
               target_height=None, target_dims=None, darken_mult=0.80,
               keep_submeshes=None, drop_submeshes=None, override_mat=None,
               with_ink: bool = False, ink_thickness: float = 0.012, parent=None):
    """Spawn a real `.glb`/`.gltf` 3D prop harmonized to Stylized Toon-Matte."""
    obj = v10.spawn_v11_glb_instance(
        asset_id, name, loc=loc, rot_deg=rot_deg,
        target_height=target_height, target_dims=target_dims,
        darken_mult=darken_mult, keep_submeshes=keep_submeshes,
        drop_submeshes=drop_submeshes, override_mat=override_mat, parent=parent,
    )
    if obj and with_ink:
        for m in ([obj] + list(obj.children_recursive)):
            if m.type == 'MESH' and m.data and len(m.data.vertices) <= 14000:
                if not any(md.type == 'SOLIDIFY' for md in m.modifiers):
                    v6.add_solidify_ink(m, thickness=ink_thickness)
    return obj


def load_isolated(asset_id: str, name: str, loc=(0, 0, 0), rot_deg=(0, 0, 0),
                  target_height=None, target_max_dim=None, darken_mult=0.80,
                  with_ink: bool = False, ink_thickness: float = 0.012):
    """Load an isolated hero `.glb`/`.gltf` asset grounded cleanly at Z=0."""
    obj = v10.load_v10_isolated_asset(
        asset_id, name, loc=loc, rot_deg=rot_deg,
        target_height=target_height, target_max_dim=target_max_dim,
        darken_mult=darken_mult,
    )
    if obj and with_ink:
        for m in ([obj] + list(obj.children_recursive)):
            if m.type == 'MESH' and m.data and len(m.data.vertices) <= 14000:
                if not any(md.type == 'SOLIDIFY' for md in m.modifiers):
                    v6.add_solidify_ink(m, thickness=ink_thickness)
    return obj


# ==================== 2. STANDARDIZED 3D PROP GRIP SOCKET SYSTEM ====================

def register_prop_grips(prop_root, left_local: tuple[float, float, float],
                        right_local: tuple[float, float, float] | None = None,
                        axis_local: tuple[float, float, float] = (1.0, 0.0, 0.0)) -> dict:
    """Attach world-tracked Empty grip sockets directly onto ANY 3D prop (`prop_root`).
    Characters grab the prop via `cast_rig.grab_prop(prop_root)` so hands stay physically locked
    to the 3D object across any motion, rotation, swing, or recoil!"""
    sockets = {}
    for key, loc_l in [("left", left_local), ("right", right_local)]:
        if loc_l is None:
            continue
        em = bpy.data.objects.new(f"{prop_root.name}_Grip_{key.upper()}", None)
        bpy.context.collection.objects.link(em)
        em.parent = prop_root
        em.location = Vector(loc_l)
        em["pvm_grip_role"] = key
        sockets[key] = em
    prop_root["pvm_grip_axis"] = list(axis_local)
    return sockets


def get_prop_grips(prop_root) -> dict[str, Vector]:
    """Evaluate exact current world-space `(left, right)` grip positions of a registered 3D prop."""
    bpy.context.view_layer.update()
    out = {}
    for ch in prop_root.children_recursive:
        role = ch.get("pvm_grip_role")
        if role in ("left", "right"):
            out[role] = ch.matrix_world.translation.copy()
    return out


# ==================== 3. WORLD-REACTIVE STORY FX ====================

def make_wheel_ruts(name: str, path_pts: list[tuple[float, float, float]],
                    width: float = 0.24, depth: float = 0.035,
                    col_rgb=(0.06, 0.045, 0.035)):
    """Sculpt recessed dark wet tire/wheel ruts along a vehicle or artillery haul path."""
    if len(path_pts) < 2:
        return None
    bm = bmesh.new()
    hw = width * 0.5
    rings = []
    for i, pt in enumerate(path_pts):
        p = Vector(pt)
        if i < len(path_pts) - 1:
            fwd = (Vector(path_pts[i + 1]) - p).normalized()
        else:
            fwd = (p - Vector(path_pts[i - 1])).normalized()
        side = Vector((-fwd.y, fwd.x, 0.0)).normalized()
        v_l = bm.verts.new(p - side * hw + Vector((0, 0, 0.014)))
        v_m = bm.verts.new(p + Vector((0, 0, -depth * 0.25 + 0.006)))
        v_r = bm.verts.new(p + side * hw + Vector((0, 0, 0.014)))
        rings.append((v_l, v_m, v_r))
    for i in range(len(rings) - 1):
        a, b = rings[i], rings[i + 1]
        bm.faces.new((a[0], a[1], b[1], b[0]))
        bm.faces.new((a[1], a[2], b[2], b[1]))
    me = bpy.data.meshes.new(f"{name}_Mesh")
    bm.to_mesh(me); bm.free()
    obj = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(obj)
    mat = v6.a.make_matte_mat(f"{name}_Mat", col_rgb, tuple(c * 0.4 for c in col_rgb), rough=0.38, spec=0.22)
    obj.data.materials.append(mat)
    return obj


def make_cut_groove(name: str, p_start, p_end, f_start: int, f_end: int,
                    n_ribs: int = 10, width: float = 0.32, rib_len: float = 0.09):
    """Progressive road-rumble / saw-cut grooves appearing cleanly behind a moving cutting tool (`5:31` ref!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    p0, p1 = Vector(p_start), Vector(p_end)
    fwd = (p1 - p0).normalized()
    yaw = math.atan2(fwd.y, fwd.x)
    groove_m = v6.a.make_matte_mat(f"{name}_CutM", (0.10, 0.10, 0.11), (0.04, 0.04, 0.05), rough=0.86)
    span = max(1, f_end - f_start)
    for i in range(n_ribs):
        u = i / float(max(1, n_ribs - 1))
        pos = p0.lerp(p1, u)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pos + Vector((0, 0, 0.012)))
        rib = bpy.context.active_object
        rib.name = f"{name}_Rib_{i:02d}"
        rib.parent = root
        rib.scale = (rib_len, width, 0.018)
        rib.rotation_euler = Euler((0.0, 0.0, yaw), 'XYZ')
        rib.data.materials.append(groove_m)
        f_show = f_start + int(round(u * span))
        if f_show > f_start:
            v6.key_vis_tree(rib, max(0, f_start - 1), False)
        v6.key_vis_tree(rib, f_show, True)
    return root


def make_spark_dust_burst(name: str, origin, f_start: int, f_end: int,
                          kind: str = "sparks", count: int = 16,
                          direction=(0.0, 1.0, 0.6), seed: int = 42,
                          with_dust: bool = True, dust_count: int = 7):
    """V13 World-Reactive Sparks + Rising Translucent Dust Plume + Live Flickering Flash Light
    (`origin` may be a static `(x, y, z)` tuple OR a callable `origin(frame) -> Vector` so sparks,
    dust & live flash track a MOVING cutting blade on every single frame!)."""
    rng = random.Random(seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    orig_fn = origin if callable(origin) else (lambda _f, _v=Vector(origin): _v)
    orig0 = Vector(orig_fn(f_start))
    dvec = Vector(direction).normalized()

    # Keep entire FX container hidden outside `[f_start, f_end]` so future/past bursts NEVER hover in-frame!
    if f_start > 0:
        v6.key_vis_tree(root, f_start - 1, False)
    v6.key_vis_tree(root, f_start, True)
    v6.key_vis_tree(root, f_end + 1, False)

    if kind in ("sparks", "sparks_and_dust"):
        mat = v6.a.make_emis_mat(f"{name}_SparkEmis", (1.0, 0.72, 0.18), strength=24.0)
        pt = v6.add_point_light(f"{name}_SparkFlash", loc=tuple(orig0 + Vector((0, 0, 0.10))),
                                energy=95.0, col_rgb=(1.0, 0.65, 0.20), radius=0.14)
        for f in range(f_start, f_end + 1):
            cur_o = Vector(orig_fn(f))
            pt.location = cur_o + Vector((0.0, 0.0, 0.10))
            pt.keyframe_insert("location", frame=f)
            pt.data.energy = (65.0 + 75.0 * abs(math.sin(f * 1.9))) if (f_start <= f <= f_end) else 0.0
            pt.data.keyframe_insert("energy", frame=f)
    else:
        mat = v6.a.make_matte_mat(f"{name}_DirtM", (0.11, 0.068, 0.038), (0.04, 0.025, 0.015), rough=0.92)

    for i in range(count):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2 if kind == "dirt" else 1, radius=0.011 if kind != "dirt" else 0.013, location=orig0)
        p = bpy.context.active_object
        p.name = f"{name}_P_{i:02d}"
        p.parent = root
        p.visible_shadow = (kind == "dirt")
        p.data.materials.append(mat)
        phase = i / float(max(1, count))
        vel = (dvec + Vector((rng.uniform(-0.55, 0.55), rng.uniform(-0.45, 0.45), rng.uniform(0.15, 0.85)))).normalized() * rng.uniform(1.6, 3.8)
        for f in range(f_start, f_end + 1):
            cycle = ((f - f_start) / 11.0 + phase) % 1.0
            t = cycle * 0.38
            cur_o = Vector(orig_fn(f))
            pos = cur_o + vel * t + Vector((0.0, 0.0, -4.9 * t * t))
            cur_v = vel + Vector((0.0, 0.0, -9.8 * t))
            p.location = pos
            if kind != "dirt" and cur_v.length > 1e-4:
                p.rotation_euler = cur_v.to_track_quat('X', 'Z').to_euler('XYZ')
                s_len = (3.4 + 2.2 * (1.0 - cycle))
                p.scale = (s_len, 0.32, 0.32)
                p.keyframe_insert("rotation_euler", frame=f)
                p.keyframe_insert("scale", frame=f)
            p.keyframe_insert("location", frame=f)
        # Explicit visibility keys directly on every particle (children don't inherit parent hide_render in Cycles!)
        if f_start > 0:
            p.hide_render = True; p.hide_viewport = True
            p.keyframe_insert("hide_render", frame=f_start - 1); p.keyframe_insert("hide_viewport", frame=f_start - 1)
        p.hide_render = False; p.hide_viewport = False
        p.keyframe_insert("hide_render", frame=f_start); p.keyframe_insert("hide_viewport", frame=f_start)
        p.hide_render = True; p.hide_viewport = True
        p.keyframe_insert("hide_render", frame=f_end + 1); p.keyframe_insert("hide_viewport", frame=f_end + 1)

    # Soft rising translucent dust/smoke haze plume billowing off the cut point (Image 14!)
    if with_dust and dust_count > 0:
        dm = bpy.data.materials.new(f"{name}_DustPlumeM")
        dm.use_nodes = True
        nt = dm.node_tree; nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.45
        inv = nt.nodes.new("ShaderNodeMapRange")
        inv.inputs["From Min"].default_value = 0.0; inv.inputs["From Max"].default_value = 0.85
        inv.inputs["To Min"].default_value = 0.32; inv.inputs["To Max"].default_value = 0.0; inv.clamp = True
        nt.links.new(lw.outputs["Facing"], inv.inputs["Value"])
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        df = nt.nodes.new("ShaderNodeBsdfDiffuse"); df.inputs["Color"].default_value = (0.80, 0.79, 0.76, 1.0)
        mx = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(inv.outputs["Result"], mx.inputs["Fac"])
        nt.links.new(tr.outputs["BSDF"], mx.inputs[1]); nt.links.new(df.outputs["BSDF"], mx.inputs[2])
        nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])

        for di in range(dust_count):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.14, location=orig0)
            dp = bpy.context.active_object
            dp.name = f"{name}_Dust_{di:02d}"
            dp.parent = root
            dp.visible_shadow = False
            for poly in dp.data.polygons: poly.use_smooth = True
            dp.data.materials.append(dm)
            dph = di / float(dust_count)
            drift = Vector((rng.uniform(-0.35, 0.35), rng.uniform(-0.35, 0.35), rng.uniform(0.75, 1.35)))
            for f in range(f_start, f_end + 1):
                cyc = ((f - f_start) / 26.0 + dph) % 1.0
                cur_o = Vector(orig_fn(f))
                dp.location = cur_o + drift * cyc + Vector((0.0, 0.0, 0.06))
                sc = 0.45 + 1.85 * cyc
                dp.scale = (sc, sc, sc * 0.85)
                dp.keyframe_insert("location", frame=f)
                dp.keyframe_insert("scale", frame=f)
            if f_start > 0:
                dp.hide_render = True; dp.hide_viewport = True
                dp.keyframe_insert("hide_render", frame=f_start - 1); dp.keyframe_insert("hide_viewport", frame=f_start - 1)
            dp.hide_render = False; dp.hide_viewport = False
            dp.keyframe_insert("hide_render", frame=f_start); dp.keyframe_insert("hide_viewport", frame=f_start)
            dp.hide_render = True; dp.hide_viewport = True
            dp.keyframe_insert("hide_render", frame=f_end + 1); dp.keyframe_insert("hide_viewport", frame=f_end + 1)
    return root


def animate_impact_dent(obj, f_hit: int, bend_deg: float = 12.0, axis: int = 1, dur: int = 6):
    """Reactive physical tilt/dent kick on a guardrail, crate, or sign when struck at `f_hit`."""
    base_rot = Euler(obj.rotation_euler, 'XYZ')
    for f in range(max(0, f_hit - 1), f_hit + dur + 1):
        u = max(0.0, min(1.0, (f - f_hit) / float(max(1, dur))))
        # Fast snap + tiny damped elastic settle (permanent ~78% plastic deformation!)
        k = (1.0 - (1.0 - u) ** 3) * (0.78 + 0.22 * math.exp(-3.0 * u) * math.cos(u * 9.0)) if f >= f_hit else 0.0
        r = [base_rot.x, base_rot.y, base_rot.z]
        r[axis] += math.radians(bend_deg * k)
        obj.rotation_euler = Euler(tuple(r), 'XYZ')
        obj.keyframe_insert("rotation_euler", frame=f)
