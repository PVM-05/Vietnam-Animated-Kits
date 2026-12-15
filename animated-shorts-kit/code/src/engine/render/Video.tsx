// "The shopping cart nobody would touch" - Ricks-Clips-style short (formula C). v1: no voice, estimated word timings.
import '@fontsource/archivo-black/400.css';
import '@fontsource/be-vietnam-pro/900.css';
import React, {useEffect, useMemo, useState} from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, Audio, staticFile, delayRender, continueRender, getInputProps} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {EffectComposer} from '@react-three/postprocessing';
import {BlendFunction, BloomEffect, NoiseEffect, SMAAEffect, SMAAPreset, ToneMappingEffect, ToneMappingMode} from 'postprocessing';
import * as THREE from 'three';
import {InkPass, GradeEffect, GradeParams, GRADE_DAY, GRADE_GOLDEN, LensBlur} from '../look/ink';
import {LOOK_LIGHT, LOOK_FOG, LOOK_CHAR_TINT, LOOK_HALO, LOOK_GRADE, LOOK_BLACK, LOOK_BLOOM, LOOK_NOISE, LOOK_DOF, LOOK_BG, LOOK_PREM, LOOK_COLOUR, todAt, X, XV} from '../look/look';
import {AOPass, PREM, ColourEffect} from '../look/premium';
import {TOTAL, alignDissolveCues, shotAt, type V3, warp} from '../core/clock';
import {stage, velocities} from '../core/staging';
import {camAt, applyCam, applyRenderedCamera, flashAt, outgoingCameraAt, Cam} from '../camera/camera';
import {Character, setCharTint} from '../chars/rig';
import {setFaceLight, sunOffset} from '../chars/faceLight';   // engine v2: face light (no-op in the lite tier)
import {WORDS, CAPS} from '@story/timeline';
import {INTERIOR} from '@story/look';
import * as StoryLook from '@story/look';
import {AUDIO, SetBefore, SetAfter, useSetData} from '@story/set';
import * as StorySet from '@story/set';
import {moodAt} from '../kits/grocery/store';
import {SpeedLines} from '../fx/Emotes3D';
import {StoryHUD, type StoryHudSpec} from '../fx/StoryHUD';
import {dissolveAt, Transitions, type TransitionCue} from '../fx/Transitions';
import {preloadPolyModels} from '../kits/PolyModel';
const safeMood = (f: number) => (typeof moodAt === 'function' ? moodAt(f) : 0);
const playbackRate = (StoryLook as {PVM_PLAYBACK_RATE?: number}).PVM_PLAYBACK_RATE ?? 1;
export {TOTAL};
export const outputFrames = Math.ceil(TOTAL / playbackRate);
const plane = new THREE.PlaneGeometry(1, 1);
const ricksLook = (StoryLook as {PVM_RICKS_LOOK?: boolean}).PVM_RICKS_LOOK === true;
const bloom = ricksLook ? {...LOOK_BLOOM, intensity: 0.5, threshold: 1, radius: 0.6} : LOOK_BLOOM;

// <CAM>  camera v3 lives in ./camera.ts + continuous living handheld breathing from motion_helpers.ts
const Rig: React.FC<{c: Cam; f: number}> = ({c, f}) => {
  const {camera} = useThree();
  applyRenderedCamera(camera as THREE.PerspectiveCamera, c, f);
  return null;
};
// </CAM>

// ---------- mood: 0 = warm store, 1 = blue night (day 3 + dust) ----------

// ---------- lights ----------
const col = (h: string) => new THREE.Color(h);
const mix = (a: string, b: string, k: number) => col(a).lerp(col(b), k);
const glowTex = (() => { if (typeof document === 'undefined') return null as any; const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d')!;
  const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.35, 'rgba(255,255,255,0.45)'); r.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = r; g.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const shaftTex = (() => { if (typeof document === 'undefined') return null as any; const c = document.createElement('canvas'); c.width = 64; c.height = 256; const g = c.getContext('2d')!;
  const v = g.createLinearGradient(0, 0, 0, 256); v.addColorStop(0, 'rgba(255,255,255,0.9)'); v.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = v; g.fillRect(0, 0, 64, 256);
  g.globalCompositeOperation = 'destination-in'; const h = g.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, 'rgba(0,0,0,0)'); h.addColorStop(0.5, 'rgba(0,0,0,1)'); h.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = h; g.fillRect(0, 0, 64, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const LAMPS: V3[] = [[0, 2.95, -10], [0, 2.95, -6], [0, 2.95, -2], [0, 2.95, 1.5]];

const Lights: React.FC<{f: number; extra: string[]; at: THREE.Vector3}> = ({f, extra, at}) => {
  const k = safeMood(f), spotT = useMemo(() => new THREE.Object3D(), []), keyT = useMemo(() => new THREE.Object3D(), []), poolT = useMemo(() => new THREE.Object3D(), []);
  const sh = shotAt(f), wk = !!INTERIOR && INTERIOR.shots.includes(sh.name), ox = wk ? INTERIOR.centre[0] : Math.max(-40, Math.min(40, at.x)), oz = wk ? INTERIOR.centre[1] : Math.max(2, Math.min(16, at.z));
  const sw = extra.includes('sunsweep') ? (sh.t - 0.5) * 2 : 0;   // time-lapse: the sun swings across the street
  const P = LOOK_PREM, IN = wk ? P.interior : null;   // PREMIUM: the workshop is an interior lit by its practical lamp
  keyT.position.set(ox, 0, oz); poolT.position.set(...(IN ? INTERIOR.pool : [2.6, 0, 2.7]) as V3);
  const L0 = LOOK_LIGHT[todAt(f)];   // LOOK rig
  const L = {...L0, hemiI: L0.hemiI * XV('fill', 1), ambI: L0.ambI * XV('fill', 1), sunI: L0.sunI * XV('sun', 1)};   // XV: A/B overrides only
  { const ev = XV('ev', 1); L.sunI *= ev; L.hemiI *= ev; L.ambI *= ev; L.rimI *= ev; L.bounceI *= ev; }
  if (IN) { L.sunI *= IN.sun; L.hemiI *= IN.sky; L.ambI *= IN.amb; L.rimI *= IN.rim; }
  // PREMIUM shadows: the light sits P.shadow.dist m away along the sun direction and its shadow camera covers +-extent m, so
  // off-screen buildings / awnings / cars throw their shadows into the frame (v4: dist 0 = 13 m, +-11 m)
  const SH = P.shadow.extent, SM = P.shadow.mapSize;
  const sunD = sunOffset(L.sunOff, sw); PREM.premSunDir.value.copy(sunD).normalize();
  const sd = PREM.premSunDir.value, sunP: V3 = P.shadow.dist > 0 ? [ox + sd.x * P.shadow.dist, sd.y * P.shadow.dist, oz + sd.z * P.shadow.dist] : [ox + sunD.x, sunD.y, oz + sunD.z];
  const sun = mix(L.sun, '#6d86e8', k), amb = mix(L.amb, '#4a62c8', k);
  const spot = extra.includes('spot') || extra.includes('spot2');
  spotT.position.set(...(extra.includes('spot2') ? [1.2, 0, 1.2] as V3 : [0, 0, 1.2] as V3));
  return (<>
    <primitive object={spotT} /><primitive object={keyT} /><primitive object={poolT} />
    <ambientLight intensity={L.ambI + 0.3 * k} color={amb} />
    {/* sky = warm, floor bounce = teal tile / blue at night */}
    <hemisphereLight args={[mix(L.skyFill, '#4a62c0', k), mix(L.groundFill, '#141c40', k), L.hemiI + 0.1 * k]} />
    {/* key: high warm sun (open roof, so the facade only shades the front strip) */}
    <directionalLight position={sunP} target={keyT} intensity={L.sunI - 1.8 * k} color={sun} castShadow shadow-mapSize={[SM, SM]}
      shadow-camera-left={-SH} shadow-camera-right={SH} shadow-camera-top={SH} shadow-camera-bottom={-SH} shadow-camera-near={1} shadow-camera-far={P.shadow.far} shadow-bias={-0.0004} shadow-normalBias={0.03} shadow-radius={L.shadowRadius} />
    {/* rim / back light: cool in the day, ice-blue at night */}
    <directionalLight position={[ox - 4, 4, oz - 9]} intensity={L.rimI + 0.35 * k} color={mix(L.rim, '#7fa0ff', k)} />
    {/* warm bounce from the floor side facing the camera */}
    <directionalLight position={[0, -2, 6]} intensity={L.bounceI * (1 - k)} color={L.bounce} />
    {spot && <spotLight position={[0.3, 3.4, 1.6]} target={spotT} angle={0.38} penumbra={0.9} intensity={70} color={'#fff0d4'} castShadow shadow-bias={-0.0004} />}
    {/* practical lamp pool for the blue evening */}
    {k > 0.02 && <spotLight position={[2.6, 3.0, 2.3]} target={poolT} angle={0.62} penumbra={1} decay={1.6} distance={9} intensity={22 * k} color={'#ffb35e'} />}
    {k > 0.02 && <pointLight position={[2.6, 2.6, 4.6]} intensity={4 * k} distance={7} color={'#7f9cff'} />}
    {k < 0.98 && <pointLight position={[0, 2.8, 1.5]} intensity={5 * (1 - k)} distance={9} color={'#ffcf8a'} />}
    {wk && !IN && <pointLight position={INTERIOR.warm} intensity={14} distance={9} decay={1.4} color={'#ffd9a0'} />}
    {IN && <spotLight position={INTERIOR.lamp} target={poolT} angle={0.95} penumbra={0.85} intensity={IN.lamp} distance={8} decay={1.5} color={'#ffcf8a'} castShadow shadow-bias={-0.0004} shadow-radius={4} />}
    {IN && <pointLight position={INTERIOR.lampPt} intensity={4} distance={5} decay={1.6} color={'#ffcf8a'} />}
    {/* COLOUR v2: cool daylight from the street side of the workshop (complementary to the warm lamp pool) */}
    {IN && IN.cool > 0 && <pointLight position={INTERIOR.cool} intensity={IN.cool} distance={8} decay={1.4} color={'#8eaaf0'} />}
  </>);
};

// ---------- fx: contact shadows, character halos, lamp glows, light shafts ----------
const addMat = (c: string, o: number, map: THREE.Texture) => new THREE.MeshBasicMaterial({color: c, map, transparent: true, opacity: o, depthWrite: false, blending: THREE.AdditiveBlending, fog: false});
const FX: React.FC<{f: number; people: {p: V3}[]; carts: {p: V3}[]; cam: THREE.Vector3}> = ({f, people, carts, cam}) => {
  const k = safeMood(f);
  const mats = useMemo(() => ({
    contact: new THREE.MeshBasicMaterial({color: '#0a0818', map: glowTex, transparent: true, opacity: 0.6, depthWrite: false, fog: false}),
    halo: addMat('#ffffff', 0.2, glowTex), lamp: addMat('#ffffff', 0.8, glowTex), shaft: addMat('#ffffff', 0.1, shaftTex),
  }), []);
  const H = LOOK_HALO[todAt(f)]; mats.halo.color.set(mix(H.color, '#7f9cff', k)); mats.halo.opacity = H.opacity + 0.1 * k;   // LOOK
  mats.lamp.color.set(mix('#ffd490', '#ffb060', k)); mats.lamp.opacity = 0.5 + 0.2 * k;
  mats.shaft.color.set(mix('#ffe0a8', '#6f8cff', k)); mats.shaft.opacity = 0.11 * (1 - k);
  mats.contact.opacity = 0.55 + 0.1 * k;
  const ry = (p: V3) => Math.atan2(cam.x - p[0], cam.z - p[2]);
  return (<>
    {carts.map((c, i) => <mesh key={'c' + i} geometry={plane} material={mats.contact} rotation={[-Math.PI / 2, 0, 0]} position={[c.p[0], 0.008, c.p[2]]} scale={[1.0, 0.7, 1]} renderOrder={1} />)}
    {people.map((p, i) => <group key={'p' + i}>
      <mesh geometry={plane} material={mats.contact} rotation={[-Math.PI / 2, 0, 0]} position={[p.p[0], 0.009, p.p[2]]} scale={[0.95, 0.55, 1]} renderOrder={1} />
      {!ricksLook && <mesh geometry={plane} material={mats.halo} rotation={[0, ry(p.p), 0]} position={[p.p[0] - Math.sin(ry(p.p)) * 0.12, 0.95, p.p[2] - Math.cos(ry(p.p)) * 0.12]} scale={[1.7, 2.3, 1]} renderOrder={-1} />}
    </group>)}
    {(StorySet as any).SHOW_GROCERY_FX === true && LAMPS.map((l, i) => <mesh key={'l' + i} geometry={plane} material={mats.lamp} position={[l[0], l[1] - 0.12, l[2] + 0.2]} rotation={[0, ry(l), 0]} scale={1.3} />)}
    {(StorySet as any).SHOW_GROCERY_FX === true && [[-0.9, -3], [0.7, -7], [0.2, 0]].map(([x, z], i) => <mesh key={'s' + i} geometry={plane} material={mats.shaft} position={[x, 1.8, z]} rotation={[0, 0.5, 0.28]} scale={[0.9, 4, 1]} />)}
  </>);
};

// ---------- post ----------
const GRADE_NIGHT: GradeParams = {ky: [0.02, 0.1, 0.25, 0.5, 0.78, 0.93, 1], sat: [1.1, 1.0, 0.85], tintS: [0.05, -0.02], tintM: [0.045, -0.02], tintH: [0.015, 0.0], vig: [0.42, 0.36]};
// DOF (v3): LensBlur from src/v3 after the ink pass; focus = view distance to the current camera subject, blur at
// infinity by shot size (CU 28 px .. WS 7 px @1080), so subjects are sharp and background signs go soft.
const _sv = new THREE.Vector3();
const Post: React.FC<{k: number; focus: number; cInf: number; tod: ReturnType<typeof todAt>; anchor: THREE.Vector3}> = ({k, focus, cInf, tod, anchor}) => {
  const {camera, scene} = useThree();
  const fx = useMemo(() => {
    const b = new BloomEffect({blendFunction: BlendFunction.ADD, intensity: bloom.intensity, luminanceThreshold: bloom.threshold, luminanceSmoothing: bloom.smoothing, mipmapBlur: true, levels: 6, radius: bloom.radius});
    const g = new GradeEffect(LOOK_GRADE.day, 1); g.black = ricksLook ? [4 / 255, 4 / 255, 10 / 255] : LOOK_BLACK;
    const n = new NoiseEffect({blendFunction: BlendFunction.OVERLAY, premultiply: true}); n.blendMode.opacity.value = ricksLook ? 0 : LOOK_NOISE;
    const tm = X('agx') ? ToneMappingMode.AGX : X('aces') ? ToneMappingMode.ACES_FILMIC : X('reinhard') ? ToneMappingMode.REINHARD2 : ToneMappingMode.NEUTRAL;
    const A = LOOK_PREM.ao, ao = new AOPass(camera as THREE.PerspectiveCamera, {radius: XV('aor', A.radius), strength: XV('ao', A.strength), bias: 0.004, color: A.color, scale: A.scale, gain: XV('aog', A.gain)});
    const cv = !ricksLook && LOOK_COLOUR ? new ColourEffect(LOOK_COLOUR.day) : null;   // ricksLook uses fitted GRADE_DAY/GOLDEN directly (avoids double-saturation)
    const smaa = new SMAAEffect({preset: SMAAPreset.HIGH});
    return {ao, ink: new InkPass(scene, camera as THREE.PerspectiveCamera), bloom: b, tone: new ToneMappingEffect({mode: tm}), grade: g, noise: n, lens: new LensBlur({maxCoC: 18, nearScale: 1.1}), cv, smaa};
  }, [camera, scene]);
  fx.lens.focus = Math.max(0.3, focus); fx.lens.cInf = cInf * LOOK_DOF.cInfScale; fx.lens.farDim = 0.08;
  {
    const G0 = ricksLook && tod === 'day' ? GRADE_DAY : ricksLook && tod === 'golden' ? GRADE_GOLDEN : LOOK_GRADE[tod];
    const G = ricksLook && (tod === 'day' || tod === 'golden')
      ? {...G0, ky: [0.015, 0.125, 0.305, 0.545, 0.79, 0.93, 1], sat: [G0.sat[0] * 0.82, G0.sat[1] * 0.82, XV('hsat', G0.sat[2] * 0.82)] as [number, number, number]}
      : {...G0, sat: [G0.sat[0], G0.sat[1], XV('hsat', G0.sat[2])] as [number, number, number]};
    fx.grade.set(G, GRADE_NIGHT, k);
  } fx.bloom.intensity = bloom.intensity + 0.25 * k;
  // PREMIUM experiments (values move to look.ts once chosen)
  const P = LOOK_PREM;
  PREM.premCookie.value.x = XV('cookie', P.cookie.strength); PREM.premCookie.value.y = XV('ck', P.cookie.tile); PREM.premMacro.value.x = XV('macro', P.macro); PREM.premMacro.value.w = XV('macroh', P.macroGround); PREM.premGround.value.x = XV('ground', P.ground);
  fx.ao.enabledAO = XV('ao', P.ao.strength) > 0; fx.ao.debug = XV('aodbg', 0);
  { camera.updateMatrixWorld(); _sv.copy(anchor).project(camera); }   // subject light pool follows the camera subject on screen
  fx.ao.set({subj: new THREE.Vector2(_sv.x * 0.5 + 0.5, _sv.y * 0.5 + 0.5), pool: [XV('pool', P.pool.gain), XV('edge', P.pool.edge), XV('poolr', P.pool.radius)], fg: [XV('fg', 0), 0.35, 0.85], focus});
  fx.bloom.luminanceMaterial.threshold = XV('bt', bloom.threshold); fx.bloom.intensity *= XV('bi', 1);
  fx.ink.set(P.ink);
  if (fx.cv && LOOK_COLOUR) fx.cv.set(LOOK_COLOUR[tod]);
  if (X('nograde')) fx.grade.amount = 0; if (X('nolens')) fx.lens.cInf = 0; if (X('nonoise')) fx.noise.blendMode.opacity.value = 0; if (X('nobloom')) fx.bloom.intensity = 0;
  useEffect(() => () => { fx.ink.dispose(); fx.lens.dispose(); fx.ao.dispose(); fx.smaa.dispose(); }, [fx]);
  return useMemo(() => (
    <EffectComposer multisampling={8}>
      <primitive object={fx.ao} />{!X('noink') && <primitive object={fx.ink} />}
      <primitive object={fx.lens.pre} /><primitive object={fx.lens.main} /><primitive object={fx.bloom} />
      {!X('notone') && <primitive object={fx.tone} />}{fx.cv && !X('nocolour') && <primitive object={fx.cv} />}<primitive object={fx.grade} /><primitive object={fx.noise} /><primitive object={fx.smaa} />
    </EffectComposer>), [fx]);
};

// ---------- captions (matched to Ricks Clips: 1-3 words, lowercase, white heavy + black outline, ~74px@1080 ascender 54px, centre 70 % height, hard swap) ----------
// Detect Vietnamese once for the whole video so chunks without diacritics never flicker to Archivo Black
const IS_VI = WORDS.some((w) => /[^\x00-\x7F]/.test(w[0]));
const Caption: React.FC<{f: number; width: number; height: number}> = ({f, width, height}) => {
  if ((getInputProps() as any).captions === false) return null;
  const t = f / 30; let ci = -1;
  for (let i = 0; i < CAPS.length; i++) if (WORDS[CAPS[i][0]][1] <= t) ci = i;
  if (ci < 0) return null;
  const [a, b] = CAPS[ci], end = WORDS[b][2] + 0.6, next = CAPS[ci + 1] ? WORDS[CAPS[ci + 1][0]][1] : 1e9;
  if (t > Math.min(end, next)) return null;
  const txt = WORDS.slice(a, b + 1).map((w) => w[0]).join(' ').replace(/["\u201d\u201c]/g, '');
  const isWide = width > height;
  const k = isWide ? height / 1080 : width / 1080;
  const isVi = IS_VI;
  const parts = txt.split(/(\[\[[^\]]+\]\]|\{\{[^}]+\}\}|<<[^>]+>>)/g).filter(Boolean);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: height * (isWide ? 0.855 : 0.703), transform: 'translateY(-50%)', textAlign: 'center',
      fontFamily: isVi ? '"Be Vietnam Pro", sans-serif' : '"Archivo Black", Impact, sans-serif', fontWeight: isVi ? 900 : 400, fontSize: (isVi ? (isWide ? 58 : 66) : 74) * k, lineHeight: 1.15, color: '#fff', letterSpacing: 0.5 * k,
      WebkitTextStroke: `${5 * k}px #000`, paintOrder: 'stroke fill', textShadow: `0 ${4 * k}px 0 rgba(0,0,0,.5)`, padding: `0 ${(isWide ? 140 : 50) * k}px`}}>
      {parts.map((p, i) => {
        if (p.startsWith('[[') && p.endsWith(']]')) return <span key={i} style={{color: '#FFD43B'}}>{p.slice(2, -2)}</span>; // Character name: gold
        if (p.startsWith('{{') && p.endsWith('}}')) return <span key={i} style={{color: '#4DABF7'}}>{p.slice(2, -2)}</span>; // Place name: sky blue
        if (p.startsWith('<<') && p.endsWith('>>')) return <span key={i} style={{color: '#FF922B'}}>{p.slice(2, -2)}</span>; // Skill / product: vibrant orange
        return <React.Fragment key={i}>{p.toLowerCase()}</React.Fragment>;
      })}
    </div>
  );
};

// ---------- anti-reup channel watermark (PVM · @pvm219 — subject-hugging subtle orbit, hard to AI-erase/crop) ----------
const _wmCam = new THREE.PerspectiveCamera(40, 9 / 16, 0.05, 80);
const _wmPt = new THREE.Vector3();
const clamp = (v: number, lo: number, hi: number) => Math.max(lo, Math.min(hi, v));
const Watermark: React.FC<{rt: number; width: number; height: number; cc: ReturnType<typeof camAt>}> = ({rt, width, height, cc}) => {
  const isWide = width > height;
  const k = isWide ? height / 1080 : width / 1080;
  // Project the active camera subject anchor (near face/upper body) into screen space
  _wmCam.aspect = width / height;
  applyCam(_wmCam, cc);
  _wmPt.copy(cc.anchor).project(_wmCam);
  const ax = _wmPt.z < 1 ? clamp(_wmPt.x * 0.5 + 0.5, 0.26, 0.74) : 0.5;
  const ay = _wmPt.z < 1 ? clamp(-_wmPt.y * 0.5 + 0.5, isWide ? 0.22 : 0.24, isWide ? 0.64 : 0.56) : (isWide ? 0.44 : 0.42);
  // Gentle Lissajous orbit around the subject's face/shoulder zone so it rarely sits on plain empty background
  const ox = Math.sin(rt * 0.43 + 0.7) * (isWide ? 0.08 : 0.11);
  const oy = Math.cos(rt * 0.31 + 1.4) * (isWide ? 0.07 : 0.06);
  const dx = clamp(ax + ox, 0.20, 0.80);
  const dy = clamp(ay + oy, isWide ? 0.18 : 0.20, isWide ? 0.72 : 0.60);
  return (
    <div
      style={{
        position: 'absolute',
        left: width * dx,
        top: height * dy,
        transform: 'translate(-50%, -50%) rotate(-8deg)',
        fontFamily: '"Be Vietnam Pro", sans-serif',
        fontWeight: 900,
        fontSize: 21 * k,
        letterSpacing: 1.0 * k,
        color: 'rgba(255, 255, 255, 0.24)',
        WebkitTextStroke: `${1.5 * k}px rgba(20, 14, 28, 0.26)`,
        paintOrder: 'stroke fill',
        whiteSpace: 'nowrap',
        pointerEvents: 'none',
        userSelect: 'none',
      }}
    >
      PVM · @pvm219
    </div>
  );
};

// ---------- main ----------
// Preload both latin and Vietnamese unicode-range subsets before any frame or Canvas2D sign renders
const VI_SAMPLE = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 Tiếng Việt ĐĂÂÊÔƠƯđăâêôơưệưởồừặắằẳẵ';
const fontsReady = typeof document !== 'undefined'
  ? Promise.all([
      document.fonts.load('400 80px "Archivo Black"', 'ABCabc123'),
      document.fonts.load('900 80px "Be Vietnam Pro"', VI_SAMPLE),
      document.fonts.load('900 40px "Be Vietnam Pro"', VI_SAMPLE),
      preloadPolyModels(),
    ]).then(() => document.fonts.ready)
  : Promise.resolve();
/** the composition every video renders (story = @story) */
export const Video: React.FC = () => {
  const f = useCurrentFrame(), {width, height} = useVideoConfig();
  const [ready, setReady] = useState(false);
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { fontsReady.then(() => { setReady(true); continueRender(h); }); }, [h]);
  if (!ready) return null;
  const rt = f * playbackRate / 30;
  return <Inner f={warp(rt) * 30} rt={rt} width={width} height={height} />;
};
type FrameProps = {f: number; rt: number; width: number; height: number};
const {stageForDissolve, TRANSITIONS} = StorySet as {
  stageForDissolve?: (lastFrame: number, elapsedFrames: number) => ReturnType<typeof stage>;
  TRANSITIONS?: readonly TransitionCue[];
};
const cues = alignDissolveCues(TRANSITIONS ?? []);
const Picture: React.FC<FrameProps & {cameraTail?: number}> = ({f, rt, width, height, cameraTail = 0}) => {
  const d = useSetData();
  const outgoingStage = cameraTail > 0 ? stageForDissolve : undefined;
  const elapsedFrames = outgoingStage ? warp(rt + cameraTail) * 30 - f : 0;
  const animationFrame = f + elapsedFrames;
  const st = outgoingStage ? outgoingStage(f, elapsedFrames) : stage(f);
  const next = outgoingStage?.(f, elapsedFrames + 1);
  const cc = cameraTail ? outgoingCameraAt(rt, cameraTail) : camAt(rt), cam = cc.p, k = safeMood(f), fl = flashAt(rt), vel = velocities(f, st, next);
  const tod = todAt(f), FG = LOOK_FOG[tod];   // LOOK
  setCharTint(new THREE.Color(LOOK_CHAR_TINT[tod]).lerp(new THREE.Color('#a3aedb'), k));
  { const sh = shotAt(f), sw = st.extra.includes('sunsweep') ? (sh.t - 0.5) * 2 : 0; setFaceLight(tod, k, sunOffset(LOOK_LIGHT[tod].sunOff, sw)); }   // engine v2
  const bg = new THREE.Color(LOOK_BG[tod]).lerp(new THREE.Color('#1a2350'), k), fogC = new THREE.Color(FG.color).lerp(new THREE.Color('#1a2350'), k);
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <div style={{position: 'absolute', inset: 0, filter: cc.blur > 0.5 ? `blur(${cc.blur}px)` : undefined, transform: cc.blur > 0.5 ? `scale(${1 + cc.blur * 0.004})` : undefined}}>
      <ThreeCanvas width={width} height={height} shadows="percentage" gl={{antialias: true}} camera={{fov: 38, near: 0.05, far: 450}}>
        <color attach="background" args={[bg]} />
        {!X('nofog') && <fog attach="fog" args={[fogC, FG.near, FG.far]} />}
        <Rig c={cc} f={f} />
        <Lights f={f} extra={st.extra} at={cc.anchor} />
        <SetBefore d={d} f={f} st={st} cam={cam} vel={vel} tod={tod} />
        {st.people.map((p, i) => (!p.bg || Math.abs(p.p[0] - cam.x) < 32) && <Character key={i} c={p} f={animationFrame} cam={cam} vel={vel[i]} />)}
        <SetAfter d={d} f={f} st={st} cam={cam} vel={vel} tod={tod} />
        <FX f={animationFrame} people={st.people} carts={st.carts} cam={cam} />
        <Post k={k} focus={cc.focus} cInf={cc.cInf} tod={tod} anchor={cc.anchor} />
      </ThreeCanvas>
      </div>
      {fl > 0 && <AbsoluteFill style={{backgroundColor: '#fff', opacity: fl}} />}
      <SpeedLines active={st.extra.includes('speedlines')} f={Math.round(f)} />
    </AbsoluteFill>
  );
};
const Inner: React.FC<FrameProps> = ({f, rt, width, height}) => {
  const cc = camAt(rt);
  const dissolve = dissolveAt(cues, rt);
  const voice = (getInputProps() as any).voice !== false;
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      {voice && AUDIO.voice && <Audio playbackRate={playbackRate} src={staticFile(AUDIO.voice)} />}
      {AUDIO.bed && <Audio playbackRate={playbackRate} src={staticFile(AUDIO.bed)} />}
      <Picture f={f} rt={rt} width={width} height={height} />
      {dissolve && <AbsoluteFill style={{opacity: dissolve.outgoingOpacity}}>
        <Picture f={warp(dissolve.outgoingTime) * 30} rt={dissolve.outgoingTime} width={width} height={height} cameraTail={dissolve.cameraTail} />
      </AbsoluteFill>}
      <Transitions cues={cues} rt={rt} />
      {/* Shared HUD, watermark and caption stay outside the picture dissolve. */}
      {(getInputProps() as any).hud !== false && (
        <div data-pvm-overlay="StoryHUD"><StoryHUD spec={(StorySet as any).HUD as StoryHudSpec | undefined} rt={rt} dur={TOTAL / 30} width={width} height={height} /></div>
      )}
      {(getInputProps() as any).watermark !== false && (
        <div data-pvm-overlay="Watermark"><Watermark rt={rt} width={width} height={height} cc={cc} /></div>
      )}
      <div data-pvm-overlay="Caption"><Caption f={f} width={width} height={height} /></div>
    </AbsoluteFill>
  );
};

