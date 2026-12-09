// Atmospheric depth & ambient environmental life (adapted from Celyxi Set Quality Study):
// - Aerial distance fog matching weather/time of day (separates hero & foreground from distant skyline)
// - Animated distant flying bird flock (outdoor life)
// - Floating sun/lamp dust motes (indoor / dramatic light-beam atmosphere)
import React, {useMemo} from 'react';
import {seededRand} from '../kits/vn_architecture';

export type AtmospherePreset = 'day' | 'golden' | 'night' | 'rain' | 'indoor_warm' | 'indoor_cool';

const FOG_PRESETS: Record<AtmospherePreset, {color: string; near: number; far: number}> = {
  day: {color: '#cfe4f5', near: 18, far: 54},
  golden: {color: '#f2cfa0', near: 16, far: 48},
  night: {color: '#17223d', near: 14, far: 44},
  rain: {color: '#889ab0', near: 12, far: 38},
  indoor_warm: {color: '#3a2c24', near: 14, far: 34},
  indoor_cool: {color: '#202b3d', near: 14, far: 34},
};

/**
 * Adds aerial depth fog + animated flying birds (outdoor) or drifting dust motes (indoor).
 * Drop into any SetBefore to instantly elevate scene depth & living-world motion.
 */
export const AmbientLife3D: React.FC<{
  f: number;
  preset?: AtmospherePreset;
  birds?: boolean;
  dustMotes?: boolean;
  seed?: number;
  enableFog?: boolean;
}> = ({
  f,
  preset = 'day',
  birds = true,
  dustMotes = false,
  seed = 7,
  enableFog = false,
}) => {
  const t = f / 30;
  const fog = FOG_PRESETS[preset];
  const isOutdoor = preset === 'day' || preset === 'golden' || preset === 'night' || preset === 'rain';

  const birdSpecs = useMemo(() => {
    const rng = seededRand(seed * 401 + 19);
    return Array.from({length: 6}, (_, i) => ({
      x0: -18 + rng() * 36,
      y: 8.2 + rng() * 4.2,
      z: -11 - rng() * 9,
      speed: 1.6 + rng() * 1.1,
      flapFreq: 7.5 + rng() * 3.5,
      phase: rng() * Math.PI * 2,
      scale: 0.75 + rng() * 0.45,
      dir: i % 2 === 0 ? 1 : -1,
    }));
  }, [seed]);

  const dustSpecs = useMemo(() => {
    const rng = seededRand(seed * 911 + 53);
    return Array.from({length: 18}, () => ({
      x: -4.2 + rng() * 8.4,
      y: 0.7 + rng() * 2.8,
      z: -1.8 + rng() * 3.8,
      vx: (rng() - 0.5) * 0.18,
      vy: 0.04 + rng() * 0.08,
      phase: rng() * Math.PI * 2,
      r: 0.018 + rng() * 0.016,
    }));
  }, [seed]);

  return (
    <group>
      {enableFog && <fog attach="fog" args={[fog.color, fog.near, fog.far]} />}

      {/* Distant gliding bird flock for outdoor living sky */}
      {birds && isOutdoor && (
        <group>
          {birdSpecs.map((b, i) => {
            const span = 42;
            const rawX = b.x0 + b.dir * t * b.speed;
            const x = (((rawX + span / 2) % span) + span) % span - span / 2;
            const y = b.y + Math.sin(t * 1.8 + b.phase) * 0.28;
            const flap = Math.sin(t * b.flapFreq + b.phase) * 0.55;
            const col = preset === 'night' ? '#3a4a6e' : '#241726';
            return (
              <group key={i} position={[x, y, b.z]} scale={[b.scale, b.scale, b.scale]}>
                {/* Left & right flapping V-wings */}
                <mesh position={[-0.14, 0, 0]} rotation={[0, 0, flap]}>
                  <boxGeometry args={[0.28, 0.025, 0.09]} />
                  <meshBasicMaterial color={col} />
                </mesh>
                <mesh position={[0.14, 0, 0]} rotation={[0, 0, -flap]}>
                  <boxGeometry args={[0.28, 0.025, 0.09]} />
                  <meshBasicMaterial color={col} />
                </mesh>
              </group>
            );
          })}
        </group>
      )}

      {/* Drifting sunlit / lamp dust motes for rich indoor & moody atmosphere */}
      {dustMotes && (
        <group>
          {dustSpecs.map((d, i) => {
            const y = 0.6 + ((d.y + t * d.vy) % 3.0);
            const x = d.x + Math.sin(t * 0.6 + d.phase) * 0.16;
            return (
              <mesh key={i} position={[x, y, d.z]}>
                <sphereGeometry args={[d.r, 6, 6]} />
                <meshBasicMaterial
                  color={preset === 'indoor_cool' ? '#a5d8ff' : '#ffe8a3'}
                  transparent
                  opacity={0.62}
                />
              </mesh>
            );
          })}
        </group>
      )}
    </group>
  );
};
