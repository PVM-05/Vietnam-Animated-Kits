export const FPS = 30;
export const OLD_TOTAL = 270;
export const WORDS: [string, number, number][] = [
  ['Kiểm', 0, 0.4], ['thử', 0.4, 0.8], ['nhà', 0.8, 1.2], ['cửa,', 1.2, 1.6], ['quầy', 1.6, 2.0], ['hàng', 2.0, 2.4], ['tham', 2.4, 2.7], ['số.', 2.7, 3.0],
  ['Kiểm', 3.0, 3.4], ['thử', 3.4, 3.8], ['địa', 3.8, 4.2], ['hình,', 4.2, 4.6], ['mặt', 4.6, 5.0], ['nước', 5.0, 5.4], ['tham', 5.4, 5.7], ['số.', 5.7, 6.0],
  ['Kiểm', 6.0, 6.4], ['thử', 6.4, 6.8], ['nội', 6.8, 7.3], ['thất', 7.3, 7.8], ['trong', 7.8, 8.3], ['phòng.', 8.3, 9.0],
];
export const CAPS: [number, number][] = [[0, 3], [4, 7], [8, 11], [12, 15], [16, 18], [19, 21]];
export const SHOT_START: Record<string, number> = {gen_arch: 0, gen_nature: 90, gen_furn: 180};
export const SHOT_REAL: Record<string, number> = {gen_arch: 0, gen_nature: 3.0, gen_furn: 6.0};
export const WORDS_REAL = WORDS;
export const END_REAL = 9.0;
export const VOICE_END = 9.0;
export const WARP: [number, number][] = [[0, 0], [9.0, 9.0]];
export const warp = (t: number) => t;
