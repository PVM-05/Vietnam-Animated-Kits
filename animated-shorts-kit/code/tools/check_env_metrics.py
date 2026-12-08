# Programmatic Environment Quality Metric Checker (flat-blank-region detector)
# Measures largest contiguous low-texture flat region in non-sky area of rendered stills (rule: <= 15% of frame).
import sys, os
import numpy as np
from PIL import Image

def check_image(path: str):
    im = Image.open(path).convert("RGB")
    # Downsample to 240x135 for fast connected-component / grid flat-area analysis
    w, h = 240, 135
    arr = np.asarray(im.resize((w, h), Image.Resampling.BILINEAR), dtype=np.float32)
    # Local gradient magnitude (Sobel-like finite difference)
    gx = np.abs(np.diff(arr, axis=1, prepend=arr[:, :1, :])).mean(axis=2)
    gy = np.abs(np.diff(arr, axis=0, prepend=arr[:1, :, :])).mean(axis=2)
    grad = gx + gy
    # Flat pixel: very low local color gradient (< 2.2 out of 255)
    flat = grad < 2.2
    # Exclude top 20% band if it looks like open sky (high blue ratio or uniform dark night sky)
    non_sky = np.ones((h, w), dtype=bool)
    non_sky[: int(h * 0.20), :] = False

    # Quantize flat regions into 12x12 coarse blocks to measure contiguous blank patches
    bh, bw = 9, 16
    cell_h, cell_w = h // bh, w // bw
    flat_grid = np.zeros((bh, bw), dtype=bool)
    for r in range(bh):
        for c in range(bw):
            sub_f = flat[r*cell_h:(r+1)*cell_h, c*cell_w:(c+1)*cell_w]
            sub_ns = non_sky[r*cell_h:(r+1)*cell_h, c*cell_w:(c+1)*cell_w]
            if sub_ns.mean() > 0.5 and sub_f.mean() > 0.85:
                flat_grid[r, c] = True

    # Connected component BFS on flat_grid
    visited = np.zeros_like(flat_grid)
    max_comp = 0
    for r in range(bh):
        for c in range(bw):
            if flat_grid[r, c] and not visited[r, c]:
                q = [(r, c)]
                visited[r, c] = True
                cnt = 0
                while q:
                    cr, cc = q.pop()
                    cnt += 1
                    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                        nr, nc = cr+dr, cc+dc
                        if 0 <= nr < bh and 0 <= nc < bw and flat_grid[nr, nc] and not visited[nr, nc]:
                            visited[nr, nc] = True
                            q.append((nr, nc))
                max_comp = max(max_comp, cnt)

    max_pct = (max_comp / (bh * bw)) * 100.0
    total_flat_pct = (flat[non_sky].mean()) * 100.0
    status = "PASS" if max_pct <= 15.0 else "FAIL"
    print(f"[{status}] {os.path.basename(path):16s} | largest_flat_patch={max_pct:5.1f}% (limit <=15%) | non_sky_flat={total_flat_pct:5.1f}%")
    return max_pct <= 15.0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_env_metrics.py <img1.png> [img2.png ...]")
        sys.exit(1)
    ok = True
    for p in sys.argv[1:]:
        if not check_image(p):
            ok = False
    sys.exit(0 if ok else 1)
