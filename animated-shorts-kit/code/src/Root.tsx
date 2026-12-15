// Registers Shorts (9:16) and Long-form (16:9) compositions for the video chosen by the VIDEO env var.
import {Composition} from 'remotion';
import {Video, outputFrames} from './engine/render/Video';
import {SceneMatch} from './bench/SceneMatch';
export const Root = () => (<>
  <Composition id="Video" component={Video} durationInFrames={outputFrames} fps={30} width={1080} height={1920} />
  <Composition id="Preview" component={Video} durationInFrames={outputFrames} fps={30} width={540} height={960} />
  <Composition id="Long" component={Video} durationInFrames={outputFrames} fps={30} width={1920} height={1080} />
  <Composition id="LongPreview" component={Video} durationInFrames={outputFrames} fps={30} width={960} height={540} />
  <Composition id="SceneMatch" component={SceneMatch} durationInFrames={1} fps={30} width={1080} height={1920} />
</>);
