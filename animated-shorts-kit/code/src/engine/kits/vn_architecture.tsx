// Context-driven Vietnamese 3D architecture, street row generator, trees & interior finishes.
// Ensures rich architectural diversity that stays 100% coherent with each story's setting/era.
import React from 'react';
import * as THREE from 'three';

export type StreetContext = 'pho_co' | 'khu_dan_cu' | 'trung_tam' | 'ven_do_cho' | 'cong_truong';
export type HouseVariant = 'modern_tube' | 'old_tile' | 'collective' | 'low_shop' | 'glass_office';
export type FacadeStyle = 'plaster_brick' | 'old_yellow_weathered' | 'tiled_ground' | 'glass_curtain' | 'corrugated_metal';
export type InteriorWallStyle = 'vn_cream_paint' | 'old_yellow_plaster' | 'office_panel' | 'classroom_green_dado' | 'warm_brick_cafe';
export type TreeSpecies = 'bang' | 'phuong' | 'tre' | 'canopy';

/** Deterministic PRNG (Mulberry32) so every frame renders identically. */
export function seededRand(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const _facadeTexCache = new Map<string, THREE.CanvasTexture>();
/** Cached Canvas2D facade texture with 5 distinct Vietnamese architectural material styles. */
export function makeFacadeTex(
  style: FacadeStyle,
  baseCol: string,
  accentCol: string,
): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const key = `${style}|${baseCol}|${accentCol}`;
  if (_facadeTexCache.has(key)) return _facadeTexCache.get(key)!;
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 512;
  const ctx = c.getContext('2d')!;

  ctx.fillStyle = baseCol;
  ctx.fillRect(0, 0, 512, 512);

  if (style === 'plaster_brick') {
    ctx.fillStyle = 'rgba(0,0,0,0.045)';
    for (let y = 0; y < 512; y += 32) ctx.fillRect(0, y, 512, 6);
    ctx.fillStyle = accentCol;
    ctx.fillRect(0, 0, 512, 24);
    ctx.fillRect(0, 236, 512, 16);
    ctx.fillRect(0, 0, 16, 512);
    ctx.fillRect(496, 0, 16, 512);
    const bw = 42, bh = 20;
    for (let row = 0; row < 10; row++) {
      const y = 312 + row * bh;
      const off = (row % 2) * (bw / 2);
      for (let x = -bw; x < 512 + bw; x += bw) {
        ctx.fillStyle = (row + Math.floor(x / bw)) % 3 === 0 ? 'rgba(130,55,35,0.22)' : 'rgba(165,72,44,0.16)';
        ctx.fillRect(x + off + 2, y + 2, bw - 4, bh - 4);
      }
    }
  } else if (style === 'old_yellow_weathered') {
    // Aged Hanoi Old Quarter ochre plaster with rain streaks & moss plinth
    for (let i = 0; i < 18; i++) {
      const sx = (i * 37) % 512;
      const sw = 18 + (i % 4) * 10;
      ctx.fillStyle = i % 2 === 0 ? 'rgba(110,78,34,0.09)' : 'rgba(255,244,210,0.08)';
      ctx.fillRect(sx, 0, sw, 512);
    }
    // Lower damp moss/plinth band
    ctx.fillStyle = 'rgba(65,68,52,0.22)';
    ctx.fillRect(0, 420, 512, 92);
    // Decorative French-VN horizontal moldings
    ctx.fillStyle = accentCol;
    ctx.fillRect(0, 0, 512, 22);
    ctx.fillRect(0, 244, 512, 18);
    ctx.fillRect(0, 266, 512, 6);
  } else if (style === 'tiled_ground') {
    // Modern Vietnamese ceramic-tiled lower floor + clean plaster upper
    ctx.fillStyle = accentCol;
    ctx.fillRect(0, 0, 512, 20);
    ctx.fillRect(0, 248, 512, 14);
    // Glossy ceramic tiles on lower half
    ctx.fillStyle = 'rgba(240,236,228,0.45)';
    ctx.fillRect(0, 262, 512, 250);
    ctx.strokeStyle = 'rgba(80,88,96,0.28)';
    ctx.lineWidth = 2;
    for (let y = 262; y <= 512; y += 36) {
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(512, y); ctx.stroke();
    }
    for (let x = 0; x <= 512; x += 64) {
      ctx.beginPath(); ctx.moveTo(x, 262); ctx.lineTo(x, 512); ctx.stroke();
    }
  } else if (style === 'glass_curtain') {
    // Modern downtown curtain-wall glass facade with diagonal reflections
    ctx.fillStyle = baseCol;
    ctx.fillRect(0, 0, 512, 512);
    // Subtle diagonal glass glare bands
    ctx.fillStyle = 'rgba(255,255,255,0.12)';
    ctx.beginPath();
    ctx.moveTo(60, 0); ctx.lineTo(150, 0); ctx.lineTo(40, 512); ctx.lineTo(-50, 512);
    ctx.closePath(); ctx.fill();
    ctx.beginPath();
    ctx.moveTo(290, 0); ctx.lineTo(355, 0); ctx.lineTo(245, 512); ctx.lineTo(180, 512);
    ctx.closePath(); ctx.fill();
    // Aluminum mullion grid + spandrel bands
    ctx.fillStyle = accentCol;
    for (let y = 0; y < 512; y += 128) ctx.fillRect(0, y, 512, 18);
    for (let x = 0; x < 512; x += 64) ctx.fillRect(x, 0, 8, 512);
    ctx.fillRect(504, 0, 8, 512);
  } else if (style === 'corrugated_metal') {
    // Vertical corrugated metal ribs + concrete lower wall
    for (let x = 0; x < 512; x += 16) {
      ctx.fillStyle = (x / 16) % 2 === 0 ? 'rgba(0,0,0,0.08)' : 'rgba(255,255,255,0.07)';
      ctx.fillRect(x, 0, 8, 340);
    }
    ctx.fillStyle = accentCol;
    ctx.fillRect(0, 340, 512, 172);
    ctx.fillStyle = 'rgba(0,0,0,0.08)';
    ctx.fillRect(0, 340, 512, 10);
  }

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  _facadeTexCache.set(key, tex);
  return tex;
}

const _interiorTexCache = new Map<string, THREE.CanvasTexture>();
/** Cached Canvas2D interior wall texture tailored to room context (classroom, office, old home, cafe). */
export function makeInteriorWallTex(
  style: InteriorWallStyle,
  baseCol?: string,
): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const key = `${style}|${baseCol ?? ''}`;
  if (_interiorTexCache.has(key)) return _interiorTexCache.get(key)!;
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 512;
  const ctx = c.getContext('2d')!;

  if (style === 'classroom_green_dado') {
    // Classic Vietnamese classroom: warm cream upper wall + pastel green lower dado
    ctx.fillStyle = baseCol ?? '#f4eedc';
    ctx.fillRect(0, 0, 512, 315);
    ctx.fillStyle = '#3b6e52';
    ctx.fillRect(0, 315, 512, 12);
    ctx.fillStyle = '#7bb290';
    ctx.fillRect(0, 327, 512, 165);
    ctx.fillStyle = '#5c4b3b';
    ctx.fillRect(0, 492, 512, 20);
  } else if (style === 'office_panel') {
    ctx.fillStyle = baseCol ?? '#e8edf2';
    ctx.fillRect(0, 0, 512, 512);
    ctx.strokeStyle = 'rgba(90,105,125,0.18)';
    ctx.lineWidth = 3;
    for (let x = 0; x <= 512; x += 128) {
      ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, 488); ctx.stroke();
    }
    ctx.fillStyle = '#495057';
    ctx.fillRect(0, 488, 512, 24);
  } else if (style === 'old_yellow_plaster') {
    ctx.fillStyle = baseCol ?? '#ebd7a8';
    ctx.fillRect(0, 0, 512, 512);
    for (let i = 0; i < 14; i++) {
      ctx.fillStyle = i % 2 === 0 ? 'rgba(130,96,48,0.06)' : 'rgba(255,250,230,0.07)';
      ctx.fillRect((i * 41) % 512, 0, 28, 512);
    }
    ctx.fillStyle = '#7a5230';
    ctx.fillRect(0, 486, 512, 26);
  } else if (style === 'warm_brick_cafe') {
    ctx.fillStyle = baseCol ?? '#b86144';
    ctx.fillRect(0, 0, 512, 512);
    const bw = 64, bh = 28;
    for (let row = 0; row < 19; row++) {
      const y = row * bh;
      const off = (row % 2) * (bw / 2);
      for (let x = -bw; x < 512 + bw; x += bw) {
        ctx.fillStyle = (row + Math.floor(x / bw)) % 3 === 0 ? 'rgba(90,34,20,0.22)' : 'rgba(215,125,90,0.15)';
        ctx.fillRect(x + off + 3, y + 3, bw - 6, bh - 6);
      }
    }
  } else {
    // vn_cream_paint
    ctx.fillStyle = baseCol ?? '#f5efe2';
    ctx.fillRect(0, 0, 512, 512);
    ctx.fillStyle = 'rgba(0,0,0,0.025)';
    for (let y = 0; y < 512; y += 48) ctx.fillRect(0, y, 512, 4);
    ctx.fillStyle = '#8c5e38';
    ctx.fillRect(0, 488, 512, 24);
  }

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  _interiorTexCache.set(key, tex);
  return tex;
}

const _vSignCache = new Map<string, THREE.CanvasTexture>();
/** Vertical protruding Vietnamese shop signboard ("biển vẫy"). */
export function makeVerticalSignTex(title: string, bg: string, fg: string): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const key = `v|${title}|${bg}|${fg}`;
  if (_vSignCache.has(key)) return _vSignCache.get(key)!;
  const c = document.createElement('canvas');
  c.width = 160;
  c.height = 420;
  const ctx = c.getContext('2d')!;
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, 160, 420);
  ctx.strokeStyle = fg;
  ctx.lineWidth = 8;
  ctx.strokeRect(8, 8, 144, 404);
  ctx.fillStyle = fg;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  const words = title.split(/\s+/).slice(0, 4);
  ctx.font = '900 34px "Be Vietnam Pro", sans-serif';
  const step = 340 / Math.max(words.length, 1);
  words.forEach((w, i) => {
    ctx.fillText(w, 80, 44 + step * (i + 0.5));
  });
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  _vSignCache.set(key, tex);
  return tex;
}

/**
 * Recessed Vietnamese neighborhood alley ("ngõ nhỏ") that naturally breaks up a long street row.
 * Includes dark interior depth, iron welcome arch, blue-white alley nameplate, and side walls.
 */
export const AlleyGapVN: React.FC<{
  position: [number, number, number];
  width?: number;
  alleyName?: string;
  night?: boolean;
}> = ({position, width = 2.6, alleyName = 'NGÕ 42', night = false}) => {
  const signTex = React.useMemo(() => {
    if (typeof document === 'undefined') return null;
    const c = document.createElement('canvas');
    c.width = 320; c.height = 96;
    const ctx = c.getContext('2d')!;
    ctx.fillStyle = '#1b4f9c';
    ctx.fillRect(0, 0, 320, 96);
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 6;
    ctx.strokeRect(6, 6, 308, 84);
    ctx.fillStyle = '#ffffff';
    ctx.font = '900 40px "Be Vietnam Pro", sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(alleyName, 160, 50);
    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }, [alleyName]);

  const halfW = width / 2;
  const alleyDepth = 16.5;
  const sideSegs = [
    {z: -1.8, h: 5.4, colL: '#dfd2b8', colR: '#d2dbe0'},
    {z: -5.4, h: 6.2, colL: '#c8d4c4', colR: '#e0ccb4'},
    {z: -9.0, h: 5.0, colL: '#d4c4a8', colR: '#c2ced8'},
    {z: -12.6, h: 6.0, colL: '#b8c4cc', colR: '#cfc2ad'},
  ];

  return (
    <group position={position}>
      {/* Deep receding alley concrete pavement + center drainage strip for strong perspective lines */}
      <mesh position={[0, 0.02, -alleyDepth / 2 + 1.4]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[width + 0.2, alleyDepth]} />
        <meshToonMaterial color={night ? '#192136' : '#737982'} />
      </mesh>
      <mesh position={[0, 0.03, -alleyDepth / 2 + 1.4]} rotation={[-Math.PI / 2, 0, 0]}>
        <planeGeometry args={[0.24, alleyDepth]} />
        <meshToonMaterial color={night ? '#121828' : '#585e68'} />
      </mesh>
      {/* Left & right narrow curb borders leading the eye deep into the alley */}
      {[-halfW + 0.14, halfW - 0.14].map((cx, i) => (
        <mesh key={`curb_${i}`} position={[cx, 0.05, -alleyDepth / 2 + 1.4]}>
          <boxGeometry args={[0.22, 0.08, alleyDepth]} />
          <meshToonMaterial color={night ? '#232c42' : '#9c968a'} />
        </mesh>
      ))}

      {/* Receding left & right side walls, doors, protruding balconies, AC units & metal canopies */}
      {sideSegs.map((seg, i) => (
        <group key={`seg_${i}`} position={[0, 0, seg.z]}>
          {/* Left side alley wall */}
          <mesh position={[-halfW - 0.35, seg.h / 2, 0]}>
            <boxGeometry args={[0.7, seg.h, 3.55]} />
            <meshToonMaterial color={night ? '#222d4a' : seg.colL} />
          </mesh>
          {/* Right side alley wall */}
          <mesh position={[halfW + 0.35, seg.h / 2, 0]}>
            <boxGeometry args={[0.7, seg.h, 3.55]} />
            <meshToonMaterial color={night ? '#1e2842' : seg.colR} />
          </mesh>
          {/* Side house doorways & windows facing into the alley */}
          <mesh position={[-halfW + 0.02, 1.05, 0.3]} rotation={[0, Math.PI / 2, 0]}>
            <planeGeometry args={[1.05, 2.0]} />
            <meshToonMaterial color={night ? '#141c2e' : '#3a4a5e'} />
          </mesh>
          <mesh position={[halfW - 0.02, 1.05, -0.4]} rotation={[0, -Math.PI / 2, 0]}>
            <planeGeometry args={[1.05, 2.0]} />
            <meshToonMaterial color={night ? '#141c2e' : '#4d3b2c'} />
          </mesh>
          {/* Protruding 2nd-floor balcony / metal overhang narrowing the alley sky silhouette */}
          <mesh position={[-halfW + 0.36, 3.25, 0]}>
            <boxGeometry args={[0.68, 0.14, 2.4]} />
            <meshToonMaterial color={night ? '#2a3554' : '#8c6244'} />
          </mesh>
          <mesh position={[halfW - 0.32, 3.55, 0.2]}>
            <boxGeometry args={[0.62, 0.12, 2.1]} />
            <meshToonMaterial color={night ? '#24304c' : '#2f6f73'} />
          </mesh>
          {/* Wall-mounted AC condenser & potted plant inside the alley */}
          <mesh position={[halfW - 0.16, 2.65, 0.6]}>
            <boxGeometry args={[0.28, 0.38, 0.52]} />
            <meshToonMaterial color={night ? '#3d4760' : '#d8dce4'} />
          </mesh>
          {/* Overhead crisscrossing alley power cables & warm receding alley streetlamp */}
          <mesh position={[0, 4.15 - i * 0.05, 0.8]} rotation={[0, 0.25 * (i % 2 === 0 ? 1 : -1), Math.PI / 2]}>
            <cylinderGeometry args={[0.014, 0.014, width + 0.4, 5]} />
            <meshBasicMaterial color="#1e1b24" />
          </mesh>
          <mesh position={[(i % 2 === 0 ? -1 : 1) * (halfW - 0.28), 3.65, 0]}>
            <sphereGeometry args={[0.1, 8, 8]} />
            <meshBasicMaterial color={night ? '#ffd97d' : '#f1f3f5'} />
          </mesh>
        </group>
      ))}

      {/* Far-end dark vanishing-point bend & hazy distant house (15m deep — never a flat wall at the gate!) */}
      <mesh position={[0.4, 3.4, -15.2]}>
        <boxGeometry args={[width + 2.4, 6.8, 1.2]} />
        <meshToonMaterial color={night ? '#12192c' : '#9aa6b5'} />
      </mesh>

      {/* Alley entrance iron gate posts */}
      {[-halfW + 0.14, halfW - 0.14].map((px, i) => (
        <mesh key={i} position={[px, 1.85, 1.35]} castShadow>
          <cylinderGeometry args={[0.06, 0.07, 3.7, 8]} />
          <meshToonMaterial color="#3c4654" />
        </mesh>
      ))}
      {/* Overhead iron arch crossbar */}
      <mesh position={[0, 3.65, 1.35]}>
        <boxGeometry args={[width - 0.1, 0.12, 0.1]} />
        <meshToonMaterial color="#3c4654" />
      </mesh>
      {/* Blue-white Vietnamese alley sign */}
      {signTex && (
        <mesh position={[0, 3.65, 1.42]}>
          <planeGeometry args={[1.35, 0.42]} />
          <meshBasicMaterial map={signTex} />
        </mesh>
      )}
      {/* Alley streetlamp bulb under arch */}
      <mesh position={[0, 3.38, 1.35]}>
        <sphereGeometry args={[0.09, 8, 8]} />
        <meshBasicMaterial color={night ? '#ffd97d' : '#dee2e6'} />
      </mesh>
      {/* Entrance bollards & potted plant */}
      <mesh position={[-halfW + 0.34, 0.22, 1.25]}>
        <cylinderGeometry args={[0.14, 0.11, 0.44, 8]} />
        <meshToonMaterial color="#c85a3a" />
      </mesh>
      <mesh position={[-halfW + 0.34, 0.56, 1.25]}>
        <dodecahedronGeometry args={[0.26, 0]} />
        <meshToonMaterial color={night ? '#1f4f38' : '#2f9e44'} />
      </mesh>
    </group>
  );
};

/** Iconic Vietnamese school perimeter wall + iron picket fence + gate pillars for `cong_truong` context. */
export const SchoolGateWallVN: React.FC<{
  position: [number, number, number];
  width?: number;
  schoolName?: string;
  night?: boolean;
}> = ({position, width = 6.2, schoolName = 'TRƯỜNG THCS CHU VĂN AN', night = false}) => {
  const bannerTex = React.useMemo(() => {
    if (typeof document === 'undefined') return null;
    const c = document.createElement('canvas');
    c.width = 512; c.height = 96;
    const ctx = c.getContext('2d')!;
    ctx.fillStyle = '#c83228';
    ctx.fillRect(0, 0, 512, 96);
    ctx.strokeStyle = '#ffd43b';
    ctx.lineWidth = 6;
    ctx.strokeRect(6, 6, 500, 84);
    ctx.fillStyle = '#ffd43b';
    ctx.font = '900 32px "Be Vietnam Pro", sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(schoolName, 256, 50);
    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }, [schoolName]);

  const pickets = Math.max(6, Math.floor(width * 2.4));
  return (
    <group position={position}>
      {/* Lower yellow concrete wall */}
      <mesh position={[0, 0.65, 1.1]} castShadow receiveShadow>
        <boxGeometry args={[width, 1.3, 0.32]} />
        <meshToonMaterial color={night ? '#5a5a6e' : '#e6c87a'} />
      </mesh>
      {/* Left & right gate pillars */}
      {[-width / 2 + 0.22, width / 2 - 0.22].map((px, i) => (
        <group key={i} position={[px, 0, 1.1]}>
          <mesh position={[0, 1.55, 0]} castShadow>
            <boxGeometry args={[0.46, 3.1, 0.46]} />
            <meshToonMaterial color={night ? '#5a5a6e' : '#e6c87a'} />
          </mesh>
          <mesh position={[0, 3.18, 0]}>
            <boxGeometry args={[0.56, 0.16, 0.56]} />
            <meshToonMaterial color="#c85a3a" />
          </mesh>
        </group>
      ))}
      {/* Green iron picket fence above lower wall */}
      <mesh position={[0, 2.25, 1.1]}><boxGeometry args={[width - 0.5, 0.06, 0.06]} /><meshToonMaterial color="#1f6e4a" /></mesh>
      <mesh position={[0, 1.45, 1.1]}><boxGeometry args={[width - 0.5, 0.06, 0.06]} /><meshToonMaterial color="#1f6e4a" /></mesh>
      {Array.from({length: pickets}, (_, i) => {
        const px = -width / 2 + 0.5 + (i / Math.max(1, pickets - 1)) * (width - 1.0);
        return (
          <mesh key={i} position={[px, 1.85, 1.1]}>
            <boxGeometry args={[0.045, 0.92, 0.045]} />
            <meshToonMaterial color="#1f6e4a" />
          </mesh>
        );
      })}
      {/* School banner overhead */}
      {bannerTex && (
        <mesh position={[0, 3.05, 1.14]}>
          <planeGeometry args={[width * 0.78, 0.62]} />
          <meshBasicMaterial map={bannerTex} />
        </mesh>
      )}
      {/* Classroom block visible behind the fence */}
      <mesh position={[0, 2.5, -1.6]}>
        <boxGeometry args={[width + 0.2, 5.0, 2.4]} />
        <meshToonMaterial color={night ? '#414c69' : '#f0d89a'} />
      </mesh>
      {/* Red tile roof on classroom block */}
      <mesh position={[0, 5.45, -1.6]} rotation={[0, Math.PI / 4, 0]}>
        <coneGeometry args={[width * 0.62, 1.15, 4]} />
        <meshToonMaterial color={night ? '#4f282a' : '#b8422b'} />
      </mesh>
    </group>
  );
};

/**
 * Context-aware, seed-varied Vietnamese trees (replaces identical sphere blobs):
 * - `bang`: iconic layered horizontal canopy (cây bàng)
 * - `phuong`: wide umbrella canopy with red-orange flame blooms (cây phượng)
 * - `tre`: multi-stalk curved bamboo clump (lũy tre)
 * - `canopy`: asymmetric multi-lobe urban shade tree
 */
export const TreeVN: React.FC<{
  position: [number, number, number];
  species?: TreeSpecies;
  seed?: number;
  height?: number;
  night?: boolean;
}> = ({position, species = 'canopy', seed = 1, height = 3.8, night = false}) => {
  const rng = React.useMemo(() => seededRand(seed * 7919 + 17), [seed]);
  const s = height / 3.8;
  const yaw = rng() * Math.PI * 2;
  const trunkCol = night ? '#2c2530' : '#5e4028';
  const leafDark = night ? '#1b3b36' : '#2b7a44';
  const leafMid = night ? '#234a40' : '#3d9950';
  const leafLight = night ? '#2c594a' : '#52b35e';

  if (species === 'tre') {
    const stalks = [
      {x: -0.22, z: -0.1, tiltX: -0.12, tiltZ: 0.08, h: 4.2},
      {x: 0.18, z: -0.14, tiltX: 0.1, tiltZ: -0.1, h: 4.6},
      {x: 0.0, z: 0.16, tiltX: -0.06, tiltZ: -0.12, h: 3.9},
      {x: -0.14, z: 0.18, tiltX: 0.14, tiltZ: 0.06, h: 4.4},
      {x: 0.24, z: 0.12, tiltX: -0.08, tiltZ: 0.12, h: 3.7},
    ];
    return (
      <group position={position} rotation={[0, yaw, 0]} scale={[s, s, s]}>
        {stalks.map((st, i) => (
          <group key={i} position={[st.x, 0, st.z]} rotation={[st.tiltX, 0, st.tiltZ]}>
            <mesh position={[0, st.h / 2, 0]} castShadow>
              <cylinderGeometry args={[0.04, 0.065, st.h, 6]} />
              <meshToonMaterial color={night ? '#264434' : '#5c8c42'} />
            </mesh>
            <mesh position={[0, st.h * 0.88, 0]}>
              <dodecahedronGeometry args={[0.58, 0]} />
              <meshToonMaterial color={i % 2 === 0 ? leafMid : leafLight} />
            </mesh>
          </group>
        ))}
      </group>
    );
  }

  if (species === 'bang') {
    // Iconic horizontal layered pagoda canopy (cây bàng)
    return (
      <group position={position} rotation={[0, yaw, 0]} scale={[s, s, s]}>
        <mesh position={[0, 1.35, 0]} castShadow>
          <cylinderGeometry args={[0.14, 0.22, 2.7, 7]} />
          <meshToonMaterial color={trunkCol} />
        </mesh>
        <mesh position={[0, 2.45, 0]} castShadow>
          <cylinderGeometry args={[1.45, 1.55, 0.36, 9]} />
          <meshToonMaterial color={leafDark} />
        </mesh>
        <mesh position={[0.08, 3.05, -0.05]} castShadow>
          <cylinderGeometry args={[1.15, 1.25, 0.34, 9]} />
          <meshToonMaterial color={leafMid} />
        </mesh>
        <mesh position={[-0.06, 3.55, 0.04]} castShadow>
          <cylinderGeometry args={[0.72, 0.82, 0.28, 8]} />
          <meshToonMaterial color={leafLight} />
        </mesh>
      </group>
    );
  }

  if (species === 'phuong') {
    // Wide umbrella canopy + bright flame-red blossoms (hoa phượng)
    return (
      <group position={position} rotation={[0, yaw, 0]} scale={[s, s, s]}>
        <mesh position={[0, 1.2, 0]} castShadow>
          <cylinderGeometry args={[0.14, 0.24, 2.4, 7]} />
          <meshToonMaterial color={trunkCol} />
        </mesh>
        {[[-0.7, 2.65, 0.2, 0.95], [0.75, 2.75, -0.15, 0.9], [0, 3.05, 0.05, 1.05], [0.1, 2.55, 0.72, 0.78]].map(([x, y, z, r], i) => (
          <mesh key={i} position={[x, y, z]} scale={[1.25, 0.65, 1.2]} castShadow>
            <dodecahedronGeometry args={[r, 0]} />
            <meshToonMaterial color={i % 2 === 0 ? leafMid : leafLight} />
          </mesh>
        ))}
        {/* Red flame-tree flower clusters */}
        {[[-0.8, 3.1, 0.25], [0.68, 3.22, -0.2], [0.05, 3.55, 0.15], [-0.25, 2.95, 0.78], [0.5, 2.92, 0.55]].map(([x, y, z], i) => (
          <mesh key={i} position={[x, y, z]}>
            <dodecahedronGeometry args={[0.34, 0]} />
            <meshToonMaterial color={night ? '#7a2824' : '#e03131'} />
          </mesh>
        ))}
      </group>
    );
  }

  // Asymmetric multi-lobe urban shade tree ('canopy')
  const lobes = [
    {x: 0, y: 2.85, z: 0, r: 0.95, col: leafMid},
    {x: -0.62, y: 2.45, z: 0.28, r: 0.72, col: leafDark},
    {x: 0.58, y: 2.55, z: -0.22, r: 0.68, col: leafLight},
    {x: 0.12, y: 3.35, z: -0.15, r: 0.64, col: leafLight},
  ];
  return (
    <group position={position} rotation={[0, yaw, 0]} scale={[s, s, s]}>
      <mesh position={[0, 1.18, 0]} castShadow>
        <cylinderGeometry args={[0.13, 0.21, 2.36, 7]} />
        <meshToonMaterial color={trunkCol} />
      </mesh>
      {lobes.map((l, i) => (
        <mesh key={i} position={[l.x, l.y, l.z]} castShadow>
          <dodecahedronGeometry args={[l.r, 0]} />
          <meshToonMaterial color={l.col} />
        </mesh>
      ))}
    </group>
  );
};
