// Canvas2D in-world textures for s03_pudding_guy (1999 California — 100% English period signs, zero VN text!)
function mk(w, h, fn) {
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  fn(c.getContext('2d'), w, h);
  return c;
}

export const TEXTURES = {
  sign_sale: () => mk(1024, 384, (g, w, h) => {
    g.fillStyle = '#ffe548'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#d63b2f'; g.lineWidth = 22; g.strokeRect(18, 18, w - 36, h - 36);
    g.fillStyle = '#c92a2a'; g.font = '900 150px Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('25¢ SALE!', w / 2, h * 0.42);
    g.fillStyle = '#241726'; g.font = '900 62px Arial Black, sans-serif';
    g.fillText('CHOCOLATE PUDDING', w / 2, h * 0.78);
  }),
  sign_cal: () => mk(512, 560, (g, w, h) => {
    g.fillStyle = '#faf6ee'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#d63b2f'; g.fillRect(0, 0, w, 150);
    g.fillStyle = '#ffffff'; g.font = '900 76px Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('MAY 1999', w / 2, 78);
    g.fillStyle = '#241726'; g.font = '900 230px Arial Black, sans-serif';
    g.fillText('31', w / 2, 330);
    g.fillStyle = '#c92a2a'; g.font = '900 44px Arial Black, sans-serif';
    g.fillText('DEADLINE!', w / 2, 495);
    g.strokeStyle = '#241726'; g.lineWidth = 14; g.strokeRect(8, 8, w - 16, h - 16);
  }),
  sign_foodbank: () => mk(1024, 240, (g, w, h) => {
    g.fillStyle = '#f8f3e8'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#c92a2a'; g.lineWidth = 16; g.strokeRect(12, 12, w - 24, h - 24);
    g.fillStyle = '#c92a2a'; g.font = '900 116px Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('FOOD BANK', w / 2, h * 0.52);
  }),
  sign_miles: () => mk(1024, 280, (g, w, h) => {
    g.fillStyle = '#1b3b72'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#ffd43b'; g.lineWidth = 18; g.strokeRect(14, 14, w - 28, h - 28);
    g.fillStyle = '#ffd43b'; g.font = '900 124px Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('1.25M MILES', w / 2, h * 0.44);
    g.fillStyle = '#ffffff'; g.font = '900 50px Arial Black, sans-serif';
    g.fillText('FREE FLIGHTS FOR LIFE', w / 2, h * 0.80);
  }),
  coin: () => mk(256, 256, (g, w, h) => {
    g.fillStyle = '#f2b705'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#9a6800'; g.lineWidth = 16; g.beginPath(); g.arc(128, 128, 108, 0, Math.PI * 2); g.stroke();
    g.fillStyle = '#7a4f00'; g.font = '900 130px Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('$', 128, 136);
  }),
  bill: () => mk(512, 240, (g, w, h) => {
    g.fillStyle = '#e8f5ff'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#2b6cb0'; g.fillRect(0, 0, w, 62);
    g.strokeStyle = '#1b3b72'; g.lineWidth = 12; g.strokeRect(6, 6, w - 12, h - 12);
    g.fillStyle = '#ffffff'; g.font = '900 34px Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('BOARDING PASS', w / 2, 32);
    g.fillStyle = '#1b3b72'; g.font = '900 62px Arial Black, sans-serif';
    g.fillText('FIRST CLASS', w / 2, 155);
  }),
};
