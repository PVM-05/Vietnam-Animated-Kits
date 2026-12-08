# Checks — run with code, every frame, before every render
Reference implementation: `code/src/engine/check/` (check_logic.ts, check_framing.ts, gates.ts).

## Logic (hard gates)
- Person walking into / through another person, a car, a wall, a shelf, a table.
- Hand inside a shelf; hand not on the cart handle it is pushing; cart through cart.
- People, carts, cars not standing on the floor; baskets sinking into the floor.

## Framing (hard gates)
- Subject's face/head cut by the frame edge.
- Camera inside geometry (walls, cars, carts, under the floor) or < 0.5 m from a head in view.
- Subject hidden for ≥ 5 frames, or a foreground person covering the subject.
## Framing (warnings)
- Subject off-centre, too small/too big, feet cut, no headroom, face under the caption, signs unreadable.

## Rule
No render while a hard gate fails. A waiver only with a written reason you (the human) accepted.
Measured example: version 2 of our first video had 7,906 framing errors on 1,511 frames; version 3 had 0.


---

## PVM v2 Upgrade Addendum — Story Gates `S1–S9` (`check_story.ts` + `gates.ts`)

All 9 Story Gates are **HARD gates** in `code/src/engine/check/gates.ts` (auto-enabled when `beats.json` exists or `PVM_STRICT_STORY=1`). Central thresholds live in `code/src/engine/check/story_thresholds.ts`.

| Code | Hard Failure Condition | Short (`1080×1920`) | Long (`1920×1080`) |
|---|---|---|---|
| `S1_MISSING` | Required `must_show` tag missing count, wrong state, or visible `< 60%` of beat frames | `>= 60%` | `>= 60%` |
| `S2_TINY` | Main `must_show` entity too small in frame | `>= 12%` frame height | `>= 18%` frame height |
| `S3_STATIC` | Too long without new action, movement `> 0.25m`, new prop/state, or shot/location change | `<= 2.5s` | `<= 4.0s` |
| `S4_REPEAT` | Single `location|cast|shotSize` combo dominates duration, or too few distinct locations | `<= 25%`, `>= 3` locs | `<= 20%`, `>= 2` locs/min |
| `S5_SPOILER` | Any `forbidden` tag visible in frame before its reveal beat | `0` frames | `0` frames |
| `S6_CAPTION` | Caption splits Vietnamese compound/name/number+unit/tag, or covers main subject | `0` splits | `0` splits |
| `S7_OVERLAY` | Unauthorized overlay outside `[Caption, StoryHUD, Watermark]`, or meta narration on 3D signs | Whitelist only | Whitelist only |
| `S8_NO_BEAT` | Missing `beats.json`, unmatched `start_word`, or narration uncovered by any beat | `100%` covered | `100%` covered |
| `S9_TWINS` | Two main characters in same beat differ by fewer than 2 silhouette traits | `>= 2` diffs | `>= 2` diffs |

**Anti-Gaming Rule:** NEVER lower `story_thresholds.ts`, delete beats, or strip `must_show`/`forbidden` entries to force a pass. Any exception requires a written `GATE_WAIVERS` entry approved by the channel owner.
