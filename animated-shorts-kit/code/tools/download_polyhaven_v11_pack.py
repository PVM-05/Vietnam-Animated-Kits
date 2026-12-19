"""Download 20 additional Poly Haven CC0 1k GLTF architectural/WWI/terrain models for V11 Asset-First Overhaul."""
import os, json, urllib.request, concurrent.futures

OUT_BASE = r"e:\Animation\animated-shorts-kit\code\v6_full_movie\assets_3d"
HEADERS = {"User-Agent": "PVM-Animation-Kit/1.0"}

ASSETS = [
    "plunger",
    "modular_airduct_rectangular_01",
    "utility_box_01",
    "utility_box_02",
    "wooden_crate_01",
    "wooden_crate_02",
    "concrete_road_barrier",
    "coastal_cliff_01",
    "coast_land_rocks_02",
    "namaqualand_cliff_01",
    "wine_bottles_01",
    "wooden_lantern_01",
    "industrial_caged_sconce",
    "large_castle_door",
    "modular_chainlink_fence",
    "metal_toolbox",
    "oil_tin",
    "medical_box",
    "wooden_stool_01",
    "rock_face_01",
    "stone_01",
    "hatchet",
]

def _get(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def download_one(aid):
    adir = os.path.join(OUT_BASE, aid)
    if os.path.isdir(adir) and any(f.endswith((".gltf", ".glb")) for f in os.listdir(adir)):
        return aid, "cached"
    try:
        meta = json.loads(_get(f"https://api.polyhaven.com/files/{aid}").decode("utf-8"))
        gltf_blk = meta.get("gltf", {})
        res_key = "1k" if "1k" in gltf_blk else (sorted(gltf_blk.keys())[0] if gltf_blk else None)
        if not res_key:
            return aid, "no_gltf"
        entry = gltf_blk[res_key]["gltf"]
        os.makedirs(adir, exist_ok=True)
        # Main .gltf file
        main_url = entry["url"]
        main_fn = os.path.basename(main_url.split("?")[0])
        with open(os.path.join(adir, main_fn), "wb") as f:
            f.write(_get(main_url))
        # Included .bin and textures
        for rel_p, inc in entry.get("include", {}).items():
            dst = os.path.join(adir, rel_p.replace("/", os.sep))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "wb") as f:
                f.write(_get(inc["url"]))
        return aid, "ok"
    except Exception as e:
        return aid, f"err:{e}"

if __name__ == "__main__":
    ok, fail = [], []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for aid, st in ex.map(download_one, ASSETS):
            print(f"  {aid:32s} -> {st}", flush=True)
            if st in ("ok", "cached"):
                ok.append(aid)
            else:
                fail.append((aid, st))
    print(f"V11_POLYHAVEN_PACK_DONE: ok={len(ok)}/{len(ASSETS)} fail={fail}")
