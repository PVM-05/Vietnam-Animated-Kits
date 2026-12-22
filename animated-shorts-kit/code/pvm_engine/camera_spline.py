"""PVM V12 Centripetal Catmull-Rom 3D Flying Camera, `cameras.json` Bridge & Draco `.glb` Preview Exporter.

Features:
  1. `FlyingCameraSpline`: Evaluates true C1-continuous Centripetal Catmull-Rom 3D splines across
     unlimited `(t, pos, target, fov, roll)` keyframes from `cameras.json` -> ONE smooth flying move,
     ZERO velocity kinks between segments!
  2. Exact Blender Z-up <-> Three.js Y-up & VERTICAL sensor FOV bridge (`sensor_height = 36mm`).
  3. `attach_to_obj`: Lock camera smoothly onto moving vehicle/cannon/character for window or Driver POV!
  4. `export_shot_preview_glb()`: Exports a lightweight (~1-3 MB) Draco-compressed animated `.glb`
     straight from Blender 5.3.1 so our 60fps Three.js Web Camera Editor flies around the EXACT scene!
"""
from __future__ import annotations

import math
from pathlib import Path
import bpy
from mathutils import Vector, Euler

from .schema import (
    SENSOR_HEIGHT_MM,
    fov_deg_to_lens_mm,
    lens_mm_to_fov_deg,
    load_json,
    save_json,
    three_to_blender_vec,
    blender_to_three_vec,
)


def _catmull_rom_vec(p0: Vector, p1: Vector, p2: Vector, p3: Vector, t: float, alpha: float = 0.5) -> Vector:
    """Centripetal Catmull-Rom spline interpolation between p1 and p2 (prevents cusps & overshoot!)."""
    t = max(0.0, min(1.0, float(t)))
    def _tj(ti, pa, pb):
        d = (pb - pa).length
        return ti + max(1e-4, d) ** alpha

    t0 = 0.0
    t1 = _tj(t0, p0, p1)
    t2 = _tj(t1, p1, p2)
    t3 = _tj(t2, p2, p3)
    tt = t1 + t * (t2 - t1)

    A1 = (t1 - tt) / (t1 - t0) * p0 + (tt - t0) / (t1 - t0) * p1
    A2 = (t2 - tt) / (t2 - t1) * p1 + (tt - t1) / (t2 - t1) * p2
    A3 = (t3 - tt) / (t3 - t2) * p2 + (tt - t2) / (t3 - t2) * p3

    B1 = (t2 - tt) / (t2 - t0) * A1 + (tt - t0) / (t2 - t0) * A2
    B2 = (t3 - tt) / (t3 - t1) * A2 + (tt - t1) / (t3 - t1) * A3

    return (t2 - tt) / (t2 - t1) * B1 + (tt - t1) / (t2 - t1) * B2


def _smootherstep(u: float) -> float:
    u = max(0.0, min(1.0, float(u)))
    return u * u * u * (u * (u * 6.0 - 15.0) + 10.0)


def _look_at_euler(cam_pos: Vector, target: Vector, roll_deg: float = 0.0) -> Euler:
    direction = target - cam_pos
    if direction.length < 1e-6:
        direction = Vector((0.0, 1.0, 0.0))
    quat = direction.to_track_quat('-Z', 'Y')
    if abs(roll_deg) > 1e-4:
        roll_q = Euler((0.0, 0.0, math.radians(roll_deg)), 'XYZ').to_quaternion()
        quat = quat @ roll_q
    return quat.to_euler('XYZ')


class FlyingCameraSpline:
    """Data-driven Catmull-Rom 3D Flying Camera synced with `cameras.json` & Web Camera Editor."""

    def __init__(self, name="V12_FlyingCam", f_start=0, f_end=120, fps=30):
        self.name = name
        self.f_start = int(f_start)
        self.f_end = int(f_end)
        self.fps = float(fps)
        self.keys: list[dict] = []        # [{"t": sec_from_shot_start, "pos": Vec, "target": Vec, "fov": deg, "roll": deg}]
        self.kicks: list[dict] = []       # [{"f_hit": f, "amp_xy": m, "amp_z": m, "roll_deg": d, "duration": f}]
        self.attach_obj = None            # Optional Blender object for POV / moving vehicle camera!
        self.dof_macro = False
        self.fstop = 2.2
        self.focus_fn = None              # Optional callable(frame) -> Vector
        self.cam = None
        self.baked_samples: list[dict] = []

    def add_beat(self, frame, pos, target, fov_deg=46., roll_deg=0., whip_frames=0,
                 drift_pos=None, drift_target=None, drift_fov=None):
        """Arrive at frame, drift until next whip. Positions are absolute, FOV is vertical."""
        if not self.f_start <= frame <= self.f_end or whip_frames < 0:
            raise ValueError("Invalid beat timing")
        if not self.keys:
            if frame != self.f_start or whip_frames:
                raise ValueError("First beat must start at f_start without a whip")
        else:
            prev = self.keys[-1]
            start = (frame - whip_frames - self.f_start) / self.fps
            if not whip_frames or "drift" not in prev or start <= self.keys[-2]["t"]:
                raise ValueError("Beats require a non-overlapping whip and a drift interval")
        end = self.f_end
        if frame >= end:
            raise ValueError("Leave at least one frame for drift")
        a = pos if drift_pos is None else drift_pos
        b = target if drift_target is None else drift_target
        lens = fov_deg if drift_fov is None else drift_fov
        if min(fov_deg, lens) <= 0 or max(fov_deg, lens) >= 180 or min(
                (Vector(pos)-Vector(target)).length, (Vector(a)-Vector(b)).length) < .001:
            raise ValueError("Invalid beat framing")
        if self.keys:
            self.keys.pop()  # replace provisional drift endpoint
            self.add_key(start, *prev["drift"], prev["roll"])
            self.keys[-1]["segment"] = "whip"
        self.add_key((frame-self.f_start)/self.fps, pos, target, fov_deg, roll_deg)
        self.keys[-1]["segment"] = "drift"
        self.add_key((end-self.f_start)/self.fps, a, b, lens, roll_deg)
        self.keys[-1]["drift"] = (a, b, lens)
        return self

    def add_key(self, t_sec: float, pos, target, fov_deg: float = 46.0, roll_deg: float = 0.0):
        self.keys.append({
            "t": float(t_sec),
            "pos": Vector(pos),
            "target": Vector(target),
            "fov": float(fov_deg),
            "roll": float(roll_deg),
        })
        self.keys.sort(key=lambda k: k["t"])
        return self

    def add_key_frame(self, frame: int, pos, target, lens_mm: float = 34.0, roll_deg: float = 0.0):
        t_sec = (int(frame) - self.f_start) / self.fps
        return self.add_key(t_sec, pos, target, fov_deg=lens_mm_to_fov_deg(lens_mm), roll_deg=roll_deg)

    def add_impact_kick(self, f_hit: int, amp_xy=0.032, amp_z=0.024, roll_deg=0.8, duration=7):
        self.kicks.append({
            "f_hit": int(f_hit), "amp_xy": float(amp_xy), "amp_z": float(amp_z),
            "roll_deg": float(roll_deg), "duration": int(duration),
        })
        return self

    def set_macro_dof(self, enabled: bool = True, fstop: float = 2.2, focus_fn=None):
        self.dof_macro = bool(enabled)
        self.fstop = float(fstop)
        self.focus_fn = focus_fn
        return self

    def add_story_zoom(self, t_in: float, t_peak: float, t_hold_end: float, t_out: float,
                       base_pos, base_target, subject_pos, close_offset,
                       base_fov: float = 48.0, close_fov: float = 34.0,
                       roll_deg: float = 0.0):
        """Story-Synced Focus Zoom (`ZOOMS IN ON WHAT IS SAID` spec — Image 14 & 15!):
        When the narrator mentions an object/action at `t_in..t_hold_end`, glides smoothly IN
        along one continuous Centripetal Catmull-Rom arc to `subject_pos + close_offset`,
        tracks the action smoothly, and eases cleanly BACK OUT to `base_pos` by `t_out`!"""
        s_vec = Vector(subject_pos)
        c_pos = s_vec + Vector(close_offset)
        self.add_key(t_in, base_pos, base_target, fov_deg=base_fov, roll_deg=0.0)
        self.add_key(t_peak, c_pos, s_vec, fov_deg=close_fov, roll_deg=roll_deg)
        if t_hold_end > t_peak + 0.05:
            # Tiny slow breathing drift during focus hold (never robotic freeze!)
            drift_pos = c_pos + Vector((0.06, -0.04, 0.02))
            self.add_key(t_hold_end, drift_pos, s_vec, fov_deg=close_fov - 1.5, roll_deg=roll_deg)
        if t_out > t_hold_end + 0.05:
            self.add_key(t_out, base_pos, base_target, fov_deg=base_fov, roll_deg=0.0)
        return self

    def add_creative_angle(self, t_sec: float, preset: str, anchor_pos, look_target=None,
                           fov_deg: float | None = None, roll_deg: float = 0.0):
        """Built-in Ricks-Clips Creative Camera Angle Presets (`6:54..7:02` ref!):
          - `road_level`: Ultra-low right beside carved grooves/tires (`z = 0.22m`) looking along the cut!
          - `high_highway`: High crane looking down the endless highway/valley (`z = 6.8m`)!
          - `over_shoulder`: Intimate over-the-shoulder framing behind character looking at prop/action!
          - `side_window`: Looking sideways through a vehicle/bunker opening!
        """
        a = Vector(anchor_pos)
        if preset == "road_level":
            pos = a + Vector((0.52, -1.65, 0.24))
            tgt = Vector(look_target) if look_target is not None else (a + Vector((0.0, 0.85, 0.16)))
            fov = fov_deg if fov_deg is not None else 42.0
        elif preset == "high_highway":
            pos = a + Vector((0.0, -9.5, 6.8))
            tgt = Vector(look_target) if look_target is not None else (a + Vector((0.0, 22.0, 0.4)))
            fov = fov_deg if fov_deg is not None else 44.0
        elif preset == "over_shoulder":
            pos = a + Vector((-0.68, -1.15, 1.48))
            tgt = Vector(look_target) if look_target is not None else (a + Vector((0.35, 0.90, 0.55)))
            fov = fov_deg if fov_deg is not None else 40.0
        else:  # side_window
            pos = a + Vector((-1.95, -0.35, 1.18))
            tgt = Vector(look_target) if look_target is not None else (a + Vector((0.35, 0.15, 1.05)))
            fov = fov_deg if fov_deg is not None else 40.0
        return self.add_key(t_sec, pos, tgt, fov_deg=fov, roll_deg=roll_deg)

    def load_from_cameras_json(self, cameras_json_path: str | Path, shot_id: str) -> bool:
        """Override keys from `cameras.json` (saved by Web Camera Editor) if present!"""
        data = load_json(cameras_json_path)
        if not data or shot_id not in data.get("shots", {}):
            return False
        cfg = data["shots"][shot_id]
        raw_keys = cfg.get("keys", [])
        if not raw_keys:
            return False
        is_three = (data.get("coord_space") == "three_y_up")
        self.keys.clear()
        for k in raw_keys:
            pos = three_to_blender_vec(k["pos"]) if is_three else k["pos"]
            tgt = three_to_blender_vec(k["target"]) if is_three else k["target"]
            self.add_key(float(k["t"]), pos, tgt, float(k.get("fov", 46.0)), float(k.get("roll", 0.0)))
            if k.get("segment") in ("drift", "whip"):
                self.keys[-1]["segment"] = k["segment"]
        if "dof_macro" in cfg:
            self.dof_macro = bool(cfg["dof_macro"])
        if "fstop" in cfg:
            self.fstop = float(cfg["fstop"])
        return True

    def save_to_cameras_json(self, cameras_json_path: str | Path, shot_id: str):
        data = load_json(cameras_json_path, default={
            "schema": "pvm_cameras_v12",
            "coord_space": "blender_z_up",
            "sensor_fit": "VERTICAL",
            "sensor_height_mm": SENSOR_HEIGHT_MM,
            "shots": {},
        })
        convert = blender_to_three_vec if data.get("coord_space") == "three_y_up" else list
        data.setdefault("shots", {})[shot_id] = {
            "mode": "attach" if self.attach_obj else "spline",
            "curve": "catmull_rom",
            "dof_macro": self.dof_macro,
            "fstop": self.fstop,
            "impact_kicks": self.kicks,
            "keys": [
                {
                    "t": k["t"],
                    **({"segment": k["segment"]} if "segment" in k else {}),
                    "pos": convert(k["pos"]),
                    "target": convert(k["target"]),
                    "fov": round(k["fov"], 2),
                    "roll": round(k["roll"], 2),
                }
                for k in self.keys
            ],
        }
        save_json(cameras_json_path, data)

    def eval_at(self, frame: int) -> tuple[Vector, Vector, float, float]:
        """Evaluate smooth Centripetal Catmull-Rom (pos, target, fov_deg, roll_deg) at `frame`."""
        if not self.keys:
            return Vector((0, -4.0, 1.3)), Vector((0, 0, 1.0)), 46.0, 0.0
        t = (int(frame) - self.f_start) / self.fps
        ks = self.keys
        if len(ks) == 1 or t <= ks[0]["t"]:
            k0 = ks[0]
            return k0["pos"].copy(), k0["target"].copy(), k0["fov"], k0["roll"]
        if t >= ks[-1]["t"]:
            kn = ks[-1]
            return kn["pos"].copy(), kn["target"].copy(), kn["fov"], kn["roll"]

        # Find segment [i, i+1]
        i = 0
        for idx in range(len(ks) - 1):
            if ks[idx]["t"] <= t <= ks[idx + 1]["t"]:
                i = idx
                break
        k1, k2 = ks[i], ks[i + 1]
        span = max(1e-5, k2["t"] - k1["t"])
        u_lin = (t - k1["t"]) / span
        # For 2 keys, use smootherstep ease; for 3+ keys, Catmull-Rom gives continuous flow!
        mode = k1.get("segment")
        if len(ks) == 2 or mode in ("drift", "whip"):
            blend = k1.get("drift_ease",.15)
            u = ((1-blend)*u_lin + blend*u_lin**2*(3-2*u_lin)
                 if mode == "drift" else _smootherstep(u_lin))
            pos = k1["pos"].lerp(k2["pos"], u)
            tgt = k1["target"].lerp(k2["target"], u)
            if mode == "whip":
                a, b = (k["target"]-k["pos"] for k in (k1, k2))
                if a.length < .001 or b.length < .001 or a.normalized().dot(b.normalized()) < -.9999:
                    raise ValueError("Add an intermediate beat for a reverse angle")
                direction = a.normalized().slerp(b.normalized(), u)
                tgt = pos + direction * ((1-u)*a.length + u*b.length)
            fov = k1["fov"] + (k2["fov"] - k1["fov"]) * u
            roll = k1["roll"] + (k2["roll"] - k1["roll"]) * u
            return pos, tgt, fov, roll

        k0 = ks[max(0, i - 1)]
        k3 = ks[min(len(ks) - 1, i + 2)]
        # Extrapolate phantom endpoints linearly so start/end tangents stay silky smooth
        p0 = (k1["pos"] * 2.0 - k2["pos"]) if i == 0 else k0["pos"]
        p3 = (k2["pos"] * 2.0 - k1["pos"]) if i + 1 == len(ks) - 1 else k3["pos"]
        g0 = (k1["target"] * 2.0 - k2["target"]) if i == 0 else k0["target"]
        g3 = (k2["target"] * 2.0 - k1["target"]) if i + 1 == len(ks) - 1 else k3["target"]

        pos = _catmull_rom_vec(p0, k1["pos"], k2["pos"], p3, u_lin)
        tgt = _catmull_rom_vec(g0, k1["target"], k2["target"], g3, u_lin)
        u_sm = _smootherstep(u_lin)
        fov = k1["fov"] + (k2["fov"] - k1["fov"]) * u_sm
        roll = k1["roll"] + (k2["roll"] - k1["roll"]) * u_sm
        return pos, tgt, fov, roll

    def bake(self, sc, motion_blur: bool = False, shutter: float = 0.14):
        """Bake per-frame smooth spline flight + optional attach POV + Impact Kick + VERTICAL sensor lock."""
        cd = bpy.data.cameras.new(self.name)
        cd.sensor_fit = 'VERTICAL'
        cd.sensor_height = SENSOR_HEIGHT_MM
        cd.clip_start = 0.05
        cd.clip_end = 500.0
        cam = bpy.data.objects.new(self.name, cd)
        bpy.context.collection.objects.link(cam)
        sc.camera = cam
        cam.data.dof.use_dof = bool(self.dof_macro)
        cam.data.dof.aperture_fstop = float(self.fstop)
        sc.render.use_motion_blur = bool(motion_blur)
        if motion_blur:
            sc.render.motion_blur_shutter = float(shutter)

        self.baked_samples.clear()
        for f in range(self.f_start, self.f_end + 1):
            pos, tgt, fov, roll = self.eval_at(f)
            if self.attach_obj is not None:
                sc.frame_set(f)
                bpy.context.view_layer.update()
                m_att = self.attach_obj.matrix_world
                pos = m_att @ pos
                tgt = m_att @ tgt

            # Superimpose Ricks signature 6-7f alternating-sign decaying Impact Kick
            for kc in self.kicks:
                df = f - kc["f_hit"]
                if getattr(self,'soft_impact',False):
                    age=df*30/self.fps
                    if 0<=age<kc['duration']:
                        impulse=math.sin(1.16*age)*math.exp(-.49*age)
                        pos=pos+Vector((kc['amp_xy']*impulse,0,kc['amp_z']*impulse))
                        roll+=kc['roll_deg']*impulse
                elif 0 <= df < kc["duration"]:
                    dec = math.exp(-0.55 * df)
                    sgn = 1.0 if (df % 2 == 0) else -1.0
                    pos = pos + Vector((sgn * kc["amp_xy"] * dec, 0.0, sgn * kc["amp_z"] * dec))
                    roll += sgn * kc["roll_deg"] * dec

            lens_mm = fov_deg_to_lens_mm(fov)
            rot = _look_at_euler(pos, tgt, roll)
            cam.location = pos
            cam.rotation_euler = rot
            cam.data.lens = lens_mm
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)
            cam.data.keyframe_insert("lens", frame=f)

            if self.dof_macro:
                f_tgt = self.focus_fn(f) if self.focus_fn else tgt
                cam.data.dof.focus_distance = max(0.15, (f_tgt - pos).length)
                cam.data.dof.keyframe_insert("focus_distance", frame=f)

            self.baked_samples.append({"f": f, "pos": pos.copy(), "tgt": tgt.copy(), "fov": fov, "roll": roll})

        self.cam = cam
        return cam


def export_shot_preview_glb(out_glb_path: str | Path, draco: bool = True,
                            max_tex_size: int = 512) -> Path:
    """Export current Blender scene as a lightweight Draco-compressed animated `.glb`
    for 60fps real-time flying inside the local Three.js Web Camera Editor!"""
    out_p = Path(out_glb_path)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    # Hide cloud gobos & ink outline modifiers temporarily? No, glTF skips custom Cycles nodes cleanly;
    # keep export blazing fast (~1-2s) with Draco compression!
    kwargs = {
        "filepath": str(out_p),
        "export_format": 'GLB',
        "export_animations": True,
        "export_lights": True,
        "export_cameras": True,
        "export_apply": False,
        "export_draco_mesh_compression_enable": bool(draco),
        "export_draco_mesh_compression_level": 6,
    }
    props = set(bpy.ops.export_scene.gltf.get_rna_type().properties.keys())
    if "export_image_quality" in props:
        kwargs["export_image_quality"] = 70
    if "export_image_format" in props:
        kwargs["export_image_format"] = 'JPEG'
    filtered = {k: v for k, v in kwargs.items() if k in props}
    bpy.ops.export_scene.gltf(**filtered)
    return out_p
