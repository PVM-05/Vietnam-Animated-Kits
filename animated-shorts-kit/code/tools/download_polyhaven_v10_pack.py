"""Download curated Poly Haven CC0 1k GLTF 3D studio models directly into assets_3d/ (skips existing)."""
import json
import os
import shutil
import sys
import urllib.request

ASSETS_3D_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie\assets_3d"
PUBLIC_MODELS_DIR = r"e:\Animation\animated-shorts-kit\code\public\models"
os.makedirs(ASSETS_3D_DIR, exist_ok=True)

HEADERS = {"User-Agent": "PVM-Animation-Kit/1.0"}

# High-impact CC0 studio models closing architectural, terrain, foliage, sandbag & WWI prop gaps across Acts 1..6!
TARGETS = [
    # Sculpted real sandbags & sacks (replacing smooth subsurfed cubes across ALL 6 Acts!)
    "compost_bag_02",
    "cement_bag",
    # Modular timber planking, piers, corrugated metal, concrete & ruined architecture!
    "modular_wooden_pier",
    "rollershutter_door",
    "concrete_road_barrier_02",
    "modular_factory_facade",
    "modular_urban_apartments_facade",
    # Real high-poly gnarled dead trunks, tree stumps & subterranean root clusters!
    "dead_tree_trunk_02",
    "dead_quiver_trunk",
    "tree_stump_01",
    "tree_stump_02",
    "root_cluster_02",
    "pine_roots",
    "namaqualand_boulder_02",
    # Real WWI military & bunker hero props (mugs, crates, gas mask, grenade, radio, axe, saw, chess, shelves!)
    "old_military_crate",
    "old_gas_mask",
    "stick_grenade",
    "vintage_radio_transceiver",
    "pot_enamel_01",
    "metal_jerrycan_green",
    "wooden_axe_02",
    "handsaw_wood",
    "chess_set",
    "hanging_industrial_lamp",
    "painted_wooden_shelves",
    "wooden_bucket_01",
]


def _fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())


def _download_file(url, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(dst) and os.path.getsize(dst) > 0:
        return
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=45) as r, open(dst, "wb") as f:
        shutil.copyfileobj(r, f)


def download_asset(aid):
    dst_dir = os.path.join(ASSETS_3D_DIR, aid)
    # Check if already present in assets_3d
    if os.path.isdir(dst_dir) and any(fn.endswith((".gltf", ".glb")) for fn in os.listdir(dst_dir)):
        print(f"SKIP_EXISTS: {aid}")
        return True
    # Copy instantly if already present in code/public/models!
    pub_dir = os.path.join(PUBLIC_MODELS_DIR, aid)
    if os.path.isdir(pub_dir) and any(fn.endswith((".gltf", ".glb")) for fn in os.listdir(pub_dir)):
        shutil.copytree(pub_dir, dst_dir, dirs_exist_ok=True)
        print(f"COPIED_LOCAL: {aid}")
        return True

    files = _fetch_json(f"https://api.polyhaven.com/files/{aid}")
    gltf_section = files.get("gltf", {})
    res_key = "1k" if "1k" in gltf_section else (next(iter(gltf_section.keys()), None))
    if not res_key:
        print(f"NO_GLTF: {aid}")
        return False
    info = gltf_section[res_key]["gltf"]
    main_url = info["url"]
    main_name = os.path.basename(main_url.split("?")[0])
    os.makedirs(dst_dir, exist_ok=True)
    _download_file(main_url, os.path.join(dst_dir, main_name))
    for rel_path, inc in (info.get("include") or {}).items():
        inc_url = inc["url"]
        _download_file(inc_url, os.path.join(dst_dir, rel_path))
    print(f"DOWNLOADED_CC0: {aid} ({res_key}, {1 + len(info.get('include') or {})} files)")
    return True


ok, fail = 0, []
for aid in TARGETS:
    try:
        if download_asset(aid):
            ok += 1
        else:
            fail.append(aid)
    except Exception as e:
        print(f"FAIL {aid}: {e}")
        fail.append(aid)

print(f"POLYHAVEN_PACK_DONE: ok={ok}/{len(TARGETS)} fail={fail}")
