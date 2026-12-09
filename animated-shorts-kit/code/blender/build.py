"""Concatenate blender/parts/*.py into scene.py (includes reusable Vietnamese 3D kit b_vn_sets.py)."""
import glob, os

here = os.path.dirname(os.path.abspath(__file__))
parts = sorted(glob.glob(os.path.join(here, "parts", "*.py")))
out = os.path.join(here, "scene.py")
with open(out, "w", encoding="utf-8") as f:
    for p in parts:
        f.write(open(p, encoding="utf-8").read())
        f.write("\n")
print(f"built {out} from {len(parts)} parts:", [os.path.basename(p) for p in parts])
