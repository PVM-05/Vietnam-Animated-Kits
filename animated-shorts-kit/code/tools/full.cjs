const {spawnSync} = require('node:child_process');
const path = require('node:path');
const cli = path.dirname(require.resolve('@remotion/cli/package.json'));
const bin = require('@remotion/cli/package.json').bin.remotion;
const result = spawnSync(process.execPath, [path.resolve(cli, bin), ...process.argv.slice(2)], {
  env: {...process.env, REMOTION_LOOK: 'full'}, stdio: 'inherit',
});
if (result.error) throw result.error;
process.exitCode = result.status ?? 1;
