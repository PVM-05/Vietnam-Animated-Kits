// STORY GATE CHECKER (S1-S9): verifies "Show, Don't Tell" against mandatory beats.json.
import * as THREE from 'three';
import {LOOKS, SHAPES, type Who} from '../chars/charparts';
import {validateCaptionChunks, ALLOWED_OVERLAYS} from '../core/captions';
import {THRESHOLDS, type VideoFormat} from './story_thresholds';
import type {Beat, BeatsFile, StoryIssue, TaggedEntity} from './beats_types';
import type {PersonP} from '../chars/rig';
import type {Size} from '../camera/takes_api';

export type FrameSnapshot = {
  f: number;
  t: number;
  cam: THREE.PerspectiveCamera;
  shotSize: Size;
  location: string;
  people: PersonP[];
  tags: TaggedEntity[];
  overlays?: string[];
  signTexts?: string[];
};

export type StoryCheckInput = {
  format: VideoFormat;
  beatsFile: BeatsFile | null;
  words: [string, number, number][];
  caps: [number, number][];
  frames: FrameSnapshot[];
};

const norm = (s: string) =>
  s.toLowerCase().replace(/\[\[|\]\]|\{\{|\}\}|<<|>>/g, '').replace(/[^\p{L}\p{N}]+/gu, '');

const META_SIGN_RE = /(giờ thứ\s*\d|ngày thứ\s*\d|đêm không đèn|chương\s*\d|phần\s*\d)/i;

/** Resolve frame location safely: never fall back to camera key when stage.ts omits location. */
export function resolveFrameLocation(loc: string | undefined | null): string {
  return typeof loc === 'string' && loc.trim().length > 0 ? loc.trim() : 'unknown';
}

/** Validate GATE_WAIVERS entry: must have a non-empty written reason (`why`). */
export function isValidWaiver(w: {key?: string; kind?: string; why?: string} | null | undefined): boolean {
  return !!w && typeof w.why === 'string' && w.why.trim().length > 0;
}

const BOX_EDGES: [number, number][] = [
  [0, 1], [2, 3], [4, 5], [6, 7],
  [0, 2], [1, 3], [4, 6], [5, 7],
  [0, 4], [1, 5], [2, 6], [3, 7],
];

/** Projects a 3D AABB onto camera NDC AFTER clipping against the camera near plane (z <= -near in view space). */
function projectBox(p: [number, number, number], half: [number, number, number], cam: THREE.PerspectiveCamera) {
  cam.updateMatrixWorld(true);
  const viewMat = cam.matrixWorldInverse;
  const nearZ = -(cam.near > 0 ? cam.near : 0.05);
  const corners: THREE.Vector3[] = [];
  for (const sx of [-1, 1]) {
    for (const sy of [-1, 1]) {
      for (const sz of [-1, 1]) {
        corners.push(new THREE.Vector3(p[0] + sx * half[0], p[1] + sy * half[1], p[2] + sz * half[2]).applyMatrix4(viewMat));
      }
    }
  }
  const clipped: THREE.Vector3[] = [];
  for (const c of corners) {
    if (c.z <= nearZ) clipped.push(c);
  }
  for (const [ia, ib] of BOX_EDGES) {
    const a = corners[ia], b = corners[ib];
    const aIn = a.z <= nearZ, bIn = b.z <= nearZ;
    if (aIn !== bIn) {
      const t = (nearZ - a.z) / (b.z - a.z);
      clipped.push(new THREE.Vector3(a.x + (b.x - a.x) * t, a.y + (b.y - a.y) * t, nearZ));
    }
  }
  if (clipped.length === 0) return {visible: false, heightRatio: 0, centerScreenY: 0.5};

  let minX = 1e9, maxX = -1e9, minY = 1e9, maxY = -1e9;
  let inDepth = false;
  for (const cv of clipped) {
    const ndc = cv.clone().applyMatrix4(cam.projectionMatrix);
    if (ndc.z >= -1 && ndc.z <= 1) inDepth = true;
    minX = Math.min(minX, ndc.x); maxX = Math.max(maxX, ndc.x);
    minY = Math.min(minY, ndc.y); maxY = Math.max(maxY, ndc.y);
  }
  const visible = inDepth && maxX > -1 && minX < 1 && maxY > -1 && minY < 1;
  const clampedMinY = Math.max(-1, minY), clampedMaxY = Math.min(1, maxY);
  const heightRatio = visible ? Math.max(0, (clampedMaxY - clampedMinY) / 2) : 0;
  const centerScreenY = 0.5 - ((clampedMinY + clampedMaxY) / 2) * 0.5;
  return {visible, heightRatio, centerScreenY};
}

/** Collects all tagged entities in a frame (explicit stage tags + characters auto-tagged by `who`) */
function collectEntities(fr: FrameSnapshot): TaggedEntity[] {
  const list: TaggedEntity[] = [...fr.tags];
  for (const p of fr.people) {
    const sc = (LOOKS[p.who]?.scale ?? 1);
    list.push({
      tag: p.who,
      state: p.act ?? 'idle',
      p: [p.p[0], p.p[1] + 0.72 * sc, p.p[2]],
      half: [0.32 * sc, 0.72 * sc, 0.25 * sc],
      visible: true,
    });
  }
  return list;
}

/** Counts structural silhouette differences between two characters (S9 TWINS) */
export function countShapeDiffs(a: Who, b: Who): number {
  const la = LOOKS[a], lb = LOOKS[b];
  const sa = SHAPES[a], sb = SHAPES[b];
  if (!la || !lb || !sa || !sb) return 2;
  let diffs = 0;
  if ((la.hat ?? 'none') !== (lb.hat ?? 'none')) diffs++;
  if (la.hairStyle !== lb.hairStyle) diffs++;
  if (la.outfit !== lb.outfit) diffs++;
  if (!!la.glasses !== !!lb.glasses) diffs++;
  if (!!la.mustache !== !!lb.mustache) diffs++;
  if (Math.abs((la.scale ?? 1) - (lb.scale ?? 1)) >= 0.10) diffs++;
  if (Math.abs((la.wide ?? 1) - (lb.wide ?? 1)) >= 0.08) diffs++;
  if (Math.abs(sa.sq - sb.sq) >= 0.18 || Math.abs(sa.jaw - sb.jaw) >= 0.08) diffs++;
  return diffs;
}

function resolveBeatRange(beat: Beat, words: [string, number, number][], searchFrom: number): [number, number, number] {
  if (typeof beat.start_sec === 'number' && typeof beat.end_sec === 'number') {
    return [beat.start_sec, beat.end_sec, searchFrom];
  }
  const sw = norm(beat.start_word), ew = norm(beat.end_word);
  let i0 = -1;
  for (let i = searchFrom; i < words.length; i++) {
    if (norm(words[i][0]) === sw) { i0 = i; break; }
  }
  if (i0 < 0) return [-1, -1, searchFrom];
  let i1 = -1;
  for (let i = i0; i < words.length; i++) {
    if (norm(words[i][0]) === ew) { i1 = i; break; }
  }
  if (i1 < 0) return [-2, -1, searchFrom];
  return [words[i0][1], words[i1][2], i1 + 1];
}

export function checkStory(input: StoryCheckInput): StoryIssue[] {
  const {format, beatsFile, words, caps, frames} = input;
  const cfg = THRESHOLDS[format];
  const issues: StoryIssue[] = [];

  // ---- S6 CAPTION (semantic split check) ----
  for (const ci of validateCaptionChunks(words, caps)) {
    const t = words[ci.wordIndex]?.[1] ?? 0;
    issues.push({
      code: 'S6_CAPTION',
      beatId: 'global',
      timeSec: +t.toFixed(2),
      line: `${ci.prevChunk} | ${ci.nextChunk}`,
      msg: ci.reason,
      fixHint: 'Đặt lại dấu | trong kịch bản để không cắt đôi cụm nghĩa, tên riêng, số + đơn vị hoặc thẻ [[ ]]/{{ }}/<< >>.',
    });
  }

  // ---- S7 OVERLAY (whitelisted overlays & no narration text on 3D signs) ----
  const allowedSet = new Set<string>(ALLOWED_OVERLAYS);
  const flaggedOverlay = new Set<string>();
  const flaggedSign = new Set<string>();
  for (const fr of frames) {
    for (const ov of fr.overlays ?? []) {
      if (!allowedSet.has(ov) && !flaggedOverlay.has(ov)) {
        flaggedOverlay.add(ov);
        issues.push({
          code: 'S7_OVERLAY',
          beatId: 'global',
          timeSec: +fr.t.toFixed(2),
          line: '',
          msg: `Lớp phủ không hợp lệ: "${ov}" (chỉ cho phép: ${ALLOWED_OVERLAYS.join(', ')})`,
          fixHint: 'Xóa lớp phủ thừa hoặc chuyển thông tin thời gian/tiến trình vào StoryHUD.',
        });
      }
    }
    for (const stxt of fr.signTexts ?? []) {
      if (META_SIGN_RE.test(stxt) && !flaggedSign.has(stxt)) {
        flaggedSign.add(stxt);
        issues.push({
          code: 'S7_OVERLAY',
          beatId: 'global',
          timeSec: +fr.t.toFixed(2),
          line: '',
          msg: `Biển hiệu 3D chứa chữ dẫn chuyện: "${stxt}"`,
          fixHint: 'Giữ biển hiệu 3D chân thực ngoài đời; chuyển mốc giờ/ngày sang StoryHUD.',
        });
      }
    }
  }

  // ---- S8 NO_BEAT (missing beats.json or uncovered narration) ----
  const resolved: {beat: Beat; t0: number; t1: number}[] = [];
  if (!beatsFile || !beatsFile.beats || beatsFile.beats.length === 0) {
    issues.push({
      code: 'S8_NO_BEAT',
      beatId: 'none',
      timeSec: 0,
      line: words.slice(0, 6).map((w) => w[0]).join(' '),
      msg: 'Thiếu file beats.json hoặc danh sách beat rỗng.',
      fixHint: 'Tạo và xin chủ kênh duyệt beats.json trước khi viết stage.ts.',
    });
  } else {
    // Check approved === true
    if (beatsFile.approved !== true) {
      issues.push({
        code: 'S8_NO_BEAT',
        beatId: 'approval',
        timeSec: 0,
        line: '',
        msg: 'beats.json chưa được chủ kênh duyệt (approved !== true).',
        fixHint: 'Trình chủ kênh duyệt beats.json trước khi dựng và render (không tự đặt approved=true khi chưa duyệt).',
      });
    }
    // Resolve beat time ranges + verify non-empty must_show
    let cursor = 0;
    for (const b of beatsFile.beats) {
      if (!Array.isArray(b.must_show) || b.must_show.length === 0) {
        issues.push({
          code: 'S8_NO_BEAT',
          beatId: b.id,
          timeSec: 0,
          line: b.line,
          msg: `Beat ${b.id} có must_show rỗng (bắt buộc khai báo ít nhất 1 vật/nhân vật phải thấy).`,
          fixHint: 'Thêm tối thiểu 1 mục vào must_show cho beat này trong beats.json.',
        });
      }
      const [t0, t1, nextCur] = resolveBeatRange(b, words, cursor);
      if (t0 === -1) {
        issues.push({
          code: 'S8_NO_BEAT',
          beatId: b.id,
          timeSec: 0,
          line: b.line,
          msg: `Không khớp được start_word "${b.start_word}" của beat ${b.id} với timeline.`,
          fixHint: 'Kiểm tra lại start_word / end_word trong beats.json cho khớp chính xác timeline.ts.',
        });
      } else if (t0 === -2) {
        issues.push({
          code: 'S8_NO_BEAT',
          beatId: b.id,
          timeSec: 0,
          line: b.line,
          msg: `Không khớp được end_word "${b.end_word}" của beat ${b.id} với timeline.`,
          fixHint: 'Kiểm tra lại end_word trong beats.json cho khớp chính xác timeline.ts.',
        });
      } else {
        resolved.push({beat: b, t0, t1});
        cursor = nextCur;
      }
    }

    // Check uncovered narration words (S8)
    for (let wi = 0; wi < words.length; wi++) {
      const wt = (words[wi][1] + words[wi][2]) / 2;
      const covered = resolved.some((r) => wt >= r.t0 - 0.15 && wt <= r.t1 + 0.15);
      if (!covered) {
        issues.push({
          code: 'S8_NO_BEAT',
          beatId: 'uncovered',
          timeSec: +words[wi][1].toFixed(2),
          line: words.slice(wi, wi + 5).map((w) => w[0]).join(' '),
          msg: `Lời kể tại ${words[wi][1].toFixed(2)}s ("${words[wi][0]}") không thuộc beat nào.`,
          fixHint: 'Bổ sung beat tương ứng vào beats.json để 100% lời kể có phân cảnh rõ ràng.',
        });
        break;
      }
    }
  }

  // ---- Per-beat checks: S1 MISSING, S2 TINY, S5 SPOILER, S6 CAPTION OVERLAP, S9 TWINS ----
  for (let bi = 0; bi < resolved.length; bi++) {
    const {beat, t0, t1} = resolved[bi];
    const isLast = bi === resolved.length - 1;
    const bFrames = frames.filter((fr) => fr.t >= t0 && (isLast ? fr.t <= t1 : fr.t < t1 - 0.001));
    if (bFrames.length === 0) continue;

    // S1 MISSING + S2 TINY + S6 CAPTION OVERLAP
    for (const req of beat.must_show) {
      let okFrames = 0;
      let maxH = 0;
      let captionCoverFrames = 0;
      for (const fr of bFrames) {
        const ents = collectEntities(fr).filter(
          (e) => e.visible !== false && e.tag === req.tag && (!req.state || e.state === req.state),
        );
        let visCount = 0;
        let frameMaxH = 0;
        let frameCovered = false;
        for (const e of ents) {
          const pr = projectBox(e.p, e.half, fr.cam);
          if (pr.visible) {
            visCount++;
            frameMaxH = Math.max(frameMaxH, pr.heightRatio);
            if (pr.centerScreenY >= cfg.captionBandY[0] && pr.centerScreenY <= cfg.captionBandY[1]) {
              frameCovered = true;
            }
          }
        }
        if (visCount >= req.min_count) okFrames++;
        maxH = Math.max(maxH, frameMaxH);
        if (frameCovered && visCount > 0) captionCoverFrames++;
      }

      const visRatio = okFrames / bFrames.length;
      if (visRatio < cfg.s1MinVisibleRatio) {
        issues.push({
          code: 'S1_MISSING',
          beatId: beat.id,
          timeSec: +t0.toFixed(2),
          line: beat.line,
          msg: `Vật/nhân vật "${req.tag}" (min=${req.min_count}${req.state ? `, state=${req.state}` : ''}) chỉ hiện ${(visRatio * 100).toFixed(0)}% khung hình (cần >= 60%).`,
          fixHint: `Đảm bảo stage.ts/set.tsx hiển thị đủ ${req.min_count} "${req.tag}" đúng trạng thái và hướng camera thẳng vào nó.`,
        });
      } else if (maxH < cfg.s2MinHeightRatio) {
        issues.push({
          code: 'S2_TINY',
          beatId: beat.id,
          timeSec: +t0.toFixed(2),
          line: beat.line,
          msg: `Vật chính "${req.tag}" chiếm ${(maxH * 100).toFixed(1)}% chiều cao khung, dưới mốc tham khảo ${(cfg.s2MinHeightRatio * 100).toFixed(0)}%.`,
          fixHint: 'Đưa camera lại gần hơn, tăng cỡ cảnh hoặc phóng to tỷ lệ đạo cụ chính.',
        });
      }

      if (captionCoverFrames / bFrames.length > 0.6) {
        issues.push({
          code: 'S6_CAPTION',
          beatId: beat.id,
          timeSec: +t0.toFixed(2),
          line: beat.line,
          msg: `Phụ đề che lên vật chính "${req.tag}" trong ${(captionCoverFrames / bFrames.length * 100).toFixed(0)}% thời lượng beat.`,
          fixHint: 'Nâng góc máy (el) hoặc dịch bố cục vật chính lên vùng trên phụ đề.',
        });
      }
    }

    // S5 SPOILER (forbidden entities must NOT be visible in frame)
    for (const forb of beat.forbidden) {
      let seenAt = -1;
      for (const fr of bFrames) {
        const ents = collectEntities(fr).filter((e) => e.visible !== false && e.tag === forb);
        for (const e of ents) {
          if (projectBox(e.p, e.half, fr.cam).visible) { seenAt = fr.t; break; }
        }
        if (seenAt >= 0) break;
      }
      if (seenAt >= 0) {
        issues.push({
          code: 'S5_SPOILER',
          beatId: beat.id,
          timeSec: +seenAt.toFixed(2),
          line: beat.line,
          msg: `Lộ sớm vật/chi tiết bị cấm "${forb}" trước thời điểm được kể.`,
          fixHint: `Ẩn "${forb}" (visible=false hoặc chỉ mount từ beat sau) cho tới đúng mốc lời kể.`,
        });
      }
    }

    // S9 TWINS (check EVERY frame in the beat for co-appearing main non-bg character pairs)
    const reportedPairs = new Set<string>();
    for (const fr of bFrames) {
      const mainChars = Array.from(new Set(fr.people.filter((p) => !p.bg).map((p) => p.who))).sort();
      for (let i = 0; i < mainChars.length; i++) {
        for (let j = i + 1; j < mainChars.length; j++) {
          const pk = `${mainChars[i]}|${mainChars[j]}`;
          if (reportedPairs.has(pk)) continue;
          const d = countShapeDiffs(mainChars[i], mainChars[j]);
          if (d < cfg.s9MinShapeDiffs) {
            reportedPairs.add(pk);
            issues.push({
              code: 'S9_TWINS',
              beatId: beat.id,
              timeSec: +fr.t.toFixed(2),
              line: beat.line,
              msg: `Hai nhân vật chính "${mainChars[i]}" và "${mainChars[j]}" chỉ khác nhau ${d} đặc điểm hình khối (cần >= ${cfg.s9MinShapeDiffs}).`,
              fixHint: 'Tạo khác biệt rõ về mũ, kiểu tóc, dáng người (scale/wide), trang phục hoặc kính/ria mép trong charparts.ts.',
            });
          }
        }
      }
    }
  }

  // Fallback S9 TWINS check across frames when beats.json is missing
  if (resolved.length === 0 && frames.length > 0) {
    const seenPairs = new Set<string>();
    for (const fr of frames) {
      const mainChars = Array.from(new Set(fr.people.filter((p) => !p.bg).map((p) => p.who))).sort();
      for (let i = 0; i < mainChars.length; i++) {
        for (let j = i + 1; j < mainChars.length; j++) {
          const pk = `${mainChars[i]}|${mainChars[j]}`;
          if (seenPairs.has(pk)) continue;
          seenPairs.add(pk);
          const d = countShapeDiffs(mainChars[i], mainChars[j]);
          if (d < cfg.s9MinShapeDiffs) {
            issues.push({
              code: 'S9_TWINS',
              beatId: 'global',
              timeSec: +fr.t.toFixed(2),
              line: '',
              msg: `Hai nhân vật chính "${mainChars[i]}" và "${mainChars[j]}" chỉ khác nhau ${d} đặc điểm hình khối (cần >= ${cfg.s9MinShapeDiffs}).`,
              fixHint: 'Tạo khác biệt rõ về mũ, kiểu tóc, dáng người (scale/wide), trang phục hoặc kính/ria mép trong charparts.ts.',
            });
          }
        }
      }
    }
  }

  // ---- S3 STATIC (measure real Euclidean distance > 0.25m from last-change frame; no grid-rounding jitter bypass) ----
  const MOVE_THRESH = 0.25;
  const dist3 = (a: [number, number, number], b: [number, number, number]) =>
    Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
  const hasRealVisualChange = (ref: FrameSnapshot, cur: FrameSnapshot): boolean => {
    if (ref.location !== cur.location || ref.shotSize !== cur.shotSize) return true;
    const refP = ref.people.filter((p) => !p.bg);
    const curP = cur.people.filter((p) => !p.bg);
    if (refP.length !== curP.length) return true;
    const refPMap = new Map<string, PersonP>();
    for (const p of refP) refPMap.set(p.who, p);
    for (const p of curP) {
      const rp = refPMap.get(p.who);
      if (!rp) return true;
      if ((rp.act ?? 'idle') !== (p.act ?? 'idle')) return true;
      if (dist3(rp.p, p.p) > MOVE_THRESH) return true;
    }
    const refT = ref.tags.filter((e) => e.visible !== false);
    const curT = cur.tags.filter((e) => e.visible !== false);
    if (refT.length !== curT.length) return true;
    for (let idx = 0; idx < curT.length; idx++) {
      const a = refT[idx], b = curT[idx];
      if (!a || a.tag !== b.tag || (a.state ?? '') !== (b.state ?? '') || dist3(a.p, b.p) > MOVE_THRESH) return true;
    }
    return false;
  };
  if (frames.length > 1) {
    let refFrame = frames[0];
    let reportedStatic = false;
    for (let i = 1; i < frames.length; i++) {
      if (hasRealVisualChange(refFrame, frames[i])) {
        refFrame = frames[i];
        reportedStatic = false;
      } else if (!reportedStatic && frames[i].t - refFrame.t > cfg.s3MaxStaticSec) {
        reportedStatic = true;
        const b = resolved.find((r) => frames[i].t >= r.t0 && frames[i].t <= r.t1)?.beat;
        issues.push({
          code: 'S3_STATIC',
          beatId: b?.id ?? 'unknown',
          timeSec: +frames[i].t.toFixed(2),
          line: b?.line ?? '',
          msg: `Cảnh đứng yên quá ${cfg.s3MaxStaticSec}s không có hành động, di chuyển (>0.25m), vật thể hay bố cục mới.`,
          fixHint: 'Thêm chuyển động nhân vật (walk/carry/work), biến đổi đạo cụ hoặc đổi góc/cỡ cảnh.',
        });
      }
    }
  }

  // ---- S4 REPEAT (layout repetition + minimum distinct locations) ----
  if (frames.length > 0) {
    const comboCounts = new Map<string, number>();
    const locs = new Set<string>();
    for (const fr of frames) {
      locs.add(fr.location);
      const cast = fr.people.filter((p) => !p.bg).map((p) => p.who).sort().join(',');
      const key = `${fr.location}|${cast}|${fr.shotSize}`;
      comboCounts.set(key, (comboCounts.get(key) ?? 0) + 1);
    }
    for (const [key, cnt] of comboCounts) {
      const ratio = cnt / frames.length;
      if (ratio > cfg.s4MaxRepeatRatio) {
        issues.push({
          code: 'S4_REPEAT',
          beatId: 'global',
          timeSec: 0,
          line: '',
          msg: `Tổ hợp bố cục "${key}" chiếm ${(ratio * 100).toFixed(0)}% thời lượng, trên mốc tham khảo ${(cfg.s4MaxRepeatRatio * 100).toFixed(0)}%.`,
          fixHint: 'Đa dạng hóa bối cảnh, cỡ cảnh (WS/MS/MCU/cận vật) và dàn nhân vật thay vì giữ một kiểu bố cục.',
        });
      }
    }
    const durMin = Math.max(0.25, (frames[frames.length - 1].t - frames[0].t) / 60);
    const minLocs = format === 'short' ? cfg.minLocationsShort : Math.max(2, Math.round(durMin * cfg.minLocationsPerMinLong));
    if (locs.size < minLocs) {
      issues.push({
        code: 'S4_REPEAT',
        beatId: 'global',
        timeSec: 0,
        line: '',
        msg: `Có ${locs.size} bối cảnh khác nhau, dưới mốc tham khảo ${minLocs} cho định dạng ${format}.`,
        fixHint: 'Nếu câu chuyện diễn ra tại một nơi, kiểm tra sự thay đổi hành động, hướng nhìn và quy mô ngay trong bối cảnh đó.',
      });
    }
  }

  return issues;
}
