---
name: animated-shorts-kit
description: Production studio for PVM (@pvm219) Vietnamese 3D stickman animated storytelling videos — BOTH Vertical Shorts (1080x1920) and Horizontal Long-form (1920x1080) using Blender 5.x EEVEE 2x Supersampled Pipeline (Ricks Clips Look-Dev) + Three.js/Remotion, OmniVoice, mandatory beats.json storyboarding, look_compare.py, qa_motion.py, and S1-S9 story gates.
---

# PVM Animated Storytelling Studio Kit (Short & Long-form)

> **Priority Rule:** Whenever this kit conflicts with `.agents/rules/pvm-*.md`, **PVM rules ALWAYS win**.
> **Render Engine Choice:** Prefer **Blender 5.x EEVEE 2× Supersampling (`code/blender/`)** for maximum Ricks Clips visual fidelity (inverted-hull ink `#0b0a0c`, unlit 2D cards + blob shadow, Sky Gradient + Mist Pass + Fog Glow, `use_gtao=False`, 6-metric `look_compare.py`). Use Three.js/Remotion (`code/src/videos/`) for fast Remotion-native builds.

## Quick Reference Map
| File / Folder | Purpose | When to read |
|---|---|---|
| `.agents/rules/pvm-style.md` | PVM stickman art, Ricks Clips Look-Dev metrics, Vietnamese captions, 3-layer anti-reup | Always |
| `.agents/rules/pvm-production.md` | 8-step production workflow, Blender EEVEE + Three.js rules, Short & Long rules, S1-S9 | Always before building |
| `.agents/rules/pvm-content-safety.md` | 10 storytelling niches (no shallow comedy), VN safety/history rules | Picking topics & scripting |
| `.agents/rules/pvm-publishing.md` | Approval before upload/playlist, SEO, historical posts, `learnings.md` | Before publishing |
| `.agents/rules/pvm-environment-quality.md` | 3D set quality spec (`sets/<ten>.md`, ≥20 objects, Celyxi bar, A–H 14/16 rubric, `references/golden/`) | Before building any 3D set |
| `references/09_BLENDER_EEVEE_PIPELINE.md` | **Blender 5.x EEVEE 2× Supersampled Pipeline**, Ricks 6 Look-Dev metrics, 10 camera transitions, `WORKBENCH` proxy QA | Building any Blender EEVEE video |
| `code/blender/` | Full Blender EEVEE pipeline (`a_lib.py`–`f_drive.py`, `b_vn_sets.py`, `export.mjs`, `RENDER_BLENDER.bat`) | Building/rendering in Blender |
| `code/tools/look_compare.py` | 6-metric quantitative Ricks Clips Look-Dev checker (Luma, Shadow RGB, Pure Black, Sat, Hue, Ink %) | Before locking any set look |
| `CATALOG.md` & `CREDITS.md` | Shared 3D kits, FX, `Crowd`, actions, props & CC0/CC BY license log | Before building/downloading |
| `references/01_WORKFLOW.md` | End-to-end workflow (Short + Long) & approval gates | Start of every video |
| `references/02_STORY_FORMULA.md` | Hooks, pacing, Long-form chapter structure, niche templates, audio | Writing scripts |
| `references/03_CAMERA_GRAMMAR.md` | "Kể gì chiếu nấy" framing, `PROPS`, Short 9:16 vs Long 16:9 | Writing `takes.ts` |
| `references/05_AGENT_TEAM.md` | Agent roles + **Blind Muted Check** (no-script visual comprehension test) | Reviewing drafts |
| `references/06_CHECKS.md` | Geometric gates + **Story Gates `S1_MISSING`–`S9_TWINS`** | Before every render |
| `code/src/videos/_template_short/` | Starter template for Vertical Shorts (`1080×1920`, `hard=0`) | Starting a new Short |
| `code/src/videos/_template_long/` | Starter template for Horizontal Long-form (`1920×1080`, `hard=0`) | Starting a new Long chapter |

## Standard Production Steps (Short & Long-form)
1. **Research & `sources.md`:** Verify facts for history/real-people/science/news; stay inside the 10 PVM storytelling niches.
2. **3–5 Hooks + Script with `|` phrase breaks:** Present to channel owner for approval before voice generation.
3. **Mandatory `beats.json`:** Define every beat (`event`, `place`, `quantity`, `abstract`, `dialogue`, `reaction`), `location`, `time`, `must_show`, `action`, `shot`, `camera`, `forbidden`, `muted_meaning`. **Wait for channel owner approval before writing `stage.ts`.**
4. **Voice & Timeline (`code/tools/pvm_voice.py`):** Use host voice (`E:\Ommivoice\voices\pvm_host.wav`) if present, dynamic `mood`, semantic-safe captions (`|`).
5. **Copy `_template_short/` or `_template_long/`** (NEVER copy old 2-person `01_example`). Check `CATALOG.md` first; use `Crowd.tsx`, `Transforms3D.tsx`, `Explainers3D.tsx`, `Transitions.tsx`, `BrandMark3D.tsx`, `StoryHUD.tsx`, and expanded actions. Never download 3D characters; always code Vietnamese historical/cultural sets; log any CC0/CC BY `.glb` props in `CREDITS.md` (zero NC).
6. **Hard Gates (`gates.ts` with `PVM_STRICT_STORY=1`):** Must pass `hard=0` (including `S1–S9`). Never lower thresholds or delete beats/requirements to pass.
7. **Blind Muted Check:** Have an agent that has NOT read the script summarize the muted preview; compare with `muted_meaning` in `beats.json` and fix mismatches.
8. **Render Full (`REMOTION_LOOK=full`)** + clean `1280×720` Thumbnail (`make_thumbnail.py`). **NEVER auto-upload or auto-create playlists without owner approval.**
