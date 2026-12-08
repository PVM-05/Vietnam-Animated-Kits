"""Restore missing Polyfork .glb models listed in CREDITS.md into code/public/models/."""
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CREDITS = os.path.join(ROOT, "CREDITS.md")
CODE_DIR = os.path.join(ROOT, "code")
MODELS_DIR = os.path.join(CODE_DIR, "public", "models")

def main():
    if not os.path.exists(CREDITS):
        print(f"[ERROR] CREDITS.md not found at {CREDITS}")
        sys.exit(1)
    os.makedirs(MODELS_DIR, exist_ok=True)
    text = open(CREDITS, encoding="utf-8").read()
    # Parse table rows: | `model-id.glb` | Polyfork ... |
    models = re.findall(r"\|\s*`([a-zA-Z0-9._-]+\.glb)`\s*\|\s*Polyfork", text)
    if not models:
        print("[WARN] No Polyfork .glb entries found in CREDITS.md")
        return
    missing = [m for m in models if not os.path.exists(os.path.join(MODELS_DIR, m))]
    print(f"[restore_models] Total in CREDITS.md: {len(models)} | Present: {len(models) - len(missing)} | Missing: {len(missing)}")
    if not missing:
        print("[restore_models] All models are already present locally!")
        return
    npx = "npx.cmd" if os.name == "nt" else "npx"
    failed = []
    for m in missing:
        model_id = m[:-4]  # strip .glb
        print(f"  Downloading {model_id}...")
        r = subprocess.run([npx, "polyfork", "add", model_id, "--dir", "public/models"], cwd=CODE_DIR)
        if r.returncode != 0 or not os.path.exists(os.path.join(MODELS_DIR, m)):
            failed.append(m)
    if failed:
        print(f"[ERROR] Failed to restore: {', '.join(failed)}")
        sys.exit(1)
    print(f"[restore_models] Restored {len(missing)} models successfully!")

if __name__ == "__main__":
    main()
