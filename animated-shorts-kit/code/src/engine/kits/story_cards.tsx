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
