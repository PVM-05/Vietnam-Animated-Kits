// Shared Vietnamese semantic caption validator (used by check_story.ts S6 CAPTION & build tools).
// Ensures captions NEVER split inside [[...]], {{...}}, <<...>>, number+unit pairs, proper names, or key compound words.

export const ALLOWED_OVERLAYS = ['Caption', 'StoryHUD', 'Watermark', 'Dashcam', 'MapOverlay', 'TunnelVision'] as const;

const VI_UNITS = new Set([
  'giây', 'phút', 'giờ', 'ngày', 'tuần', 'tháng', 'năm', 'thế', 'kỷ',
  'đồng', 'triệu', 'tỷ', 'nghìn', 'ngàn', 'tấn', 'kg', 'km', 'mét', 'm', 'cm', 'kv', 'w', 'kw', 'mw',
  'người', 'chiếc', 'con', 'tàu', 'xe', 'nhà', 'tầng', 'lần', 'cuộc', 'chữ', 'bài', 'chương', 'phần', 'món', 'lít', 'chai', 'gói', 'hộp', 'cục',
]);

const VI_COMPOUNDS = new Set([
  'mất điện', 'toàn quốc', 'điện thoại', 'tiền mặt', 'nước sạch', 'lương thực', 'giao thông',
  'tê liệt', 'thành phố', 'làng quê', 'trường học', 'học sinh', 'giáo viên', 'văn phòng',
  'công sở', 'bệnh viện', 'siêu thị', 'tạp hóa', 'bến tàu', 'tàu thủy', 'nhà ga', 'đường sắt',
  'lưới điện', 'khởi động', 'máy phát', 'ngân hàng', 'tủ lạnh', 'quạt trần', 'bảng xanh',
  'phấn trắng', 'hàng xóm', 'gia đình', 'đồng hồ', 'bóng tối', 'ánh sáng', 'sinh tồn',
  'lịch sử', 'doanh nhân', 'khẩu hiệu', 'đối thủ', 'phá sản', 'miễn phí', 'độc quyền',
  'bầu trời', 'đêm trăng', 'cây xăng', 'trạm bơm', 'thủy điện', 'viễn thông', 'phát thanh',
]);

const stripMarkup = (w: string) => w.replace(/\[\[|\]\]|\{\{|\}\}|<<|>>/g, '');
const cleanWord = (w: string) => stripMarkup(w).replace(/^["""'«(\[]+|["""'»)\],.!?;:—-]+$/g, '');
const tagOf = (w: string): string | null => {
  if (w.includes('[[') || w.includes(']]')) return 'char';
  if (w.includes('{{') || w.includes('}}')) return 'place';
  if (w.includes('<<') || w.includes('>>')) return 'key';
  return null;
};
const isUnclosedTag = (chunkText: string) => {
  const checks: [string, string][] = [['[[', ']]'], ['{{', '}}'], ['<<', '>>']];
  for (const [o, c] of checks) {
    const no = chunkText.split(o).length - 1;
    const nc = chunkText.split(c).length - 1;
    if (no !== nc) return true;
  }
  return false;
};
const isNumberToken = (w: string) => /^\d+([.,]\d+)?%?$/.test(cleanWord(w));
const isCapitalized = (w: string) => {
  const c = cleanWord(w);
  return c.length > 0 && /^\p{Lu}/u.test(c);
};

export type CaptionIssue = {
  chunkIndex: number;
  wordIndex: number;
  reason: string;
  prevChunk: string;
  nextChunk: string;
};

/**
 * Validates caption chunk boundaries [startIdx, endIdx] against Vietnamese semantic rules.
 * Returns a list of S6 CAPTION violations (empty = PASS).
 */
export function validateCaptionChunks(words: [string, number, number][], caps: [number, number][]): CaptionIssue[] {
  const issues: CaptionIssue[] = [];
  for (let ci = 0; ci < caps.length; ci++) {
    const [a, b] = caps[ci];
    const chunkTxt = words.slice(a, b + 1).map((w) => w[0]).join(' ');
    if (isUnclosedTag(chunkTxt)) {
      issues.push({
        chunkIndex: ci,
        wordIndex: b,
        reason: 'split inside [[ ]], {{ }}, or << >> markup span',
        prevChunk: chunkTxt,
        nextChunk: caps[ci + 1] ? words.slice(caps[ci + 1][0], caps[ci + 1][1] + 1).map((w) => w[0]).join(' ') : '',
      });
    }

    if (ci + 1 >= caps.length) continue;
    const [na, nb] = caps[ci + 1];
    if (na !== b + 1) continue;
    const wLast = words[b][0];
    const wNext = words[na][0];
    const prevTxt = chunkTxt;
    const nextTxt = words.slice(na, nb + 1).map((w) => w[0]).join(' ');

    // Skip semantic boundary checks if wLast ends a sentence/clause with strong punctuation (including closing quote)
    if (/[.!?;:—]["'”’]?$/.test(stripMarkup(wLast))) continue;

    // 1. Same markup tag split across chunks (e.g. [[Bạch]] [[Thái]] | [[Bưởi]])
    const t1 = tagOf(wLast), t2 = tagOf(wNext);
    if (t1 && t1 === t2 && !/[,]$/.test(stripMarkup(wLast))) {
      issues.push({chunkIndex: ci, wordIndex: b, reason: `split tagged entity (${t1}): "${cleanWord(wLast)}" / "${cleanWord(wNext)}"`, prevChunk: prevTxt, nextChunk: nextTxt});
      continue;
    }

    // 2. Number + unit split (e.g. "30" | "ngày", "600" | "tấn")
    if (isNumberToken(wLast) && VI_UNITS.has(cleanWord(wNext).toLowerCase())) {
      issues.push({chunkIndex: ci, wordIndex: b, reason: `split number and unit: "${cleanWord(wLast)}" / "${cleanWord(wNext)}"`, prevChunk: prevTxt, nextChunk: nextTxt});
      continue;
    }

    // 3. Consecutive capitalized proper name split (not after comma)
    if (!/[,]$/.test(stripMarkup(wLast)) && isCapitalized(wLast) && isCapitalized(wNext)) {
      issues.push({chunkIndex: ci, wordIndex: b, reason: `split proper name: "${cleanWord(wLast)}" / "${cleanWord(wNext)}"`, prevChunk: prevTxt, nextChunk: nextTxt});
      continue;
    }

    // 4. Common Vietnamese compound word split
    const pair = `${cleanWord(wLast).toLowerCase()} ${cleanWord(wNext).toLowerCase()}`;
    if (VI_COMPOUNDS.has(pair)) {
      issues.push({chunkIndex: ci, wordIndex: b, reason: `split Vietnamese compound word: "${pair}"`, prevChunk: prevTxt, nextChunk: nextTxt});
    }
  }
  return issues;
}
