function mk(w, h, fn) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  fn(c.getContext('2d'), w, h); return c;
}
export const TEXTURES = {
  sign_vn_night: () => mk(1024, 320, (g, w, h) => {
    g.fillStyle = '#1b264f'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#ffd43b'; g.lineWidth = 18; g.strokeRect(14, 14, w - 28, h - 28);
    g.fillStyle = '#ffd43b'; g.font = '900 116px "Be Vietnam Pro", Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('CÀ PHÊ ĐÊM', w / 2, h * 0.44);
    g.fillStyle = '#ff922b'; g.font = '900 54px "Be Vietnam Pro", Arial Black, sans-serif';
    g.fillText('PHỐ CỔ · 1999', w / 2, h * 0.80);
  }),
  coin: () => mk(256, 256, (g, w, h) => {
    g.fillStyle = '#f2b705'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#9a6800'; g.lineWidth = 16; g.beginPath(); g.arc(128, 128, 108, 0, Math.PI * 2); g.stroke();
    g.fillStyle = '#7a4f00'; g.font = '900 130px Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('$', 128, 136);
  }),
};
