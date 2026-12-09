"""
Auto-searches and downloads genuine CC0 / Public Domain Foley Sound Effects on demand
from OpenGameArt.org (CC0) and Wikimedia Commons (CC0 / Public Domain), trims silence,
applies smooth fade-out, normalizes to 48kHz stereo WAV, and prints CREDITS.md entries.

Usage:
  # Fetch one or more custom context-specific Foley SFX for a video:
  python code/tools/fetch_cc0_sfx.py --get cash_register "cash register" --dur 1.8
  python code/tools/fetch_cc0_sfx.py --get clock_tick "clock ticking" --get paper_peel "paper tear" --dur 2.0
  # Or refresh default starter pack:
  python code/tools/fetch_cc0_sfx.py
"""
import argparse
import json
import os
import re
import subprocess
import urllib.parse
import urllib.request

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "public", "sfx"))
os.makedirs(BASE, exist_ok=True)
UA = {"User-Agent": "PVM-Studio-SFX-Fetcher/1.0 (https://youtube.com/@pvm219)"}

QUERIES = {
    "whoosh":      ("whoosh", 1.2),
    "pop":         ("click", 0.6),
    "ding":        ("chime+ding+coin", 1.4),
    "bell":        ("bell+ring", 1.8),
    "boom":        ("explosion+impact+boom", 1.8),
    "shock":       ("thunder", 1.5),
    "ship_horn":   ("horn", 2.4),
    "glass_break": ("glass+break+shatter", 1.5),
}


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "ignore")


def find_opengameart_cc0(query: str, used_pages: set[str]):
    q = urllib.parse.quote_plus(query)
    search_url = (
        f"https://opengameart.org/art-search-advanced?keys={q}"
        f"&field_art_type_tid%5B%5D=13&field_art_licenses_tid%5B%5D=4&sort_by=count&sort_order=DESC"
    )
    try:
        html = fetch_text(search_url)
    except Exception:
        return None
    pages = []
    for m in re.findall(r'href="(/content/[^"#?]+)"', html):
        if m not in pages and not m.startswith("/content/faq") and not m.startswith("/content/about"):
            pages.append(m)

    for rel in pages[:10]:
        page_url = "https://opengameart.org" + rel
        if page_url in used_pages:
            continue
        try:
            phtml = fetch_text(page_url)
        except Exception:
            continue
        if "CC0" not in phtml and "publicdomain/zero" not in phtml:
            continue
        title_m = re.search(r"<title>(.*?)\s*\|\s*OpenGameArt", phtml)
        title = title_m.group(1).strip() if title_m else rel
        author_m = re.search(r'class="username"[^>]*>([^<]+)<', phtml)
        author = author_m.group(1).strip() if author_m else "OpenGameArt CC0 Author"
        audio_urls = re.findall(
            r'href="(https://opengameart\.org/sites/default/files/[^"]+\.(?:wav|ogg|mp3))"',
            phtml,
            re.IGNORECASE,
        )
        if audio_urls:
            used_pages.add(page_url)
            return {
                "title": title,
                "author": author,
                "license": "CC0 1.0 (Public Domain)",
                "page": page_url,
                "file_url": audio_urls[0],
            }
    return None


def find_wikimedia_cc0(query: str, used_pages: set[str]):
    """Search Wikimedia Commons for genuine CC0 / Public Domain / CC BY real-world audio foley."""
    q = urllib.parse.quote_plus(f"{query} ogg OR wav")
    api_url = (
        "https://commons.wikimedia.org/w/api.php?action=query&format=json"
        f"&generator=search&gsrsearch={q}&gsrnamespace=6&gsrlimit=15"
        "&prop=imageinfo&iiprop=url|extmetadata|mime"
    )
    try:
        data = json.loads(fetch_text(api_url))
    except Exception:
        return None
    pages = (data.get("query") or {}).get("pages") or {}
    for _, p in pages.items():
        title = p.get("title", "")
        iis = p.get("imageinfo") or []
        if not iis:
            continue
        ii = iis[0]
        url = ii.get("url", "")
        if not re.search(r"\.(wav|ogg|oga|mp3|flac)$", url, re.I):
            continue
        if url in used_pages:
            continue
        meta = ii.get("extmetadata") or {}
        lic = (meta.get("LicenseShortName") or {}).get("value", "")
        # Only accept CC0, Public Domain, or CC BY (strictly zero NC!)
        if "NC" in lic.upper():
            continue
        if not any(k in lic.upper() for k in ("CC0", "PUBLIC DOMAIN", "PD", "CC BY")):
            continue
        author_raw = (meta.get("Artist") or {}).get("value", "Wikimedia Commons Author")
        author = re.sub(r"<[^>]+>", "", author_raw).strip()[:60] or "Wikimedia Commons Author"
        page_url = f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(title.replace(' ', '_'))}"
        used_pages.add(url)
        return {
            "title": title.replace("File:", ""),
            "author": author,
            "license": lic,
            "page": page_url,
            "file_url": url,
        }
    return None


def find_sfx(query: str, used_pages: set[str], prefer_real: bool = True):
    if prefer_real:
        info = find_wikimedia_cc0(query, used_pages) or find_opengameart_cc0(query, used_pages)
    else:
        info = find_opengameart_cc0(query, used_pages) or find_wikimedia_cc0(query, used_pages)
    return info


def download_and_convert(name: str, info: dict, max_dur: float):
    ext = os.path.splitext(urllib.parse.urlparse(info["file_url"]).path)[1] or ".wav"
    tmp_path = os.path.join(BASE, f"_tmp_{name}{ext}")
    out_wav = os.path.join(BASE, f"{name}.wav")
    req = urllib.request.Request(info["file_url"], headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r, open(tmp_path, "wb") as f:
        f.write(r.read())
    fade_start = max(0.2, max_dur - 0.18)
    af = (
        f"silenceremove=start_periods=1:start_threshold=-45dB:detection=peak,"
        f"atrim=0:{max_dur},"
        f"afade=t=out:st={fade_start:.2f}:d=0.18,"
        f"loudnorm=I=-14:TP=-1.5:LRA=11"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", tmp_path,
            "-af", af,
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_wav,
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    os.remove(tmp_path)
    sz = os.path.getsize(out_wav) / 1024
    print(f"[OK] {name}.wav ({sz:.0f} KB) <- {info['title']} by {info['author']} [{info['license']}]")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--get", nargs=2, action="append", metavar=("NAME", "QUERY"),
                    help="Search & download a specific Foley SFX by name and query")
    ap.add_argument("--dur", type=float, default=1.8, help="Max clip duration in seconds")
    ap.add_argument("--oga-first", action="store_true", help="Prefer OpenGameArt before Wikimedia")
    args = ap.parse_args()

    used: set[str] = set()
    results = {}

    if args.get:
        items = [(name, query, args.dur) for name, query in args.get]
    else:
        items = [(name, q, d) for name, (q, d) in QUERIES.items()]

    for name, q, max_dur in items:
        print(f"Searching Foley SFX for '{name}' ({q})...")
        info = find_sfx(q, used, prefer_real=not args.oga_first)
        if not info:
            print(f"[WARN] No CC0/CC-BY audio found for {name}")
            continue
        try:
            download_and_convert(name, info, max_dur)
            results[name] = info
        except Exception as e:
            print(f"[ERR] Failed {name}: {e}")

    if results:
        print("\n--- CREDITS.md SFX ENTRIES ---")
        for name, info in results.items():
            print(f"| `sfx/{name}.wav` | {info['title']} | {info['author']} | {info['license']} | {info['page']} |")


if __name__ == "__main__":
    main()
