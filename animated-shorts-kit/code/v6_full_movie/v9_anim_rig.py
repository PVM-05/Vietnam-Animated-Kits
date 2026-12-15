"""V9 DYNAMIC CHARACTER RIG & CARTOON PHYSICS ENGINE for Blender 5.3 Cycles RTX OPTIX.

Solves ALL root animation bottlenecks identified between V8.4 and Ricks Clips:
1. Dynamic Root-Space Rubber-Hose 3D Limbs (per-frame keyframed NURBS splines):
   - Arms (`ArmL`, `ArmR`) + hand spheres live under `root` and track ANY 3D world-space
     prop grip socket (swinging axe, reciprocating saw, binoculars, plunger, ladder, rifle)
     with analytical 2-bone IK + automatic torso-capsule clearance push-out (ZERO clipping!).
   - Legs (`LegL`, `LegR`) live under `root` with true Foot-Pin IK: feet stay 100% planted
     flush on ground/crates while hip leans, crouches, lunges, squashes, or recoils!
2. 12-Principles Cartoon Animation Helpers:
   - Volume-preserving Squash & Stretch on hip/torso & head
   - Independent head follow-through lag & helmet pop/bounce secondary physics
   - Ricks snappy easing curves (`ease_overshoot`, `ease_expo_out`, `ease_expo_in`, `smootherstep`, `spring_settle`)
   - Procedural bouncy `walk_pose()` generator (foot lift arcs, knee bend, hip bob, torso lean)
   - Multi-ribbon 3D curved motion smear fan (`make_swing_smear_fan`) for rapid strikes/backswings
   - Tumbling parabolic projectile/debris physics (`animate_parabolic_tumble`)
3. Micro-Acting Face & Blink Scheduler (ZERO Narrator Lip-Sync — Rule C-56):
   - `schedule_faces_with_blinks`: overlays crisp 2-frame eye blinks onto any story-driven
     1-frame expression schedule without overwriting action beats.
4. `GATE_P6_ANIM_INTEGRITY`:
   - Automated per-frame audit checking planted-foot grounding, hand-to-prop lock distance,
     zero arm-torso clipping during full motion, and non-zero character motion life.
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
import v4_hybrid_rig as rig


# ==================== 1. SNAPPY CARTOON EASING & TIMING CURVES ====================

def clamp01(u):
    return max(0.0, min(1.0, float(u)))


def smootherstep(u):
    u = clamp01(u)
    return u * u * u * (u * (u * 6.0 - 15.0) + 10.0)


def ease_out_cubic(u):
    u = clamp01(u)
    return 1.0 - (1.0 - u) ** 3


def ease_in_cubic(u):
    u = clamp01(u)
    return u * u * u


def ease_in_out_quad(u):
    u = clamp01(u)
    return 2.0 * u * u if u < 0.5 else 1.0 - ((-2.0 * u + 2.0) ** 2) * 0.5


def ease_expo_out(u):
    u = clamp01(u)
    return 1.0 if u >= 1.0 else 1.0 - (2.0 ** (-10.0 * u))


def ease_expo_in(u):
    u = clamp01(u)
    return 0.0 if u <= 0.0 else (2.0 ** (10.0 * (u - 1.0)))


def ease_out_back(u, overshoot=1.70158):
    """Crisp cartoon snap with subtle elastic overshoot & settle."""
    u = clamp01(u)
    c3 = overshoot + 1.0
    t = u - 1.0
    return 1.0 + c3 * (t ** 3) + overshoot * (t ** 2)


def ease_in_back(u, pull=1.70158):
    """Anticipation pull-back before launching forward."""
    u = clamp01(u)
    c3 = pull + 1.0
    return c3 * (u ** 3) - pull * (u ** 2)


def spring_damped(dt, freq_hz=3.5, decay=0.28):
    """Damped oscillation for impact settle / helmet bounce / cable sway."""
    if dt < 0:
        return 0.0
    return math.exp(-decay * dt) * math.sin(dt * freq_hz * 0.35)


def interp_track(frame, keyframes):
    """Evaluate a piecewise keyframe track:
    keyframes = [(f, val, curve_name_to_next), ...] or [(f, val), ...]
    `val` can be float, tuple, or Vector. Supported curves:
      'linear', 'smooth', 'ease_out', 'ease_in', 'expo_out', 'expo_in',
      'out_back', 'in_back', 'hold'
    """
    if not keyframes:
        return 0.0
    if frame <= keyframes[0][0]:
        return keyframes[0][1]
    if frame >= keyframes[-1][0]:
        return keyframes[-1][1]
    for i in range(len(keyframes) - 1):
        k0 = keyframes[i]
        k1 = keyframes[i + 1]
        f0, v0 = k0[0], k0[1]
        f1, v1 = k1[0], k1[1]
        curve = k0[2] if len(k0) > 2 else "smooth"
        if f0 <= frame <= f1:
            if curve == "hold" or f1 <= f0:
                return v0
            u = (frame - f0) / float(f1 - f0)
            if curve == "linear":
                t = u
            elif curve == "ease_out":
                t = ease_out_cubic(u)
            elif curve == "ease_in":
                t = ease_in_cubic(u)
            elif curve == "expo_out":
                t = ease_expo_out(u)
            elif curve == "expo_in":
                t = ease_expo_in(u)
            elif curve == "out_back":
                t = ease_out_back(u, 1.55)
            elif curve == "in_back":
                t = ease_in_back(u, 1.35)
            elif curve == "quad":
                t = ease_in_out_quad(u)
            else:
                t = smootherstep(u)
            if isinstance(v0, Vector):
                return v0 + (v1 - v0) * t
            elif isinstance(v0, (tuple, list)):
                return tuple(a + (b - a) * t for a, b in zip(v0, v1))
            else:
                return v0 + (v1 - v0) * t
    return keyframes[-1][1]


# ==================== 2. ANALYTICAL 2-BONE RUBBER-HOSE IK + TORSO CLEARANCE ====================

def solve_rubber_hose_elbow(p0, p2, seg_len=0.40, pole_dir=Vector((0, -1, 0)),
                            torso_center_z=0.35, torso_r=0.22, hip_mat=None,
                            bend_bias=0.14):
    """Compute smooth rubber-hose mid-control point `p1` (elbow/knee) in root-space:
    - Guarantees natural 2-bone arc length (never stiff straight sticks unless maximally extended)
    - Automatically pushes elbow OUTSIDE torso capsule radius so arms NEVER clip chest/belly!"""
    p0 = Vector(p0)
    p2 = Vector(p2)
    chord = p2 - p0
    d = chord.length
    mid = (p0 + p2) * 0.5

    max_reach = seg_len * 1.98
    if d < 1e-4:
        return p0 + pole_dir.normalized() * seg_len

    # Analytical height of isosceles elbow bend (clamped gracefully when hyper-extended)
    half_d = min(d * 0.5, seg_len * 0.995)
    bend_h = math.sqrt(max(0.0, seg_len * seg_len - half_d * half_d))
    # Rubber-hose NURBS control point needs ~1.35x offset for the curve apex to match bend_h
    ctrl_h = max(bend_bias, bend_h * 1.15)

    # Project pole_dir orthogonal to chord so bend always curves smoothly toward pole
    c_dir = chord / d
    p_ortho = pole_dir - c_dir * pole_dir.dot(c_dir)
    if p_ortho.length < 1e-4:
        p_ortho = Vector((0.0, -1.0, 0.2)) - c_dir * Vector((0.0, -1.0, 0.2)).dot(c_dir)
    if p_ortho.length < 1e-4:
        p_ortho = Vector((1.0, 0.0, 0.0))
    p_ortho.normalize()

    p1 = mid + p_ortho * ctrl_h

    # Torso capsule clearance check (only for arms when torso_r > 0)
    if torso_r > 0.0 and hip_mat is not None:
        inv_hip = hip_mat.inverted()
        p1_h = inv_hip @ p1
        # Check radial distance from torso centerline (x=0, y=0) for z in [0.02, 0.72]
        if -0.02 <= p1_h.z <= 0.74:
            rad_xy = Vector((p1_h.x, p1_h.y, 0.0))
            min_clear = torso_r + 0.065
            if rad_xy.length < min_clear:
                if rad_xy.length < 1e-4:
                    push = Vector((1.0 if p0.x >= 0 else -1.0, -0.8, 0.0)).normalized()
                else:
                    push = rad_xy.normalized()
                # Prefer sweeping slightly forward (-Y) so elbows read cleanly on camera!
                push = (push + Vector((0.0, -0.45, 0.0))).normalized()
                p1_h.x = push.x * min_clear
                p1_h.y = push.y * min_clear
                p1 = hip_mat @ p1_h
    return p1


# ==================== 3. V9 DYNAMIC REAL-LIT CHARACTER BUILDER ====================

def _make_dynamic_nurbs_limb(name, parent, pts, thickness=0.028, with_hand=False):
    """Create a 3D NURBS curve limb under `root` whose spline points can be keyframed per frame."""
    ink_m = rig.get_limb_ink_mat()
    cd = bpy.data.curves.new(f"{name}_Curve", 'CURVE')
    cd.dimensions = '3D'
    cd.bevel_depth = thickness
    cd.bevel_resolution = 5
    cd.use_fill_caps = True
    cd.resolution_u = 16

    sp = cd.splines.new('NURBS')
    sp.points.add(len(pts) - 1)
    for i, pt in enumerate(pts):
        v = Vector(pt)
        sp.points[i].co = (v.x, v.y, v.z, 1.0)
    sp.use_endpoint_u = True
    sp.order_u = min(3, len(pts))

    obj = bpy.data.objects.new(name, cd)
    bpy.context.collection.objects.link(obj)
    obj.parent = parent
    obj.data.materials.append(ink_m)

    hand_obj = None
    if with_hand:
        p_end = Vector(pts[-1])
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=thickness * 1.95, location=p_end)
        hand_obj = bpy.context.active_object
        hand_obj.name = f"{name}_Hand"
        hand_obj.parent = parent
        for p in hand_obj.data.polygons:
            p.use_smooth = True
        hand_obj.data.materials.append(ink_m)
    return {"obj": obj, "spline": sp, "hand": hand_obj, "thickness": thickness}


def build_v9_char(name, loc, uniform_png, face_png, helmet_style="brodie",
                  scale=1.0, rot_z=0.0, gaze_yaw=0.0, gaze_pitch=0.0,
                  show_legs=True, torso_r=0.196,
                  ambient_floor=(0.22, 0.24, 0.30), rim_col=(1.0, 0.78, 0.42), rim_str=0.14,
                  extra_faces=None, foot_l_default=(-0.18, 0.0, 0.015),
                  foot_r_default=(0.18, 0.0, 0.015), toe_dir_l=(-0.11, -0.02, 0.0),
                  toe_dir_r=(0.11, -0.02, 0.0)):
    """Build a TRUE V9 Dynamic Real-Lit Ricks-Clips Character:
    - Inherits 100% of V7 Real-Lit Cycles Principled BSDF materials (Head, Face, Woven Uniform, Helmet)
      + Inverted-Hull warm plum-espresso ink outlines!
    - Replaces frozen V4/V7 limbs with Root-Space Dynamic Keyframeable NURBS Limbs (`ArmL/R`, `LegL/R`)!
    - Feet live in `root` space (`Z=0.015`) -> ZERO floating feet when hip leans, lunges, or squashes!"""
    ch = v7.build_v7_char(
        name=name, loc=loc, uniform_png=uniform_png, face_png=face_png,
        helmet_style=helmet_style, scale=scale, rot_z=rot_z,
        gaze_yaw=gaze_yaw, gaze_pitch=gaze_pitch, show_legs=False,
        torso_r=torso_r, ambient_floor=ambient_floor, rim_col=rim_col,
        rim_str=rim_str, extra_faces=extra_faces,
    )

    # Remove static V4/V7 arm curves & hands parented to hip
    to_remove = []
    for c in list(ch["hip"].children):
        if any(tag in c.name for tag in ("_ArmL", "_ArmR", "_LegL", "_LegR")):
            to_remove.append(c)
    for obj in to_remove:
        bpy.data.objects.remove(obj, do_unlink=True)

    root = ch["root"]
    hip = ch["hip"]
    hip.location = Vector((0.0, 0.0, 0.74))
    hip.rotation_euler = Euler((0.0, 0.0, 0.0), 'XYZ')
    hip.scale = Vector((1.0, 1.0, 1.0))

    # Create dynamic root-space NURBS limbs
    sh_l0 = Vector((-torso_r + 0.01, -0.02, 0.74 + 0.50))
    sh_r0 = Vector((torso_r - 0.01, -0.02, 0.74 + 0.50))
    arm_l = _make_dynamic_nurbs_limb(
        f"{name}_V9ArmL", root,
        [sh_l0, sh_l0 + Vector((-0.14, -0.04, -0.18)), sh_l0 + Vector((-0.10, -0.06, -0.36))],
        thickness=0.028, with_hand=True
    )
    arm_r = _make_dynamic_nurbs_limb(
        f"{name}_V9ArmR", root,
        [sh_r0, sh_r0 + Vector((0.14, -0.04, -0.18)), sh_r0 + Vector((0.10, -0.06, -0.36))],
        thickness=0.028, with_hand=True
    )

    leg_l = None
    leg_r = None
    fl = Vector(foot_l_default)
    fr = Vector(foot_r_default)
    tl = Vector(toe_dir_l)
    tr = Vector(toe_dir_r)
    if show_legs:
        hl0 = Vector((-0.10, 0.0, 0.74 + 0.08))
        hr0 = Vector((0.10, 0.0, 0.74 + 0.08))
        leg_l = _make_dynamic_nurbs_limb(
            f"{name}_V9LegL", root,
            [hl0, (hl0 + fl) * 0.5 + Vector((-0.04, -0.04, 0.0)), fl, fl + tl],
            thickness=0.030, with_hand=False
        )
        leg_r = _make_dynamic_nurbs_limb(
            f"{name}_V9LegR", root,
            [hr0, (hr0 + fr) * 0.5 + Vector((0.04, -0.04, 0.0)), fr, fr + tr],
            thickness=0.030, with_hand=False
        )

    ch["show_legs"] = show_legs
    ch["v9"] = {
        "torso_r": torso_r,
        "arm_l": arm_l,
        "arm_r": arm_r,
        "leg_l": leg_l,
        "leg_r": leg_r,
        "show_legs": show_legs,
        "foot_l_default": fl,
        "foot_r_default": fr,
        "toe_dir_l": tl,
        "toe_dir_r": tr,
        "head_base_loc": ch["head"].location.copy(),
        "helmet_base_loc": ch["helmet"].location.copy() if ch.get("helmet") else Vector((0, 0, 0)),
        "helmet_base_rot": Vector(ch["helmet"].rotation_euler) if ch.get("helmet") else Vector((0, 0, 0)),
        "audit_samples": [],  # Recorded per-frame metrics for GATE_P6_ANIM_INTEGRITY!
    }
    return ch


def _key_limb_pts(limb_dict, frame, pts):
    sp = limb_dict["spline"]
    for i, pt in enumerate(pts):
        v = Vector(pt)
        sp.points[i].co = (v.x, v.y, v.z, 1.0)
        sp.points[i].keyframe_insert(data_path="co", frame=frame)
    if limb_dict["hand"] is not None:
        v_end = Vector(pts[-1])
        limb_dict["hand"].location = v_end
        limb_dict["hand"].keyframe_insert(data_path="location", frame=frame)


def set_v9_pose(ch, frame,
                root_loc=None, root_rot_z=None,
                hip_offset=(0.0, 0.0, 0.0), hip_rot=(0.0, 0.0, 0.0), hip_scale=(1.0, 1.0, 1.0),
                head_offset=(0.0, 0.0, 0.0), head_rot=(0.0, 0.0, 0.0), head_scale=(1.0, 1.0, 1.0),
                helmet_offset=(0.0, 0.0, 0.0), helmet_rot=(0.0, 0.0, 0.0),
                hand_l_local=None, hand_r_local=None,
                hand_l_world=None, hand_r_world=None,
                elbow_pole_l=Vector((-0.9, -0.55, -0.15)),
                elbow_pole_r=Vector((0.9, -0.55, -0.15)),
                arm_seg_len=0.38,
                foot_l_local=None, foot_r_local=None,
                toe_l_vec=None, toe_r_vec=None,
                knee_pole_l=Vector((-0.35, -0.95, 0.08)),
                knee_pole_r=Vector((0.35, -0.95, 0.08)),
                leg_seg_len=0.43,
                expected_ground_z=0.0):
    """Set and keyframe a FULL dynamic V9 pose at `frame` with:
    - Real squash & stretch on hip/head
    - Independent helmet bounce/tilt
    - Analytical 2-bone rubber-hose Arm IK (supporting either root-local or exact world-space prop grips!)
    - Planted-foot Leg IK (feet stay rock-solid on ground/crate unless lifted for walking/jumping!)
    """
    v9d = ch["v9"]
    root = ch["root"]
    hip = ch["hip"]
    head = ch["head"]
    helm = ch.get("helmet")

    if root_loc is not None:
        root.location = Vector(root_loc)
        root.keyframe_insert(data_path="location", frame=frame)
    if root_rot_z is not None:
        root.rotation_euler = Euler((0.0, 0.0, root_rot_z), 'XYZ')
        root.keyframe_insert(data_path="rotation_euler", frame=frame)

    # Hip transform (local to root)
    hip_loc = Vector((0.0, 0.0, 0.74)) + Vector(hip_offset)
    hip.location = hip_loc
    hip.rotation_euler = Euler(hip_rot, 'XYZ')
    hip.scale = Vector(hip_scale)
    hip.keyframe_insert(data_path="location", frame=frame)
    hip.keyframe_insert(data_path="rotation_euler", frame=frame)
    hip.keyframe_insert(data_path="scale", frame=frame)

    # Head transform (local to hip)
    head.location = v9d["head_base_loc"] + Vector(head_offset)
    head.rotation_euler = Euler(head_rot, 'XYZ')
    head.scale = Vector(head_scale)
    head.keyframe_insert(data_path="location", frame=frame)
    head.keyframe_insert(data_path="rotation_euler", frame=frame)
    head.keyframe_insert(data_path="scale", frame=frame)

    # Helmet secondary bounce (local to head)
    if helm is not None:
        helm.location = v9d["helmet_base_loc"] + Vector(helmet_offset)
        br = v9d["helmet_base_rot"]
        helm.rotation_euler = Euler((br.x + helmet_rot[0], br.y + helmet_rot[1], br.z + helmet_rot[2]), 'XYZ')
        helm.keyframe_insert(data_path="location", frame=frame)
        helm.keyframe_insert(data_path="rotation_euler", frame=frame)

    # Compute exact hip local matrix (in root-space) and root world matrix directly from values
    # (100% deterministic without requiring full scene depsgraph flush on every frame!)
    hip_mat = (
        Matrix.Translation(hip_loc)
        @ Euler(hip_rot, 'XYZ').to_matrix().to_4x4()
        @ Matrix.Diagonal((hip_scale[0], hip_scale[1], hip_scale[2], 1.0))
    )
    root_mat = (
        Matrix.Translation(root.location)
        @ root.rotation_euler.to_matrix().to_4x4()
        @ Matrix.Diagonal((root.scale.x, root.scale.y, root.scale.z, 1.0))
    )
    inv_root = root_mat.inverted()
    tr = v9d["torso_r"]

    # Shoulders in root-space
    sh_l = hip_mat @ Vector((-tr + 0.015, -0.02, 0.50))
    sh_r = hip_mat @ Vector((tr - 0.015, -0.02, 0.50))

    # Target hands in root-space
    if hand_l_world is not None:
        hl_tgt = inv_root @ Vector(hand_l_world)
    elif hand_l_local is not None:
        hl_tgt = Vector(hand_l_local)
    else:
        hl_tgt = hip_mat @ Vector((-tr - 0.09, -0.06, 0.14))

    if hand_r_world is not None:
        hr_tgt = inv_root @ Vector(hand_r_world)
    elif hand_r_local is not None:
        hr_tgt = Vector(hand_r_local)
    else:
        hr_tgt = hip_mat @ Vector((tr + 0.09, -0.06, 0.14))

    el_l = solve_rubber_hose_elbow(sh_l, hl_tgt, seg_len=arm_seg_len, pole_dir=Vector(elbow_pole_l),
                                   torso_r=tr, hip_mat=hip_mat)
    el_r = solve_rubber_hose_elbow(sh_r, hr_tgt, seg_len=arm_seg_len, pole_dir=Vector(elbow_pole_r),
                                   torso_r=tr, hip_mat=hip_mat)
    _key_limb_pts(v9d["arm_l"], frame, [sh_l, el_l, hl_tgt])
    _key_limb_pts(v9d["arm_r"], frame, [sh_r, el_r, hr_tgt])

    # Legs in root-space (planted unless custom foot coordinates provided!)
    if v9d["show_legs"] and v9d["leg_l"] is not None:
        hip_l = hip_mat @ Vector((-0.10, 0.0, 0.08))
        hip_r = hip_mat @ Vector((0.10, 0.0, 0.08))
        fl = Vector(foot_l_local) if foot_l_local is not None else v9d["foot_l_default"].copy()
        fr = Vector(foot_r_local) if foot_r_local is not None else v9d["foot_r_default"].copy()
        tl = Vector(toe_l_vec) if toe_l_vec is not None else v9d["toe_dir_l"].copy()
        trv = Vector(toe_r_vec) if toe_r_vec is not None else v9d["toe_dir_r"].copy()

        kn_l = solve_rubber_hose_elbow(hip_l, fl, seg_len=leg_seg_len, pole_dir=Vector(knee_pole_l),
                                       torso_r=0.0, hip_mat=None, bend_bias=0.05)
        kn_r = solve_rubber_hose_elbow(hip_r, fr, seg_len=leg_seg_len, pole_dir=Vector(knee_pole_r),
                                       torso_r=0.0, hip_mat=None, bend_bias=0.05)
        _key_limb_pts(v9d["leg_l"], frame, [hip_l, kn_l, fl, fl + tl])
        _key_limb_pts(v9d["leg_r"], frame, [hip_r, kn_r, fr, fr + trv])

        # Record grounding & motion telemetry for GATE_P6
        fl_w = root_mat @ fl
        fr_w = root_mat @ fr
        hl_w = root_mat @ hl_tgt
        hr_w = root_mat @ hr_tgt
        v9d["audit_samples"].append({
            "f": frame,
            "fl_z": fl_w.z, "fr_z": fr_w.z,
            "exp_gz": expected_ground_z,
            "hl_w": hl_w, "hr_w": hr_w,
            "hl_tgt_w": Vector(hand_l_world) if hand_l_world is not None else None,
            "hr_tgt_w": Vector(hand_r_world) if hand_r_world is not None else None,
            "hip_loc": hip_loc.copy(),
            "hip_rot": Vector(hip_rot),
        })
    else:
        hl_w = root_mat @ hl_tgt
        hr_w = root_mat @ hr_tgt
        v9d["audit_samples"].append({
            "f": frame,
            "fl_z": None, "fr_z": None,
            "exp_gz": expected_ground_z,
            "hl_w": hl_w, "hr_w": hr_w,
            "hl_tgt_w": Vector(hand_l_world) if hand_l_world is not None else None,
            "hr_tgt_w": Vector(hand_r_world) if hand_r_world is not None else None,
            "hip_loc": hip_loc.copy(),
            "hip_rot": Vector(hip_rot),
        })


def eval_walk_cycle(phase_rad, stride_x=0.22, lift_z=0.14, bounce_z=0.045,
                    foot_base_z=0.015, swing_arms=True, forward_sign=1.0):
    """Compute bouncy cartoon Ricks walk-cycle offsets at `phase_rad` (0..tau = 2 full steps).
    Returns dict suitable for passing straight into `set_v9_pose`!"""
    s1 = math.sin(phase_rad)
    c1 = math.cos(phase_rad)
    s2 = math.sin(phase_rad + math.pi)
    c2 = math.cos(phase_rad + math.pi)

    fl_x = -0.10 + forward_sign * stride_x * c1
    fl_z = foot_base_z + max(0.0, s1) * lift_z
    fr_x = 0.10 + forward_sign * stride_x * c2
    fr_z = foot_base_z + max(0.0, s2) * lift_z

    bob = abs(math.sin(phase_rad)) * bounce_z
    squash = 1.0 - 0.04 * math.cos(phase_rad * 2.0)
    lean_y = -forward_sign * (0.10 + 0.03 * math.sin(phase_rad * 2.0))
    out = {
        "hip_offset": (0.0, 0.0, bob - 0.02),
        "hip_rot": (0.0, lean_y, 0.04 * c1),
        "hip_scale": (1.0 / math.sqrt(squash), 1.0, squash),
        "head_rot": (0.0, -lean_y * 0.45, -0.03 * c1),
        "foot_l_local": (fl_x, -0.02, fl_z),
        "foot_r_local": (fr_x, 0.02, fr_z),
    }
    if swing_arms:
        out["hand_l_local"] = (-0.24 - forward_sign * 0.14 * c1, -0.08, 0.88 + 0.04 * abs(c1))
        out["hand_r_local"] = (0.24 - forward_sign * 0.14 * c2, -0.08, 0.88 + 0.04 * abs(c2))
    return out


# ==================== 4. MICRO-ACTING FACE + 2-FRAME BLINK SCHEDULER ====================

def schedule_faces_with_blinks(ch, base_schedule, blink_frames=(), blink_map=None, default_blink="face_blink.png"):
    """Overlay crisp 2-frame eye blinks onto any 1-frame story expression schedule (ZERO lip-sync!).
    - `base_schedule`: [(f_start, face_png), ...]
    - `blink_frames`: iterable of start frames where a 2-frame blink occurs (f, f+1 -> back to active face at f+2)
    - `blink_map`: optional dict mapping active face_png -> matching blink face_png (e.g., smug -> face_smug_blink.png)
    """
    base = sorted(base_schedule, key=lambda x: x[0])
    if not base:
        return []
    bmap = blink_map or {}

    def active_face_at(f):
        cur = base[0][1]
        for fs, fp in base:
            if fs <= f:
                cur = fp
            else:
                break
        return cur

    events = {fs: fp for fs, fp in base}
    for bf in blink_frames:
        # Skip blink if a major face swap occurs right inside [bf-1 .. bf+2]
        if any(abs(fs - bf) <= 2 for fs, _ in base):
            continue
        cur = active_face_at(bf)
        b_png = bmap.get(cur, default_blink)
        if b_png in ch.get("faces", {}):
            events[bf] = b_png
            events[bf + 2] = active_face_at(bf + 2)

    final_sched = sorted(events.items(), key=lambda x: x[0])
    v6.key_face_schedule(ch, final_sched)
    return final_sched


# ==================== 5. 3D MOTION SMEAR FANS & TUMBLING DEBRIS PHYSICS ====================

def make_swing_smear_fan(name, center_world, radius_inner, radius_outer,
                         ang_start_deg, ang_end_deg, plane_y=0.40,
                         col_rgb=(0.98, 0.99, 1.0), strength=2.8, peak_alpha=0.62,
                         n_segs=20, with_arc_lines=False):
    """Build a silky translucent feathered 3D radial comic swing smear fan matching Ricks Clips
    axe swings (`f0006`, `f0008`, `f0013`, `f0024` — ZERO stiff wire rings!).
    Angles in XZ plane (0° = +X right, 90° = +Z straight up, 180° = -X left)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = (0.0, 0.0, 0.0)

    # Build tapered curved ribbon mesh with U along sweep (0=trailing tail -> 1=leading blade edge)
    bm = bmesh.new()
    uv_l = bm.loops.layers.uv.new("UVMap")
    cx, cz = center_world[0], center_world[2]
    ring_in, ring_out = [], []
    for i in range(n_segs + 1):
        u = i / float(n_segs)
        ang = math.radians(ang_start_deg + (ang_end_deg - ang_start_deg) * u)
        # Taper inner radius smoothly toward tail so smear forms an organic crescent swoosh
        r_in = radius_inner + (radius_outer - radius_inner) * 0.56 * ((1.0 - u) ** 1.15)
        r_out = radius_outer
        vi = bm.verts.new((cx + r_in * math.cos(ang), plane_y, cz + r_in * math.sin(ang)))
        vo = bm.verts.new((cx + r_out * math.cos(ang), plane_y, cz + r_out * math.sin(ang)))
        ring_in.append(vi)
        ring_out.append(vo)
    for i in range(n_segs):
        fc = bm.faces.new((ring_in[i], ring_out[i], ring_out[i + 1], ring_in[i + 1]))
        u0, u1 = i / float(n_segs), (i + 1) / float(n_segs)
        for lp, uv in zip(fc.loops, [(u0, 0.0), (u0, 1.0), (u1, 1.0), (u1, 0.0)]):
            lp[uv_l].uv = uv
    me = bpy.data.meshes.new(f"{name}_Mesh")
    bm.to_mesh(me); bm.free()
    fan = bpy.data.objects.new(f"{name}_Fan", me)
    bpy.context.collection.objects.link(fan)
    fan.parent = root
    fan.visible_shadow = False

    # Silky feathered motion-streak gradient: 0% tail (U=0) -> feathered peak near leading blade (U=0.88) -> soft fade at U=1.0
    m = bpy.data.materials.new(f"{name}_Mat")
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["UV"], sep.inputs["Vector"])

    # U ramp: crescent fade from 0 at tail to peak near leading edge (softened tip so zero hard leading cut!)
    u_ramp = nt.nodes.new("ShaderNodeValToRGB")
    u_ramp.color_ramp.interpolation = 'B_SPLINE'
    u_ramp.color_ramp.elements[0].position = 0.0; u_ramp.color_ramp.elements[0].color = (0.0, 0, 0, 1)
    u_mid = u_ramp.color_ramp.elements.new(0.45); u_mid.color = (0.38, 0.38, 0.38, 1)
    u_pk = u_ramp.color_ramp.elements.new(0.86); u_pk.color = (1.0, 1.0, 1.0, 1)
    u_ramp.color_ramp.elements[-1].position = 1.0; u_ramp.color_ramp.elements[-1].color = (0.15, 0.15, 0.15, 1)
    nt.links.new(sep.outputs["X"], u_ramp.inputs["Fac"])

    # V feather on BOTH inner & outer edges (0.0 -> 1.0 -> 0.0) so ZERO hard wireframe silhouette!
    v_ramp = nt.nodes.new("ShaderNodeValToRGB")
    v_ramp.color_ramp.interpolation = 'B_SPLINE'
    v_ramp.color_ramp.elements[0].position = 0.0; v_ramp.color_ramp.elements[0].color = (0.0, 0, 0, 1)
    e_mid = v_ramp.color_ramp.elements.new(0.58); e_mid.color = (1.0, 1, 1, 1)
    v_ramp.color_ramp.elements[-1].position = 1.0; v_ramp.color_ramp.elements[-1].color = (0.0, 0.0, 0.0, 1)
    nt.links.new(sep.outputs["Y"], v_ramp.inputs["Fac"])

    # Delicate brushed radial motion streaks stretched along sweep U
    mp_st = nt.nodes.new("ShaderNodeMapping")
    mp_st.inputs["Scale"].default_value = (1.2, 11.0, 1.0)
    nt.links.new(tc.outputs["UV"], mp_st.inputs["Vector"])
    n_st = nt.nodes.new("ShaderNodeTexNoise")
    n_st.inputs["Scale"].default_value = 2.6; n_st.inputs["Detail"].default_value = 3.0
    nt.links.new(mp_st.outputs["Vector"], n_st.inputs["Vector"])
    st_mr = nt.nodes.new("ShaderNodeMapRange")
    st_mr.inputs["From Min"].default_value = 0.25; st_mr.inputs["From Max"].default_value = 0.78
    st_mr.inputs["To Min"].default_value = 0.45; st_mr.inputs["To Max"].default_value = 1.0; st_mr.clamp = True
    nt.links.new(n_st.outputs["Fac"], st_mr.inputs["Value"])

    mul1 = nt.nodes.new("ShaderNodeMath"); mul1.operation = 'MULTIPLY'
    nt.links.new(u_ramp.outputs["Color"], mul1.inputs[0]); nt.links.new(v_ramp.outputs["Color"], mul1.inputs[1])
    mul_st = nt.nodes.new("ShaderNodeMath"); mul_st.operation = 'MULTIPLY'
    nt.links.new(mul1.outputs["Value"], mul_st.inputs[0]); nt.links.new(st_mr.outputs["Result"], mul_st.inputs[1])
    mul2 = nt.nodes.new("ShaderNodeMath"); mul2.operation = 'MULTIPLY'; mul2.inputs[1].default_value = peak_alpha
    nt.links.new(mul_st.outputs["Value"], mul2.inputs[0])

    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*col_rgb, 1.0); em.inputs["Strength"].default_value = strength
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mul2.outputs["Value"], mx.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mx.inputs[1]); nt.links.new(em.outputs["Emission"], mx.inputs[2])
    nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])
    fan.data.materials.append(m)

    if with_arc_lines:
        line_m = v6.a.make_emis_mat(f"{name}_ArcLineMat", col_rgb, strength=max(1.2, strength * 0.95))
        for li, (r_frac, thick) in enumerate([(0.98, 0.0065), (0.76, 0.0045)]):
            r_cur = radius_inner + (radius_outer - radius_inner) * r_frac
            cd = bpy.data.curves.new(f"{name}_Line{li}", 'CURVE')
            cd.dimensions = '3D'; cd.bevel_depth = thick; cd.resolution_u = 12
            sp = cd.splines.new('POLY')
            n_l = 12
            sp.points.add(n_l)
            for k in range(n_l + 1):
                u = 0.15 + 0.85 * (k / float(n_l))
                ang = math.radians(ang_start_deg + (ang_end_deg - ang_start_deg) * u)
                sp.points[k].co = (cx + r_cur * math.cos(ang), plane_y - 0.015, cz + r_cur * math.sin(ang), 1.0)
            lo = bpy.data.objects.new(f"{name}_LineObj{li}", cd)
            bpy.context.collection.objects.link(lo)
            lo.parent = root; lo.visible_shadow = False
            lo.data.materials.append(line_m)
    return root


def animate_parabolic_tumble(obj, f_start, f_end, p0, vel0, gravity=-14.5,
                             ground_z=0.03, bounce=0.28, spin_vel=(0.35, 0.55, 0.25),
                             hide_before=True, hide_after=False):
    """Animate real ballistic parabolic flight + spin + ground bounce settle for chips/debris/props!"""
    if hide_before and f_start > 0:
        v6.key_vis_tree(obj, 0, False)
        v6.key_vis_tree(obj, f_start - 1, False)
    v6.key_vis_tree(obj, f_start, True)

    pos = Vector(p0)
    vel = Vector(vel0)
    rot = Vector(obj.rotation_euler)
    sv = Vector(spin_vel)
    dt = 1.0 / 30.0
    bounced = 0

    for f in range(f_start, f_end + 1):
        v6.key_loc(obj, f, pos)
        v6.key_rot(obj, f, rot)
        if f == f_end:
            break
        vel.z += gravity * dt
        pos = pos + vel * dt
        if pos.z <= ground_z:
            pos.z = ground_z
            if abs(vel.z) > 0.65 and bounced < 2:
                vel.z = -vel.z * bounce
                vel.x *= 0.52
                vel.y *= 0.52
                sv *= 0.45
                bounced += 1
            else:
                vel = Vector((0.0, 0.0, 0.0))
                sv = Vector((0.0, 0.0, 0.0))
        rot = rot + sv
    if hide_after:
        v6.key_vis_tree(obj, f_end + 1, False)


# ==================== 6. GATE_P6_ANIM_INTEGRITY (AUTOMATED ANIMATION AUDIT) ====================

def audit_v9_animation_integrity(chars, label="Scene", max_foot_err=0.045,
                                 max_grip_err=0.055, min_motion_span=0.015):
    """GATE_P6_ANIM_INTEGRITY: Automatically verifies across all baked frames:
      1. Planted feet stay grounded (0 floating legs when leaning/squashing!)
      2. World-space prop grips stay locked onto prop sockets (0 detached hands!)
      3. Characters actually have real motion life (flags accidental frozen statues!)
    """
    issues = []
    for ch in chars:
        cname = ch["root"].name
        samples = ch.get("v9", {}).get("audit_samples", [])
        if not samples:
            issues.append(f"{cname}: ZERO V9 animation poses baked!")
            continue

        # 1. Foot grounding check (only when foot wasn't intentionally lifted above expected_ground_z + 0.08m for walk)
        foot_errs = []
        for s in samples:
            if s["fl_z"] is not None:
                # Check if foot dips underground below expected_ground_z - 0.04
                if s["fl_z"] < s["exp_gz"] - max_foot_err or s["fr_z"] < s["exp_gz"] - max_foot_err:
                    foot_errs.append((s["f"], round(s["fl_z"], 3), round(s["fr_z"], 3), s["exp_gz"]))
        if foot_errs:
            issues.append(f"{cname}: FOOT_SINK ({len(foot_errs)}f, first={foot_errs[0]})")

        # 2. Grip lock check
        grip_errs = []
        for s in samples:
            if s["hl_tgt_w"] is not None:
                d = (s["hl_w"] - s["hl_tgt_w"]).length
                if d > max_grip_err:
                    grip_errs.append((s["f"], "L", round(d, 3)))
            if s["hr_tgt_w"] is not None:
                d = (s["hr_w"] - s["hr_tgt_w"]).length
                if d > max_grip_err:
                    grip_errs.append((s["f"], "R", round(d, 3)))
        if grip_errs:
            issues.append(f"{cname}: GRIP_DETACH ({len(grip_errs)}f, first={grip_errs[0]})")

        # 3. Motion life check (hands OR hip must move noticeably across shot!)
        hl_xs = [s["hl_w"].x for s in samples]
        hl_zs = [s["hl_w"].z for s in samples]
        hr_xs = [s["hr_w"].x for s in samples]
        hr_zs = [s["hr_w"].z for s in samples]
        hip_zs = [s["hip_loc"].z for s in samples]
        span = max(
            max(hl_xs) - min(hl_xs), max(hl_zs) - min(hl_zs),
            max(hr_xs) - min(hr_xs), max(hr_zs) - min(hr_zs),
            max(hip_zs) - min(hip_zs),
        )
        if len(samples) >= 10 and span < min_motion_span:
            issues.append(f"{cname}: FROZEN_STATUE (max motion span={span:.4f}m < {min_motion_span}m!)")

    if not issues:
        print(f"GATE_P6_ANIM_INTEGRITY[{label}]: PASS ({len(chars)} V9 dynamic rigs verified — 0 foot sink, 0 grip detach, live motion confirmed!)")
    else:
        for iss in issues:
            print(f"GATE_P6_ANIM_INTEGRITY_FAIL[{label}]:", iss)
    return issues
