// Schema types for mandatory storyboard `beats.json` and tagged 3D scene objects.
import type {V3} from '../core/clock';
import type {Size} from '../camera/takes_api';

export type BeatType = 'event' | 'place' | 'quantity' | 'abstract' | 'dialogue' | 'reaction';

export type MustShow = {
  tag: string;
  min_count: number;
  state?: string;
};

export type Beat = {
  id: string;
  chapter?: string;
  type: BeatType;
  line: string;
  start_word: string;
  end_word: string;
  /** Optional explicit seconds override [startSec, endSec] when words repeat */
  start_sec?: number;
  end_sec?: number;
  location: string;
  time: string;
  must_show: MustShow[];
  action: string;
  shot: Size;
  camera: string;
  forbidden: string[];
  muted_meaning: string;
};

export type BeatsFile = {
  format: 'short' | 'long';
  approved?: boolean;
  beats: Beat[];
};

/** Tagged 3D object reported by stage(f).tags for S1/S2/S3/S5 projection checks */
export type TaggedEntity = {
  tag: string;
  state?: string;
  /** World center [x, y, z] */
  p: V3;
  /** World bounding box half-extents [hx, hy, hz] */
  half: V3;
  visible?: boolean;
};

export type StoryIssue = {
  code: 'S1_MISSING' | 'S2_TINY' | 'S3_STATIC' | 'S4_REPEAT' | 'S5_SPOILER' | 'S6_CAPTION' | 'S7_OVERLAY' | 'S8_NO_BEAT' | 'S9_TWINS';
  beatId: string;
  timeSec: number;
  line: string;
  msg: string;
  fixHint: string;
};
