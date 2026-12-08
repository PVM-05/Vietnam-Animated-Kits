// Runs `tsc --noEmit` across EVERY video project in src/videos/*/tsconfig.json
import * as fs from 'fs';
import * as path from 'path';
import {spawnSync} from 'child_process';

const videosDir = path.resolve(process.cwd(), 'src/videos');
const dirs = fs.readdirSync(videosDir).filter((d) => fs.existsSync(path.join(videosDir, d, 'tsconfig.json'))).sort();

let failed = 0;
for (const d of dirs) {
  const cfg = path.join('src/videos', d, 'tsconfig.json');
  const r = spawnSync(process.platform === 'win32' ? 'npx.cmd' : 'npx', ['tsc', '--noEmit', '-p', cfg], {
    encoding: 'utf-8',
    shell: process.platform === 'win32',
  });
  if (r.status !== 0) {
    failed++;
    console.error(`\n[FAIL] typecheck ${d}:`);
    console.error((r.stdout || '') + (r.stderr || ''));
  } else {
    console.log(`[PASS] typecheck ${d}`);
  }
}
if (failed > 0) {
  console.error(`\nTYPECHECK FAILED: ${failed}/${dirs.length} projects have errors.`);
  process.exit(1);
}
console.log(`\nTYPECHECK PASSED: 0 errors across all ${dirs.length} projects!`);
