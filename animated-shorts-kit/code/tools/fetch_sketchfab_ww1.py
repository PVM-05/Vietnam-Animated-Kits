"""Official Sketchfab v3 API downloader for curated CC-BY / CC0 WW1 Hero 3D Models (.glb/.gltf).
Usage:
  1. Get your free Sketchfab API token from https://sketchfab.com/settings/password
  2. Run:
       $env:SKETCHFAB_API_TOKEN = "<YOUR_TOKEN>"
       python code/tools/fetch_sketchfab_ww1.py
  OR manually download GLB files from the curated URLs into:
       code/v6_full_movie/assets_3d/<asset_id>/<asset_id>.glb
  Every downloaded model automatically logs CC-BY author & license attribution into CREDITS.md!
"""
import json
import os
import shutil
import sys
import urllib.request
import zipfile

ASSETS_3D_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie\assets_3d"
CREDITS_PATH = r"e:\Animation\animated-shorts-kit\CREDITS.md"
os.makedirs(ASSETS_3D_DIR, exist_ok=True)

# Curated downloadable game-ready WW1 hero models (clean polycounts for fast Cycles RTX rendering!)
SKETCHFAB_PACK = [
    ("skf_trench_set",        "f91624a4e7bd4832ba06f8f7f3ff45e5", "Trench set (WW1 modular trench)", "Richi11"),
    ("skf_field_gun_75mm",    "f717828c62264b66a2235f585b85d729", "75mm Field Gun (WW1 spoked artillery)", "kisotsu"),
    ("skf_ww1_artillery",     "4ee955fda8db4a2ea9e6a5fe7beded21", "WW1 Artillery", "LukasBobor"),
    ("skf_caquot_balloon",    "6505e342f89f400ea889795c732082f8", "Caquot Observation Balloon", "Acum100ani.ro"),
    ("skf_sandbag_single",    "8560a93adc7d4c8781d45bac09ddf7b9", "Sculpted Sandbag", "capus.design"),
    ("skf_sandbag_wall",      "6ab8f2c7db3d46f49b5b58ae0b686e2e", "Sandbag Wall 02", "PieterSnauwaert"),
    ("skf_barbed_barrier",    "a99f8daa113a4439b24869e41643ecb4", "Wooden Barbed Wire Barrier", "ahmagh2e"),
    ("skf_corrugated_panels", "ea06568a9e304ecc806cb7cb0552e269", "Rusted Corrugated Panels", "sousinho"),
    ("skf_wooden_pallet",     "95d1659e3e2b4900a40a650e6906d970", "Old Wooden Pallet / Duckboard", "lferic"),
    ("skf_military_tent",     "979c0784868b4fdeb2b4563f65e0b5b4", "Military Tent", "venik42"),
    ("skf_ruined_church",     "ab40afe857a6409e9334345622ae6e05", "Ruined Church", "coulbi.tim.friedmann"),
    ("skf_old_barn",          "3366ee69c2dd4908a99f386e07faa1d6", "Old Wooden Barn", "narighillya"),
    ("skf_dead_stump",        "7efdf3304fa64258a90be4f47b9aedb6", "Dead Tree Log Stump", "gamingassets"),
]


def main():
    token = os.environ.get("SKETCHFAB_API_TOKEN", "").strip()
    if not token and len(sys.argv) > 1:
        token = sys.argv[1].strip()
    if not token:
        print("NO SKETCHFAB_API_TOKEN SET. Set $env:SKETCHFAB_API_TOKEN or pass token as arg.")
        print("Curated URLs for 1-click GLB download:")
        for aid, uid, label, author in SKETCHFAB_PACK:
            print(f"  - {aid}: https://sketchfab.com/3d-models/{uid}  ({label} by {author})")
        sys.exit(2)

    headers = {
        "Authorization": f"Token {token}",
        "User-Agent": "PVM-Animation-Kit/1.0",
    }
    ok, fail, credits_lines = 0, [], []
    for aid, uid, label, author in SKETCHFAB_PACK:
        dst_dir = os.path.join(ASSETS_3D_DIR, aid)
        if os.path.isdir(dst_dir) and any(fn.endswith((".glb", ".gltf")) for fn in os.listdir(dst_dir)):
            print(f"SKIP_EXISTS: {aid}")
            ok += 1
            continue
        try:
            req = urllib.request.Request(f"https://api.sketchfab.com/v3/models/{uid}/download", headers=headers)
            info = json.loads(urllib.request.urlopen(req, timeout=25).read())
            dl = info.get("glb") or info.get("gltf")
            if not dl or "url" not in dl:
                print(f"NO_GLB_OR_GLTF: {aid} ({list(info.keys())})")
                fail.append(aid)
                continue
            os.makedirs(dst_dir, exist_ok=True)
            is_glb = ("glb" in info and info["glb"] is dl)
            tmp_path = os.path.join(dst_dir, f"{aid}.glb" if is_glb else f"{aid}.zip")
            req_f = urllib.request.Request(dl["url"], headers={"User-Agent": "PVM-Animation-Kit/1.0"})
            with urllib.request.urlopen(req_f, timeout=90) as r, open(tmp_path, "wb") as f:
                shutil.copyfileobj(r, f)
            if not is_glb and tmp_path.endswith(".zip"):
                with zipfile.ZipFile(tmp_path, "r") as zf:
                    zf.extractall(dst_dir)
                os.remove(tmp_path)
            print(f"DOWNLOADED_SKETCHFAB: {aid} ({'GLB' if is_glb else 'GLTF'})")
            credits_lines.append(f"- `{aid}`: \"{label}\" by {author} — https://sketchfab.com/3d-models/{uid} (Sketchfab CC-BY/CC0)")
            ok += 1
        except Exception as e:
            print(f"FAIL {aid} ({uid}): {e}")
            fail.append(aid)

    if credits_lines and os.path.exists(CREDITS_PATH):
        with open(CREDITS_PATH, "r", encoding="utf-8") as cf:
            existing = cf.read()
        new_lines = [ln for ln in credits_lines if ln.split(":")[0] not in existing]
        if new_lines:
            with open(CREDITS_PATH, "a", encoding="utf-8") as cf:
                cf.write("\n### Sketchfab CC-BY / CC0 WW1 3D Hero Models (V10 Upgrade)\n" + "\n".join(new_lines) + "\n")
    print(f"SKETCHFAB_PACK_DONE: ok={ok}/{len(SKETCHFAB_PACK)} fail={fail}")


if __name__ == "__main__":
    main()
