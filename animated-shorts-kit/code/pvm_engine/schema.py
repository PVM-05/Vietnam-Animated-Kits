"""Strict JSON Data Contracts, Project Path Resolution & Blender<->Three.js Math Bridge.

Separates DATA (`projects/<slug>/*.json`) cleanly from reusable ENGINE CODE (`code/pvm_engine/`).
Coordinate & Optical Contract (pixel-identical framing between Blender 5.3 & Three.js Web Camera Editor):
  - Blender Right-Handed Z-up:  (xb, yb, zb)
  - Three.js / glTF Y-up:       (xt, yt, zt) = (xb, zb, -yb)
  - Inverse Three.js -> Blender: (xb, yb, zb) = (xt, -zt, yt)
  - Sensor Contract: `camera.data.sensor_fit = 'VERTICAL'`, `sensor_height = 36.0` mm
    -> `lens_mm = 18.0 / tan(radians(fov_deg) / 2.0)`
    -> `fov_deg = degrees(2.0 * atan(18.0 / lens_mm))`
"""
from __future__ import annotations

import json
import math
import os
from pathlib import Path
from typing import Any

ENGINE_DIR = Path(__file__).resolve().parent
CODE_DIR = ENGINE_DIR.parent
KIT_ROOT = CODE_DIR.parent
PROJECTS_DIR = KIT_ROOT / "projects"
LIBRARY_DIR = KIT_ROOT / "library"
AUDIO_LIBRARY_DIR = LIBRARY_DIR / "audio" / "audio"
BGM_LIBRARY_DIR = AUDIO_LIBRARY_DIR / "music"
MOVIE_DIR = CODE_DIR / "v6_full_movie"
TOOLS_DIR = CODE_DIR / "tools"
THREE_DIR = CODE_DIR / "node_modules" / "three"

SENSOR_HEIGHT_MM = 36.0


# ==================== COORDINATE & FOV BRIDGE ====================

def blender_to_three_vec(v) -> list[float]:
    """Convert Blender Z-up (x, y, z) -> Three.js / glTF Y-up (x, z, -y)."""
    return [round(float(v[0]), 4), round(float(v[2]), 4), round(-float(v[1]), 4)]


def three_to_blender_vec(v) -> tuple[float, float, float]:
    """Convert Three.js / glTF Y-up (x, y, z) -> Blender Z-up (x, -z, y)."""
    return (float(v[0]), -float(v[2]), float(v[1]))


def fov_deg_to_lens_mm(fov_deg: float, sensor_h: float = SENSOR_HEIGHT_MM) -> float:
    """Convert vertical FOV in degrees (Three.js PerspectiveCamera.fov) -> Blender focal length (mm)."""
    fov_clamped = max(8.0, min(140.0, float(fov_deg)))
    return (sensor_h * 0.5) / math.tan(math.radians(fov_clamped) * 0.5)


def lens_mm_to_fov_deg(lens_mm: float, sensor_h: float = SENSOR_HEIGHT_MM) -> float:
    """Convert Blender focal length (mm, VERTICAL sensor_fit) -> vertical FOV in degrees."""
    lens_clamped = max(6.0, min(300.0, float(lens_mm)))
    return math.degrees(2.0 * math.atan((sensor_h * 0.5) / lens_clamped))


# ==================== PROJECT DIRECTORY LAYOUT ====================

class ProjectLayout:
    """Normalized folder & JSON manifest layout for any PVM episode under `projects/<slug>/`."""

    def __init__(self, slug: str, root: Path | None = None):
        self.slug = slug
        self.root = Path(root) if root else (PROJECTS_DIR / slug)
        self.project_json = self.root / "project.json"
        self.story_json = self.root / "story.json"
        self.timeline_json = self.root / "timeline.json"
        self.shots_json = self.root / "shots.json"
        self.cameras_json = self.root / "cameras.json"
        self.audio_json = self.root / "audio.json"
        self.episode_py = self.root / "build_episode.py"
        self.preview_dir = self.root / "preview"
        self.check_dir = self.root / "check_frames"
        self.raw_dir = self.check_dir / "raw"
        self.out_dir = self.root / "out"
        self.voice_wav = self.out_dir / "voice.wav"
        self.captions_ass = self.out_dir / "captions.ass"
        self.draft_mp4 = self.out_dir / "draft_video.mp4"
        self.final_mp4 = self.out_dir / "final_1080x1920.mp4"
        self.gates_report = self.check_dir / "gates_report.json"

    def ensure_dirs(self) -> "ProjectLayout":
        for d in (self.root, self.preview_dir, self.check_dir, self.raw_dir, self.out_dir):
            d.mkdir(parents=True, exist_ok=True)
        return self


def load_json(path: Path | str, default: Any = None) -> Any:
    p = Path(path)
    if not p.is_file():
        return default
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path | str, data: Any) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return p


# ==================== DEFAULT MANIFEST TEMPLATES ====================

def init_project_manifests(slug: str, title: str, fps: int = 30,
                           width: int = 1080, height: int = 1920,
                           style_profile: str = "ricks_v12_hero") -> ProjectLayout:
    """Scaffold a clean 7-step PVM episode project with valid default JSON contracts."""
    lay = ProjectLayout(slug).ensure_dirs()

    if not lay.project_json.is_file():
        save_json(lay.project_json, {
            "schema": "pvm_project_v12",
            "slug": slug,
            "title": title,
            "fps": fps,
            "resolution": [width, height],
            "style_profile": style_profile,
            "ricks_locks": {
                "dissolve_ratio_target": [0.14, 1.0],
                "dissolve_frames": 7,
                "closeup_head_max_pct": 0.47,
                "caption_y_pct": 0.705,
                "caption_hard_swap": True,
                "max_tail_silence_s": 0.08,
                "sun_angle_max_deg": 2.0,
                "lipsync": "only_when_narrator_quotes_character",
            },
            "steps_status": {
                "1_story": "pending",
                "2_shots": "pending",
                "3_world": "pending",
                "4_cast": "pending",
                "5_light": "pending",
                "6_render": "pending",
                "7_check": "pending",
            },
        })

    if not lay.story_json.is_file():
        save_json(lay.story_json, {
            "schema": "pvm_story_v12",
            "title": title,
            "language": "vi",
            "voice_preset": "north_narrator_lufs14",
            "sources": [],
            "beats": [
                {
                    "id": "shot_01",
                    "narration": "Câu mở hook 3 giây đầu tiên kéo thẳng vào hành động.",
                    "caption": "Câu mở|hook|hành động.",
                    "location": "ngoai_canh",
                    "time_of_day": "day_crisp",
                    "transition_in": "none",
                }
            ],
        })

    if not lay.shots_json.is_file():
        save_json(lay.shots_json, {
            "schema": "pvm_shots_v12",
            "fps": fps,
            "shots": [
                {
                    "id": "shot_01",
                    "f_start": 0,
                    "f_end": 119,
                    "lighting": "day_crisp",
                    "transition_out": "dissolve",
                    "transition_frames": 7,
                    "dof_macro": False,
                    "fstop": 2.2,
                    "emotions": [],
                    "sfx": [],
                    "check_pcts": [0.35, 0.75],
                }
            ],
        })

    if not lay.cameras_json.is_file():
        save_json(lay.cameras_json, {
            "schema": "pvm_cameras_v12",
            "coord_space": "blender_z_up",
            "sensor_fit": "VERTICAL",
            "sensor_height_mm": SENSOR_HEIGHT_MM,
            "shots": {
                "shot_01": {
                    "mode": "spline",
                    "curve": "catmull_rom",
                    "dof_macro": False,
                    "fstop": 2.2,
                    "impact_kicks": [],
                    "keys": [
                        {"t": 0.0, "pos": [1.8, -4.5, 1.4], "target": [0.0, 0.0, 1.0], "fov": 48.0, "roll": 0.0},
                        {"t": 2.0, "pos": [0.6, -3.8, 1.3], "target": [0.0, 0.0, 1.0], "fov": 44.0, "roll": 0.0},
                        {"t": 4.0, "pos": [-0.8, -3.4, 1.25], "target": [0.0, 0.0, 1.05], "fov": 40.0, "roll": 0.0},
                    ],
                }
            },
        })

    if not lay.audio_json.is_file():
        save_json(lay.audio_json, {
            "schema": "pvm_audio_v12",
            "bgm_track": "",
            "bgm_volume_db": -16.0,
            "silence_windows": [],
            "ambience": "",
            "ambience_db": -24.0,
            "grade": "reference",
            "cues": [],
        })

    return lay


def validate_cameras_schema(data: dict) -> list[str]:
    """Validate `cameras.json` integrity before Blender render or after Web Camera Editor save."""
    errs = []
    if not isinstance(data, dict) or "shots" not in data:
        return ["cameras.json missing top-level 'shots' dict"]
    for sid, cfg in data["shots"].items():
        keys = cfg.get("keys", [])
        if not keys:
            errs.append(f"{sid}: empty keys[]")
            continue
        prev_t = -1e9
        for ki, k in enumerate(keys):
            for field in ("t", "pos", "target", "fov"):
                if field not in k:
                    errs.append(f"{sid}.keys[{ki}] missing '{field}'")
            t_val = float(k.get("t", 0.0))
            if t_val < prev_t:
                errs.append(f"{sid}.keys[{ki}] non-monotonic time {t_val} < {prev_t}")
            prev_t = t_val
            if len(k.get("pos", [])) != 3 or len(k.get("target", [])) != 3:
                errs.append(f"{sid}.keys[{ki}] pos/target must be 3-vectors")
    return errs
