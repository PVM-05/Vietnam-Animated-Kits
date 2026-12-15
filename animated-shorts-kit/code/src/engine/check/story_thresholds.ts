// Central configuration of S1-S9 Story Gate thresholds for Short (1080x1920) and Long (1920x1080).
// Do NOT lower thresholds to bypass a failing video; waivers require written channel-owner approval.

export type VideoFormat = 'short' | 'long';

export type StoryThresholds = {
  s1MinVisibleRatio: number;     // Minimum fraction of beat frames where must_show is visible (0.60 = 60%)
  s2MinHeightRatio: number;      // Minimum projected height of primary must_show subject (Short 0.05, Long 0.18)
  s3MaxStaticSec: number;        // Max seconds without new action / object / layout change (Short 2.5s, Long 4.0s)
  s4MaxRepeatRatio: number;      // Max share of a single (location + cast + shot) combo (Short 0.40, Long 0.20 per chapter)
  minLocationsShort: number;     // A single identified location is valid for a Short.
  minLocationsPerMinLong: number;// Minimum distinct locations per minute in Long video (2/min)
  s9MinShapeDiffs: number;       // Minimum silhouette/shape differences between two main characters (2)
  captionBandY: [number, number];// Normalized screen Y band [top, bottom] (0=top, 1=bottom) occupied by captions
};

export const THRESHOLDS: Record<VideoFormat, StoryThresholds> = {
  short: {
    s1MinVisibleRatio: 0.60,
    s2MinHeightRatio: 0.05,
    s3MaxStaticSec: 2.5,
    s4MaxRepeatRatio: 0.40,
    minLocationsShort: 1,
    minLocationsPerMinLong: 2,
    s9MinShapeDiffs: 2,
    captionBandY: [0.64, 0.77],
  },
  long: {
    s1MinVisibleRatio: 0.60,
    s2MinHeightRatio: 0.18,
    s3MaxStaticSec: 4.0,
    s4MaxRepeatRatio: 0.20,
    minLocationsShort: 1,
    minLocationsPerMinLong: 2,
    s9MinShapeDiffs: 2,
    captionBandY: [0.80, 0.91],
  },
};
