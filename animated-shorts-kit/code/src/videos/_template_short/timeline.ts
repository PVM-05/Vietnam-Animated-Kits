// Timeline for _template_short (5 beats, ~12s, semantic-safe captions)
export const WORDS: [string, number, number][] = [
  ['Đúng', 0.0, 0.3], ['<<8', 0.3, 0.55], ['giờ>>', 0.55, 0.85], ['sáng,', 0.85, 1.15],
  ['dòng', 1.15, 1.4], ['xe', 1.4, 1.65], ['nối', 1.65, 1.9], ['đuôi', 1.9, 2.15], ['dài', 2.15, 2.35], ['hàng', 2.35, 2.55], ['cây', 2.55, 2.75], ['số.', 2.75, 3.0],
  ['Bên', 3.0, 3.25], ['trong', 3.25, 3.55], ['văn', 3.55, 3.85], ['phòng,', 3.85, 4.15],
  ['mọi', 4.15, 4.4], ['người', 4.4, 4.7], ['đang', 4.7, 4.95], ['chạy', 4.95, 5.2], ['đua', 5.2, 5.45], ['thời', 5.45, 5.75], ['gian.', 5.75, 6.0],
  ['Chỉ', 6.0, 6.25], ['sau', 6.25, 6.5], ['<<30', 6.5, 6.8], ['ngày>>,', 6.8, 7.15],
  ['kết', 7.15, 7.45], ['quả', 7.45, 7.7], ['tăng', 7.7, 8.0], ['gấp', 8.0, 8.25], ['ba', 8.25, 8.5], ['lần.', 8.5, 8.8],
  ['Cả', 8.8, 9.05], ['đội', 9.05, 9.35], ['cùng', 9.35, 9.65], ['ăn', 9.65, 9.95], ['mừng', 9.95, 10.25], ['thành', 10.25, 10.55], ['quả', 10.55, 10.8], ['mới.', 10.8, 11.0],
  ['Còn', 11.0, 11.25], ['bạn,', 11.25, 11.55], ['bạn', 11.55, 11.8], ['nghĩ', 11.8, 12.1], ['sao', 12.1, 12.35], ['về', 12.35, 12.6], ['cách', 12.6, 12.85], ['làm', 12.85, 13.1], ['này?', 13.1, 13.5],
];

export const CAPS: [number, number][] = [
  [0, 3], [4, 7], [8, 11],
  [12, 15], [16, 18], [19, 22],
  [23, 26], [27, 29], [30, 32],
  [33, 35], [36, 38], [39, 40],
  [41, 42], [43, 45], [46, 49],
];

export const FPS = 30;
export const OLD_TOTAL = 405;
export const SHOT_START: Record<string, number> = {
  street: 0,
  office: 90,
  studio: 180,
  plaza: 264,
  outro: 330,
};
export const SHOT_REAL: Record<string, number> = {
  street: 0,
  office: 3.0,
  studio: 6.0,
  plaza: 8.8,
  outro: 11.0,
};
export const WORDS_REAL = WORDS;
export const END_REAL = 13.5;
export const VOICE_END = 13.5;
export const WARP: [number, number][] = [[0, 0], [13.5, 13.5]];
export const warp = (t: number) => t;
