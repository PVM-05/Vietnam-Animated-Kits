"""Download 27 curated stylized 3D .glb WWI & European Architecture assets from Polyfork (commercial video license)."""
import os, shutil, subprocess, concurrent.futures

CODE_DIR = r"e:\Animation\animated-shorts-kit\code"
OUT_BASE = r"e:\Animation\animated-shorts-kit\code\v6_full_movie\assets_3d"
TMP_PF   = r"e:\Animation\animated-shorts-kit\code\public\models\_pf_v11_tmp"
os.makedirs(TMP_PF, exist_ok=True)

PACK = {
    "pf_barrage_balloon": "barrage-balloon-2edc43",
    "pf_revetted_trench": "revetted-trench-section-2603a5",
    "pf_open_trench":     "open-trench-bay-45eddb",
    "pf_trench_plate":    "trench-plate-30c3a3",
    "pf_sandbag_wall":    "sandbag-wall-section-7075ee",
    "pf_back_bracing":    "back-bracing-run-91fe8a",
    "pf_timber_dugout":   "timber-dugout-shelter-bbb56d",
    "pf_concrete_pillbox":"concrete-pillbox-ea855a",
    "pf_pier_stair":      "pier-access-stair-7369dc",
    "pf_wattle_fence":    "wattle-fence-run-703830",
    "pf_field_barricade": "field-barricade-a646b9",
    "pf_boardwalk_plank": "boardwalk-plank-tile-678e52",
    "pf_oak_plank_tile":  "oak-plank-floor-tile-70ee12",
    "pf_timber_pallet":   "timber-eur-pallet-a1f655",
    "pf_deck_cannon":     "deck-cannon-17849e",
    "pf_artillery_shell": "artillery-shell-0870bc",
    "pf_commander_tent":  "commander-s-tent-c8b8b5",
    "pf_soldiers_tent":   "soldiers-tent-4bd5b9",
    "pf_parish_church":   "parish-church-543cf8",
    "pf_brick_church":    "brick-church-322885",
    "pf_bell_tower":      "tiered-bell-tower-e1b706",
    "pf_field_barn":      "gabled-field-barn-cc6dd2",
    "pf_timber_barn":     "timber-barn-90b3ce",
    "pf_detached_house":  "small-detached-house-36b4fa",
    "pf_ruined_nave":     "ruined-nave-wall-43d9a0",
    "pf_ruined_gable":    "ruined-gable-end-834895",
    "pf_office_mug":      "office-mug-8afee0",
    "pf_duckboard_walkway":"duckboard-walkway-b523bc",
    "pf_barbed_fence":    "barbed-wire-fence-section-a01906",
}

def fetch_one(item):
    aid, pf_id = item
    dst_dir = os.path.join(OUT_BASE, aid)
    dst_glb = os.path.join(dst_dir, f"{pf_id}.glb")
    if os.path.isfile(dst_glb):
        return aid, "cached"
    os.makedirs(dst_dir, exist_ok=True)
    npx = "npx.cmd" if os.name == "nt" else "npx"
    r = subprocess.run([npx, "polyfork", "add", pf_id, "--dir", dst_dir],
                       cwd=CODE_DIR, capture_output=True, text=True, timeout=60)
    if r.returncode == 0 and os.path.isfile(dst_glb):
        return aid, "ok"
    return aid, f"fail(rc={r.returncode}):{(r.stderr or r.stdout).strip()[:120]}"

if __name__ == "__main__":
    ok, fail = [], []
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for aid, st in ex.map(fetch_one, PACK.items()):
            print(f"  {aid:22s} -> {st}", flush=True)
            if st in ("ok", "cached"): ok.append(aid)
            else: fail.append((aid, st))
    shutil.rmtree(TMP_PF, ignore_errors=True)
    print(f"V11_POLYFORK_PACK_DONE: ok={len(ok)}/{len(PACK)} fail={fail}")
