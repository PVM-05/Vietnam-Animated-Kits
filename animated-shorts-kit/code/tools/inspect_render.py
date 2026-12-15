"""Đo bản dựng và các cảnh đã biết bằng FFmpeg trên Windows hoặc Unix."""

import argparse
import json
import math
import re
import subprocess
from fractions import Fraction
from pathlib import Path


def inspect(video, shot_starts):
    metadata = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(video)
    ]))
    image = next(stream for stream in metadata["streams"] if stream["codec_type"] == "video")
    fps = float(Fraction(image["avg_frame_rate"]))
    duration = float(image.get("duration", metadata["format"]["duration"]))
    if shot_starts[0] != 0 or any(not math.isfinite(t) or t < 0 or t >= duration for t in shot_starts):
        raise ValueError("Danh sách cảnh phải bắt đầu từ 0 và kết thúc trước thời lượng video.")
    if any(b <= a for a, b in zip(shot_starts, shot_starts[1:])):
        raise ValueError("Mốc bắt đầu cảnh phải tăng nghiêm ngặt.")

    width, height = 54, 96
    pixels = width * height
    data = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(video), "-an",
        "-vf", f"crop=iw:trunc(ih*0.64/2)*2:0:0,scale={width}:{height},format=gray",
        "-f", "rawvideo", "-",
    ])
    frames = len(data) // pixels
    if frames == 0:
        raise ValueError("Video không có khung hình đọc được.")
    first = memoryview(data)
    shots = []
    for start, end in zip(shot_starts, [*shot_starts[1:], duration]):
        lo, hi = round(start * fps), min(frames, round(end * fps))
        differences = []
        for index in range(lo + 1, hi):
            before = first[(index - 1) * pixels:index * pixels]
            after = first[index * pixels:(index + 1) * pixels]
            differences.append(sum(abs(a - b) for a, b in zip(before, after)) / pixels / 255)
        shots.append({
            "bat_dau_giay": start,
            "ket_thuc_giay": round(end, 3),
            "thoi_luong_giay": round(end - start, 3),
            "chenh_lech_do_sang_trung_binh": round(sum(differences) / len(differences), 5) if differences else None,
        })

    audio = None
    if any(stream["codec_type"] == "audio" for stream in metadata["streams"]):
        measured = subprocess.run([
            "ffmpeg", "-nostats", "-hide_banner", "-i", str(video), "-vn",
            "-af", "loudnorm=print_format=json", "-f", "null", "-",
        ], capture_output=True, text=True, check=True)
        results = re.findall(r'\{\s*"input_i".*?\}', measured.stderr, re.DOTALL)
        if results:
            values = json.loads(results[-1])
            audio = {
                "LUFS_tich_hop": values["input_i"],
                "dBTP_dinh_that": values["input_tp"],
                "LRA": values["input_lra"],
            }
    return {
        "tep": str(video),
        "chieu_rong": image["width"],
        "chieu_cao": image["height"],
        "khung_hinh_moi_giay": fps,
        "thoi_luong_giay": round(duration, 3),
        "so_khung_hinh": frames,
        "am_thanh": audio,
        "ghi_chu": "Chênh lệch độ sáng đo trên 64% phía trên ảnh, không diễn giải thành vận tốc máy quay.",
        "cac_canh": shots,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--shots", required=True, help="Mốc cảnh theo giây, ngăn cách bằng dấu phẩy.")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    points = [float(value.strip()) for value in args.shots.split(",")]
    report = inspect(args.video, points)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
