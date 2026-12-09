// Cinematic 3D Storytelling Setpieces for PVM (adapted from Blender-MCP G02/G03/G10 recipes into fast flat-toon Three.js)
// 1. Newspaper3D      — Falling Vietnamese newspaper on stack + animated red grease-pencil highlight circle
// 2. CaseFileDesk3D   — Detective/archive wooden desk where top evidence page slides away (never flips!) to reveal page 2
// 3. WarRoomTable3D   — Strategy/history map table with animated wooden unit blocks, flags & pointer stick
// 4. PhotoParallax3D  — Physical archive photo print with 3 depth layers + drifting dust motes
// 5. RetroTV3D        — Classic 80s-90s wood-grain CRT TV with scanlines, rabbit-ear antenna & glowing screen
import React, {useMemo} from 'react';
import * as THREE from 'three';

const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const easeOutCubic = (t: number) => 1 - Math.pow(1 - cl(t), 3);
const easeOutBack = (t: number) => {
  const x = cl(t);
  const c1 = 1.70158;
  const c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
};
const easeInOutCubic = (t: number) => {
  const x = cl(t);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};

function wrapCanvasText(
  ctx: CanvasRenderingContext2D,
  text: string,
  x: number,
  y: number,
  maxWidth: number,
  lineHeight: number,
  maxLines = 3,
) {
  const words = text.split(/\s+/);
  const lines: string[] = [];
  let cur = '';
  for (const w of words) {
    const test = cur ? `${cur} ${w}` : w;
    if (ctx.measureText(test).width > maxWidth && cur) {
      lines.push(cur);
      cur = w;
    } else {
      cur = test;
    }
  }
  if (cur) lines.push(cur);
  lines.slice(0, maxLines).forEach((ln, i) => ctx.fillText(ln, x, y + i * lineHeight));
}

// ---------------------------------------------------------------------------
// 1. Newspaper3D (G02 — Newspaper Headline)
// ---------------------------------------------------------------------------
function makeNewspaperTex(masthead: string, date: string, headline: string, subhead: string): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 768;
  c.height = 1024;
  const ctx = c.getContext('2d')!;

  // Aged newsprint paper base + subtle fiber noise & center crease
  ctx.fillStyle = '#e7dfd0';
  ctx.fillRect(0, 0, 768, 1024);
  ctx.fillStyle = 'rgba(110,92,68,0.06)';
  for (let i = 0; i < 24; i++) ctx.fillRect(0, i * 44, 768, 8);
  // Horizontal center fold shadow
  const foldGrad = ctx.createLinearGradient(0, 498, 0, 526);
  foldGrad.addColorStop(0, 'rgba(0,0,0,0)');
  foldGrad.addColorStop(0.5, 'rgba(60,48,34,0.14)');
  foldGrad.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = foldGrad;
  ctx.fillRect(0, 498, 768, 28);

  // Outer editorial border
  ctx.strokeStyle = '#26221d';
  ctx.lineWidth = 4;
  ctx.strokeRect(28, 28, 712, 968);

  // Masthead
  ctx.fillStyle = '#1f1c18';
  ctx.font = '900 56px "Be Vietnam Pro", serif';
  ctx.textAlign = 'center';
  ctx.fillText(masthead.toUpperCase(), 384, 104, 680);

  // Date rule
  ctx.fillRect(46, 126, 676, 4);
  ctx.font = '700 22px "Be Vietnam Pro", sans-serif';
  ctx.fillStyle = '#4a4339';
  ctx.fillText(date, 384, 158, 660);
  ctx.fillStyle = '#1f1c18';
  ctx.fillRect(46, 174, 676, 2);

  // Main bold headline
  ctx.font = '900 58px "Be Vietnam Pro", sans-serif';
  ctx.fillStyle = '#1c1814';
  wrapCanvasText(ctx, headline.toUpperCase(), 384, 248, 660, 68, 3);

  // Subheading
  ctx.font = '700 28px "Be Vietnam Pro", sans-serif';
  ctx.fillStyle = '#453e35';
  wrapCanvasText(ctx, subhead, 384, 462, 640, 36, 2);

  // Halftone-styled documentary photo panel
  ctx.fillStyle = '#3c3a36';
  ctx.fillRect(54, 540, 410, 270);
  ctx.fillStyle = '#9e9586';
  ctx.fillRect(62, 548, 394, 254);
  // Stylized graphic inside halftone box (mountains/buildings silhouette)
  ctx.fillStyle = '#3d3933';
  ctx.beginPath();
  ctx.moveTo(62, 802); ctx.lineTo(140, 660); ctx.lineTo(220, 740); ctx.lineTo(315, 625); ctx.lineTo(456, 760); ctx.lineTo(456, 802);
  ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#d4c9b4';
  ctx.beginPath(); ctx.arc(365, 608, 28, 0, Math.PI * 2); ctx.fill();

  // Body text columns (clean visual texture lines)
  ctx.fillStyle = '#4a4339';
  for (let y = 552; y < 810; y += 18) {
    ctx.fillRect(486, y, y % 36 === 0 ? 195 : 226, 6);
  }
  for (let col = 0; col < 3; col++) {
    const cx = 54 + col * 228;
    for (let y = 838; y < 968; y += 16) {
      ctx.fillRect(cx, y, y % 32 === 0 ? 170 : 204, 5);
    }
  }

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

/** Falling Vietnamese newspaper stack with animated red grease-pencil highlight circle (G02). */
export const Newspaper3D: React.FC<{
  position?: [number, number, number];
  rotation?: [number, number, number];
  masthead?: string;
  date?: string;
  headline: string;
  subhead?: string;
  progress: number; // 0..1: 0..0.35 drop & settle, 0.5..0.92 red grease-pencil highlight
  scale?: number;
}> = ({
  position = [0, 0, 0],
  rotation = [-0.42, 0, 0],
  masthead = 'NHẬT BÁO THỜI SỰ',
  date = 'THỨ HAI · SỐ ĐẶC BIỆT',
  headline,
  subhead = 'Sự kiện gây chấn động dư luận cả nước',
  progress,
  scale = 1,
}) => {
  const tex = useMemo(() => makeNewspaperTex(masthead, date, headline, subhead), [masthead, date, headline, subhead]);
  const dropT = easeOutBack(cl(progress / 0.35));
  const dropY = (1 - dropT) * 1.45;
  const dropRotZ = (1 - dropT) * 0.24 - 0.03;
  const ringProgress = cl((progress - 0.5) / 0.42);
  const ringArc = easeInOutCubic(ringProgress) * Math.PI * 2;

  return (
    <group position={position} rotation={rotation} scale={[scale, scale, scale]}>
      {/* Warm worn wooden counter */}
      <mesh position={[0, -0.08, 0]} receiveShadow>
        <boxGeometry args={[3.4, 0.14, 2.8]} />
        <meshToonMaterial color="#6e4426" />
      </mesh>
      {/* Underlying stack of 5 slightly offset newspapers */}
      {[0, 1, 2, 3, 4].map((i) => (
        <mesh
          key={i}
          position={[(i % 2 === 0 ? 1 : -1) * 0.025 * i, 0.015 + i * 0.022, (i - 2) * 0.015]}
          rotation={[0, (i - 2) * 0.03, 0]}
          castShadow
        >
          <boxGeometry args={[1.68, 0.018, 2.22]} />
          <meshToonMaterial color={i % 2 === 0 ? '#dbd2c1' : '#cfc5b2'} />
        </mesh>
      ))}
      {/* Hero top newspaper dropping into place */}
      <group position={[0, 0.13 + dropY, 0]} rotation={[0, dropRotZ, 0]}>
        <mesh castShadow receiveShadow>
          <boxGeometry args={[1.68, 0.022, 2.22]} />
          <meshToonMaterial color="#e7dfd0" />
        </mesh>
        {tex && (
          <mesh position={[0, 0.013, 0]} rotation={[-Math.PI / 2, 0, 0]}>
            <planeGeometry args={[1.64, 2.18]} />
            <meshBasicMaterial map={tex} />
          </mesh>
        )}
        {/* Red grease-pencil circle drawing around the headline */}
        {ringArc > 0.04 && (
          <mesh position={[0, 0.02, -0.34]} rotation={[-Math.PI / 2, 0, 0]} scale={[1.38, 0.52, 1]}>
            <ringGeometry args={[0.48, 0.535, 36, 1, 0, ringArc]} />
            <meshBasicMaterial color="#d62828" side={2} />
          </mesh>
        )}
      </group>
    </group>
  );
};

// ---------------------------------------------------------------------------
// 2. CaseFileDesk3D (G03 — Case File: desk and page slide reveal)
// ---------------------------------------------------------------------------
function makeDossierPageTex(
  caseCode: string,
  title: string,
  bullets: string[],
  isDiagram: boolean,
): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 768;
  c.height = 576;
  const ctx = c.getContext('2d')!;

  ctx.fillStyle = isDiagram ? '#efe7d6' : '#e8dcc2';
  ctx.fillRect(0, 0, 768, 576);
  ctx.strokeStyle = '#7a5c3a';
  ctx.lineWidth = 4;
  ctx.strokeRect(20, 20, 728, 536);

  // Top classified stamp
  ctx.save();
  ctx.translate(610, 76);
  ctx.rotate(-0.14);
  ctx.strokeStyle = '#c83228';
  ctx.lineWidth = 4;
  ctx.strokeRect(-105, -24, 210, 48);
  ctx.fillStyle = '#c83228';
  ctx.font = '900 24px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(caseCode.toUpperCase(), 0, 2);
  ctx.restore();

  // Title
  ctx.fillStyle = '#241c15';
  ctx.font = '900 36px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'left';
  ctx.fillText(title, 44, 86, 440);
  ctx.fillRect(44, 106, 440, 4);

  if (isDiagram) {
    // Clean schematic / key reveal diagram
    ctx.strokeStyle = '#2b547e';
    ctx.lineWidth = 4;
    ctx.strokeRect(54, 140, 320, 360);
    ctx.beginPath();
    ctx.arc(214, 300, 96, 0, Math.PI * 2);
    ctx.moveTo(118, 300); ctx.lineTo(310, 300);
    ctx.moveTo(214, 204); ctx.lineTo(214, 396);
    ctx.stroke();
    ctx.fillStyle = '#c83228';
    ctx.beginPath(); ctx.arc(254, 260, 14, 0, Math.PI * 2); ctx.fill();
  } else {
    // Two pinned Polaroid-style evidence photos connected by red string
    const drawPhoto = (x: number, y: number, rot: number, bg: string) => {
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(rot);
      ctx.fillStyle = '#faf6ee';
      ctx.fillRect(-82, -72, 164, 152);
      ctx.fillStyle = bg;
      ctx.fillRect(-70, -60, 140, 108);
      ctx.fillStyle = '#d62828';
      ctx.beginPath(); ctx.arc(0, -56, 8, 0, Math.PI * 2); ctx.fill();
      ctx.restore();
    };
    drawPhoto(145, 230, -0.08, '#4a647a');
    drawPhoto(295, 390, 0.07, '#6b5b47');
    ctx.strokeStyle = '#d62828';
    ctx.lineWidth = 3.5;
    ctx.beginPath(); ctx.moveTo(148, 174); ctx.lineTo(298, 334); ctx.stroke();
  }

  // Handwritten-style notes on right half
  ctx.fillStyle = '#2d241b';
  ctx.font = '700 24px "Be Vietnam Pro", sans-serif';
  bullets.slice(0, 4).forEach((b, i) => {
    wrapCanvasText(ctx, `• ${b}`, 412, 168 + i * 92, 316, 30, 3);
  });

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

/** Top-down detective/archive desk where page 1 slides off to reveal page 2 underneath (G03). */
export const CaseFileDesk3D: React.FC<{
  position?: [number, number, number];
  rotation?: [number, number, number];
  caseCode?: string;
  page1Title: string;
  page1Notes: string[];
  page2Title: string;
  page2Notes: string[];
  progress: number; // 0..1: 0.35..0.85 slides top page cleanly to the right
  scale?: number;
}> = ({
  position = [0, 0, 0],
  rotation = [-0.55, 0, 0],
  caseCode = 'HỒ SƠ MẬT',
  page1Title,
  page1Notes,
  page2Title,
  page2Notes,
  progress,
  scale = 1,
}) => {
  const tex1 = useMemo(() => makeDossierPageTex(caseCode, page1Title, page1Notes, false), [caseCode, page1Title, page1Notes.join('|')]);
  const tex2 = useMemo(() => makeDossierPageTex('KẾT LUẬN', page2Title, page2Notes, true), [page2Title, page2Notes.join('|')]);
  const slide = easeInOutCubic(cl((progress - 0.35) / 0.5));

  return (
    <group position={position} rotation={rotation} scale={[scale, scale, scale]}>
      {/* Dark wooden detective desk */}
      <mesh position={[0, -0.08, 0]} receiveShadow>
        <boxGeometry args={[4.4, 0.14, 3.0]} />
        <meshToonMaterial color="#4a2e1b" />
      </mesh>
      {/* Manila folder base */}
      <mesh position={[0, 0.005, 0]}>
        <boxGeometry args={[2.75, 0.015, 2.08]} />
        <meshToonMaterial color="#c9a56b" />
      </mesh>
      {/* Page 2 underneath (revealed as page 1 slides off) */}
      <group position={[0, 0.02, 0]}>
        <mesh><boxGeometry args={[2.56, 0.014, 1.92]} /><meshToonMaterial color="#efe7d6" /></mesh>
        {tex2 && (
          <mesh position={[0, 0.009, 0]} rotation={[-Math.PI / 2, 0, 0]}>
            <planeGeometry args={[2.52, 1.88]} />
            <meshBasicMaterial map={tex2} />
          </mesh>
        )}
      </group>
      {/* Page 1 on top — slides smoothly off the desk (never flips!) */}
      <group position={[slide * 2.95, 0.042 + slide * 0.03, slide * 0.22]} rotation={[0, -slide * 0.16, 0]}>
        <mesh castShadow><boxGeometry args={[2.56, 0.016, 1.92]} /><meshToonMaterial color="#e8dcc2" /></mesh>
        {tex1 && (
          <mesh position={[0, 0.01, 0]} rotation={[-Math.PI / 2, 0, 0]}>
            <planeGeometry args={[2.52, 1.88]} />
            <meshBasicMaterial map={tex1} />
          </mesh>
        )}
      </group>
      {/* Brass magnifying glass resting at left edge */}
      <group position={[-1.62, 0.04, 0.55]} rotation={[0, 0.45, 0]}>
        <mesh rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[0.24, 0.032, 8, 20]} /><meshToonMaterial color="#d4a037" /></mesh>
        <mesh rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[0.22, 18]} /><meshBasicMaterial color="#cde7f5" transparent opacity={0.55} /></mesh>
        <mesh position={[0, 0, 0.44]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.032, 0.04, 0.46, 8]} /><meshToonMaterial color="#2b211a" /></mesh>
      </group>
      {/* Fountain pen at bottom-right edge */}
      <mesh position={[1.55, 0.03, 0.85]} rotation={[0, -0.35, Math.PI / 2]}>
        <cylinderGeometry args={[0.025, 0.028, 0.72, 8]} />
        <meshToonMaterial color="#1f2a38" />
      </mesh>
    </group>
  );
};

// ---------------------------------------------------------------------------
// 3. WarRoomTable3D (G02 — War Room / Strategy Table)
// ---------------------------------------------------------------------------
function makeMapTableTex(title: string): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 768;
  c.height = 512;
  const ctx = c.getContext('2d')!;
  ctx.fillStyle = '#dfd1b0';
  ctx.fillRect(0, 0, 768, 512);
  // Subtle grid lines
  ctx.strokeStyle = 'rgba(70,56,40,0.16)';
  ctx.lineWidth = 1.5;
  for (let x = 0; x <= 768; x += 64) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, 512); ctx.stroke(); }
  for (let y = 0; y <= 512; y += 64) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(768, y); ctx.stroke(); }
  // River band
  ctx.strokeStyle = '#6da3b8';
  ctx.lineWidth = 26;
  ctx.beginPath();
  ctx.moveTo(0, 320); ctx.bezierCurveTo(220, 250, 440, 390, 768, 210);
  ctx.stroke();
  // Elevation contour rings (northern ridge)
  ctx.strokeStyle = 'rgba(115,82,48,0.45)';
  ctx.lineWidth = 3;
  [1, 0.72, 0.45].forEach((s) => {
    ctx.beginPath();
    ctx.ellipse(420, 130, 210 * s, 68 * s, -0.1, 0, Math.PI * 2);
    ctx.stroke();
  });
  // Map title cartouche
  ctx.fillStyle = 'rgba(42,32,22,0.86)';
  ctx.fillRect(24, 24, 310, 56);
  ctx.fillStyle = '#f5e8c8';
  ctx.font = '900 26px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(title.toUpperCase(), 179, 53, 290);

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

export interface StrategyUnit {
  from: [number, number]; // [x, z] on table (-1.4..1.4, -0.9..0.9)
  to: [number, number];
  team: 'blue' | 'red';
}

/** Operations/strategy table with animated painted wooden blocks, flags & pointer stick (G02). */
export const WarRoomTable3D: React.FC<{
  position?: [number, number, number];
  title?: string;
  units?: StrategyUnit[];
  progress: number; // 0..1 drives smooth unit movement
  scale?: number;
}> = ({
  position = [0, 0, 0],
  title = 'BẢN ĐỒ CHIẾN LƯỢC',
  units = [
    {from: [-0.9, 0.65], to: [-0.35, 0.05], team: 'blue'},
    {from: [-0.3, 0.72], to: [0.65, -0.35], team: 'blue'},
    {from: [-0.1, -0.55], to: [-0.1, -0.45], team: 'red'},
    {from: [0.55, -0.52], to: [0.45, -0.42], team: 'red'},
  ],
  progress,
  scale = 1,
}) => {
  const mapTex = useMemo(() => makeMapTableTex(title), [title]);
  const moveT = easeInOutCubic(cl((progress - 0.12) / 0.74));

  return (
    <group position={position} scale={[scale, scale, scale]}>
      {/* Sturdy wooden war-room table */}
      <mesh position={[0, 0.82, 0]} castShadow receiveShadow>
        <boxGeometry args={[3.6, 0.14, 2.4]} />
        <meshToonMaterial color="#593822" />
      </mesh>
      {[-1.55, 1.55].map((lx) =>
        [-0.95, 0.95].map((lz) => (
          <mesh key={`${lx}_${lz}`} position={[lx, 0.4, lz]} castShadow>
            <boxGeometry args={[0.14, 0.8, 0.14]} />
            <meshToonMaterial color="#422918" />
          </mesh>
        )),
      )}
      {/* Pinned map sheet */}
      {mapTex && (
        <mesh position={[0, 0.898, 0]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[3.24, 2.12]} />
          <meshBasicMaterial map={mapTex} />
        </mesh>
      )}
      {/* Corner brass pins */}
      {[-1.56, 1.56].map((px) =>
        [-0.98, 0.98].map((pz) => (
          <mesh key={`${px}_${pz}`} position={[px, 0.92, pz]}>
            <sphereGeometry args={[0.04, 8, 8]} />
            <meshToonMaterial color="#e6b830" />
          </mesh>
        )),
      )}
      {/* Animated wooden unit blocks */}
      {units.map((u, i) => {
        const ux = u.from[0] + (u.to[0] - u.from[0]) * moveT;
        const uz = u.from[1] + (u.to[1] - u.from[1]) * moveT;
        const col = u.team === 'blue' ? '#256fa8' : '#c83e2b';
        return (
          <group key={i} position={[ux, 0.96, uz]}>
            <mesh castShadow>
              <boxGeometry args={[0.32, 0.12, 0.18]} />
              <meshToonMaterial color={col} />
            </mesh>
            {/* Tiny unit flag pin */}
            <mesh position={[0, 0.16, 0]}>
              <cylinderGeometry args={[0.012, 0.012, 0.24, 6]} />
              <meshToonMaterial color="#e8dcc2" />
            </mesh>
            <mesh position={[0.07, 0.24, 0]}>
              <boxGeometry args={[0.14, 0.08, 0.015]} />
              <meshToonMaterial color={col} />
            </mesh>
          </group>
        );
      })}
      {/* Wooden pointer stick resting on right edge */}
      <mesh position={[1.45, 0.92, 0.4]} rotation={[0, 0.22, Math.PI / 2]}>
        <cylinderGeometry args={[0.018, 0.025, 1.15, 8]} />
        <meshToonMaterial color="#a67244" />
      </mesh>
    </group>
  );
};

// ---------------------------------------------------------------------------
// 4. PhotoParallax3D (G02 — Archive Photo with 3-layer depth & floating dust)
// ---------------------------------------------------------------------------
function makeArchivePlateTex(caption: string, year: string, bg: string): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 640;
  c.height = 440;
  const ctx = c.getContext('2d')!;
  const grad = ctx.createLinearGradient(0, 0, 0, 440);
  grad.addColorStop(0, bg);
  grad.addColorStop(1, '#2a241d');
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, 640, 440);
  ctx.fillStyle = 'rgba(255,244,218,0.12)';
  ctx.beginPath(); ctx.arc(480, 110, 68, 0, Math.PI * 2); ctx.fill();
  // Caption bar at bottom
  ctx.fillStyle = 'rgba(24,18,14,0.78)';
  ctx.fillRect(0, 356, 640, 84);
  ctx.fillStyle = '#ffd43b';
  ctx.font = '900 22px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'left';
  ctx.fillText(year, 24, 388);
  ctx.fillStyle = '#fdf9f6';
  ctx.font = '700 26px "Be Vietnam Pro", sans-serif';
  ctx.fillText(caption, 24, 422, 590);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

/** 3-layer physical archive photo frame with gentle depth parallax & drifting dust motes (G02). */
export const PhotoParallax3D: React.FC<{
  position?: [number, number, number];
  caption: string;
  year?: string;
  f: number;
  bgColor?: string;
  scale?: number;
}> = ({position = [0, 1.8, 0], caption, year = 'TƯ LIỆU LỊCH SỬ', f, bgColor = '#5e503f', scale = 1}) => {
  const plateTex = useMemo(() => makeArchivePlateTex(caption, year, bgColor), [caption, year, bgColor]);
  const t = f / 30;
  const driftX = Math.sin(t * 0.45) * 0.08;
  const rotY = Math.sin(t * 0.35) * 0.09;

  return (
    <group position={position} rotation={[0, rotY, 0]} scale={[scale, scale, scale]}>
      {/* Physical glossy photo border print */}
      <mesh position={[0, 0, -0.06]} castShadow>
        <boxGeometry args={[3.35, 2.42, 0.06]} />
        <meshToonMaterial color="#f4efe6" />
      </mesh>
      {/* Layer 1: Background print plate */}
      {plateTex && (
        <mesh position={[0, 0, 0]}>
          <planeGeometry args={[3.06, 2.12]} />
          <meshBasicMaterial map={plateTex} />
        </mesh>
      )}
      {/* Layer 2: Mid-ground architectural/landscape silhouette lifted forward for real parallax */}
      <mesh position={[-0.45 + driftX * 0.6, -0.18, 0.12]}>
        <boxGeometry args={[0.92, 1.05, 0.02]} />
        <meshToonMaterial color="#3b3228" />
      </mesh>
      {/* Layer 3: Foreground accent frame / dust motes drifting at two depths */}
      {[-1.1, -0.45, 0.25, 0.85, 1.25].map((dx, i) => {
        const y = -0.6 + ((i * 0.47 + t * (0.14 + (i % 2) * 0.08)) % 1.4);
        const z = 0.22 + (i % 2) * 0.18;
        return (
          <mesh key={i} position={[dx + Math.sin(t + i) * 0.08, y, z]}>
            <sphereGeometry args={[0.026, 6, 6]} />
            <meshBasicMaterial color="#ffe8a3" />
          </mesh>
        );
      })}
    </group>
  );
};

// ---------------------------------------------------------------------------
// 5. RetroTV3D (G02 — Classic 80s-90s Wood-Grain CRT Television)
// ---------------------------------------------------------------------------
function makeTVScreenTex(headline: string, channelTag: string): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 384;
  const ctx = c.getContext('2d')!;
  const grad = ctx.createLinearGradient(0, 0, 0, 384);
  grad.addColorStop(0, '#1e3a5f');
  grad.addColorStop(1, '#102138');
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, 512, 384);

  // Subtle CRT horizontal scanlines
  ctx.fillStyle = 'rgba(0,0,0,0.16)';
  for (let y = 0; y < 384; y += 6) ctx.fillRect(0, y, 512, 2);

  // Channel badge
  ctx.fillStyle = '#d62828';
  ctx.fillRect(28, 24, 152, 40);
  ctx.fillStyle = '#ffffff';
  ctx.font = '900 22px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(channelTag, 104, 45);

  // Main broadcast headline
  ctx.fillStyle = '#ffd43b';
  ctx.font = '900 38px "Be Vietnam Pro", sans-serif';
  wrapCanvasText(ctx, headline.toUpperCase(), 256, 172, 440, 48, 3);

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

/** Classic wood-grain CRT TV with rabbit-ear antenna, dials, scanlines & screen glow (G02). */
export const RetroTV3D: React.FC<{
  position?: [number, number, number];
  rotation?: [number, number, number];
  headline: string;
  channelTag?: string;
  f: number;
  powerOn?: boolean;
  scale?: number;
}> = ({position = [0, 0, 0], rotation = [0, 0, 0], headline, channelTag = 'TIN TỨC', f, powerOn = true, scale = 1}) => {
  const screenTex = useMemo(() => makeTVScreenTex(headline, channelTag), [headline, channelTag]);
  const flicker = powerOn ? 0.94 + Math.sin(f * 0.9) * 0.06 : 0;

  return (
    <group position={position} rotation={rotation} scale={[scale, scale, scale]}>
      {/* Wooden TV stand */}
      <mesh position={[0, 0.34, 0]} castShadow><boxGeometry args={[1.55, 0.68, 0.82]} /><meshToonMaterial color="#5c3820" /></mesh>
      {/* Wood-grain CRT cabinet */}
      <mesh position={[0, 1.12, 0]} castShadow><boxGeometry args={[1.42, 0.92, 0.78]} /><meshToonMaterial color="#7a4a2a" /></mesh>
      {/* Dark recessed bezel */}
      <mesh position={[-0.14, 1.12, 0.39]}><boxGeometry args={[0.98, 0.76, 0.04]} /><meshToonMaterial color="#242730" /></mesh>
      {/* Glowing CRT glass screen */}
      <mesh position={[-0.14, 1.12, 0.415]}>
        <planeGeometry args={[0.88, 0.66]} />
        {powerOn && screenTex ? (
          <meshBasicMaterial map={screenTex} />
        ) : (
          <meshBasicMaterial color="#1b2029" />
        )}
      </mesh>
      {/* Right control panel: 2 rotary dials + speaker grille */}
      <mesh position={[0.5, 1.28, 0.4]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.07, 0.07, 0.05, 12]} /><meshToonMaterial color="#adb5bd" /></mesh>
      <mesh position={[0.5, 1.08, 0.4]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.06, 0.06, 0.05, 12]} /><meshToonMaterial color="#adb5bd" /></mesh>
      {[0.82, 0.87, 0.92].map((sy) => (
        <mesh key={sy} position={[0.5, sy, 0.4]}><boxGeometry args={[0.22, 0.02, 0.02]} /><meshToonMaterial color="#2b2d36" /></mesh>
      ))}
      {/* Telescopic V rabbit-ear antenna */}
      <mesh position={[-0.18, 1.88, -0.05]} rotation={[0, 0, 0.42]}><cylinderGeometry args={[0.012, 0.016, 0.72, 6]} /><meshToonMaterial color="#ced4da" /></mesh>
      <mesh position={[0.18, 1.88, -0.05]} rotation={[0, 0, -0.42]}><cylinderGeometry args={[0.012, 0.016, 0.72, 6]} /><meshToonMaterial color="#ced4da" /></mesh>
      {powerOn && <pointLight position={[-0.14, 1.12, 0.95]} intensity={1.8 * flicker} distance={5.5} color="#8ecae6" />}
    </group>
  );
};

// ---------------------------------------------------------------------------
// 6. PhoneScreen3D (G06 — Smartphone Mockup for Chat / Viral Post / Alert)
// ---------------------------------------------------------------------------
export interface PhoneMessage {
  from: 'me' | 'other';
  text: string;
}

function makePhoneTex(
  mode: 'chat' | 'social' | 'alert',
  header: string,
  messages: PhoneMessage[],
  shownCount: number,
  badgeText: string,
): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 420;
  c.height = 760;
  const ctx = c.getContext('2d')!;

  // Status bar + background
  ctx.fillStyle = mode === 'alert' ? '#1e1624' : '#f4f6f9';
  ctx.fillRect(0, 0, 420, 760);
  ctx.fillStyle = mode === 'alert' ? '#c83228' : '#1f5e8c';
  ctx.fillRect(0, 0, 420, 96);

  // Notch pill
  ctx.fillStyle = '#14161a';
  ctx.beginPath();
  ctx.roundRect(150, 12, 120, 22, 11);
  ctx.fill();

  // Header title
  ctx.fillStyle = '#ffffff';
  ctx.font = '900 26px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(header, 210, 66, 380);

  if (mode === 'chat') {
    let y = 132;
    messages.slice(0, shownCount).forEach((m) => {
      const isMe = m.from === 'me';
      const bw = 276;
      const bh = 86;
      const bx = isMe ? 420 - bw - 22 : 22;
      ctx.fillStyle = isMe ? '#228be6' : '#e4e8ef';
      ctx.beginPath();
      ctx.roundRect(bx, y, bw, bh, 18);
      ctx.fill();
      ctx.fillStyle = isMe ? '#ffffff' : '#1e2430';
      ctx.font = '700 22px "Be Vietnam Pro", sans-serif';
      ctx.textAlign = 'left';
      wrapCanvasText(ctx, m.text, bx + 16, y + 32, bw - 32, 28, 2);
      y += bh + 18;
    });
  } else if (mode === 'social') {
    // Viral post card
    ctx.fillStyle = '#ffffff';
    ctx.beginPath();
    ctx.roundRect(22, 124, 376, 470, 20);
    ctx.fill();
    ctx.fillStyle = '#241726';
    ctx.font = '900 28px "Be Vietnam Pro", sans-serif';
    ctx.textAlign = 'left';
    wrapCanvasText(ctx, messages[0]?.text ?? header, 44, 178, 332, 38, 4);
    ctx.fillStyle = '#3c5a78';
    ctx.fillRect(44, 345, 332, 165);
    ctx.fillStyle = '#ffd43b';
    ctx.font = '900 32px "Be Vietnam Pro", sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(badgeText || 'VIRAL', 210, 430, 300);
    ctx.fillStyle = '#d62828';
    ctx.font = '800 22px "Be Vietnam Pro", sans-serif';
    ctx.textAlign = 'left';
    ctx.fillText(messages[1]?.text ?? '128K lượt thích · 14K bình luận', 44, 558, 332);
  } else {
    // Alert / notification card
    ctx.fillStyle = '#2d1e36';
    ctx.beginPath();
    ctx.roundRect(26, 170, 368, 360, 22);
    ctx.fill();
    ctx.strokeStyle = '#ff922b';
    ctx.lineWidth = 5;
    ctx.stroke();
    ctx.fillStyle = '#ffd43b';
    ctx.font = '900 36px "Be Vietnam Pro", sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(badgeText || 'CẢNH BÁO', 210, 240, 330);
    ctx.fillStyle = '#fdf9f6';
    ctx.font = '700 26px "Be Vietnam Pro", sans-serif';
    wrapCanvasText(ctx, messages[0]?.text ?? header, 210, 326, 320, 38, 4);
  }

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

/** 3D Smartphone mockup displaying Vietnamese chat, viral post, or urgent alert (G06). */
export const PhoneScreen3D: React.FC<{
  position?: [number, number, number];
  rotation?: [number, number, number];
  mode?: 'chat' | 'social' | 'alert';
  header?: string;
  messages: PhoneMessage[];
  badgeText?: string;
  progress: number; // 0..1 pops in phone + reveals messages progressively
  f?: number;
  scale?: number;
}> = ({
  position = [0, 1.5, 0],
  rotation = [0, 0, 0],
  mode = 'chat',
  header = 'TIN NHẮN MỚI',
  messages,
  badgeText = '',
  progress,
  f = 0,
  scale = 1,
}) => {
  const pop = easeOutBack(cl(progress / 0.25));
  const shownCount = Math.max(1, Math.min(messages.length, Math.ceil(cl((progress - 0.15) / 0.75) * messages.length)));
  const tex = useMemo(
    () => makePhoneTex(mode, header, messages, shownCount, badgeText),
    [mode, header, messages.map((m) => `${m.from}:${m.text}`).join('|'), shownCount, badgeText],
  );
  const floatY = Math.sin((f / 30) * 1.4) * 0.04;
  const tiltY = Math.sin((f / 30) * 0.7) * 0.08;

  return (
    <group
      position={[position[0], position[1] + floatY, position[2]]}
      rotation={[rotation[0], rotation[1] + tiltY, rotation[2]]}
      scale={[scale * pop, scale * pop, scale * pop]}
    >
      {/* Smartphone dark aluminum body */}
      <mesh castShadow>
        <boxGeometry args={[1.18, 2.18, 0.12]} />
        <meshToonMaterial color="#242730" />
      </mesh>
      {/* Screen face */}
      {tex && (
        <mesh position={[0, 0, 0.064]}>
          <planeGeometry args={[1.08, 1.98]} />
          <meshBasicMaterial map={tex} />
        </mesh>
      )}
      {/* Side power button */}
      <mesh position={[0.605, 0.28, 0]}>
        <boxGeometry args={[0.025, 0.22, 0.04]} />
        <meshToonMaterial color="#495057" />
      </mesh>
    </group>
  );
};

// ---------------------------------------------------------------------------
// 7. CrowdStat3D (G05 — Statistic Shown as Miniature Stickman Crowd Grid)
// ---------------------------------------------------------------------------
function makeStatHeaderTex(label: string, sublabel: string): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 128;
  const ctx = c.getContext('2d')!;
  ctx.fillStyle = '#241726';
  ctx.beginPath();
  ctx.roundRect(6, 6, 500, 116, 18);
  ctx.fill();
  ctx.fillStyle = '#ffd43b';
  ctx.font = '900 46px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(label, 256, 48, 470);
  ctx.fillStyle = '#fdf9f6';
  ctx.font = '700 24px "Be Vietnam Pro", sans-serif';
  ctx.fillText(sublabel, 256, 94, 470);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

/** Displays a statistic (e.g. "12 / 100 người") as a 3D grid of miniature PVM stick figures (G05). */
export const CrowdStat3D: React.FC<{
  position?: [number, number, number];
  rows?: number;
  cols?: number;
  highlightRatio: number; // 0..1 fraction of figures highlighted
  header: string;
  sublabel?: string;
  highlightColor?: string;
  progress: number;
  scale?: number;
  backdrop?: boolean;
}> = ({
  position = [0, 0, 0],
  rows = 3,
  cols = 10,
  highlightRatio,
  header,
  sublabel = 'TỶ LỆ THỰC TẾ',
  highlightColor = '#ff922b',
  progress,
  scale = 1,
  backdrop = true,
}) => {
  const headerTex = useMemo(() => makeStatHeaderTex(header, sublabel), [header, sublabel]);
  const total = rows * cols;
  const targetHighlighted = Math.round(cl(highlightRatio) * total);
  const activeHighlighted = Math.round(easeOutCubic(cl(progress / 0.85)) * targetHighlighted);
  const spacingX = 0.34;
  const spacingZ = 0.38;
  const boardW = cols * spacingX + 0.55;
  const boardD = rows * spacingZ + 0.5;

  return (
    <group position={position} scale={[scale, scale, scale]}>
      {/* Base plinth */}
      <mesh position={[0, 0.05, 0]} receiveShadow>
        <boxGeometry args={[boardW, 0.1, boardD]} />
        <meshToonMaterial color="#2b3242" />
      </mesh>
      {/* Optional clean dark backing panel so background signs never bleed through the figures */}
      {backdrop && (
        <mesh position={[0, 0.78, -boardD / 2 - 0.04]}>
          <boxGeometry args={[boardW + 0.08, 1.56, 0.06]} />
          <meshToonMaterial color="#1f2533" />
        </mesh>
      )}
      {/* Grid of miniature PVM stickmen — feet ALWAYS 100% planted at y=0.10 on plinth (never floating!) */}
      {Array.from({length: total}, (_, idx) => {
        const r = Math.floor(idx / cols);
        const c = idx % cols;
        const x = (c - (cols - 1) / 2) * spacingX;
        const z = (r - (rows - 1) / 2) * spacingZ;
        const isLit = idx < activeHighlighted;
        const bodyCol = isLit ? highlightColor : '#6e7688';
        const headCol = isLit ? '#fdf9f6' : '#aeb6c4';
        const figScale = isLit ? 1.08 : 0.96;
        return (
          <group key={idx} position={[x, 0.1, z]} scale={[figScale, figScale, figScale]}>
            {/* Torso */}
            <mesh position={[0, 0.24, 0]} castShadow>
              <cylinderGeometry args={[0.055, 0.07, 0.26, 8]} />
              <meshToonMaterial color={bodyCol} />
            </mesh>
            {/* Legs firmly planted at y = 0 (flush on plinth top!) */}
            <mesh position={[-0.03, 0.06, 0]}><cylinderGeometry args={[0.018, 0.018, 0.12, 6]} /><meshToonMaterial color="#241726" /></mesh>
            <mesh position={[0.03, 0.06, 0]}><cylinderGeometry args={[0.018, 0.018, 0.12, 6]} /><meshToonMaterial color="#241726" /></mesh>
            {/* Classic white PVM round head */}
            <mesh position={[0, 0.45, 0]} castShadow>
              <sphereGeometry args={[0.088, 10, 10]} />
              <meshToonMaterial color={headCol} />
            </mesh>
          </group>
        );
      })}
      {/* Floating stat header plaque cleanly inside top of backing board */}
      {headerTex && (
        <mesh position={[0, 1.18, -boardD / 2 + 0.02]}>
          <planeGeometry args={[2.6, 0.65]} />
          <meshBasicMaterial map={headerTex} />
        </mesh>
      )}
    </group>
  );
};

// ---------------------------------------------------------------------------
// 8. CalloutLabel3D (G08 — Station Nine: Thin Leader Line + Floating Callout Card)
// ---------------------------------------------------------------------------
function makeCalloutTex(title: string, subtitle: string, accent: string): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 440;
  c.height = 128;
  const ctx = c.getContext('2d')!;
  ctx.fillStyle = 'rgba(28,22,34,0.92)';
  ctx.beginPath();
  ctx.roundRect(4, 4, 432, 120, 14);
  ctx.fill();
  ctx.fillStyle = accent;
  ctx.fillRect(4, 4, 12, 120);
  ctx.fillStyle = '#fdf9f6';
  ctx.font = '900 32px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'left';
  ctx.textBaseline = 'middle';
  ctx.fillText(title, 30, 46, 392);
  ctx.fillStyle = '#cfd6e2';
  ctx.font = '600 22px "Be Vietnam Pro", sans-serif';
  ctx.fillText(subtitle, 30, 90, 392);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

/** 3D forensic/explainer callout with thin leader line from `anchor` to floating `labelPos` card (G08). */
export const CalloutLabel3D: React.FC<{
  anchor: [number, number, number];
  labelPos: [number, number, number];
  title: string;
  subtitle?: string;
  accentColor?: string;
  progress: number;
}> = ({anchor, labelPos, title, subtitle = '', accentColor = '#ffd43b', progress}) => {
  const tex = useMemo(() => makeCalloutTex(title, subtitle, accentColor), [title, subtitle, accentColor]);
  const lineT = easeOutCubic(cl(progress / 0.45));
  const cardPop = easeOutBack(cl((progress - 0.3) / 0.45));

  const segments = useMemo(() => {
    const a = new THREE.Vector3(...anchor);
    const b = new THREE.Vector3(...labelPos);
    const mid = new THREE.Vector3(a.x + (b.x - a.x) * 0.45, b.y, a.z + (b.z - a.z) * 0.45);
    const curEnd = lineT < 0.5 ? a.clone().lerp(mid, lineT * 2) : mid.clone().lerp(b, (lineT - 0.5) * 2);
    const pts = lineT < 0.5 ? [a, curEnd] : [a, mid, curEnd];
    const segs: Array<{pos: [number, number, number]; quat: THREE.Quaternion; len: number}> = [];
    const up = new THREE.Vector3(0, 1, 0);
    for (let i = 0; i < pts.length - 1; i++) {
      const diff = pts[i + 1].clone().sub(pts[i]);
      const len = diff.length();
      if (len < 0.005) continue;
      const center = pts[i].clone().add(pts[i + 1]).multiplyScalar(0.5);
      const quat = new THREE.Quaternion().setFromUnitVectors(up, diff.clone().normalize());
      segs.push({pos: [center.x, center.y, center.z], quat, len});
    }
    return segs;
  }, [anchor[0], anchor[1], anchor[2], labelPos[0], labelPos[1], labelPos[2], lineT]);

  return (
    <group>
      {/* Anchor pin dot */}
      <mesh position={anchor} scale={[lineT, lineT, lineT]}>
        <sphereGeometry args={[0.055, 10, 10]} />
        <meshBasicMaterial color={accentColor} />
      </mesh>
      {/* Crisp 3D thin white leader line (visible at any resolution unlike 1px WebGL GL_LINES) */}
      {segments.map((s, i) => (
        <mesh key={i} position={s.pos} quaternion={s.quat}>
          <cylinderGeometry args={[0.014, 0.014, s.len, 6]} />
          <meshBasicMaterial color="#fdf9f6" />
        </mesh>
      ))}
      {/* Floating callout card */}
      {tex && cardPop > 0.02 && (
        <mesh position={labelPos} scale={[cardPop, cardPop, cardPop]}>
          <planeGeometry args={[1.65, 0.48]} />
          <meshBasicMaterial map={tex} transparent />
        </mesh>
      )}
    </group>
  );
};

// ---------------------------------------------------------------------------
// 9. DominoChain3D (G09 — Chain Reaction / Cascading Crisis Metaphor)
// ---------------------------------------------------------------------------
/** Row of 3D domino tiles toppling sequentially along `progress` (G09). */
export const DominoChain3D: React.FC<{
  position?: [number, number, number];
  count?: number;
  spacing?: number;
  progress: number; // 0..1 topples dominoes from left to right
  accentFirst?: string;
  tileColor?: string;
  scale?: number;
}> = ({
  position = [0, 0, 0],
  count = 12,
  spacing = 0.42,
  progress,
  accentFirst = '#ff6b35',
  tileColor = '#f4efe6',
  scale = 1,
}) => {
  const totalWidth = (count - 1) * spacing;
  return (
    <group position={position} scale={[scale, scale, scale]}>
      {/* Base rail */}
      <mesh position={[0, 0.03, 0]} receiveShadow>
        <boxGeometry args={[totalWidth + 1.2, 0.06, 0.9]} />
        <meshToonMaterial color="#343b4a" />
      </mesh>
      {Array.from({length: count}, (_, i) => {
        const x = -totalWidth / 2 + i * spacing;
        const triggerAt = (i / Math.max(1, count)) * 0.78;
        const fallT = easeOutCubic(cl((progress - triggerAt) / 0.24));
        const maxTilt = i === count - 1 ? -1.42 : -1.16; // last tile falls flatter
        const angle = fallT * maxTilt;
        const col = i === 0 ? accentFirst : i === count - 1 ? '#d62828' : tileColor;
        return (
          <group key={i} position={[x, 0.06, 0]} rotation={[0, 0, angle]}>
            {/* Domino tile pivoted cleanly at bottom edge (y = 0) */}
            <mesh position={[0, 0.42, 0]} castShadow>
              <boxGeometry args={[0.11, 0.84, 0.44]} />
              <meshToonMaterial color={col} />
            </mesh>
            {/* Center divider stripe */}
            <mesh position={[0.058, 0.42, 0]}>
              <boxGeometry args={[0.008, 0.03, 0.36]} />
              <meshToonMaterial color="#241726" />
            </mesh>
          </group>
        );
      })}
    </group>
  );
};

// ---------------------------------------------------------------------------
// 10. LineGraph3D (G05 — Animated 3D Rising / Crashing Line Chart)
// ---------------------------------------------------------------------------
/** Animated 3D line chart drawing smoothly across `points` (0..1) with glowing nodes (G05). */
export const LineGraph3D: React.FC<{
  position?: [number, number, number];
  title: string;
  points: number[]; // values normalized 0..1
  endBadge?: string;
  lineColor?: string;
  progress: number;
  scale?: number;
}> = ({
  position = [0, 1.4, 0],
  title,
  points,
  endBadge = '',
  lineColor = '#ff922b',
  progress,
  scale = 1,
}) => {
  const headerTex = useMemo(() => makeStatHeaderTex(title, endBadge || 'BIỂU ĐỒ DIỄN BIẾN'), [title, endBadge]);
  const w = 3.2;
  const h = 1.75;
  const drawT = easeInOutCubic(cl(progress));
  const coords = useMemo(
    () =>
      points.map((val, i) => {
        const x = -w * 0.42 + (i / Math.max(1, points.length - 1)) * (w * 0.84);
        const y = -h * 0.36 + cl(val) * (h * 0.72);
        return new THREE.Vector3(x, y, 0.08);
      }),
    [points.join(',')],
  );

  const visibleSegments = Math.max(0, Math.min(coords.length - 1, Math.floor(drawT * (coords.length - 1))));
  const frac = drawT * (coords.length - 1) - visibleSegments;

  return (
    <group position={position} scale={[scale, scale, scale]}>
      {/* Dark chart board */}
      <mesh castShadow>
        <boxGeometry args={[w, h, 0.08]} />
        <meshToonMaterial color="#202838" />
      </mesh>
      {/* Subtle horizontal gridlines */}
      {[-0.45, -0.15, 0.15, 0.45].map((gy) => (
        <mesh key={gy} position={[0, gy, 0.045]}>
          <boxGeometry args={[w * 0.86, 0.012, 0.01]} />
          <meshBasicMaterial color="#37435c" />
        </mesh>
      ))}
      {/* Drawn 3D thick line segments */}
      {coords.slice(0, coords.length - 1).map((a, i) => {
        if (i > visibleSegments) return null;
        const b = i === visibleSegments ? a.clone().lerp(coords[i + 1], frac) : coords[i + 1];
        const diff = b.clone().sub(a);
        const len = diff.length();
        if (len < 0.005) return null;
        const mid = a.clone().add(b).multiplyScalar(0.5);
        const ang = Math.atan2(diff.y, diff.x);
        return (
          <mesh key={i} position={[mid.x, mid.y, mid.z]} rotation={[0, 0, ang]}>
            <boxGeometry args={[len, 0.055, 0.04]} />
            <meshBasicMaterial color={lineColor} />
          </mesh>
        );
      })}
      {/* Data point nodes */}
      {coords.map((pt, i) => {
        const reached = i <= visibleSegments + (frac > 0.85 ? 1 : 0);
        if (!reached) return null;
        return (
          <mesh key={i} position={[pt.x, pt.y, pt.z + 0.02]}>
            <sphereGeometry args={[0.068, 10, 10]} />
            <meshBasicMaterial color="#ffd43b" />
          </mesh>
        );
      })}
      {/* Chart title plaque above board */}
      {headerTex && (
        <mesh position={[0, h / 2 + 0.36, 0.05]}>
          <planeGeometry args={[2.5, 0.62]} />
          <meshBasicMaterial map={headerTex} />
        </mesh>
      )}
    </group>
  );
};
