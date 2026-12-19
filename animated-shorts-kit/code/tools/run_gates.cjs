const {existsSync} = require('node:fs');
const {join} = require('node:path');
const {spawnSync} = require('node:child_process');

const video = process.env.VIDEO || require('./default_video.json').video;
if (video === '_template_long') process.env.PVM_FORMAT = 'long';
const config = join('src', 'videos', video, 'tsconfig.json');
if (!/^[a-zA-Z0-9_-]+$/.test(video) || !existsSync(config)) {
  console.error('VIDEO must name an existing project in src/videos.');
  process.exit(1);
}

const result = spawnSync(process.execPath, [
  require.resolve('tsx/cli'),
  '--tsconfig',
  config,
  'src/engine/check/gates.ts',
], {stdio: 'inherit'});
if (result.error) console.error(result.error.message);
process.exit(result.status ?? 1);
