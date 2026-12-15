// Synchronous-on-mount Polyfork .glb 3D model loader for Remotion + Three.js.
// Preloads models into SYNC_CACHE alongside fontsReady in Video.tsx so <ThreeCanvas> renders every GLB on frame 0!
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {staticFile} from 'remotion';
import {lookToon} from '../look/look';

export const POLY_FILES = [
  'rental-scooter-031ee2.glb',
  'boxy-sedan-70s-7d55f7.glb',
  'sound-recording-truck-e85459.glb',
  'traffic-light-b217a2.glb',
  'sofa-9c0e7e.glb',
  'flat-screen-television-97b1f3.glb',
  'floor-lamp-f0ba3f.glb',
  'potted-shrub-43bd21.glb',
  'bookshelf-5e881a.glb',
  'office-desk-021eb3.glb',
  'office-chair-7c9874.glb',
  'computer-bench-run-lit-87d9cf.glb',
  'wooden-crate-e46521.glb',
  'barrel-8d63c4.glb',
  'wall-lantern-abf2b1.glb',
  'oak-tree-50ee7c.glb',
  'street-lamp-29f365.glb',
  'city-bicycle-5b67d1.glb',
  'metal-trash-can-f57043.glb',
  'soda-vending-machine-4a5347.glb',
  'park-bench-3059dc.glb',
];

export const EXTRA_GLTF_FILES = [
  'dead_tree_trunk_02/dead_tree_trunk_02_2k.gltf',
  'old_military_crate/old_military_crate_2k.gltf',
  'ammo_box/ammo_box_1k.gltf',
  'cannon_01/cannon_01_1k.gltf',
  'Lantern_01/Lantern_01_1k.gltf',
  'Barrel_01/Barrel_01_1k.gltf',
  'metal_jerrycan_green/metal_jerrycan_green_1k.gltf',
  'vintage_radio_transceiver/vintage_radio_transceiver_1k.gltf',
  'wooden_table_02/wooden_table_02_1k.gltf',
  'rock_moss_set_02/rock_moss_set_02_1k.gltf',
];

const ALL_PRELOAD_FILES = [...POLY_FILES, ...EXTRA_GLTF_FILES];
const SYNC_CACHE = new Map<string, THREE.Group>();
let preloadPromise: Promise<void> | null = null;

export function preloadPolyModels(): Promise<void> {
  if (typeof window === 'undefined') return Promise.resolve();
  if (!preloadPromise) {
    const loader = new GLTFLoader();
    preloadPromise = Promise.all(
      ALL_PRELOAD_FILES.map(
        (file) =>
          new Promise<void>((resolve) => {
            if (SYNC_CACHE.has(file)) return resolve();
            loader.load(
              staticFile(`models/${file}`),
              (gltf) => {
                SYNC_CACHE.set(file, gltf.scene);
                resolve();
              },
              undefined,
              () => resolve(),
            );
          }),
      ),
    ).then(() => undefined);
  }
  return preloadPromise;
}

export type PolyModelProps = {
  /** Filename inside code/public/models/ (e.g. "rental-scooter-031ee2.glb") */
  file: string;
  position?: [number, number, number];
  rotation?: [number, number, number];
  /** Target height in meters (auto-scales uniformly and grounds bottom at y=0) */
  height?: number;
  /** Optional uniform scale multiplier (used if height is omitted) */
  scale?: number;
  /** Convert PBR materials to PVM flat lookToon so models match stickmen 100% */
  toon?: boolean;
  /** Optional tint override for vehicles / props */
  tint?: string;
};

export const PolyModel: React.FC<PolyModelProps> = ({
  file,
  position = [0, 0, 0],
  rotation = [0, 0, 0],
  height,
  scale = 1,
  toon = true,
  tint,
}) => {
  const raw = SYNC_CACHE.get(file) ?? null;

  const obj = useMemo(() => {
    if (!raw) return null;
    const clone = raw.clone(true);
    clone.traverse((child) => {
      if ((child as THREE.Mesh).isMesh) {
        const mesh = child as THREE.Mesh;
        mesh.castShadow = true;
        mesh.receiveShadow = true;
        if (toon && mesh.material) {
          const hasVC = !!mesh.geometry?.attributes?.color;
          const conv = (mat: THREE.Material) => {
            const std = mat as THREE.MeshStandardMaterial;
            const col = std.color ? std.color.clone() : new THREE.Color('#ffffff');
            if (tint) col.lerp(new THREE.Color(tint), 0.45);
            return lookToon({
              color: '#' + col.getHexString(),
              map: std.map ?? undefined,
              vertexColors: hasVC,
              transparent: !!std.transparent && (std.opacity ?? 1) < 0.99,
              opacity: std.opacity ?? 1,
            });
          };
          mesh.material = Array.isArray(mesh.material) ? mesh.material.map(conv) : conv(mesh.material);
        }
      }
    });

    // Auto-normalize height and place bottom cleanly on y = 0
    clone.updateMatrixWorld(true);
    const bb = new THREE.Box3().setFromObject(clone);
    const sz = new THREE.Vector3();
    const ctr = new THREE.Vector3();
    bb.getSize(sz);
    bb.getCenter(ctr);
    const s = height && sz.y > 1e-4 ? height / sz.y : scale;
    const wrap = new THREE.Group();
    clone.scale.setScalar(s);
    clone.position.set(-ctr.x * s, -bb.min.y * s, -ctr.z * s);
    wrap.add(clone);
    return wrap;
  }, [raw, height, scale, toon, tint]);

  if (!obj) return null;
  return <primitive object={obj} position={position} rotation={rotation} />;
};
