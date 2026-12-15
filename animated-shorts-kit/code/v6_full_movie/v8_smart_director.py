"""V8.2 SMART DIRECTOR & WORD-SYNCED CAMERA ENGINE for Blender 5.3 Cycles RTX OPTIX.
Reusable automated director module for ALL future PVM animated shorts:
  1. WordSyncActionDirector (Narrator-Driven, ZERO Lip-Sync!):
     - Maps word-level narration timestamps directly to 30fps action triggers & 1-frame expression swaps
       (characters NEVER flap mouths for narration — expressions respond strictly to story actions!).
  2. SmartRicksCamera:
     - Composable per-frame baked camera rail (linear truck/dolly, smootherstep glide, ease-out brake,
       continuous 0.14%/f push-in creep, 6-7f alternating-sign exponential Impact Kick, dynamic per-frame
       auto rack-focus Optical DOF, and Cycles shutter Motion Blur!).
     - GATE_P5_CAMERA_PATH: Automated verification of obstacle clearance, zero teleport jumps & safe head framing!
  3. Articulated Multi-Part Physics Helpers:
     - `make_articulated_v82_cannon` (separate hydraulic barrel recoil, carriage buck, wheel roll, muzzle/breech sockets)
     - `animate_cannon_shot` (3-layer flash PointLight + expanding orange-to-smoke blast + parabolic shell ejection + tiny gag mode)
     - `animate_gunner_reaction` (anticipation lean + 1f face swap + head/helmet blast jerk with planted feet!)
     - `animate_lantern_shockwave` (damped shockwave pendulum sway!)
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler
from bpy_extras.object_utils import world_to_camera_view

MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
if MOVIE_DIR not in sys.path:
    sys.path.insert(0, MOVIE_DIR)

import v6_core as v6
import v7_studio_engine as v7


# ==================== 1. WORD-SYNC ACTION DIRECTOR (ZERO LIP-SYNC!) ====================

class WordSyncActionDirector:
    """Binds narrator word timestamps (seconds) to 30fps story actions & 1-frame expression swaps.
    Rule: Single narrator drives the story — characters NEVER lip-sync; they only react to actions!"""

    def __init__(self, word_timeline, f_base=0, fps=30):
        """word_timeline: list of (word_str, time_sec_from_base) or dicts {'word':..., 't':...}."""
        self.fps = fps
        self.f_base = f_base
        self.words = []
        for item in word_timeline:
            if isinstance(item, dict):
                self.words.append((item["word"], float(item["t"])))
            else:
                self.words.append((str(item[0]), float(item[1])))

    def frame_of(self, match_word, occurrence=0, lead_frames=0):
        """Return exact 30fps frame for the Nth occurrence of `match_word`, shifted by `lead_frames`."""
        target = match_word.lower().strip(".,!?")
        seen = 0
        for w, t in self.words:
            if w.lower().strip(".,!?") == target:
                if seen == occurrence:
                    return self.f_base + int(round(t * self.fps)) + lead_frames
                seen += 1
        raise ValueError(f"Word '{match_word}' (occ={occurrence}) not found in narration timeline!")

    def bind_story_expressions(self, ch, action_faces):
        """Apply crisp 1-frame hard expression swaps (ZERO lip-sync!) to a V7/V8 Real-Lit character."""
        schedule = sorted(action_faces, key=lambda x: x[0])
        v6.key_face_schedule(ch, schedule)
        return schedule


# ==================== 2. SMART RICKS CAMERA ENGINE + GATE_P5_CAMERA_PATH ====================

def _smootherstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)


def _ease_out_cubic(t):
    t = max(0.0, min(1.0, t))
    u = 1.0 - t
    return 1.0 - u * u * u


def _ease_in_out_quad(t):
    t = max(0.0, min(1.0, t))
    return 2.0 * t * t if t < 0.5 else 1.0 - ((-2.0 * t + 2.0) ** 2) * 0.5


class SmartRicksCamera:
    """Subject-aware Ricks-Clips camera engine baked cleanly per frame at 30fps."""

    def __init__(self, name="V82_SmartCam", f_start=0, f_end=120):
        self.name = name
        self.f_start = f_start
        self.f_end = f_end
        self.segments = []
        self.kicks = []
        self.creep_rate_per_f = 0.0014   # Authentic ~0.14%/frame gentle zoom life during holds!
        self.focus_fn = None
        self.fstop = 2.8
        self.cam = None

    def add_segment(self, f0, f1, loc0, loc1, tgt0, tgt1, lens0=32.0, lens1=32.0,
                    roll0=0.0, roll1=0.0, curve="linear", creep_hold=False):
        """Append a continuous camera rail segment from frame f0 to f1."""
        self.segments.append({
            "f0": f0, "f1": f1,
            "loc0": Vector(loc0), "loc1": Vector(loc1),
            "tgt0": Vector(tgt0), "tgt1": Vector(tgt1),
            "lens0": float(lens0), "lens1": float(lens1),
            "roll0": float(roll0), "roll1": float(roll1),
            "curve": curve, "creep_hold": creep_hold,
        })

    def add_impact_kick(self, f_hit, amp_xy=0.036, amp_z=0.024, roll_deg=0.30, duration=7):
        """Ricks Clips signature 6-7 frame alternating-sign exponentially decaying Impact Kick."""
        self.kicks.append({
            "f_hit": int(f_hit),
            "amp_xy": float(amp_xy),
            "amp_z": float(amp_z),
            "roll_deg": float(roll_deg),
            "duration": int(duration),
        })

    def set_auto_rack_focus(self, focus_fn, fstop=2.8):
        """Provide `focus_fn(frame) -> Vector(world_xyz)` for automatic per-frame Optical DOF rack-focus."""
        self.focus_fn = focus_fn
        self.fstop = fstop

    def _eval_base(self, f):
        seg = self.segments[0]
        for s in self.segments:
            if s["f0"] <= f <= s["f1"]:
                seg = s
                break
            elif f > s["f1"]:
                seg = s
        span = max(1.0, float(seg["f1"] - seg["f0"]))
        u = max(0.0, min(1.0, (f - seg["f0"]) / span))
        if seg["curve"] == "smootherstep":
            t = _smootherstep(u)
        elif seg["curve"] == "ease_out":
            t = _ease_out_cubic(u)
        elif seg["curve"] == "ease_in_out":
            t = _ease_in_out_quad(u)
        else:
            t = u
        loc = seg["loc0"].lerp(seg["loc1"], t)
        tgt = seg["tgt0"].lerp(seg["tgt1"], t)
        lens = seg["lens0"] + (seg["lens1"] - seg["lens0"]) * t
        roll = seg["roll0"] + (seg["roll1"] - seg["roll0"]) * t
        if seg["creep_hold"]:
            df = max(0, f - seg["f0"])
            lens *= (1.0 + self.creep_rate_per_f * df)
        return loc, tgt, lens, roll

    def bake(self, sc, motion_blur=True, shutter=0.35, camera_locked_objs=None):
        """Bake camera location, rotation, lens, Impact Kicks & Auto Rack-Focus DOF at every 30fps frame!
        `camera_locked_objs`: optional list of (obj, offset_vec) whose X tracks camera X (e.g., moonlight reflector!)."""
        loc0, tgt0, lens0, roll0 = self._eval_base(self.f_start)
        cam = v6.make_camera(self.name, loc=loc0, target=tgt0, lens=lens0, roll_deg=roll0)
        cam.data.dof.use_dof = (self.focus_fn is not None)
        cam.data.dof.aperture_fstop = self.fstop
        cam.data.dof.aperture_blades = 6
        self.cam = cam

        if motion_blur:
            sc.render.use_motion_blur = True
            sc.render.motion_blur_shutter = shutter

        for f in range(self.f_start, self.f_end + 1):
            loc, tgt, lens, roll = self._eval_base(f)
            # Layer all active 6-7 frame alternating-sign exponential Impact Kicks
            for k in self.kicks:
                dt = f - k["f_hit"]
                if 0 <= dt < k["duration"]:
                    sgn = 1.0 if (dt % 2 == 0) else -1.0
                    dec = math.exp(-dt / 2.15)
                    loc = loc + Vector((sgn * k["amp_xy"] * dec, 0.0, sgn * k["amp_z"] * dec))
                    tgt = tgt + Vector((sgn * k["amp_xy"] * 0.4 * dec, 0.0, sgn * k["amp_z"] * 0.5 * dec))
                    roll += sgn * k["roll_deg"] * dec

            v6.key_camera_pose(cam, f, loc, tgt, lens=lens, roll_deg=roll)

            if self.focus_fn is not None:
                fp = Vector(self.focus_fn(f))
                cam.data.dof.focus_distance = max(0.5, (fp - loc).length)
                cam.data.dof.keyframe_insert(data_path="focus_distance", frame=f)

            if camera_locked_objs:
                for lobj, offset_fn in camera_locked_objs:
                    lpos, ltgt = offset_fn(loc)
                    lobj.location = Vector(lpos)
                    lobj.keyframe_insert(data_path="location", frame=f)
                    if ltgt is not None:
                        lobj.rotation_euler = (Vector(ltgt) - Vector(lpos)).to_track_quat('-Z', 'Y').to_euler()
                        lobj.keyframe_insert(data_path="rotation_euler", frame=f)
        return cam

    def audit_camera_path(self, sc, subject_track_fn=None, obstacle_names=None,
                          max_step_m=0.65, min_clear_m=0.22, step_f=4):
        """GATE_P5_CAMERA_PATH: Verifies zero camera-prop collisions, zero teleport jumps & safe subject framing!"""
        warnings = []
        obs_objs = []
        if obstacle_names:
            for o in bpy.data.objects:
                if o.type == 'MESH' and any(k in o.name for k in obstacle_names):
                    if not any(sk in o.name for sk in ("Mist", "Cloud", "Halo", "Vol", "Smoke", "Fire", "Plume", "Pop", "Eject", "Jet", "Spark")):
                        obs_objs.append(o)

        prev_loc = None
        deps = bpy.context.evaluated_depsgraph_get()
        for f in range(self.f_start, self.f_end + 1, step_f):
            sc.frame_set(f)
            bpy.context.view_layer.update()
            cloc = self.cam.matrix_world.translation.copy()
            if prev_loc is not None:
                step_per_f = (cloc - prev_loc).length / float(step_f)
                if step_per_f > max_step_m:
                    warnings.append(f"CAM_TELEPORT@f{f}: speed={step_per_f:.2f}m/f > {max_step_m}m/f!")
            prev_loc = cloc

            for obs in obs_objs:
                if obs.hide_viewport or obs.hide_render:
                    continue
                ev = obs.evaluated_get(deps)
                if not ev.data or len(ev.data.polygons) == 0:
                    continue
                inv = ev.matrix_world.inverted()
                hit, loc_l, _, _ = ev.closest_point_on_mesh(inv @ cloc)
                if hit:
                    d_w = (ev.matrix_world @ loc_l - cloc).length
                    if d_w < min_clear_m:
                        warnings.append(f"CAM_COLLISION@f{f}: {obs.name} dist={d_w:.2f}m < {min_clear_m}m!")

            if subject_track_fn is not None:
                subj_pt = subject_track_fn(f)
                if subj_pt is not None:
                    ndc = world_to_camera_view(sc, self.cam, Vector(subj_pt))
                    if ndc.z <= 0.2 or not (0.04 <= ndc.x <= 0.96 and 0.18 <= ndc.y <= 0.93):
                        warnings.append(f"CAM_FRAMING@f{f}: subject NDC=({ndc.x:.2f},{ndc.y:.2f},z={ndc.z:.1f}) out of safe frame!")

        if not warnings:
            print(f"GATE_P5_CAMERA_PATH[{self.name}]: PASS (0 collisions, 0 teleports, safe framing across f{self.f_start}..f{self.f_end}!)")
        else:
            for w in warnings:
                print(f"GATE_P5_CAMERA_PATH_FAIL[{self.name}]:", w)
        return warnings


# ==================== 3. ARTICULATED MULTI-PART CANNON + SYNCHRONIZED PHYSICS RIG ====================

def make_articulated_v82_cannon(name="V82_Cannon", loc=(0, 0, 0), rot_z=0.22, scale=1.10):
    """Articulated WW1 12-Spoke Field Artillery Cannon returning independent animatable sub-rigs:
      - `root`: whole carriage (bucks slightly back & pitches up on blast)
      - `barrel_assy`: hydraulic sliding barrel + recuperator + breech (kicks back -0.28m in 2f!)
      - `wheels`: [wheel_l, wheel_r] (roll slightly backward on recoil!)
      - `muzzle_world`: exact world tip of barrel (for muzzle flash light & blast plume)
      - `breech_world`: exact world breech coordinate (for lanyard IK & ejected shell arc!)"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler((0, 0, rot_z), 'XYZ')
    root.scale = (scale, scale, scale)

    wood_m = v6.make_hazed_matte(f"{name}_Wood", (0.24, 0.16, 0.09), rough=0.68, haze_amt=0.08)
    iron_m = v6.a.make_metal_mat(f"{name}_Iron", (0.14, 0.16, 0.19), 0.78, 0.34)
    tire_m = v6.a.make_metal_mat(f"{name}_TireSteel", (0.11, 0.12, 0.14), 0.85, 0.38)
    olive_m = v6.make_hazed_matte(f"{name}_Olive", (0.17, 0.20, 0.12), rough=0.58, haze_amt=0.08)

    wheels = []
    for wy in (-0.64, 0.64):
        wroot = bpy.data.objects.new(f"{name}_Wheel_{wy:+.2f}", None)
        bpy.context.collection.objects.link(wroot)
        wroot.parent = root
        wroot.location = (0.0, wy, 0.64)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.59, minor_radius=0.052, major_segments=28, minor_segments=10, location=(0, 0, 0))
        rim = bpy.context.active_object; rim.name = f"{name}_Rim_{wy:+.2f}"; rim.parent = wroot
        rim.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        for p in rim.data.polygons: p.use_smooth = True
        rim.data.materials.append(wood_m)

        bpy.ops.mesh.primitive_torus_add(major_radius=0.635, minor_radius=0.018, major_segments=28, minor_segments=8, location=(0, 0, 0))
        tire = bpy.context.active_object; tire.name = f"{name}_Tire_{wy:+.2f}"; tire.parent = wroot
        tire.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        for p in tire.data.polygons: p.use_smooth = True
        tire.data.materials.append(tire_m)

        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.115, depth=0.22, location=(0, 0, 0))
        hub = bpy.context.active_object; hub.name = f"{name}_Hub_{wy:+.2f}"; hub.parent = wroot
        hub.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        for p in hub.data.polygons: p.use_smooth = True
        hub.data.materials.append(iron_m)

        for si in range(12):
            ang = si / 12.0 * math.tau
            bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.022, depth=1.14, location=(0, 0, 0))
            sp = bpy.context.active_object; sp.name = f"{name}_Spoke_{si}"; sp.parent = wroot
            sp.rotation_euler = Euler((0, ang, 0), 'XYZ'); sp.data.materials.append(wood_m)
        wheels.append(wroot)

    # Axle + Gun Shield + Trail Beam (sloping cleanly DOWN-LEFT at rot_y=-0.28!) + Spade
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.055, depth=1.46, location=(0, 0, 0.64))
    ax = bpy.context.active_object; ax.name = f"{name}_Axle"; ax.parent = root
    ax.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ'); ax.data.materials.append(iron_m)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.24, 0, 1.04))
    sh = bpy.context.active_object; sh.name = f"{name}_Shield"; sh.parent = root
    sh.scale = (0.055, 1.24, 1.18); sh.rotation_euler = Euler((0, -0.14, 0), 'XYZ')
    bv = sh.modifiers.new("Bevel", 'BEVEL'); bv.width = 0.014; bv.segments = 2
    sh.data.materials.append(olive_m)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.12, 0, 0.36))
    trl = bpy.context.active_object; trl.name = f"{name}_Trail"; trl.parent = root
    trl.scale = (2.42, 0.17, 0.16); trl.rotation_euler = Euler((0, -0.28, 0), 'XYZ')
    bv2 = trl.modifiers.new("Bevel", 'BEVEL'); bv2.width = 0.012; bv2.segments = 2
    trl.data.materials.append(olive_m)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-2.26, 0, 0.09))
    spd = bpy.context.active_object; spd.name = f"{name}_TrailSpade"; spd.parent = root
    spd.scale = (0.22, 0.34, 0.18); spd.data.materials.append(tire_m)

    # INDEPENDENT HYDRAULIC SLIDING BARREL ASSEMBLY! (Slides along local -X during recoil!)
    barrel_assy = bpy.data.objects.new(f"{name}_BarrelAssy", None)
    bpy.context.collection.objects.link(barrel_assy)
    barrel_assy.parent = root
    barrel_assy.location = (0.0, 0.0, 0.0)

    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.115, radius2=0.072, depth=2.30, location=(0.82, 0, 0.96))
    brl = bpy.context.active_object; brl.name = f"{name}_Barrel"; brl.parent = barrel_assy
    brl.rotation_euler = Euler((0, math.pi / 2 - 0.11, 0), 'XYZ')
    for p in brl.data.polygons: p.use_smooth = True
    brl.data.materials.append(iron_m)

    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.068, depth=1.35, location=(0.55, 0, 0.80))
    rec = bpy.context.active_object; rec.name = f"{name}_Recuperator"; rec.parent = barrel_assy
    rec.rotation_euler = Euler((0, math.pi / 2 - 0.11, 0), 'XYZ')
    for p in rec.data.polygons: p.use_smooth = True
    rec.data.materials.append(olive_m)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.38, 0, 0.83))
    brc = bpy.context.active_object; brc.name = f"{name}_Breech"; brc.parent = barrel_assy
    brc.scale = (0.28, 0.24, 0.24); brc.data.materials.append(iron_m)

    bpy.context.view_layer.update()
    muzzle_w = root.matrix_world @ Vector((2.05, 0.0, 1.09))
    breech_w = root.matrix_world @ Vector((-0.42, -0.14, 0.88))
    return {
        "root": root, "barrel_assy": barrel_assy, "wheels": wheels,
        "base_loc": Vector(loc), "rot_z": rot_z, "scale": scale,
        "muzzle_world": muzzle_w, "breech_world": breech_w,
    }


def animate_cannon_shot(cannon, f_fire, blast_energy=1100.0, is_tiny_gag=False, seed=1):
    """Synchronized 4-layer artillery blast animation at frame `f_fire`:
      1. Hydraulic barrel recoil (-0.28m in 2f -> smooth 8f return) + carriage buck + wheel roll
      2. Dynamic Cycles muzzle flash PointLight (lights gunner, sandbags, smoke & wet mud!)
      3. Expanding glowing orange-to-smoke blast cloud right at barrel muzzle tip!
      4. Ejected spinning brass shell casing arcing from breech onto mud with 1 tiny settle bounce!"""
    root = cannon["root"]
    assy = cannon["barrel_assy"]
    base = cannon["base_loc"]
    rz = cannon["rot_z"]
    mz = cannon["muzzle_world"]
    br = cannon["breech_world"]
    fwd = Vector((math.cos(rz), math.sin(rz), 0.0))

    if is_tiny_gag:
        # Comical 3-frame TINY flame pop & 2cm twitch (ZERO carriage buck, ZERO shell ejection!)
        v6.key_loc(assy, f_fire - 1, (0.0, 0.0, 0.0))
        v6.key_loc(assy, f_fire,     (-0.06, 0.0, 0.0))
        v6.key_loc(assy, f_fire + 3, (0.0, 0.0, 0.0))

        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.14, location=mz + fwd * 0.08)
        pop = bpy.context.active_object; pop.name = f"{root.name}_TinyPop"
        pop.visible_shadow = False
        pop.data.materials.append(v6.a.make_emis_mat(f"{root.name}_PopEmis", (1.0, 0.72, 0.22), strength=16.0))
        v6.key_vis_tree(pop, f_fire - 1, False)
        v6.key_vis_tree(pop, f_fire,     True)
        v6.key_vis_tree(pop, f_fire + 3, False)
        v6.key_scale(pop, f_fire,     (0.85, 0.85, 0.85))
        v6.key_scale(pop, f_fire + 1, (1.15, 1.15, 1.15))
        v6.key_scale(pop, f_fire + 2, (0.65, 0.65, 0.65))

        pt = v6.add_point_light(f"{root.name}_TinyFlashPt", mz + fwd * 0.12, energy=0.0, col_rgb=(1.0, 0.68, 0.24), radius=0.08)
        for fi, en in [(f_fire - 1, 0.0), (f_fire, 110.0), (f_fire + 1, 75.0), (f_fire + 3, 0.0)]:
            pt.data.energy = en; pt.data.keyframe_insert(data_path="energy", frame=fi)
        return

    # 1. FULL ARTILLERY HYDRAULIC BARREL RECOIL + CARRIAGE BUCK + WHEEL ROLL!
    v6.key_loc(assy, f_fire - 1, (0.0, 0.0, 0.0))
    v6.key_loc(assy, f_fire + 1, (-0.30, 0.0, 0.0))
    v6.key_loc(assy, f_fire + 4, (-0.16, 0.0, 0.0))
    v6.key_loc(assy, f_fire + 10, (0.0, 0.0, 0.0))

    v6.key_loc(root, f_fire - 1, base)
    v6.key_loc(root, f_fire + 2, base - fwd * 0.11)
    v6.key_loc(root, f_fire + 9, base - fwd * 0.02)
    v6.key_rot(root, f_fire - 1, (0.0, 0.0, rz))
    v6.key_rot(root, f_fire + 2, (0.0, -0.042, rz))   # Barrel nose kicks slightly UP on blast!
    v6.key_rot(root, f_fire + 6, (0.0, 0.008, rz))    # Slight heavy slam settle!
    v6.key_rot(root, f_fire + 10, (0.0, 0.0, rz))

    for w in cannon["wheels"]:
        v6.key_rot(w, f_fire - 1, (0.0, 0.0, 0.0))
        v6.key_rot(w, f_fire + 2, (0.0, -0.14, 0.0))
        v6.key_rot(w, f_fire + 9, (0.0, -0.03, 0.0))

    # 2. REAL-TIME HIGH-ENERGY MUZZLE FLASH ILLUMINATION (lights wet mud puddle, sandbags, gunner & storm clouds!)
    pt = v6.add_point_light(f"{root.name}_MuzzleFlashPt", mz + fwd * 0.55, energy=0.0, col_rgb=(1.0, 0.58, 0.16), radius=0.68)
    for fi, en in [(f_fire - 1, 0.0), (f_fire, blast_energy * 2.6), (f_fire + 1, blast_energy * 1.9),
                   (f_fire + 3, blast_energy * 0.65), (f_fire + 6, blast_energy * 0.14), (f_fire + 9, 0.0)]:
        pt.data.energy = en; pt.data.keyframe_insert(data_path="energy", frame=fi)

    # 3A. REAL-WORLD JAGGED DIRECTIONAL MUZZLE FLAME JET + FLYING SPARKS (f_fire..f_fire+1!)
    jet_root = bpy.data.objects.new(f"{root.name}_MuzzleJet", None)
    bpy.context.collection.objects.link(jet_root)
    jet_root.location = mz
    jet_root.rotation_euler = Euler((0.0, -0.11, rz), 'XYZ')

    def _make_jet_mat(nm, col_rgb, em_str, power_edge=2.0):
        jm = bpy.data.materials.new(nm)
        jm.use_nodes = True; nt_j = jm.node_tree; nt_j.nodes.clear()
        oj = nt_j.nodes.new("ShaderNodeOutputMaterial")
        lw_j = nt_j.nodes.new("ShaderNodeLayerWeight"); lw_j.inputs["Blend"].default_value = 0.45
        inv_j = nt_j.nodes.new("ShaderNodeMath"); inv_j.operation = 'SUBTRACT'; inv_j.inputs[0].default_value = 1.0
        nt_j.links.new(lw_j.outputs["Facing"], inv_j.inputs[1])
        pw_j = nt_j.nodes.new("ShaderNodeMath"); pw_j.operation = 'POWER'; pw_j.inputs[1].default_value = power_edge
        nt_j.links.new(inv_j.outputs["Value"], pw_j.inputs[0])
        em_j = nt_j.nodes.new("ShaderNodeEmission"); em_j.inputs["Color"].default_value = (*col_rgb, 1.0); em_j.inputs["Strength"].default_value = em_str
        tr_j = nt_j.nodes.new("ShaderNodeBsdfTransparent")
        mx_j = nt_j.nodes.new("ShaderNodeMixShader")
        nt_j.links.new(pw_j.outputs["Value"], mx_j.inputs["Fac"])
        nt_j.links.new(tr_j.outputs["BSDF"], mx_j.inputs[1]); nt_j.links.new(em_j.outputs["Emission"], mx_j.inputs[2])
        nt_j.links.new(mx_j.outputs["Shader"], oj.inputs["Surface"])
        return jm

    core_jet_m = _make_jet_mat(f"{root.name}_JetWhiteGold", (1.0, 0.94, 0.70), 38.0, power_edge=1.6)
    outer_jet_m = _make_jet_mat(f"{root.name}_JetOrangeHalo", (1.0, 0.44, 0.06), 18.0, power_edge=2.8)

    # Sharp tapered fiery artillery spear shooting straight OUT of barrel bore (+X, 1.55m long)
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.14, radius2=0.012, depth=1.55, location=(0.76, 0, 0))
    j_in = bpy.context.active_object; j_in.name = f"{root.name}_JetCore"; j_in.parent = jet_root; j_in.visible_shadow = False
    j_in.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    for p in j_in.data.polygons: p.use_smooth = True
    j_in.data.materials.append(core_jet_m)

    # 3 secondary jagged fiery tongues fanning tightly around spear axis (real turbulent muzzle flash silhouette!)
    rng = random.Random(seed)
    for ti, (ty, tz, tlen) in enumerate([(0.0, 0.0, 1.65), (0.14, 0.10, 1.05), (-0.12, -0.09, 1.10)]):
        bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.22, radius2=0.02, depth=tlen, location=(tlen * 0.48, ty, tz))
        jt = bpy.context.active_object; jt.name = f"{root.name}_JetTongue_{ti}"; jt.parent = jet_root; jt.visible_shadow = False
        jt.rotation_euler = Euler((0, math.pi / 2 + tz * 0.9, ty * 0.9), 'XYZ')
        for p in jt.data.polygons: p.use_smooth = True
        jt.data.materials.append(outer_jet_m)

    # 10 hot golden spark streaks darting forward out of the muzzle cone!
    spark_m = v6.a.make_emis_mat(f"{root.name}_Sparks", (1.0, 0.86, 0.38), strength=28.0)
    for sp_i in range(10):
        ang_s = rng.uniform(0, math.tau)
        r_s = rng.uniform(0.14, 0.62)
        lx = rng.uniform(0.55, 2.05)
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.011, depth=rng.uniform(0.24, 0.50),
                                            location=(lx, math.cos(ang_s) * r_s, math.sin(ang_s) * r_s))
        sp_o = bpy.context.active_object; sp_o.name = f"{root.name}_Spark_{sp_i}"; sp_o.parent = jet_root
        sp_o.visible_shadow = False
        sp_o.rotation_euler = Euler((0, math.pi / 2 + rng.uniform(-0.26, 0.26), rng.uniform(-0.26, 0.26)), 'XYZ')
        sp_o.data.materials.append(spark_m)

    # Crisp 2-frame blazing flash (f_fire & f_fire+1 -> gone by f_fire+2, leaving pure billowing smoke!)
    v6.key_vis_tree(jet_root, f_fire - 1, False)
    v6.key_vis_tree(jet_root, f_fire,     True)
    v6.key_vis_tree(jet_root, f_fire + 2, False)
    v6.key_scale(jet_root, f_fire,     (1.15, 1.0, 1.0))
    v6.key_scale(jet_root, f_fire + 1, (1.32, 1.15, 1.15))

    # 3B. TRUE LOCALIZED 3D VOLUMETRIC GUNPOWDER SMOKE PLUME (ZERO onion rings, ZERO sky grain, REAL fire scattering!)
    # Single compact bounding cube right at the muzzle tip filled with procedural 3D turbulent billowing cloud density!
    vol_m = bpy.data.materials.new(f"{root.name}_VolGunpowderSmoke")
    vol_m.use_nodes = True; nt = vol_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")

    # Center Object coords (-0.5..+0.5) -> spherical radial distance^2 falloff so cloud NEVER touches cube walls!
    vec_len = nt.nodes.new("ShaderNodeVectorMath"); vec_len.operation = 'LENGTH'
    nt.links.new(tc.outputs["Object"], vec_len.inputs[0])
    rad_mr = nt.nodes.new("ShaderNodeMapRange"); rad_mr.interpolation_type = 'SMOOTHSTEP'
    rad_mr.inputs["From Min"].default_value = 0.08; rad_mr.inputs["From Max"].default_value = 0.48
    rad_mr.inputs["To Min"].default_value = 1.0; rad_mr.inputs["To Max"].default_value = 0.0; rad_mr.clamp = True
    nt.links.new(vec_len.outputs["Value"], rad_mr.inputs["Value"])

    # Multi-octave turbulent 3D cloud billows (distorted wispy real gunpowder smoke!)
    n_vol = nt.nodes.new("ShaderNodeTexNoise")
    n_vol.inputs["Scale"].default_value = 3.8; n_vol.inputs["Detail"].default_value = 8.0
    n_vol.inputs["Roughness"].default_value = 0.62; n_vol.inputs["Distortion"].default_value = 0.95
    nt.links.new(tc.outputs["Object"], n_vol.inputs["Vector"])
    n_mr = nt.nodes.new("ShaderNodeMapRange"); n_mr.interpolation_type = 'SMOOTHSTEP'
    n_mr.inputs["From Min"].default_value = 0.32; n_mr.inputs["From Max"].default_value = 0.72; n_mr.clamp = True
    nt.links.new(n_vol.outputs["Fac"], n_mr.inputs["Value"])

    # Density = spherical_mask * cloud_noise * animated_density_strength
    d_mul1 = nt.nodes.new("ShaderNodeMath"); d_mul1.operation = 'MULTIPLY'
    nt.links.new(rad_mr.outputs["Result"], d_mul1.inputs[0]); nt.links.new(n_mr.outputs["Result"], d_mul1.inputs[1])
    d_mul2 = nt.nodes.new("ShaderNodeMath"); d_mul2.operation = 'MULTIPLY'; d_mul2.inputs[1].default_value = 0.0
    nt.links.new(d_mul1.outputs["Value"], d_mul2.inputs[0])

    # Internal fiery core glow only near center (`r < 0.28`) fading in 3 frames -> pure moonlit white-grey smoke!
    fire_mr = nt.nodes.new("ShaderNodeMapRange"); fire_mr.interpolation_type = 'SMOOTHSTEP'
    fire_mr.inputs["From Min"].default_value = 0.05; fire_mr.inputs["From Max"].default_value = 0.30
    fire_mr.inputs["To Min"].default_value = 1.0; fire_mr.inputs["To Max"].default_value = 0.0; fire_mr.clamp = True
    nt.links.new(vec_len.outputs["Value"], fire_mr.inputs["Value"])
    em_mul = nt.nodes.new("ShaderNodeMath"); em_mul.operation = 'MULTIPLY'; em_mul.inputs[1].default_value = 0.0
    nt.links.new(fire_mr.outputs["Result"], em_mul.inputs[0])

    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (0.76, 0.79, 0.86, 1.0)     # Realistic silver-white gunpowder smoke!
    vol.inputs["Anisotropy"].default_value = 0.35
    vol.inputs["Emission Color"].default_value = (1.0, 0.50, 0.12, 1.0)
    nt.links.new(d_mul2.outputs["Value"], vol.inputs["Density"])
    nt.links.new(em_mul.outputs["Value"], vol.inputs["Emission Strength"])
    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])

    # Keyframe density & internal fire glow: dense fiery jet (f+0..f+2) -> rolling pale smoke (f+3..f+12) -> fade!
    for fi, dens_v, em_v in [
        (f_fire - 1, 0.0, 0.0),
        (f_fire,     3.4, 8.5),
        (f_fire + 1, 3.8, 5.2),
        (f_fire + 2, 3.2, 1.4),
        (f_fire + 4, 2.4, 0.0),
        (f_fire + 8, 1.3, 0.0),
        (f_fire + 13, 0.0, 0.0),
    ]:
        d_mul2.inputs[1].default_value = dens_v
        d_mul2.inputs[1].keyframe_insert(data_path="default_value", frame=fi)
        em_mul.inputs[1].default_value = em_v
        em_mul.inputs[1].keyframe_insert(data_path="default_value", frame=fi)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=mz + fwd * 0.45)
    v_box = bpy.context.active_object; v_box.name = f"{root.name}_SmokeVolDomain"
    v_box.rotation_euler = Euler((0.0, -0.11, rz), 'XYZ')
    v_box.visible_shadow = False
    v_box.data.materials.append(vol_m)

    # Plume rockets forward out of muzzle along +X while expanding & drifting upward!
    v6.key_vis_tree(v_box, f_fire - 1, False)
    v6.key_vis_tree(v_box, f_fire,     True)
    v6.key_vis_tree(v_box, f_fire + 14, False)
    v6.key_loc(v_box, f_fire,      mz + fwd * 0.55)
    v6.key_loc(v_box, f_fire + 3,  mz + fwd * 1.45 + Vector((0, 0, 0.25)))
    v6.key_loc(v_box, f_fire + 13, mz + fwd * 2.40 + Vector((0, 0, 0.95)))
    v6.key_scale(v_box, f_fire,      (1.8, 1.1, 1.1))
    v6.key_scale(v_box, f_fire + 3,  (3.4, 2.2, 2.3))
    v6.key_scale(v_box, f_fire + 13, (4.8, 3.4, 3.6))

    # 4. EJECTED SPINNING BRASS SHELL CASING ARCING FROM BREECH ONTO WET MUD!
    brass_m = v6.a.make_metal_mat(f"{root.name}_EjectBrass", (0.90, 0.68, 0.22), 0.88, 0.22)
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.028, depth=0.26, location=br)
    sh = bpy.context.active_object; sh.name = f"{root.name}_EjectShell"; sh.data.materials.append(brass_m)
    land = Vector((br.x - 0.55 - rng.uniform(0.0, 0.25), br.y - 0.55, 0.028))
    v6.key_vis_tree(sh, f_fire + 1, False)
    v6.key_vis_tree(sh, f_fire + 2, True)
    for dt_s, frac, arc_z, spin in [(2, 0.0, 0.0, 0.0), (5, 0.38, 0.42, 1.8), (9, 0.82, 0.16, 3.6),
                                    (12, 1.0, 0.0, 4.7), (14, 1.05, 0.08, 5.1), (16, 1.08, 0.0, 5.2)]:
        p_s = br.lerp(land, min(1.0, frac))
        p_s.z = max(0.028, p_s.z + arc_z)
        if frac > 1.0:
            p_s.x -= (frac - 1.0) * 0.6
        v6.key_loc(sh, f_fire + dt_s, p_s)
        v6.key_rot(sh, f_fire + dt_s, (math.pi / 2 + 0.35 * (1.0 - min(1.0, frac)), spin * 0.25, spin))


def animate_gunner_reaction(ch, f_fire):
    """Animate artillery gunner Anticipation (-5f) -> Blast Head/Helmet Recoil (+0..+7f) with planted feet!"""
    hip = ch["hip"]
    head = ch["head"]
    helm = ch.get("helmet")

    # Hip lean: slight pull-back anticipation before shot -> brief shock recoil -> recover
    v6.key_rot(hip, f_fire - 8, (0.0, 0.0, 0.0))
    v6.key_rot(hip, f_fire - 3, (0.0, -0.07, 0.0))
    v6.key_rot(hip, f_fire + 1, (0.0, -0.13, 0.0))
    v6.key_rot(hip, f_fire + 7, (0.0, -0.02, 0.0))

    # Head tilt jerk on impact
    v6.key_rot(head, f_fire - 6, (0.0, 0.0, 0.0))
    v6.key_rot(head, f_fire - 2, (-0.06, -0.04, 0.0))
    v6.key_rot(head, f_fire + 1, (0.10, -0.10, 0.0))
    v6.key_rot(head, f_fire + 4, (-0.04, 0.03, 0.0))
    v6.key_rot(head, f_fire + 8, (0.0, 0.0, 0.0))

    # Subtle 3cm Brodie helmet shock pop & settle (classic Ricks tactile detail!)
    if helm is not None:
        hloc0 = helm.location.copy()
        v6.key_loc(helm, f_fire - 1, hloc0)
        v6.key_loc(helm, f_fire + 1, hloc0 + Vector((0.0, 0.0, 0.045)))
        v6.key_loc(helm, f_fire + 4, hloc0)


def animate_lantern_shockwave(pivot_obj, f_fire, amp_deg=6.0):
    """Damped pendulum swing on hanging oil lantern triggered by cannon blast shockwave."""
    v6.key_rot(pivot_obj, f_fire - 1, (0.0, 0.0, 0.0))
    for i, (dt, mult) in enumerate([(2, 1.0), (6, -0.72), (10, 0.45), (14, -0.22), (18, 0.0)]):
        v6.key_rot(pivot_obj, f_fire + dt, (0.0, math.radians(amp_deg * mult), 0.0))
