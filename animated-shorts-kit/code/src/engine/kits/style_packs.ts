// Region x Era Style Pack Registry for PVM Parametric Generators.
// Rule: Only author a new region/era pack when a video actually needs it (based on real references), then keep it here for reuse!

export type RegionId =
  | 'vietnam' | 'east_asia' | 'south_asia' | 'middle_east'
  | 'europe' | 'north_america' | 'latin_america' | 'africa';

export type EraId = 'ancient' | 'medieval' | 'early_20c' | 'modern' | 'future';

export interface StylePack {
  id: string;
  region: RegionId;
  era: EraId;
  wallColors: string[];
  trimColors: string[];
  roofStyle: 'flat' | 'pitched_tile' | 'curved_asian' | 'dome' | 'mansard';
  roofColor: string;
  windowStyle: 'louver_vn' | 'arched' | 'shoji' | 'glass_modern';
  treeKinds: ('broadleaf' | 'pine' | 'palm' | 'bamboo')[];
  signPalette: [string, string]; // [bg, fg]
  groundColor: string;
  waterColor: string;
}

export const STYLE_PACKS: Record<string, StylePack> = {
  vietnam_modern: {
    id: 'vietnam_modern',
    region: 'vietnam',
    era: 'modern',
    wallColors: ['#f2e4c8', '#e6cf9e', '#c2d6dc', '#e8ccb8', '#d8e2d0'],
    trimColors: ['#c86b3c', '#b8733b', '#4a6e7a', '#2f6f73'],
    roofStyle: 'flat',
    roofColor: '#b84a39',
    windowStyle: 'louver_vn',
    treeKinds: ['broadleaf', 'palm', 'bamboo'],
    signPalette: ['#c83e2b', '#ffd43b'],
    groundColor: '#d8ceb8',
    waterColor: '#4a8ea8',
  },
  vietnam_early_20c: {
    id: 'vietnam_early_20c',
    region: 'vietnam',
    era: 'early_20c',
    wallColors: ['#e8cf8e', '#dec17c', '#e6d6b4', '#d9b580'],
    trimColors: ['#7a4a2a', '#2b6e4e', '#8c3b2b'],
    roofStyle: 'pitched_tile',
    roofColor: '#9e3e2b',
    windowStyle: 'louver_vn',
    treeKinds: ['broadleaf', 'bamboo', 'palm'],
    signPalette: ['#7a2f1c', '#f7e6b8'],
    groundColor: '#c9b796',
    waterColor: '#8c6d4f', // Red River silt tone
  },
};

export function getStylePack(region: RegionId, era: EraId): StylePack {
  const key = `${region}_${era}`;
  return STYLE_PACKS[key] ?? STYLE_PACKS.vietnam_modern;
}
