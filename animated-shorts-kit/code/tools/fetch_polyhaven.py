#!/usr/bin/env python3
"""
Fetch 100% CC0 Public Domain 2K Photographic PBR Textures & High-Poly .glb 3D Models
from the official Poly Haven API (https://api.polyhaven.com).

Usage:
  python code/tools/fetch_polyhaven.py --search-tex "mud"
  python code/tools/fetch_polyhaven.py --get-tex brown_mud_02
  python code/tools/fetch_polyhaven.py --search-model "barrel"
  python code/tools/fetch_polyhaven.py --get-model wooden_barrel_01
"""
import argparse, json, os, sys, urllib.request, urllib.error

API = "https://api.polyhaven.com"
UA  = "PVM-AnimatedShortsKit/1.0 (CC0 asset fetcher)"

BASE_DIR   = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "public"))
TEX_DIR    = os.path.join(BASE_DIR, "pbr_textures")
MODEL_DIR  = os.path.join(BASE_DIR, "models")
HDRI_DIR   = os.path.join(BASE_DIR, "hdri")
CREDITS_MD = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "CREDITS.md"))

def api_get(path: str):
    req = urllib.request.Request(API + path, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))

def download_file(url: str, dst: str):
    if os.path.exists(dst) and os.path.getsize(dst) > 1024:
        return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    with open(dst, "wb") as f:
        f.write(data)
    return dst

def log_credit(rel_path: str, title: str, slug: str):
    line = f"| `{rel_path}` | {title} | Poly Haven | CC0 1.0 (Public Domain) | https://polyhaven.com/a/{slug} |\n"
    try:
        existing = open(CREDITS_MD, "r", encoding="utf-8").read() if os.path.exists(CREDITS_MD) else ""
        if slug not in existing:
            with open(CREDITS_MD, "a", encoding="utf-8") as f:
                f.write(line)
    except Exception:
        pass

def search_assets(asset_type: str, query: str, limit: int = 8):
    data = api_get(f"/assets?t={asset_type}")
    q_words = [w.lower() for w in query.split() if w.strip()]
    hits = []
    for slug, meta in data.items():
        hay = (slug + " " + meta.get("name", "") + " " + " ".join(meta.get("tags", [])) + " " + " ".join(meta.get("categories", []))).lower()
        score = sum(2 if w in slug.lower() else 1 for w in q_words if w in hay)
        if score > 0:
            hits.append((score, meta.get("download_count", 0), slug, meta.get("name", slug)))
    hits.sort(key=lambda x: (-x[0], -x[1]))
    for _, dl, slug, name in hits[:limit]:
        print(f"  {slug:32s} | {name} ({dl:,} dls)")
    return [h[2] for h in hits[:limit]]

def fetch_texture(slug: str, res: str = "2k"):
    files = api_get(f"/files/{slug}")
    out_dir = os.path.join(TEX_DIR, slug)
    os.makedirs(out_dir, exist_ok=True)
    wanted = {
        "Diffuse":  ("diff", ["jpg", "png"]),
        "Rough":    ("rough", ["jpg", "png"]),
        "nor_gl":   ("nor", ["jpg", "png", "exr"]),
        "Displacement": ("disp", ["jpg", "png"]),
    }
    saved = {}
    for map_key, (short, exts) in wanted.items():
        if map_key not in files:
            continue
        res_dict = files[map_key].get(res) or files[map_key].get("1k")
        if not res_dict:
            continue
        for ext in exts:
            if ext in res_dict and "url" in res_dict[ext]:
                dst = os.path.join(out_dir, f"{short}.{ext}")
                download_file(res_dict[ext]["url"], dst)
                saved[short] = dst
                break
    if not saved:
        print(f"[WARN] No maps found for texture '{slug}'")
        return None
    log_credit(f"pbr_textures/{slug}/", slug, slug)
    print(f"[OK] PBR Texture '{slug}' ({res}): {list(saved.keys())} -> {out_dir}")
    return out_dir

def fetch_model(slug: str, res: str = "2k"):
    files = api_get(f"/files/{slug}")
    gltf_block = files.get("gltf", {})
    res_dict = gltf_block.get(res) or gltf_block.get("1k")
    if not res_dict or "gltf" not in res_dict:
        # Fallback to fbx or blend? Prefer gltf with embedded/sidecar textures
        print(f"[WARN] No glTF found for model '{slug}'")
        return None
    out_dir = os.path.join(MODEL_DIR, slug)
    os.makedirs(out_dir, exist_ok=True)
    main_info = res_dict["gltf"]
    main_url = main_info["url"]
    main_fn = os.path.basename(main_url.split("?")[0])
    main_dst = os.path.join(out_dir, main_fn)
    download_file(main_url, main_dst)
    # Download all included .bin and texture dependencies!
    for rel_path, inc in main_info.get("include", {}).items():
        inc_dst = os.path.join(out_dir, rel_path)
        download_file(inc["url"], inc_dst)
    log_credit(f"models/{slug}/{main_fn}", slug, slug)
    print(f"[OK] High-Poly Model '{slug}' ({res}) -> {main_dst}")
    return main_dst

def fetch_hdri(slug: str, res: str = "2k"):
    files = api_get(f"/files/{slug}")
    hdri_block = files.get("hdri", {})
    res_dict = hdri_block.get(res) or hdri_block.get("1k")
    if not res_dict:
        print(f"[WARN] No HDRI found for '{slug}'")
        return None
    os.makedirs(HDRI_DIR, exist_ok=True)
    for ext in ("hdr", "exr"):
        if ext in res_dict and "url" in res_dict[ext]:
            dst = os.path.join(HDRI_DIR, f"{slug}_{res}.{ext}")
            download_file(res_dict[ext]["url"], dst)
            log_credit(f"hdri/{slug}_{res}.{ext}", f"HDRI {slug}", slug)
            print(f"[OK] HDRI '{slug}' ({res}) -> {dst}")
            return dst
    return None

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--search-tex")
    ap.add_argument("--get-tex")
    ap.add_argument("--search-model")
    ap.add_argument("--get-model")
    ap.add_argument("--search-hdri")
    ap.add_argument("--get-hdri")
    ap.add_argument("--res", default="2k")
    args = ap.parse_args()
    if args.search_tex:
        search_assets("textures", args.search_tex)
    if args.get_tex:
        fetch_texture(args.get_tex, args.res)
    if args.search_model:
        search_assets("models", args.search_model)
    if args.get_model:
        fetch_model(args.get_model, args.res)
    if args.search_hdri:
        search_assets("hdris", args.search_hdri)
    if args.get_hdri:
        fetch_hdri(args.get_hdri, args.res)
