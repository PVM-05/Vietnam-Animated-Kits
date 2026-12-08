// Genre-adaptive Story HUD widgets (Survival Clock, History Year Stamp, Mystery Dossier, Life Clock)
// Keeps 3D world signs 100% realistic while giving viewers crisp visual time/progress tracking.
import React from 'react';

export type StoryHudSpec =
  | {kind: 'survival_clock'; day?: number; startHour: number; endHour?: number; hoursSpan?: number; keys?: [number, number][]; label?: string; powerOff?: boolean}
  | {kind: 'history_year'; year: string; place?: string}
  | {kind: 'mystery_case'; code: string; subtitle?: string}
  | {kind: 'life_clock'; timeText: string; sub?: string};

export const StoryHUD: React.FC<{spec: StoryHudSpec | null | undefined; rt: number; dur: number; width: number; height: number}> = ({
  spec,
  rt,
  dur,
  width,
  height,
}) => {
  if (!spec) return null;
  const isWide = width > height;
  const k = isWide ? height / 1080 : width / 1080;
  const prog = Math.max(0, Math.min(1, dur > 0 ? rt / dur : 0));

  // Placed cleanly in top-right safe area (never touches YouTube Shorts top-left Play/Mute or right-middle action icons)
  const boxStyle: React.CSSProperties = {
    position: 'absolute',
    top: (isWide ? 42 : 76) * k,
    right: (isWide ? 48 : 38) * k,
    pointerEvents: 'none',
    userSelect: 'none',
    fontFamily: '"Be Vietnam Pro", sans-serif',
  };

  if (spec.kind === 'survival_clock') {
    let curHour: number;
    if (spec.keys && spec.keys.length >= 2) {
      const ks = spec.keys;
      if (rt <= ks[0][0]) curHour = ks[0][1];
      else if (rt >= ks[ks.length - 1][0]) curHour = ks[ks.length - 1][1];
      else {
        curHour = ks[0][1];
        for (let i = 0; i < ks.length - 1; i++) {
          const [t0, h0] = ks[i], [t1, h1] = ks[i + 1];
          if (rt >= t0 && rt <= t1) {
            const u = t1 > t0 ? (rt - t0) / (t1 - t0) : 0;
            curHour = h0 + (h1 - h0) * u;
            break;
          }
        }
      }
    } else {
      const span = spec.hoursSpan ?? (spec.endHour !== undefined ? Math.max(0, spec.endHour - spec.startHour) : 0);
      curHour = spec.startHour + span * prog;
    }
    const dayNum = (spec.day ?? 1) + Math.floor(curHour / 24);
    const hh = Math.floor(curHour) % 24;
    const mm = Math.floor((curHour - Math.floor(curHour)) * 60);
    const timeStr = `${String(hh).padStart(2, '0')}:${String(mm).padStart(2, '0')}`;
    const blink = Math.floor(rt * 2) % 2 === 0;
    const dayStr = `NGÀY ${String(dayNum).padStart(2, '0')}`;
    const accent = spec.powerOff !== false ? '#ff5252' : '#51cf66';
    return (
      <div
        style={{
          ...boxStyle,
          display: 'flex',
          alignItems: 'center',
          gap: 14 * k,
          padding: `${12 * k}px ${22 * k}px`,
          borderRadius: 18 * k,
          backgroundColor: 'rgba(14, 16, 24, 0.78)',
          border: `${2.5 * k}px solid ${accent}`,
          boxShadow: `0 ${6 * k}px ${18 * k}px rgba(0,0,0,0.42)`,
        }}
      >
        {/* Animated analog clock icon */}
        <svg width={44 * k} height={44 * k} viewBox="0 0 44 44" style={{display: 'block', flexShrink: 0}}>
          <circle cx="22" cy="22" r="19" fill="#1b2030" stroke={accent} strokeWidth="3" />
          <line
            x1="22" y1="22"
            x2={22 + Math.sin((hh / 12) * Math.PI * 2) * 9}
            y2={22 - Math.cos((hh / 12) * Math.PI * 2) * 9}
            stroke="#ffd43b" strokeWidth="3" strokeLinecap="round"
          />
          <line
            x1="22" y1="22"
            x2={22 + Math.sin((mm / 60) * Math.PI * 2) * 13}
            y2={22 - Math.cos((mm / 60) * Math.PI * 2) * 13}
            stroke="#ffffff" strokeWidth="2.2" strokeLinecap="round"
          />
          <circle cx="22" cy="22" r="2.5" fill={accent} />
        </svg>
        <div style={{display: 'flex', flexDirection: 'column', lineHeight: 1.15}}>
          <div style={{display: 'flex', alignItems: 'center', gap: 8 * k}}>
            <span
              style={{
                width: 10 * k, height: 10 * k, borderRadius: '50%',
                backgroundColor: accent, opacity: blink ? 1 : 0.35, display: 'inline-block',
              }}
            />
            <span style={{color: '#ffd43b', fontWeight: 900, fontSize: 22 * k, letterSpacing: 0.8 * k}}>{dayStr}</span>
            <span style={{color: '#ffffff', fontWeight: 900, fontSize: 24 * k, letterSpacing: 1 * k}}>{timeStr}</span>
          </div>
          {spec.label && (
            <span style={{color: 'rgba(255,255,255,0.82)', fontWeight: 700, fontSize: 16 * k, marginTop: 3 * k}}>
              {spec.label}
            </span>
          )}
        </div>
      </div>
    );
  }

  if (spec.kind === 'history_year') {
    return (
      <div
        style={{
          ...boxStyle,
          padding: `${12 * k}px ${24 * k}px`,
          borderRadius: 12 * k,
          backgroundColor: 'rgba(34, 24, 18, 0.82)',
          border: `${2.5 * k}px solid #e9b64a`,
          boxShadow: `0 ${6 * k}px ${16 * k}px rgba(0,0,0,0.4)`,
          textAlign: 'right',
        }}
      >
        <div style={{color: '#ffd43b', fontWeight: 900, fontSize: 30 * k, lineHeight: 1.05, letterSpacing: 1 * k}}>
          {spec.year}
        </div>
        {spec.place && (
          <div style={{color: '#f4e6c8', fontWeight: 700, fontSize: 17 * k, marginTop: 4 * k, letterSpacing: 0.6 * k}}>
            {spec.place}
          </div>
        )}
      </div>
    );
  }

  if (spec.kind === 'mystery_case') {
    return (
      <div
        style={{
          ...boxStyle,
          padding: `${10 * k}px ${20 * k}px`,
          borderRadius: 10 * k,
          backgroundColor: 'rgba(18, 16, 30, 0.84)',
          borderLeft: `${5 * k}px solid #4dabf7`,
          boxShadow: `0 ${6 * k}px ${16 * k}px rgba(0,0,0,0.45)`,
        }}
      >
        <div style={{color: '#4dabf7', fontWeight: 900, fontSize: 22 * k, letterSpacing: 1 * k}}>{spec.code}</div>
        {spec.subtitle && (
          <div style={{color: '#e9ecef', fontWeight: 700, fontSize: 16 * k, marginTop: 3 * k}}>{spec.subtitle}</div>
        )}
      </div>
    );
  }

  // life_clock
  return (
    <div
      style={{
        ...boxStyle,
        padding: `${10 * k}px ${22 * k}px`,
        borderRadius: 999 * k,
        backgroundColor: 'rgba(255, 250, 240, 0.9)',
        border: `${2.5 * k}px solid #241726`,
        boxShadow: `0 ${4 * k}px ${12 * k}px rgba(0,0,0,0.28)`,
        display: 'flex',
        alignItems: 'center',
        gap: 10 * k,
      }}
    >
      <span style={{color: '#241726', fontWeight: 900, fontSize: 24 * k}}>{spec.timeText}</span>
      {spec.sub && <span style={{color: '#c8432a', fontWeight: 800, fontSize: 17 * k}}>{spec.sub}</span>}
    </div>
  );
};
