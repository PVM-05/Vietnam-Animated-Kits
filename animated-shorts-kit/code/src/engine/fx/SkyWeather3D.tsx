// Living 3D Sky & Weather system for PVM Studio (sunny, golden, cloudy, night, rain, storm).
// Ensures NO outdoor shot ever has a flat, lifeless blank sky.
import React, {useMemo} from 'react';

export type WeatherKind = 'sunny' | 'golden' | 'cloudy' | 'night' | 'rain' | 'storm';

type CloudDef = {x: number; y: number; z: number; scale: number; speed: number; puffs: number};

function seeded(n: number): number {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
}

const CLOUD_STYLE: Record<WeatherKind, {color: string; opacity: number; count: number; speedMul: number}> = {
  sunny:  {color: '#fffcf5', opacity: 0.92, count: 9,  speedMul: 0.35},
  golden: {color: '#ffd8a8', opacity: 0.90, count: 9,  speedMul: 0.30},
  cloudy: {color: '#c2cad6', opacity: 0.95, count: 14, speedMul: 0.45},
  night:  {color: '#2c3a66', opacity: 0.78, count: 10, speedMul: 0.28},
  rain:   {color: '#5a667a', opacity: 0.95, count: 16, speedMul: 0.85},
  storm:  {color: '#343c4d', opacity: 0.98, count: 18, speedMul: 1.35},
};

export const SkyWeather3D: React.FC<{
  f: number;
  weather?: WeatherKind;
  z?: number;
  span?: number;
  yBase?: number;
  seed?: number;
}> = ({f, weather = 'sunny', z = -22, span = 56, yBase = 11.5, seed = 11}) => {
  const t = f / 30;
  const st = CLOUD_STYLE[weather];

  const clouds = useMemo<CloudDef[]>(() => {
    return Array.from({length: st.count}, (_, i) => {
      const s = seed * 31 + i * 7.3;
      return {
        x: (seeded(s) - 0.5) * span,
        y: yBase + (seeded(s + 1) - 0.35) * 4.2,
        z: z - seeded(s + 2) * 8.0,
        scale: 0.85 + seeded(s + 3) * 0.95,
        speed: (0.4 + seeded(s + 4) * 0.5) * st.speedMul,
        puffs: 3 + Math.floor(seeded(s + 5) * 3),
      };
    });
  }, [st.count, st.speedMul, span, yBase, z, seed]);

  const stars = useMemo(() => {
    if (weather !== 'night') return [];
    return Array.from({length: 36}, (_, i) => {
      const s = seed * 97 + i * 13.7;
      return {
        x: (seeded(s) - 0.5) * (span + 10),
        y: yBase - 2.0 + seeded(s + 1) * 9.5,
        z: z - 9.5,
        r: 0.06 + seeded(s + 2) * 0.08,
        phase: seeded(s + 3) * 6.28,
      };
    });
  }, [weather, span, yBase, z, seed]);

  const rainDrops = useMemo(() => {
    if (weather !== 'rain' && weather !== 'storm') return [];
    const cnt = weather === 'storm' ? 90 : 55;
    return Array.from({length: cnt}, (_, i) => {
      const s = seed * 53 + i * 5.9;
      return {
        x: (seeded(s) - 0.5) * 26,
        y0: seeded(s + 1) * 14,
        z: -6 + seeded(s + 2) * 12,
        speed: (weather === 'storm' ? 18 : 13) + seeded(s + 3) * 5,
      };
    });
  }, [weather, seed]);

  const wrap = (x: number) => ((x + span / 2) % span + span) % span - span / 2;
  // Occasional brief lightning pulse in storm mode
  const lightning = weather === 'storm' && ((f % 73) === 0 || (f % 73) === 2);

  return (
    <group>
      {/* Sun or Crescent Moon */}
      {weather === 'sunny' && (
        <mesh position={[span * 0.24, yBase + 2.8, z - 8]}>
          <sphereGeometry args={[1.45, 16, 16]} />
          <meshBasicMaterial color="#fff3b0" />
        </mesh>
      )}
      {weather === 'golden' && (
        <mesh position={[span * 0.2, yBase + 1.0, z - 8]}>
          <sphereGeometry args={[1.85, 16, 16]} />
          <meshBasicMaterial color="#ff9f43" />
        </mesh>
      )}
      {weather === 'night' && (
        <group position={[-span * 0.22, yBase + 2.2, z - 8.5]}>
          <mesh>
            <sphereGeometry args={[1.15, 16, 16]} />
            <meshBasicMaterial color="#fef3c7" />
          </mesh>
          {/* Soft moonlight halo */}
          <mesh position={[0, 0, -0.2]}>
            <circleGeometry args={[2.1, 20]} />
            <meshBasicMaterial color="#93c5fd" transparent opacity={0.14} />
          </mesh>
        </group>
      )}

      {/* Twinkling night stars */}
      {stars.map((s, i) => {
        const tw = 0.55 + 0.45 * Math.sin(t * 2.4 + s.phase);
        return (
          <mesh key={`st_${i}`} position={[s.x, s.y, s.z]}>
            <sphereGeometry args={[s.r * tw, 6, 6]} />
            <meshBasicMaterial color="#e2ecff" />
          </mesh>
        );
      })}

      {/* Drifting 3D stylized low-poly clouds */}
      {clouds.map((c, ci) => {
        const cx = wrap(c.x + t * c.speed);
        return (
          <group key={`cl_${ci}`} position={[cx, c.y, c.z]} scale={c.scale}>
            {Array.from({length: c.puffs}, (_, pi) => {
              const ox = (pi - (c.puffs - 1) / 2) * 1.15;
              const oy = pi % 2 === 0 ? 0.12 : 0.42;
              const rad = pi === Math.floor(c.puffs / 2) ? 1.05 : 0.78;
              return (
                <mesh key={pi} position={[ox, oy, (pi % 2) * 0.18]} scale={[1.35, 0.72, 0.85]}>
                  <icosahedronGeometry args={[rad, 1]} />
                  <meshBasicMaterial color={lightning ? '#dce7ff' : st.color} transparent opacity={st.opacity} />
                </mesh>
              );
            })}
          </group>
        );
      })}

      {/* Slanted rain streaks for rain & storm */}
      {rainDrops.map((r, ri) => {
        const ry = ((r.y0 - t * r.speed) % 14 + 14) % 14;
        const slant = weather === 'storm' ? 0.24 : 0.1;
        return (
          <mesh key={`rn_${ri}`} position={[r.x + (14 - ry) * slant * 0.4, ry, r.z]} rotation={[0, 0, -slant]}>
            <boxGeometry args={[0.02, weather === 'storm' ? 0.65 : 0.42, 0.02]} />
            <meshBasicMaterial color="#cfe3ff" transparent opacity={weather === 'storm' ? 0.68 : 0.48} />
          </mesh>
        );
      })}
    </group>
  );
};
