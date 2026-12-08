// Diegetic 3D brand mark (PVM emblem) for subtle placement on crates, wall corners, desks, or modern props.
// Rule: NEVER place on historical artifacts/buildings where it breaks period authenticity.
import React, {useMemo} from 'react';
import * as THREE from 'three';

export interface BrandMark3DProps {
  position: [number, number, number];
  rotation?: [number, number, number];
  size?: number;
  style?: 'stencil' | 'plaque' | 'sticker';
  /** Set 'historical' on period scenes; renders ONLY if explicitSafePlacement=true (e.g., discreet wood crate stamp, never on monuments/banners) */
  era?: 'modern' | 'historical';
  explicitSafePlacement?: boolean;
  tint?: string;
  opacity?: number;
}

function makeMarkTexture(style: 'stencil' | 'plaque' | 'sticker', tint: string): THREE.CanvasTexture {
  const c = document.createElement('canvas');
  c.width = 256;
  c.height = 128;
  const ctx = c.getContext('2d')!;
  ctx.clearRect(0, 0, 256, 128);

  if (style === 'plaque') {
    ctx.fillStyle = '#241726';
    ctx.fillRect(10, 14, 236, 100);
    ctx.strokeStyle = tint;
    ctx.lineWidth = 6;
    ctx.strokeRect(16, 20, 224, 88);
  } else if (style === 'sticker') {
    ctx.fillStyle = tint;
    ctx.beginPath();
    ctx.roundRect(14, 18, 228, 92, 18);
    ctx.fill();
    ctx.strokeStyle = '#241726';
    ctx.lineWidth = 6;
    ctx.stroke();
  } else {
    // stencil (wood crate / concrete wall corner)
    ctx.strokeStyle = tint;
    ctx.lineWidth = 5;
    ctx.strokeRect(18, 22, 220, 84);
  }

  ctx.fillStyle = style === 'sticker' ? '#241726' : tint;
  ctx.font = '900 54px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText('PVM', 128, 66);

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

export const BrandMark3D: React.FC<BrandMark3DProps> = ({
  position,
  rotation = [0, 0, 0],
  size = 0.28,
  style = 'stencil',
  era = 'modern',
  explicitSafePlacement = false,
  tint = '#3b2b24',
  opacity = 0.65,
}) => {
  const tex = useMemo(() => (typeof document !== 'undefined' ? makeMarkTexture(style, tint) : null), [style, tint]);
  if (era === 'historical' && !explicitSafePlacement) return null;
  if (!tex) return null;
  return (
    <mesh position={position} rotation={rotation}>
      <planeGeometry args={[size, size * 0.5]} />
      <meshBasicMaterial map={tex} transparent opacity={opacity} depthWrite={false} polygonOffset polygonOffsetFactor={-2} />
    </mesh>
  );
};
