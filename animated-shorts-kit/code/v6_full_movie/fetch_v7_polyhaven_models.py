"""Download ~18 CC0 Studio-Grade 3D Models (1k GLTF + textures) from Poly Haven API for V7 Studio Cinema.
All assets are 100% CC0 Public Domain -> reusable permanently across all WW1 & Vietnamese historical shorts!
Output: e:\\Animation\\animated-shorts-kit\\code\\v6_full_movie\\assets_3d\\<asset_id>\\<asset_id>_1k.gltf
"""
import os
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

OUT_ROOT = r"e:\Animation\animated-shorts-kit\code\v6_full_movie\assets_3d"
os.makedirs(OUT_ROOT, exist_ok=True)

ASSETS = [
    "cannon_01",
    "wooden_military_crate",
    "ammo_box",
    "Lantern_01",
    "vintage_oil_lamp",
    "caged_hanging_light",
    "vintage_binocular",
    "bolt_action_rifle_7_62",
    "wooden_axe",
    "WoodenChair_01",
    "wooden_table_02",
    "bar_chair_round_01",
    "Shelf_01",
    "russian_food_cans_01",
    "can_rusted",
    "wooden_ladder",
    "stationery_supplies",
    "bark_debris_01",
    "grass_medium_01",
    "boulder_01",
]

HEADERS = {"User-Agent": "PVM-Studio-V7/1.0"}


def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))


def download_file(url, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.exists(dest) and os.path.getsize(dest) > 100:
        return True
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=45) as r:
        data = r.read()
    with open(dest, "wb") as f:
        f.write(data)
    return True


def fetch_asset(aid):
    adir = os.path.join(OUT_ROOT, aid)
    os.makedirs(adir, exist_ok=True)
    try:
        files = fetch_json(f"https://api.polyhaven.com/files/{aid}")
        gltf_blk = files.get("gltf", {})
        res = "1k" if "1k" in gltf_blk else (list(gltf_blk.keys())[0] if gltf_blk else None)
        if not res:
            print(f"SKIP_NO_GLTF: {aid}")
            return aid, False
        entry = gltf_blk[res].get("gltf", {})
        main_url = entry.get("url")
        if not main_url:
            print(f"SKIP_NO_URL: {aid}")
            return aid, False
        main_name = os.path.basename(main_url)
        download_file(main_url, os.path.join(adir, main_name))
        inc = entry.get("include", {})
        for rel_path, meta in inc.items():
            u = meta.get("url")
            if u:
                download_file(u, os.path.join(adir, rel_path))
        print(f"DL_OK: {aid} ({res}, {1 + len(inc)} files)")
        return aid, True
    except Exception as e:
        print(f"DL_ERR: {aid} -> {e}")
        return aid, False


def main():
    with ThreadPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(fetch_asset, ASSETS))
    ok = [a for a, s in res if s]
    fail = [a for a, s in res if not s]
    print(f"V7_ASSETS_DONE: ok={len(ok)}/{len(ASSETS)} fail={fail}")


if __name__ == "__main__":
    main()
