"""PVM V12 Local Studio Web Server (Camera Editor 60fps + BGM Picker).

Zero external dependencies (Python stdlib `http.server` only!).
Serves:
  - `/camera` and `/bgm` interactive HTML studio tools
  - `/three/*` directly from local `code/node_modules/three/` (100% OFFLINE Three.js + Draco WASM!)
  - `/project-files/<slug>/*` & `/bgm-files/*` with full HTTP Range streaming for smooth audio/video scrubbing
  - REST APIs to read/write `cameras.json`, `audio.json`, and trigger final FFmpeg export!
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent.parent
CODE_DIR = ENGINE_DIR.parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from pvm_engine.schema import (
    BGM_LIBRARY_DIR,
    PROJECTS_DIR,
    THREE_DIR,
    ProjectLayout,
    load_json,
    save_json,
    validate_cameras_schema,
)
from pvm_engine.audio_engine import (
    generate_ricks_hardswap_ass,
    list_bgm_tracks,
    mix_audio_master,
    mux_final_mp4,
)

UI_DIR = Path(__file__).resolve().parent

MIME_EXTRA = {
    ".js": "application/javascript; charset=utf-8",
    ".mjs": "application/javascript; charset=utf-8",
    ".wasm": "application/wasm",
    ".glb": "model/gltf-binary",
    ".gltf": "model/gltf+json",
    ".mp3": "audio/mpeg",
    ".wav": "audio/wav",
    ".ogg": "audio/ogg",
    ".mp4": "video/mp4",
    ".html": "text/html; charset=utf-8",
    ".json": "application/json; charset=utf-8",
}


def _safe_under(root: Path, rel: str) -> Path | None:
    try:
        target = (root / rel.lstrip("/")).resolve()
        if str(target).startswith(str(root.resolve())):
            return target
    except Exception:
        return None
    return None


class PVMStudioHandler(BaseHTTPRequestHandler):
    default_slug = ""

    def log_message(self, fmt, *args):
        sys.stderr.write(f"[PVM-UI] {self.address_string()} - {fmt % args}\n")

    def _send_json(self, obj, status=200):
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def _serve_file(self, path: Path):
        if not path or not path.is_file():
            self.send_error(404, "File not found")
            return
        ext = path.suffix.lower()
        ctype = MIME_EXTRA.get(ext) or mimetypes.guess_type(str(path))[0] or "application/octet-stream"
        size = path.stat().st_size
        rng = self.headers.get("Range")
        if rng and rng.startswith("bytes="):
            m = re.match(r"bytes=(\d*)-(\d*)", rng)
            if m:
                start = int(m.group(1)) if m.group(1) else 0
                end = int(m.group(2)) if m.group(2) else size - 1
                end = min(end, size - 1)
                if start <= end:
                    length = end - start + 1
                    self.send_response(206)
                    self.send_header("Content-Type", ctype)
                    self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
                    self.send_header("Accept-Ranges", "bytes")
                    self.send_header("Content-Length", str(length))
                    self.end_headers()
                    with path.open("rb") as f:
                        f.seek(start)
                        self.wfile.write(f.read(length))
                    return
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(size))
        self.end_headers()
        with path.open("rb") as f:
            self.wfile.write(f.read())

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        p = parsed.path

        if p in ("/", "/index.html"):
            slug_q = f"?slug={self.default_slug}" if self.default_slug else ""
            html = (
                "<!doctype html><html><head><meta charset='utf-8'><title>PVM Studio V12</title>"
                "<style>body{background:#0f1219;color:#eef2f8;font-family:Segoe UI,sans-serif;display:flex;"
                "gap:24px;justify-content:center;align-items:center;height:100vh;margin:0}"
                "a{background:#1b2232;border:2px solid #f4c44e;color:#f4c44e;padding:24px 36px;border-radius:14px;"
                "text-decoration:none;font-size:20px;font-weight:700}a:hover{background:#263148}</style></head>"
                f"<body><a href='/camera{slug_q}'>1. Camera Editor (60fps Fly)</a>"
                f"<a href='/bgm{slug_q}'>2. BGM Picker & Final Mux</a></body></html>"
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return

        if p == "/camera":
            return self._serve_file(UI_DIR / "camera_editor.html")
        if p == "/bgm":
            return self._serve_file(UI_DIR / "bgm_picker.html")

        if p.startswith("/three/"):
            rel = urllib.parse.unquote(p[len("/three/"):])
            return self._serve_file(_safe_under(THREE_DIR, rel))

        if p.startswith("/bgm-files/"):
            rel = urllib.parse.unquote(p[len("/bgm-files/"):])
            return self._serve_file(_safe_under(BGM_LIBRARY_DIR, rel))

        if p.startswith("/project-files/"):
            parts = urllib.parse.unquote(p[len("/project-files/"):]).split("/", 1)
            if len(parts) == 2:
                lay = ProjectLayout(parts[0])
                return self._serve_file(_safe_under(lay.root, parts[1]))
            self.send_error(404)
            return

        if p == "/api/projects":
            slugs = sorted([d.name for d in PROJECTS_DIR.iterdir() if d.is_dir()]) if PROJECTS_DIR.is_dir() else []
            return self._send_json({"projects": slugs, "default": self.default_slug or (slugs[0] if slugs else "")})

        if p == "/api/bgm/list":
            return self._send_json({"tracks": list_bgm_tracks()})

        if p.startswith("/api/project/"):
            slug = urllib.parse.unquote(p[len("/api/project/"):]).strip("/")
            lay = ProjectLayout(slug)
            if not lay.root.is_dir():
                return self._send_json({"error": f"Project '{slug}' not found"}, status=404)
            previews = sorted([f.name for f in lay.preview_dir.glob("*.glb")]) if lay.preview_dir.is_dir() else []
            return self._send_json({
                "slug": slug,
                "project": load_json(lay.project_json, {}),
                "shots": load_json(lay.shots_json, {"shots": []}),
                "timeline": load_json(lay.timeline_json, {"words": []}),
                "cameras": load_json(lay.cameras_json, {"shots": {}}),
                "audio": load_json(lay.audio_json, {}),
                "previews": previews,
                "has_voice": lay.voice_wav.is_file(),
                "has_draft": lay.draft_mp4.is_file(),
            })

        self.send_error(404, "Endpoint not found")

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        p = parsed.path
        clen = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(clen) if clen > 0 else b"{}"
        try:
            payload = json.loads(body.decode("utf-8"))
        except Exception as e:
            return self._send_json({"error": f"Invalid JSON: {e}"}, status=400)

        if p.startswith("/api/cameras/"):
            slug = urllib.parse.unquote(p[len("/api/cameras/"):]).strip("/")
            errs = validate_cameras_schema(payload)
            if errs:
                return self._send_json({"ok": False, "errors": errs}, status=400)
            lay = ProjectLayout(slug).ensure_dirs()
            save_json(lay.cameras_json, payload)
            return self._send_json({"ok": True, "path": str(lay.cameras_json)})

        if p.startswith("/api/audio/"):
            slug = urllib.parse.unquote(p[len("/api/audio/"):]).strip("/")
            lay = ProjectLayout(slug).ensure_dirs()
            save_json(lay.audio_json, payload)
            return self._send_json({"ok": True, "path": str(lay.audio_json)})

        if p.startswith("/api/export-final/"):
            slug = urllib.parse.unquote(p[len("/api/export-final/"):]).strip("/")
            lay = ProjectLayout(slug)
            if not lay.draft_mp4.is_file() or not lay.voice_wav.is_file():
                return self._send_json({"ok": False, "error": "Missing draft_video.mp4 or voice.wav in project out/"}, status=400)
            audio_cfg = payload if payload else load_json(lay.audio_json, {})
            save_json(lay.audio_json, audio_cfg)
            mixed_wav = lay.out_dir / "master_mix.wav"
            mix_audio_master(lay.voice_wav, audio_cfg, mixed_wav, fps=load_json(lay.project_json, {}).get("fps",30))
            cap_p = None
            if lay.timeline_json.is_file():
                cap_p = generate_ricks_hardswap_ass(lay.timeline_json, lay.captions_ass)
            mux_final_mp4(lay.draft_mp4, mixed_wav, lay.final_mp4, captions_ass=cap_p, grade=audio_cfg.get("grade"))
            return self._send_json({"ok": True, "final_mp4": str(lay.final_mp4), "size_mb": round(lay.final_mp4.stat().st_size / (1024*1024), 2)})

        self.send_error(404, "Endpoint not found")


def run_server(port: int = 8765, default_slug: str = ""):
    PVMStudioHandler.default_slug = default_slug
    srv = ThreadingHTTPServer(("127.0.0.1", port), PVMStudioHandler)
    print(f"PVM_STUDIO_UI_READY: http://127.0.0.1:{port}/camera?slug={default_slug}")
    print(f"PVM_BGM_PICKER_READY: http://127.0.0.1:{port}/bgm?slug={default_slug}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--slug", default="")
    args = ap.parse_args()
    run_server(port=args.port, default_slug=args.slug)
