"""Download Điện Biên Phủ / Tô Vĩnh Diện Stylized Polyfork .glb & Poly Haven CC0 3D pack into assets_3d/."""
import os, subprocess, concurrent.futures, json, urllib.request, shutil

CODE_DIR = r"e:\Animation\animated-shorts-kit\code"
OUT_BASE = r"e:\Animation\animated-shorts-kit\code\v6_full_movie\assets_3d"
CREDITS_PATH = r"e:\Animation\animated-shorts-kit\CREDITS.md"

POLYFORK_DBP = {
    "pf_aa_gun":          "anti-aircraft-gun-93cc80",
    "pf_banana_plant":    "banana-plant-978d7f",
    "pf_bamboo_grove":    "bamboo-grove-clump-7c747d",
    "pf_tropical_fern":   "tropical-fern-bush-c70147",
    "pf_tree_fern":       "tree-fern-78320e",
    "pf_fern_boulder":    "fern-covered-boulder-2e0375",
    "pf_c47_aircraft":    "twin-engine-piston-light-f417c7",
    "pf_wine_glass":      "stemmed-wine-glass-a4f002",
    "pf_wine_bottle":     "wine-bottle-75a822",
    "pf_flagpole":        "chilean-flag-on-a-8b9693",
    "pf_palm_tree":       "palm-tree-a307da",
    "pf_tall_pine":       "tall-pine-tree-ab4108",
    "pf_twisted_pine":    "twisted-pine-on-a-525dc7",
    "pf_steel_helmet":    "steel-helmet-f5aa7d",
}

POLYHAVEN_DBP = [
    "island_tree_01",
    "island_tree_02",
    "fern_02",
    "shrub_01",
    "shrub_02",
    "tree_small_02",
]


def fetch_pf(item):
    aid, pf_id = item
    dst_dir = os.path.join(OUT_BASE, aid)
    dst_glb = os.path.join(dst_dir, f"{pf_id}.glb")
    if os.path.isfile(dst_glb):
        return aid, "cached"
    os.makedirs(dst_dir, exist_ok=True)
    npx = "npx.cmd" if os.name == "nt" else "npx"
    r = subprocess.run([npx, "polyfork", "add", pf_id, "--dir", dst_dir],
                       cwd=CODE_DIR, capture_output=True, text=True, timeout=90)
    if r.returncode == 0 and any(fn.endswith(".glb") for fn in os.listdir(dst_dir)):
        return aid, "ok"
    return aid, f"fail(rc={r.returncode}):{(r.stderr or r.stdout).strip()[:120]}"


def fetch_ph(aid):
    dst_dir = os.path.join(OUT_BASE, aid)
    if os.path.isdir(dst_dir) and any(fn.endswith((".gltf", ".glb")) for fn in os.listdir(dst_dir)):
        return aid, "cached"
    os.makedirs(dst_dir, exist_ok=True)
    headers = {"User-Agent": "PVM-Kit/1.0"}
    try:
        req = urllib.request.Request(f"https://api.polyhaven.com/files/{aid}", headers=headers)
        data = json.loads(urllib.request.urlopen(req, timeout=25).read())
        gltf_blk = data.get("gltf", {})
        res_k = "1k" if "1k" in gltf_blk else (list(gltf_blk.keys())[0] if gltf_blk else None)
        if not res_k:
            return aid, "no_gltf"
        entry = gltf_blk[res_k]["gltf"]
        main_url = entry["url"]
        main_fn = os.path.basename(main_url)
        with urllib.request.urlopen(urllib.request.Request(main_url, headers=headers), timeout=40) as r, \
             open(os.path.join(dst_dir, main_fn), "wb") as f:
            shutil.copyfileobj(r, f)
        for rel_p, inc in entry.get("include", {}).items():
            out_p = os.path.join(dst_dir, rel_p.replace("/", os.sep))
            os.makedirs(os.path.dirname(out_p), exist_ok=True)
            with urllib.request.urlopen(urllib.request.Request(inc["url"], headers=headers), timeout=40) as r, \
                 open(out_p, "wb") as f:
                shutil.copyfileobj(r, f)
        return aid, f"ok({res_k})"
    except Exception as e:
        return aid, f"fail:{e}"


if __name__ == "__main__":
    print("=== Downloading Polyfork Stylized .glb Pack (DBP / Tô Vĩnh Diện) ===", flush=True)
    pf_ok, pf_fail = [], []
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for aid, st in ex.map(fetch_pf, POLYFORK_DBP.items()):
            print(f"  PF {aid:20s} -> {st}", flush=True)
            (pf_ok if st in ("ok", "cached") else pf_fail).append((aid, st))

    print("=== Downloading Poly Haven CC0 Tropical Jungle Pack ===", flush=True)
    ph_ok, ph_fail = [], []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for aid, st in ex.map(fetch_ph, POLYHAVEN_DBP):
            print(f"  PH {aid:20s} -> {st}", flush=True)
            (ph_ok if st.startswith(("ok", "cached")) else ph_fail).append((aid, st))

    if os.path.isfile(CREDITS_PATH):
        with open(CREDITS_PATH, "r", encoding="utf-8") as cf:
            existing = cf.read()
        add_lines = []
        for aid, pf_id in POLYFORK_DBP.items():
            if f"`{aid}`" not in existing:
                add_lines.append(f"- `{aid}` (`{pf_id}.glb`) — Polyfork Stylized 3D Library (commercial video license)")
        for aid in POLYHAVEN_DBP:
            if f"`{aid}`" not in existing:
                add_lines.append(f"- `{aid}` — Poly Haven CC0 (`https://polyhaven.com/a/{aid}`)")
        if add_lines:
            with open(CREDITS_PATH, "a", encoding="utf-8") as cf:
                cf.write("\n### Điện Biên Phủ / Tô Vĩnh Diện 3D Asset Pack (Polyfork & Poly Haven CC0)\n" + "\n".join(add_lines) + "\n")
    print(f"DBP_ASSETS_DONE: PF={len(pf_ok)}/{len(POLYFORK_DBP)} PH={len(ph_ok)}/{len(POLYHAVEN_DBP)} fail_pf={pf_fail} fail_ph={ph_fail}")
