export interface TransitionCue {
  t: number;
  dur?: number;
  kind: 'wipe' | 'light_sweep' | 'time_skip' | 'flashback' | 'dissolve';
  preset?: 'quick' | 'standard' | 'long';
  outgoingCamera?: 'continue';
}

const dissolveSeconds = {quick: 4 / 30, standard: 6 / 30, long: 20 / 30};
const joinTolerance = 1 / 60;

export function hardCutTimes(joins: readonly number[], cues: readonly TransitionCue[], hiddenEdits: readonly number[] = []) {
  const frames = new Map<number, number>();
  for (const time of joins) {
    if (time <= 0) continue;
    const hasTransition = cues.some(cue => {
      if (cue.kind === 'dissolve') return Math.abs(cue.t - time) <= joinTolerance;
      return cue.t < time && time < cue.t + transitionDuration(cue);
    });
    if (!hasTransition && !hiddenEdits.some(edit => Math.abs(edit - time) <= joinTolerance)) {
      frames.set(Math.ceil(time * 30 - 1e-6), time);
    }
  }
  return [...frames.values()].sort((a, b) => a - b);
}

export function transitionDuration(cue: TransitionCue): number {
  return cue.dur ?? (cue.kind === 'dissolve' ? dissolveSeconds[cue.preset ?? 'standard'] : cue.kind === 'light_sweep' ? 3 / 30 : 0.35);
}

export function transitionTimingIssues(cues: readonly TransitionCue[], videoSeconds: number, shotStarts: number[]) {
  const issues: {t: number; message: string}[] = [];
  const sorted = [...cues].sort((a, b) => a.t - b.t);
  let previousEnd = 0;
  for (const cue of sorted) {
    const duration = transitionDuration(cue);
    if (!Number.isFinite(cue.t) || !Number.isFinite(duration) || cue.t < 0 || duration <= 0
      || cue.t + duration > videoSeconds) {
      issues.push({t: Number.isFinite(cue.t) ? cue.t : 0, message: 'Điểm nối nằm ngoài video hoặc có thời lượng không hợp lệ.'});
      continue;
    }
    if (cue.t < previousEnd - 1e-6) issues.push({t: cue.t, message: 'Hai chuyển cảnh chồng thời gian.'});
    if (cue.kind === 'dissolve' && (cue.t === 0 || !shotStarts.some(t => t > 0 && Math.abs(t - cue.t) <= joinTolerance))) {
      issues.push({t: cue.t, message: 'Hòa mờ cần bắt đầu ở điểm nối giữa hai cảnh.'});
    }
    previousEnd = Math.max(previousEnd, cue.t + duration);
  }
  return issues;
}
