// Timeline for _template_long (16:9 chapter sample, 5 beats, ~15s, semantic-safe captions)
export const WORDS: [string, number, number][] = [
  ['Điều', 0.0, 0.3], ['gì', 0.3, 0.55], ['xảy', 0.55, 0.85], ['ra', 0.85, 1.1],
  ['nếu', 1.1, 1.4], ['toàn', 1.4, 1.7], ['thành', 1.7, 2.0], ['phố', 2.0, 2.3], ['mất', 2.3, 2.65], ['điện?', 2.65, 3.0],
  ['Lộ', 3.0, 3.3], ['trình', 3.3, 3.6], ['vận', 3.6, 3.9], ['chuyển', 3.9, 4.2],
  ['bị', 4.2, 4.5], ['đứt', 4.5, 4.8], ['gãy', 4.8, 5.1], ['ngay', 5.1, 5.4], ['lập', 5.4, 5.7], ['tức.', 5.7, 6.0],
  ['Nguồn', 6.0, 6.3], ['nước', 6.3, 6.6], ['dự', 6.6, 6.9], ['trữ', 6.9, 7.2],
  ['giảm', 7.2, 7.5], ['mạnh', 7.5, 7.8], ['chỉ', 7.8, 8.1], ['sau', 8.1, 8.4], ['<<2', 8.4, 8.7], ['ngày>>.', 8.7, 9.0],
  ['Hàng', 9.0, 9.3], ['chục', 9.3, 9.6], ['người', 9.6, 9.9], ['dân', 9.9, 10.2],
  ['xếp', 10.2, 10.5], ['hàng', 10.5, 10.8], ['dài', 10.8, 11.1], ['trước', 11.1, 11.4], ['trạm', 11.4, 11.7], ['nước.', 11.7, 12.0],
  ['Nhưng', 12.0, 12.3], ['điều', 12.3, 12.6], ['bất', 12.6, 12.9], ['ngờ', 12.9, 13.2],
  ['nhất', 13.2, 13.5], ['sẽ', 13.5, 13.8], ['ở', 13.8, 14.1], ['chương', 14.1, 14.5], ['tiếp', 14.5, 14.8], ['theo.', 14.8, 15.2],
];

export const CAPS: [number, number][] = [
  [0, 3], [4, 7], [8, 9],
  [10, 13], [14, 16], [17, 19],
  [20, 23], [24, 26], [27, 29],
  [30, 33], [34, 36], [37, 39],
  [40, 43], [44, 46], [47, 49],
];

export const FPS = 30;
export const OLD_TOTAL = 456;
export const SHOT_START: Record<string, number> = {
  avenue: 0,
  map_room: 90,
  warehouse: 180,
  station_yard: 270,
  hook_next: 360,
};
export const SHOT_REAL: Record<string, number> = {
  avenue: 0,
  map_room: 3.0,
  warehouse: 6.0,
  station_yard: 9.0,
  hook_next: 12.0,
};
export const WORDS_REAL = WORDS;
export const END_REAL = 15.2;
export const VOICE_END = 15.2;
export const WARP: [number, number][] = [[0, 0], [15.2, 15.2]];
export const warp = (t: number) => t;
