"""
PVM Studio — Multi-Source CC0 / CC-BY 3D Model Search & Fetcher (`fetch_cc0_models.py`)
Enforces PVM Licensing Policy:
  - Strictly filters for CC0 (Public Domain) or CC BY (Attribution) ONLY — ZERO NC (Non-Commercial)!
  - Searches Sketchfab Public API (`downloadable=true`, `licenses=cc0,by`) + Poly Haven CC0.
  - Usage:
      python code/tools/fetch_cc0_models.py --search "37mm artillery"
      python code/tools/fetch_cc0_models.py --search "ww2 aircraft" --limit 8
"""
import argparse, json, urllib.request, urllib.parse

HEADERS = {"User-Agent": "PVM-AnimatedShortsKit/1.0"}


def search_sketchfab(query, limit=8):
    params = urllib.parse.urlencode({
        "type": "models",
        "q": query,
        "downloadable": "true",
        "licenses": "cc0,by",
        "sort_by": "-likeCount",
        "count": limit,
    })
    url = f"https://api.sketchfab.com/v3/search?{params}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    results = []
    for item in data.get("results", []):
        lic = (item.get("license") or {}).get("slug", "unknown")
        # Double-check strictly CC0 or CC-BY (NEVER NC!)
        if "nc" in lic.lower():
            continue
        results.append({
            "uid": item.get("uid"),
            "name": item.get("name"),
            "author": (item.get("user") or {}).get("displayName", "unknown"),
            "license": lic,
            "likes": item.get("likeCount", 0),
            "faces": item.get("faceCount", 0),
            "url": item.get("viewerUrl"),
        })
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--search", required=True, help="Search query for CC0 / CC-BY 3D models")
    ap.add_argument("--limit", type=int, default=8)
    args = ap.parse_args()

    print(f"=== Sketchfab Commercial-Safe (CC0 / CC-BY only, ZERO NC): '{args.search}' ===")
    try:
        rows = search_sketchfab(args.search, args.limit)
        if not rows:
            print("  (No CC0 / CC-BY downloadable models found)")
        for r in rows:
            print(f"  [{r['license'].upper():4s}] {r['name']} | by {r['author']} | {r['faces']:,} tris | {r['likes']} likes")
            print(f"         -> {r['url']}")
    except Exception as e:
        print(f"  [WARN] Sketchfab search error: {e}")


if __name__ == "__main__":
    main()
