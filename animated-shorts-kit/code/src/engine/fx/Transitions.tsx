// Shared 2D/Visual Transitions for location switches, time skips, and flashbacks.
// Note: These are non-text visual transitions (no unauthorized text overlays -> S7_OVERLAY clean).
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {transitionDuration, type TransitionCue} from './transition_timing';
export type {TransitionCue} from './transition_timing';

export function dissolveAt(cues: readonly TransitionCue[], rt: number) {
  for (const cue of cues) {
    if (cue.kind !== 'dissolve' || cue.t <= 0) continue;
    const duration = transitionDuration(cue);
    if (duration <= 0 || rt < cue.t || rt >= cue.t + duration) continue;
    const outgoingTime = Math.max(0, (Math.ceil(cue.t * 30 - 1e-6) - 1) / 30);
    return {outgoingTime,
      cameraTail: cue.outgoingCamera === 'continue' ? rt - outgoingTime : 0,
      outgoingOpacity: 1 - (rt - cue.t) / duration};
  }
  return undefined;
}

export const Transitions: React.FC<{cues?: readonly TransitionCue[]; rt: number}> = ({cues, rt}) => {
  if (!cues || cues.length === 0) return null;
  for (const c of cues) {
    if (c.kind === 'dissolve') continue;
    const dur = transitionDuration(c);
    if (rt >= c.t && rt <= c.t + dur) {
      const u = (rt - c.t) / dur; // 0..1
      if (c.kind === 'light_sweep') {
        return <AbsoluteFill style={{pointerEvents: 'none', overflow: 'hidden'}}>
          <div style={{position: 'absolute', inset: 0,
            background: 'linear-gradient(90deg, transparent 33%, #fff5d3 49%, #fff 50%, transparent 67%)',
            transform: `translateX(${(u * 2 - 1) * 100}%)`}} />
        </AbsoluteFill>;
      }
      if (c.kind === 'wipe') {
        const x = (u * 2 - 1) * 100;
        return (
          <AbsoluteFill style={{pointerEvents: 'none', overflow: 'hidden'}}>
            <div style={{
              position: 'absolute',
              inset: 0,
              backgroundColor: '#241726',
              transform: `translateX(${x}%)`,
              opacity: 0.92,
            }} />
          </AbsoluteFill>
        );
      }
      if (c.kind === 'time_skip') {
        const op = Math.sin(u * Math.PI) * 0.72;
        return <AbsoluteFill style={{pointerEvents: 'none', backgroundColor: '#16111c', opacity: op}} />;
      }
      if (c.kind === 'flashback') {
        const op = Math.sin(u * Math.PI) * 0.38;
        return <AbsoluteFill style={{pointerEvents: 'none', backgroundColor: '#d9b578', mixBlendMode: 'multiply', opacity: op}} />;
      }
    }
  }
  return null;
};
