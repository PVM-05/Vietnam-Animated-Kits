// Studio-grade 3D Toon WW1 World for 07_fake_tree_benchmark using REAL SCULPTED CC0 GLTF models via <PolyModel toon />
// Assets loaded: dead_tree_trunk_02, old_military_crate, ammo_box, cannon_01, Lantern_01, Barrel_01,
//                metal_jerrycan_green, vintage_radio_transceiver, wooden_table_02, rock_moss_set_02
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon, LOOK_SKY, type Tod} from '../../engine/look/look';
import {NOINK} from '../../engine/look/ink';
import {PolyModel} from '../../engine/kits/PolyModel';
import {shotAt, cl} from '../../engine/core/clock';
import type {Stage} from './stage';
export {stageForDissolve} from './stage';
export {TRANSITIONS} from './timeline';

export const AUDIO: {voice: string | null; bed: string | null} = {
  voice: 's06_fake_tree/voice.wav',
  bed: 's06_fake_tree/bed.wav',
};

const M_TREE = 'dead_tree_trunk_02/dead_tree_trunk_02_2k.gltf';
const M_CRATE = 'old_military_crate/old_military_crate_2k.gltf';
const M_AMMO = 'ammo_box/ammo_box_1k.gltf';
const M_CANNON = 'cannon_01/cannon_01_1k.gltf';
const M_LANTERN = 'Lantern_01/Lantern_01_1k.gltf';
const M_BARREL = 'Barrel_01/Barrel_01_1k.gltf';
const M_JERRY = 'metal_jerrycan_green/metal_jerrycan_green_1k.gltf';
const M_RADIO = 'vintage_radio_transceiver/vintage_radio_transceiver_1k.gltf';
const M_TABLE = 'wooden_table_02/wooden_table_02_1k.gltf';
const M_ROCK = 'rock_moss_set_02/rock_moss_set_02_1k.gltf';

const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(1, 1, 1, 12);
const sph = new THREE.SphereGeometry(1, 12, 9);
const cone = new THREE.ConeGeometry(1, 1, 8);

function makeCanvasTex(w: number, h: number, draw: (g: CanvasRenderingContext2D, w: number, h: number) => void, rx = 1, ry = 1) {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  const g = c.getContext('2d')!;
  draw(g, w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(rx, ry);
  return t;
}

function makeMats() {
  // Hand-painted battlefield mud & wheel-rut texture (subtle painted strokes, no giant polka-dot ellipses!)
  const mudTex = makeCanvasTex(512, 512, (g, w, h) => {
    g.fillStyle = '#7b6653'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 90; i++) {
      const x = (i * 67) % w, y = (i * 113) % h;
      g.fillStyle = i % 3 === 0 ? '#685443' : i % 3 === 1 ? '#8c7560' : '#5e4b3c';
      g.fillRect(x, y, 26 + (i % 40), 4 + (i % 6));
    }
    g.strokeStyle = 'rgba(46,35,28,0.28)'; g.lineWidth = 3;
    for (let i = 0; i < 18; i++) {
      g.beginPath();
      const y = (i / 18) * h;
      g.moveTo(0, y); g.bezierCurveTo(w * 0.3, y + 8, w * 0.7, y - 8, w, y); g.stroke();
    }
  }, 6, 6);

  // Crisp timber trench plank texture (horizontal boards with nail heads & dark seams)
  const plankTex = makeCanvasTex(512, 512, (g, w, h) => {
    g.fillStyle = '#b4926c'; g.fillRect(0, 0, w, h);
    const n = 8, ph = h / n;
    for (let i = 0; i < n; i++) {
      g.fillStyle = i % 2 === 0 ? '#bd9b74' : '#a88660';
      g.fillRect(0, i * ph, w, ph - 4);
      g.fillStyle = '#473626';
      g.fillRect(0, (i + 1) * ph - 4, w, 4);
      g.fillStyle = '#3c2e22';
      for (const nx of [24, w - 24]) {
        g.beginPath(); g.arc(nx, i * ph + ph * 0.5, 4, 0, Math.PI * 2); g.fill();
      }
    }
  }, 2, 2);

  // Hand-painted riveted dark armor steel for the cutaway sniper tube
  const steelTex = makeCanvasTex(256, 256, (g, w, h) => {
    g.fillStyle = '#4e596c'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#29303c'; g.lineWidth = 5;
    for (let y = 0; y < h; y += 64) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
    g.fillStyle = '#7a89a2';
    for (let y = 14; y < h; y += 64) {
      for (let x = 16; x < w; x += 32) {
        g.beginPath(); g.arc(x, y, 4.5, 0, Math.PI * 2); g.fill();
      }
    }
  }, 1, 2);

  // Blueprint wall chart texture
  const bpTex = makeCanvasTex(512, 320, (g, w, h) => {
    g.fillStyle = '#2e5d96'; g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(255,255,255,0.22)'; g.lineWidth = 2;
    for (let x = 0; x < w; x += 32) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
    for (let y = 0; y < h; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
    g.strokeStyle = '#f0f7ff'; g.lineWidth = 5;
    g.strokeRect(18, 18, w - 36, h - 36);
    // Drawn tree cutaway diagram on blueprint
    g.strokeRect(180, 55, 86, 210);
    g.strokeStyle = '#ffd670'; g.lineWidth = 4;
    g.strokeRect(202, 75, 42, 180);
    g.beginPath(); g.moveTo(266, 120); g.lineTo(360, 120); g.stroke();
    g.strokeRect(360, 96, 95, 48);
  });

  return {
    mud: lookToon({color: '#88725e', map: mudTex ?? undefined}),
    mudDark: lookToon({color: '#5a4a3c'}),
    plank: lookToon({color: '#c2a07a', map: plankTex ?? undefined}),
    woodDark: lookToon({color: '#5e4530'}),
    sandbagA: lookToon({color: '#d9caa8'}),
    sandbagB: lookToon({color: '#c9b892'}),
    sandbagC: lookToon({color: '#e2d6ba'}),
    steel: lookToon({color: '#546075', map: steelTex ?? undefined}, 0.6),
    steelLight: lookToon({color: '#7f8ea6'}, 0.8),
    iron: lookToon({color: '#3c424f'}, 0.5),
    wire: lookToon({color: '#464a52'}),
    wallShop: lookToon({color: '#b49e84'}),
    blueprint: new THREE.MeshBasicMaterial({map: bpTex ?? undefined, color: '#ffffff'}),
    lampGlow: new THREE.MeshBasicMaterial({color: '#ffe4a0'}),
    lanternGlow: new THREE.MeshBasicMaterial({color: '#ffba5a'}),
    flashGlow: new THREE.MeshBasicMaterial({color: '#ff9040', transparent: true, opacity: 0.88}),
    mirrorGlass: new THREE.MeshBasicMaterial({color: '#7cc8e6', transparent: true, opacity: 0.44, side: THREE.DoubleSide}),
    peepGlow: new THREE.MeshBasicMaterial({color: '#ffdf8c'}),
    smoke: new THREE.MeshBasicMaterial({color: '#a0a8b8', transparent: true, opacity: 0.5, depthWrite: false}),
    smokeWarm: new THREE.MeshBasicMaterial({color: '#e0b090', transparent: true, opacity: 0.48, depthWrite: false}),
    skylineDay: new THREE.MeshBasicMaterial({color: '#7b879e', fog: true}),
    skylineGold: new THREE.MeshBasicMaterial({color: '#8e6d7e', fog: true}),
    skylineNight: new THREE.MeshBasicMaterial({color: '#1b2542', fog: true}),
  };
}
export type Mats = ReturnType<typeof makeMats>;
export const useSetData = () => useMemo(() => makeMats(), []);

// ---------- Rich Painted Sky Dome + Layered Stylized Clouds (NOINK) ----------
const SkyDome: React.FC<{tod: Tod}> = ({tod}) => {
  const sky = LOOK_SKY[tod] ?? LOOK_SKY.day;
  const mat = useMemo(() => {
    const tex = makeCanvasTex(32, 256, (g, w, h) => {
      const gr = g.createLinearGradient(0, 0, 0, h);
      for (const [stop, col] of sky.stops) gr.addColorStop(stop, col);
      g.fillStyle = gr; g.fillRect(0, 0, w, h);
    });
    return new THREE.MeshBasicMaterial({map: tex ?? undefined, color: tex ? '#ffffff' : sky.cap, side: THREE.BackSide, fog: false, depthWrite: false});
  }, [sky]);
  const cloudCol = tod === 'night' ? '#2c3a62' : tod === 'golden' ? '#ffcfb0' : '#ffffff';
  const cloudShade = tod === 'night' ? '#1c2644' : tod === 'golden' ? '#b8849e' : '#b8c8e8';
  return (
    <group>
      <mesh material={mat} position={[0, 18, 0]} layers={NOINK}>
        <cylinderGeometry args={[95, 95, 80, 28, 1, true]} />
      </mesh>
      {[[-22, 23, -52], [4, 27, -58], [26, 21, -48], [-11, 18, -42], [15, 25, -45]].map(([x, y, z], i) => (
        <group key={i} position={[x, y, z]}>
          <mesh geometry={sph} position={[0, -0.4, 0]} scale={[7.5 + (i % 3) * 2, 1.5, 2.2]} layers={NOINK}>
            <meshBasicMaterial color={cloudShade} fog={false} transparent opacity={tod === 'night' ? 0.35 : 0.85} />
          </mesh>
          <mesh geometry={sph} position={[0.4, 0.35, 0.2]} scale={[6.8 + (i % 3) * 1.8, 1.6, 2.0]} layers={NOINK}>
            <meshBasicMaterial color={cloudCol} fog={false} transparent opacity={tod === 'night' ? 0.3 : 0.94} />
          </mesh>
        </group>
      ))}
      {tod === 'golden' && (
        <mesh geometry={sph} position={[12, 11, -72]} scale={[6.2, 6.2, 1]} layers={NOINK}>
          <meshBasicMaterial color="#ffd49e" fog={false} />
        </mesh>
      )}
    </group>
  );
};

// ---------- Detailed WW1 Ruined City Skyline (spires, gabled roofs, smokestacks, rising smoke) ----------
const RuinedSkyline: React.FC<{m: Mats; tod: Tod; f: number; xOff?: number}> = ({m, tod, f, xOff = 0}) => {
  const sm = tod === 'night' ? m.skylineNight : tod === 'golden' ? m.skylineGold : m.skylineDay;
  const smokeMat = tod === 'golden' ? m.smokeWarm : m.smoke;
  return (
    <group position={[xOff, 0, -34]}>
      {/* Far industrial & town buildings with gabled roofs & cathedral spire (matches uvpU0esVoKc horizon) */}
      {[[-18, 2.8, 3.8, 5.6], [-13.5, 3.6, 3.2, 7.2], [-9.2, 2.2, 4.0, 4.4], [-4.5, 3.2, 3.4, 6.4], [1.2, 2.4, 4.4, 4.8], [6.8, 3.8, 3.6, 7.6], [12.5, 2.6, 4.2, 5.2], [18.2, 3.2, 3.6, 6.4]].map(([x, y, w, h], i) => (
        <group key={i} position={[x, 0, (i % 3) * -2.5]}>
          <mesh geometry={box} material={sm} position={[0, y, 0]} scale={[w, h, 2.4]} />
          {/* Gabled roof or spire */}
          {i === 1 || i === 5 ? (
            <mesh geometry={cone} material={sm} position={[0, h + 2.2, 0]} scale={[w * 0.42, 4.4, 1.8]} />
          ) : (
            <mesh geometry={cone} material={sm} position={[0, h + 0.9, 0]} rotation={[0, Math.PI / 4, 0]} scale={[w * 0.72, 1.8, 2.1]} />
          )}
        </group>
      ))}
      {/* Factory smokestacks + rising smoke plumes */}
      {[[-11.5, 8.5], [9.5, 9.2]].map(([x, h], i) => (
        <group key={i} position={[x, 0, -2]}>
          <mesh geometry={cyl} material={sm} position={[0, h / 2, 0]} scale={[0.45, h, 0.45]} />
          {[0, 1, 2, 3, 4].map((k) => (
            <mesh key={k} geometry={sph} material={smokeMat} position={[k * 1.15, h + 0.8 + k * 1.35 + ((f * 0.018 + k * 0.4) % 1.1), 0]} scale={[1.1 + k * 0.48, 0.95 + k * 0.34, 1.1]} layers={NOINK} />
          ))}
        </group>
      ))}
    </group>
  );
};

// ---------- Sculpted Sandbag Parapet (staggered plump bags, 3 earthy tones) ----------
const SandbagWall: React.FC<{m: Mats; pos: [number, number, number]; cols: number; rows: number; ry?: number}> = ({m, pos, cols, rows, ry = 0}) => {
  const bags = useMemo(() => {
    const out: {p: [number, number, number]; r: [number, number, number]; s: [number, number, number]; k: number}[] = [];
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const stag = (r % 2) * 0.25;
        const x = (c - (cols - 1) / 2) * 0.52 + stag;
        const y = 0.11 + r * 0.19;
        const z = ((c * 7 + r * 13) % 5 - 2) * 0.025;
        out.push({p: [x, y, z], r: [0, ((c + r) % 3 - 1) * 0.09, ((c * 3 + r) % 3 - 1) * 0.05], s: [0.27, 0.115, 0.175], k: (c + r) % 3});
      }
    }
    return out;
  }, [cols, rows]);
  const ms = [m.sandbagA, m.sandbagB, m.sandbagC];
  return (
    <group position={pos} rotation={[0, ry, 0]}>
      {bags.map((b, i) => (
        <mesh key={i} geometry={sph} material={ms[b.k]} position={b.p} rotation={b.r} scale={b.s} castShadow receiveShadow />
      ))}
    </group>
  );
};

// ---------- Wooden Trench Ladder & Barbed Wire ----------
const TrenchLadder: React.FC<{m: Mats; pos: [number, number, number]; rot?: [number, number, number]}> = ({m, pos, rot = [-0.24, 0, 0]}) => (
  <group position={pos} rotation={rot}>
    <mesh geometry={box} material={m.plank} position={[-0.22, 0.85, 0]} scale={[0.06, 1.72, 0.07]} castShadow />
    <mesh geometry={box} material={m.plank} position={[0.22, 0.85, 0]} scale={[0.06, 1.72, 0.07]} castShadow />
    {[0.25, 0.55, 0.85, 1.15, 1.45].map((y, i) => (
      <mesh key={i} geometry={box} material={m.woodDark} position={[0, y, 0]} scale={[0.42, 0.05, 0.05]} />
    ))}
  </group>
);

const BarbedWire: React.FC<{m: Mats; pos: [number, number, number]; ry?: number}> = ({m, pos, ry = 0}) => (
  <group position={pos} rotation={[0, ry, 0]}>
    {[-1.1, 1.1].map((x, i) => (
      <group key={i} position={[x, 0.42, 0]}>
        <mesh geometry={box} material={m.woodDark} rotation={[0, 0, 0.55]} scale={[0.07, 1.0, 0.07]} castShadow />
        <mesh geometry={box} material={m.woodDark} rotation={[0, 0, -0.55]} scale={[0.07, 1.0, 0.07]} castShadow />
      </group>
    ))}
    {[0.24, 0.5, 0.72].map((y, i) => (
      <mesh key={i} geometry={box} material={m.wire} position={[0, y, 0]} scale={[2.4, 0.024, 0.024]} />
    ))}
  </group>
);

// ---------- REAL SCULPTED DEAD TREE + ANIMATED 3D CUTAWAY STEEL TUBE ----------
const RealDeadTree: React.FC<{m: Mats; pos: [number, number, number]; height?: number; cutaway?: number; showPeep?: boolean; ry?: number}> = ({
  m, pos, height = 4.2, cutaway = 0, showPeep = false, ry = 0.25,
}) => (
  <group position={pos} rotation={[0, ry, 0]}>
    {/* Real sculpted CC0 dead_tree_trunk_02 is horizontal in native GLTF -> rotate +90 deg on Z to stand upright as a gnarled tree trunk! */}
    <group position={[cutaway * 0.78, 0, cutaway * 0.15]}>
      <group position={[0, height * 0.48, 0]} rotation={[0, 0, Math.PI / 2]}>
        <PolyModel file={M_TREE} scale={height * 0.18} toon tint="#7a6048" />
      </group>
      {showPeep && (
        <mesh geometry={box} material={m.peepGlow} position={[0.02, 1.68, 0.42]} scale={[0.24, 0.075, 0.05]} />
      )}
    </group>

    {/* Riveted Bulletproof Steel Inner Cylinder + Ladder + Viewing Slit (revealed when cutaway > 0.05) */}
    {cutaway > 0.05 && (
      <group position={[-cutaway * 0.15, 0, 0.22]}>
        <mesh geometry={cyl} material={m.steel} position={[0, 1.38, 0]} scale={[0.36, 2.65, 0.36]} castShadow />
        {[0.45, 1.25, 2.05, 2.55].map((y, i) => (
          <mesh key={i} geometry={cyl} material={m.steelLight} position={[0, y, 0]} scale={[0.4, 0.085, 0.4]} />
        ))}
        {[0.35, 0.7, 1.05, 1.4, 1.75].map((ly, i) => (
          <mesh key={i} geometry={box} material={m.iron} position={[0, ly, 0.39]} scale={[0.34, 0.05, 0.06]} />
        ))}
        <mesh geometry={box} material={m.plank} position={[0, 0.95, 0.28]} scale={[0.38, 0.06, 0.24]} />
        <mesh geometry={box} material={m.peepGlow} position={[0, 1.72, 0.39]} scale={[0.25, 0.08, 0.05]} />
      </group>
    )}
  </group>
);

export const SetBefore: React.FC<{f: number; st: Stage; tod: Tod; d: Mats; [k: string]: unknown}> = ({f, tod, d: m}) => {
  const s = shotAt(f);
  const lf = s.lf;
  const isTrench = ['s03_officer_yell', 's04_scout_deadpan', 's05_officer_tree'].includes(s.name);
  const isWork = ['s07_workshop_idea', 's08_workshop_cast', 's09_cutaway_split', 's10_mirror_analogy'].includes(s.name);
  const isEnemy = ['s13_morning_sentry', 's14_morning_tree'].includes(s.name);
  const isNight = ['s11_night_artillery', 's12_night_hoist'].includes(s.name);
  const isGolden = ['s15_sunset_reveal', 's16_sunset_payoff'].includes(s.name);
  const isCutaway = s.name === 's09_cutaway_split' || s.name === 's10_mirror_analogy';

  const workshopCut = s.name === 's09_cutaway_split' ? cl((lf - 8) / 38, 0, 1) : s.name === 's10_mirror_analogy' ? 1 : 0;
  const showMirror = s.name === 's10_mirror_analogy';
  const nightFlash = isNight && ((lf % 42) < 5 || (lf % 67) < 4);

  return (
    <group>
      <SkyDome tod={tod} />

      {/* ==================== LOCATION 1 (x = 0): ALLIED TRENCH & NO-MAN'S-LAND ==================== */}
      {!isWork && !isEnemy && <group position={[0, 0, 0]}>
        <mesh geometry={box} material={m.mud} position={[0, -0.25, -6]} scale={[44, 0.5, 48]} receiveShadow />
        <RuinedSkyline m={m} tod={tod} f={f} />

        {/* Real sculpted battlefield rocks & craters */}
        <PolyModel file={M_ROCK} position={[-2.9, 0, -4.2]} rotation={[0, 0.8, 0]} height={0.55} toon tint="#6e5a48" />
        <PolyModel file={M_ROCK} position={[3.2, 0, -5.0]} rotation={[0, 2.1, 0]} height={0.68} toon tint="#6e5a48" />
        <PolyModel file={M_ROCK} position={[-1.5, 0, -7.8]} rotation={[0, 1.4, 0]} height={0.62} toon tint="#5e4c3d" />

        {/* Allied trench wall, duckboards, sandbags, REAL crates, ammo boxes, ladder & lantern (mounted in trench shots s03–s05) */}
        {isTrench && (
          <group>
            {[-3.2, -1.6, 0, 1.6, 3.2].map((x, i) => (
              <mesh key={i} geometry={box} material={m.plank} position={[x, 0.03, 1.45]} scale={[1.55, 0.06, 1.45]} receiveShadow />
            ))}
            <mesh geometry={box} material={m.plank} position={[0, 0.55, 0.45]} scale={[12, 1.1, 0.16]} castShadow receiveShadow />
            {[-4.5, -2.5, -0.5, 1.5, 3.5].map((x, i) => (
              <mesh key={i} geometry={box} material={m.woodDark} position={[x, 0.6, 0.54]} scale={[0.14, 1.25, 0.16]} castShadow />
            ))}
            <SandbagWall m={m} pos={[0, 1.05, 0.35]} cols={14} rows={3} />
            <PolyModel file={M_CRATE} position={[-1.95, 0, 0.95]} rotation={[0, 0.2, 0]} height={0.55} toon />
            <PolyModel file={M_AMMO} position={[1.75, 0, 1.05]} rotation={[0, -0.3, 0]} height={0.42} toon />
            <PolyModel file={M_JERRY} position={[2.15, 0, 0.92]} rotation={[0, 0.5, 0]} height={0.46} toon />
            <PolyModel file={M_LANTERN} position={[-1.85, 0.55, 0.95]} height={0.34} toon />
            <TrenchLadder m={m} pos={[-2.35, 0, 0.85]} />
          </group>
        )}

        {/* Background sandbag berm & barbed wire for No-Man's-Land shots */}
        {!isTrench && (
          <group>
            <SandbagWall m={m} pos={[-2.9, 0, -5.0]} cols={8} rows={2} ry={0.22} />
            <SandbagWall m={m} pos={[3.1, 0, -5.4]} cols={7} rows={2} ry={-0.18} />
          </group>
        )}
        <BarbedWire m={m} pos={[-2.8, 0, -1.5]} ry={0.18} />
        <BarbedWire m={m} pos={[3.1, 0, -1.7]} ry={-0.14} />
        <BarbedWire m={m} pos={[0.2, 0, -6.4]} ry={0.04} />

        {/* HERO REAL SCULPTED DEAD / FAKE SNIPER TREE */}
        <RealDeadTree
          m={m}
          pos={[0.15, 0, -2.95]}
          height={4.3}
          cutaway={isGolden ? 0.65 : 0}
          showPeep={isGolden}
        />

        {/* Vintage military radio transceiver inside golden-hour sniper observation post */}
        {isGolden && (
          <PolyModel file={M_RADIO} position={[-0.45, 0, -2.35]} rotation={[0, 0.5, 0]} height={0.48} toon />
        )}

        {/* Night swap: felled real trunk lying horizontally on mud + REAL glowing brass lantern + artillery horizon flash */}
        {isNight && (
          <group>
            <PolyModel file={M_TREE} position={[-2.2, 0.05, -2.55]} rotation={[0, 0.35, 0]} scale={0.45} toon tint="#4e3d2e" />
            <PolyModel file={M_LANTERN} position={[1.25, 0, -1.95]} height={0.42} toon />
            <mesh geometry={sph} material={m.lanternGlow} position={[1.25, 0.2, -1.95]} scale={[0.09, 0.12, 0.09]} />
            <pointLight position={[1.25, 0.55, -1.85]} color="#ffad4d" intensity={22} distance={8} decay={1.5} />
            <PolyModel file={M_AMMO} position={[-1.4, 0, -1.6]} rotation={[0, 0.35, 0]} height={0.38} toon />
          </group>
        )}
        {nightFlash && (
          <group position={[-4.5, 4.8, -26]}>
            <mesh geometry={sph} material={m.flashGlow} scale={[6.0, 4.2, 1]} layers={NOINK} />
            <pointLight color="#ff8e3c" intensity={50} distance={42} />
          </group>
        )}
      </group>}

      {/* ==================== LOCATION 2 (x = +18): MILITARY ARTIST'S WORKSHOP ==================== */}
      {isWork && <group position={[18, 0, 0]}>
        <mesh geometry={box} material={m.plank} position={[0, -0.1, 0]} scale={[10, 0.2, 9]} receiveShadow />
        <mesh geometry={box} material={m.wallShop} position={[0, 2.2, -3.4]} scale={[10, 4.6, 0.2]} receiveShadow />
        <mesh geometry={box} material={m.wallShop} position={[-4.8, 2.2, 0]} scale={[0.2, 4.6, 9]} receiveShadow />
        <mesh geometry={box} material={m.wallShop} position={[4.8, 2.2, 0]} scale={[0.2, 4.6, 9]} receiveShadow />
        {[-2.2, 0, 2.2].map((z, i) => (
          <mesh key={i} geometry={box} material={m.woodDark} position={[0, 3.85, z]} scale={[9.8, 0.22, 0.22]} />
        ))}
        {/* Hanging enamel workshop lamp */}
        <mesh geometry={cyl} material={m.iron} position={[0, 3.5, 0.2]} scale={[0.03, 0.7, 0.03]} />
        <mesh geometry={cone} material={m.iron} position={[0, 3.12, 0.2]} scale={[0.42, 0.22, 0.42]} />
        <mesh geometry={sph} material={m.lampGlow} position={[0, 2.98, 0.2]} scale={[0.14, 0.14, 0.14]} />

        {/* REAL wooden workshop table + vintage radio + crates + metal barrels + painted blueprint */}
        <PolyModel file={M_TABLE} position={[-2.15, 0, -1.45]} rotation={[0, 0.08, 0]} height={0.85} toon />
        <PolyModel file={M_RADIO} position={[-2.2, 0.85, -1.4]} rotation={[0, 0.35, 0]} height={0.42} toon />
        <PolyModel file={M_BARREL} position={[2.6, 0, -2.3]} height={0.95} toon />
        <PolyModel file={M_CRATE} position={[2.5, 0, -1.1]} rotation={[0, -0.35, 0]} height={0.62} toon />
        <PolyModel file={M_JERRY} position={[-1.2, 0, -1.9]} rotation={[0, 0.6, 0]} height={0.48} toon />
        <mesh geometry={box} material={m.blueprint} position={[-2.0, 1.9, -3.26]} scale={[1.85, 1.2, 0.04]} />

        {/* REAL SCULPTED CUTAWAY FAKE SNIPER TREE */}
        <RealDeadTree m={m} pos={[0.25, 0, -1.05]} height={3.5} cutaway={workshopCut} showPeep={isCutaway} ry={0.12} />

        {/* Two-way mirror analogy frame */}
        {showMirror && (
          <group position={[-1.35, 1.15, -0.35]} rotation={[0, 0.32, 0]}>
            <mesh geometry={box} material={m.steelLight} position={[0, 0, 0]} scale={[1.18, 1.55, 0.06]} />
            <mesh geometry={box} material={m.mirrorGlass} position={[0, 0, 0.04]} scale={[1.04, 1.4, 0.03]} />
          </group>
        )}
      </group>}

      {/* ==================== LOCATION 3 (x = -18): ENEMY OBSERVATION TRENCH ==================== */}
      {isEnemy && <group position={[-18, 0, 0]}>
        <mesh geometry={box} material={m.mud} position={[0, -0.25, -5]} scale={[28, 0.5, 36]} receiveShadow />
        <RuinedSkyline m={m} tod={tod} f={f} />
        <SandbagWall m={m} pos={[0, 0, -1.65]} cols={10} rows={2} />
        <PolyModel file={M_CRATE} position={[-2.05, 0, -0.95]} rotation={[0, 0.25, 0]} height={0.55} toon />
        <PolyModel file={M_AMMO} position={[-2.05, 0.55, -0.95]} rotation={[0, -0.2, 0]} height={0.34} toon />
        {/* REAL SCULPTED FIELD ARTILLERY CANNONS */}
        <PolyModel file={M_CANNON} position={[-2.6, 0, -3.4]} rotation={[0, 0.45, 0]} height={1.45} toon />
        <PolyModel file={M_CANNON} position={[2.8, 0, -4.5]} rotation={[0, -0.22, 0]} height={1.45} toon />
        <BarbedWire m={m} pos={[0, 0, -1.1]} />
        {/* Distant real sculpted dead tree across No-Man's-Land */}
        <RealDeadTree m={m} pos={[0.85, 0, -2.6]} height={3.9} ry={-0.3} />
      </group>}
    </group>
  );
};

export const SetAfter: React.FC<{f: number; st: Stage; tod: Tod; d: Mats; [k: string]: unknown}> = () => null;
