#!/usr/bin/env python3
"""Sync animated-shorts-kit/SKILL.md -> .agents/skills/animated-shorts-kit/SKILL.md.

Guarantees:
1. Single source of truth: animated-shorts-kit/SKILL.md (all links relative to animated-shorts-kit/).
2. Auto-rewrites Markdown links in .agents/skills/animated-shorts-kit/SKILL.md so they resolve
   cleanly relative to .agents/skills/animated-shorts-kit/ as well.
3. Embeds exact source SHA-256 marker and verifies EVERY relative link target exists on disk!

Usage:
  python code/tools/sync_skill.py          # Sync & verify
  python code/tools/sync_skill.py --check  # Verify sync + link integrity (exit 1 on mismatch)
"""
import hashlib
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
KIT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
REPO_ROOT = os.path.abspath(os.path.join(KIT_ROOT, ".."))

SRC_SKILL = os.path.join(KIT_ROOT, "SKILL.md")
DST_SKILL = os.path.join(REPO_ROOT, ".agents", "skills", "animated-shorts-kit", "SKILL.md")

MD_LINK_RE = re.compile(r"(\[[^\]]+\]\()([^)\s]+)(\))")


def rewrite_link_for_agents(target: str) -> str:
    """Convert a link relative to animated-shorts-kit/ into a link relative to .agents/skills/animated-shorts-kit/."""
    if re.match(r"^[a-zA-Z]+://", target) or target.startswith("#"):
        return target
    path_part, sep, anchor = target.partition("#")
    abs_target = os.path.normpath(os.path.join(KIT_ROOT, path_part))
    rel_from_dst = os.path.relpath(abs_target, os.path.dirname(DST_SKILL)).replace("\\", "/")
    return f"{rel_from_dst}{sep}{anchor}"


def build_agents_skill(src_text: str, src_sha: str) -> str:
    """Produce deterministic mirror text for .agents/skills/animated-shorts-kit/SKILL.md."""
    rewritten = MD_LINK_RE.sub(lambda m: f"{m.group(1)}{rewrite_link_for_agents(m.group(2))}{m.group(3)}", src_text)
    marker = f"<!-- synced-from: animated-shorts-kit/SKILL.md sha256:{src_sha} -->\n"
    # Insert marker right after YAML frontmatter closing '---'
    if rewritten.startswith("---"):
        end_fm = rewritten.find("\n---", 3)
        if end_fm != -1:
            nl = rewritten.find("\n", end_fm + 4)
            if nl != -1:
                return rewritten[: nl + 1] + marker + rewritten[nl + 1 :]
    return marker + rewritten


def verify_links(md_path: str, text: str) -> list[str]:
    base_dir = os.path.dirname(md_path)
    broken = []
    for m in MD_LINK_RE.finditer(text):
        target = m.group(2)
        if re.match(r"^[a-zA-Z]+://", target) or target.startswith("#"):
            continue
        path_part = target.split("#", 1)[0]
        resolved = os.path.normpath(os.path.join(base_dir, path_part))
        if not os.path.exists(resolved):
            broken.append(f"{os.path.relpath(md_path, REPO_ROOT)} -> {target} (missing: {resolved})")
    return broken


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    with open(SRC_SKILL, "rb") as f:
        src_bytes = f.read()
    src_sha = hashlib.sha256(src_bytes).hexdigest()
    src_text = src_bytes.decode("utf-8").replace("\r\n", "\n")
    expected_dst = build_agents_skill(src_text, src_sha)

    if check_only:
        if not os.path.exists(DST_SKILL):
            print(f"SYNC_FAIL: Missing {DST_SKILL}")
            return 1
        with open(DST_SKILL, "r", encoding="utf-8") as f:
            actual_dst = f.read()
        if actual_dst != expected_dst:
            print(f"SYNC_FAIL: {DST_SKILL} is out of sync with {SRC_SKILL} (source sha256={src_sha[:12]}). Run: python code/tools/sync_skill.py")
            return 1
    else:
        os.makedirs(os.path.dirname(DST_SKILL), exist_ok=True)
        with open(DST_SKILL, "w", encoding="utf-8", newline="\n") as f:
            f.write(expected_dst)

    broken = verify_links(SRC_SKILL, src_text) + verify_links(DST_SKILL, expected_dst)
    if broken:
        print("LINK_FAIL:")
        for b in broken:
            print("  -", b)
        return 1

    mode = "CHECK_OK" if check_only else "SYNC_OK"
    print(f"SKILL_{mode}: sha256={src_sha[:16]} | all relative links valid in BOTH copies!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
