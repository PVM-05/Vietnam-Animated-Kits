"""
Fetches genuine CC0 1.0 (Public Domain) Sound Effects from OpenGameArt.org
to replace synthesized sine SFX in code/public/sfx/, converting to 48kHz stereo WAV (-12 LUFS).

Usage:
  python code/tools/fetch_cc0_sfx.py
"""
import os
import re
import subprocess
import urllib.request

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "public", "sfx"))
os.makedirs(BASE, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

QUERIES = {
    "whoosh":    ("whoosh", 1.2),
    "pop":       ("click", 0.6),
    "ding":      ("chime+ding+coin", 1.4),
    "bell":      ("bell+ring", 1.8),
    "boom":      ("explosion+impact+boom", 1.8),
    "shock":       ("thunder", 1.5),
    "ship_horn":   ("horn", 2.4),
    "glass_break": ("glass+break+shatter", 1.5),
}


def fetch_html(url: str) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "ignore")


def find_cc0_sfx(query: str, used_pages: set[str]):
    # OpenGameArt: Sound Effect (tid=13) + CC0 (tid=4), sorted by popularity
    search_url = (
        f"https://opengameart.org/art-search-advanced?keys={query}"
        f"&field_art_type_tid%5B%5D=13&field_art_licenses_tid%5B%5D=4&sort_by=count&sort_order=DESC"
    )
    html = fetch_html(search_url)
    pages = []
    for m in re.findall(r'href="(/content/[^"#?]+)"', html):
        if m not in pages and not m.startswith("/content/faq") and not m.startswith("/content/about"):
            pages.append(m)

    for rel in pages[:14]:
        page_url = "https://opengameart.org" + rel
        if page_url in used_pages:
            continue
        try:
            phtml = fetch_html(page_url)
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
            return {"title": title, "author": author, "page": page_url, "file_url": audio_urls[0]}
    return None


def download_and_convert(name: str, info: dict, max_dur: float):
    ext = os.path.splitext(info["file_url"])[1] or ".wav"
    tmp_path = os.path.join(BASE, f"_tmp_{name}{ext}")
    out_wav = os.path.join(BASE, f"{name}.wav")
    req = urllib.request.Request(info["file_url"], headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r, open(tmp_path, "wb") as f:
        f.write(r.read())
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", tmp_path,
            "-t", str(max_dur),
            "-af", "loudnorm=I=-12:TP=-1.0:LRA=11",
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_wav,
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    os.remove(tmp_path)
    sz = os.path.getsize(out_wav) / 1024
    print(f"[OK] {name}.wav ({sz:.0f} KB) <- {info['title']} by {info['author']} [CC0]")


def main():
    used: set[str] = set()
    results = {}
    for name, (q, max_dur) in QUERIES.items():
        print(f"Searching CC0 SFX for {name} ({q})...")
        info = find_cc0_sfx(q, used)
        if not info:
            print(f"[WARN] No direct CC0 audio found for {name} (keeping existing)")
            continue
        try:
            download_and_convert(name, info, max_dur)
            results[name] = info
        except Exception as e:
            print(f"[ERR] Failed {name}: {e}")

    print("\n--- CREDITS.md SFX ENTRIES ---")
    for name, info in results.items():
        print(f"| `sfx/{name}.wav` | {info['title']} | {info['author']} | CC0 1.0 (Public Domain) | {info['page']} |")


if __name__ == "__main__":
    main()
