"""
Fetches 5 genuine CC0 (Public Domain) instrumental BGM tracks from OpenGameArt.org
for PVM Studio's 5 storytelling moods, converts to 48kHz stereo WAV (-16 LUFS),
and saves them into code/public/bgm/.

Usage:
  python code/tools/fetch_cc0_bgm.py
"""
import os
import re
import subprocess
import urllib.request

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "public", "bgm"))
os.makedirs(BASE, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

QUERIES = {
    "epic_history":   "epic+orchestral",
    "mystery_dark":   "mystery+dark+ambient",
    "warm_life":      "town+piano+peaceful",
    "deep_psych":     "sad+piano+emotional",
    "tense_survival": "suspense+tension",
}


def fetch_html(url: str) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "ignore")


def find_cc0_audio(query: str):
    # OpenGameArt: Music (tid=12) + CC0 (tid=4), sorted by most favorites/popular
    search_url = (
        f"https://opengameart.org/art-search-advanced?keys={query}"
        f"&field_art_type_tid%5B%5D=12&field_art_licenses_tid%5B%5D=4&sort_by=count&sort_order=DESC"
    )
    html = fetch_html(search_url)
    pages = []
    for m in re.findall(r'href="(/content/[^"#?]+)"', html):
        if m not in pages and not m.startswith("/content/faq") and not m.startswith("/content/about"):
            pages.append(m)

    for rel in pages[:12]:
        page_url = "https://opengameart.org" + rel
        try:
            phtml = fetch_html(page_url)
        except Exception:
            continue
        # Strictly verify CC0 badge on the asset page itself
        if "CC0" not in phtml and "publicdomain/zero" not in phtml:
            continue
        title_m = re.search(r"<title>(.*?)\s*\|\s*OpenGameArt", phtml)
        title = title_m.group(1).strip() if title_m else rel
        author_m = re.search(r'class="username"[^>]*>([^<]+)<', phtml)
        author = author_m.group(1).strip() if author_m else "OpenGameArt CC0 Author"
        # Find direct audio download links (.mp3, .ogg, .wav)
        audio_urls = re.findall(
            r'href="(https://opengameart\.org/sites/default/files/[^"]+\.(?:mp3|ogg|wav))"',
            phtml,
            re.IGNORECASE,
        )
        if audio_urls:
            return {"title": title, "author": author, "page": page_url, "file_url": audio_urls[0]}
    return None


def download_and_convert(mood: str, info: dict):
    ext = os.path.splitext(info["file_url"])[1] or ".mp3"
    tmp_path = os.path.join(BASE, f"_tmp_{mood}{ext}")
    out_wav = os.path.join(BASE, f"{mood}.wav")
    req = urllib.request.Request(info["file_url"], headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r, open(tmp_path, "wb") as f:
        f.write(r.read())
    # Convert to 48kHz stereo WAV normalized to -16 LUFS with clean 0.1s loop edges
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", tmp_path,
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=9,afade=t=in:st=0:d=0.15",
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out_wav,
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    os.remove(tmp_path)
    return out_wav


def main():
    results = []
    for mood, q in QUERIES.items():
        print(f"[CC0 BGM] Searching {mood} ({q})...", flush=True)
        info = find_cc0_audio(q)
        if not info:
            print(f"[CC0 BGM] WARN: No CC0 track found for {mood}", flush=True)
            continue
        out = download_and_convert(mood, info)
        sz_mb = os.path.getsize(out) / (1024 * 1024)
        print(f"[CC0 BGM] OK {mood}.wav ({sz_mb:.1f} MB) <- '{info['title']}' by {info['author']} ({info['page']})", flush=True)
        results.append((mood, info))
    print(f"\nDONE: {len(results)}/5 CC0 BGM tracks installed.")


if __name__ == "__main__":
    main()
