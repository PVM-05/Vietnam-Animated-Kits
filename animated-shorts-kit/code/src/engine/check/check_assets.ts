// HARD ASSET GATE: scans set.tsx and all local kit files it imports for .glb references,
// and verifies every referenced .glb exists in code/public/models/.
import * as fs from 'fs';
import * as path from 'path';

export interface AssetIssue {
  file: string;
  model: string;
  msg: string;
}

const GLB_RE = /['"`]([a-zA-Z0-9._-]+\.glb)['"`]/g;
const IMPORT_RE = /from\s+['"](\.[^'"]+)['"]/g;

function resolveLocalTs(baseFile: string, spec: string): string | null {
  const dir = path.dirname(baseFile);
  const raw = path.resolve(dir, spec);
  for (const cand of [raw, `${raw}.tsx`, `${raw}.ts`, path.join(raw, 'index.tsx'), path.join(raw, 'index.ts')]) {
    if (fs.existsSync(cand) && fs.statSync(cand).isFile()) return cand;
  }
  return null;
}

/** Recursively collects all `.glb` filenames referenced by `entryFile` and its local imports. */
export function scanReferencedGlbs(entryFile: string, visited = new Set<string>()): {file: string; model: string}[] {
  const abs = path.resolve(entryFile);
  if (visited.has(abs) || !fs.existsSync(abs)) return [];
  visited.add(abs);
  const src = fs.readFileSync(abs, 'utf-8');
  const found: {file: string; model: string}[] = [];

  let m: RegExpExecArray | null;
  GLB_RE.lastIndex = 0;
  while ((m = GLB_RE.exec(src)) !== null) {
    found.push({file: path.basename(abs), model: m[1]});
  }

  IMPORT_RE.lastIndex = 0;
  while ((m = IMPORT_RE.exec(src)) !== null) {
    const dep = resolveLocalTs(abs, m[1]);
    if (dep && !dep.endsWith('PolyModel.tsx')) {
      found.push(...scanReferencedGlbs(dep, visited));
    }
  }
  return found;
}

/** Verifies every `.glb` referenced by `storyDir/set.tsx` (and imported kits) exists in `modelsDir`. */
export function checkStoryAssets(storyDir: string, modelsDir?: string): AssetIssue[] {
  if (!storyDir) return [];
  const setFile = path.join(storyDir, 'set.tsx');
  if (!fs.existsSync(setFile)) return [];
  const codeRoot = path.resolve(storyDir, '../../..');
  const mDir = modelsDir ?? path.join(codeRoot, 'public', 'models');
  const refs = scanReferencedGlbs(setFile);
  const seen = new Set<string>();
  const issues: AssetIssue[] = [];
  for (const r of refs) {
    if (seen.has(r.model)) continue;
    seen.add(r.model);
    const target = path.join(mDir, r.model);
    if (!fs.existsSync(target)) {
      issues.push({
        file: r.file,
        model: r.model,
        msg: `Thiếu model 3D "${r.model}" (được gọi trong ${r.file}) tại public/models/. Chạy: python tools/restore_models.py`,
      });
    }
  }
  return issues;
}

/** Scans set.tsx for authored 3D sign text literals so S7_OVERLAY checks real signs instead of empty arrays. */
export function scanSignTexts(storyDir: string): string[] {
  if (!storyDir) return [];
  const setFile = path.join(storyDir, 'set.tsx');
  if (!fs.existsSync(setFile)) return [];
  const src = fs.readFileSync(setFile, 'utf-8');
  const texts: string[] = [];
  const patterns = [
    /makeStoreSignTex\(\s*['"`]([^'"`]+)['"`]\s*(?:,\s*['"`]([^'"`]+)['"`])?/g,
    /shopName\s*=\s*['"`]([^'"`]+)['"`]/g,
    /useMats\(\s*\{[^}]*title\s*:\s*['"`]([^'"`]+)['"`]/g,
  ];
  for (const re of patterns) {
    let m: RegExpExecArray | null;
    while ((m = re.exec(src)) !== null) {
      if (m[1]) texts.push(m[1]);
      if (m[2]) texts.push(m[2]);
    }
  }
  return Array.from(new Set(texts));
}
