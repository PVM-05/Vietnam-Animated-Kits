
// ---------- story additions, same locked look (thick FC ink, soft shade, painted detail) ----------
OUTFIT.dress = (g, b, o) => {
  const c = o.top ?? "#8a4f7d"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  // white collar, buttons, belt, skirt pleats
  for (const s of [-1, 1]) { P(g, [[b.cx, b.y0 + 6], [b.cx + s * 40, b.y0 - 6], [b.cx + s * 30, b.y0 + 26]]); fillLine(g, "#f6f1e6", 3); }
  for (const k of [50, 80]) ell(g, b.cx, b.y0 + k, 5, 5, "#f6f1e6", 2.5);
  g.fillStyle = mulc(c, 0.7); g.fillRect(b.x0 - 20, b.y0 + 108, b.w + 40, 14); line(g, [[b.x0 - 20, b.y0 + 108], [b.x1 + 20, b.y0 + 108]], 2.5); line(g, [[b.x0 - 20, b.y0 + 122], [b.x1 + 20, b.y0 + 122]], 2.5);
  for (let i = -2; i <= 2; i++) line(g, [[b.cx + i * 22, b.y0 + 130], [b.cx + i * 30, b.y1 + 10]], 2.2, mulc(c, 0.72));
};
HATS.flatcap = (g, cx, cy, o) => { const c = o.hatCol ?? "#6b5a48"; g.save(); g.translate(cx, cy - 12); g.rotate(-5 * D2R);
  const top = [[-84, -62], ...qc([-84, -62], [-92, -128], [10, -126]), ...qc([10, -126], [104, -120], [96, -62]), ...qc([96, -62], [10, -74], [-84, -62])];
  softShade(g, top, 0, -100, 95, c, mulc(c, 0.7)); clip(g, top, () => { for (let i = -5; i <= 5; i++) line(g, [[i * 18, -130], [i * 20, -60]], 1.6, mulc(c, 0.8)); });
  inkRing(g, top, 9, 0.3, Math.PI * 0.5, FC); ell(g, 6, -124, 8, 5, mulc(c, 0.85), 3.5);
  const vis = [...qc([-66, -66], [10, -78], [86, -66]), ...qc([86, -66], [20, -46], [-66, -66])]; softShade(g, vis, 0, -60, 70, mulc(c, 0.9), mulc(c, 0.62)); inkRing(g, vis, 8, 0.3, Math.PI * 0.5, FC); g.restore(); };
HATS.bowler = (g, cx, cy, o) => { const c = o.hatCol ?? "#2a2428"; g.save(); g.translate(cx, cy - 14); g.rotate(-4 * D2R);
  const dome = [[-74, -70], ...qc([-74, -70], [-80, -170], [0, -168]), ...qc([0, -168], [80, -170], [74, -70])];
  softShade(g, dome, 0, -120, 85, c, mulc(c, 0.6)); clip(g, dome, () => { g.fillStyle = "#4a2a2e"; g.fillRect(-90, -96, 180, 22); line(g, [[-30, -150], [-20, -110]], 6, mulc(c, 1.8)); }); inkRing(g, dome, 9, 0.3, Math.PI * 0.5, FC);
  const br = sup(0, -70, 112, 15, 2, 2); softShade(g, br, 0, -70, 110, mulc(c, 1.1), mulc(c, 0.7)); inkRing(g, br, 8, 0.3, Math.PI * 0.5, FC); g.restore(); };
HATS.gendarme = (g, cx, cy, o) => { const c = "#26304d"; g.save(); g.translate(cx, cy - 10);
  const top = [[-82, -62], [-90, -146], ...qc([-90, -146], [0, -158], [90, -146]), [82, -62]]; softShade(g, top, 0, -110, 95, c, mulc(c, 0.65));
  clip(g, top, () => { g.fillStyle = "#b52a32"; g.fillRect(-100, -150, 200, 16); g.fillStyle = "#e5c158"; g.fillRect(-100, -86, 200, 8); }); inkRing(g, top, 9, 0.3, Math.PI * 0.5, FC);
  ell(g, 0, -114, 11, 13, "#e5c158", 4);
  const vis = [...qc([-70, -64], [0, -72], [70, -64]), ...qc([70, -64], [0, -40], [-70, -64])]; softShade(g, vis, 0, -58, 70, "#141826", "#0b0d16"); inkRing(g, vis, 8, 0.3, Math.PI * 0.5, FC); g.restore(); };
OUTFIT.uniform = (g, b, o) => { OUTFIT.suit(g, b, { ...o, top: "#26304d", tie: "#141826", trim: "#e5c158" }); for (const k of [120, 150, 180]) ell(g, b.cx, b.y0 + k, 5, 5, "#e5c158", 2.5); P(g, [[b.cx + 30, b.y0 + 40], [b.cx + 52, b.y0 + 40], [b.cx + 52, b.y0 + 62], [b.cx + 41, b.y0 + 70], [b.cx + 30, b.y0 + 62]]); fillLine(g, "#e5c158", 2.5); };
OUTFIT.apron = (g, b, o) => { OUTFIT.tee(g, b, o); P(g, [[b.cx - 46, b.y0 + 40], [b.cx + 46, b.y0 + 40], [b.cx + 56, b.y1 + 20], [b.cx - 56, b.y1 + 20]]); fillLine(g, "#f1ece0", 3); line(g, [[b.cx - 46, b.y0 + 40], [b.cx - 40, b.y0 - 10]], 3); line(g, [[b.cx + 46, b.y0 + 40], [b.cx + 40, b.y0 - 10]], 3); P(g, [[b.cx - 22, b.y0 + 110], [b.cx + 22, b.y0 + 110], [b.cx + 22, b.y0 + 140], [b.cx - 22, b.y0 + 140]]); fillLine(g, "#e6dfd0", 2.5); };
PROPS.envelope = (g, x, y) => { P(g, [[x - 34, y - 22], [x + 34, y - 22], [x + 34, y + 22], [x - 34, y + 22]]); fillLine(g, "#efe3c4", 4, FC); line(g, [[x - 34, y - 22], [x, y + 4], [x + 34, y - 22]], 3.5, FC); ell(g, x, y + 4, 7, 7, "#b52a32", 2.5); P(g, [[x - 20, y - 30], [x + 18, y - 30], [x + 18, y - 22], [x - 20, y - 22]]); fillLine(g, "#7fae5a", 2.5, FC); };
PROPS.bill = (g, x, y) => { P(g, [[x - 26, y - 30], [x + 26, y - 30], [x + 30, y + 190], [x - 22, y + 196]]); fillLine(g, "#fbf6e8", 4, FC); for (let i = 0; i < 12; i++) line(g, [[x - 16, y - 14 + i * 16], [x + 16 + (i % 3) * 3, y - 14 + i * 16]], 3, "#8a8a9a"); g.fillStyle = "#c0392b"; g.font = "bold 30px sans-serif"; g.fillText("$$$", x - 22, y + 184); ell(g, x, y - 32, 30, 8, "#e8dfc8", 3.5); };
PROPS.cash = (g, x, y) => { for (let i = 0; i < 3; i++) { P(g, [[x - 34, y - 14 + i * 7], [x + 34, y - 18 + i * 7], [x + 36, y + 10 + i * 7], [x - 32, y + 14 + i * 7]]); fillLine(g, "#8fbf6a", 3.5, FC); } ell(g, x, y + 4, 9, 9, "#5f8a3c", 2.5); };
PROPS.cigar = (g, x, y) => { line(g, [[x, y], [x + 34, y + 6]], 11, FC); line(g, [[x, y], [x + 34, y + 6]], 6.5, "#7a4a2a"); ell(g, x + 36, y + 6, 5, 5, "#ff8a3d", 0); };

// ---------- Vietnamese market costume, hat & prop pack (locked Ricks Clips ink & shading) ----------
HATS.nonla = (g, cx, cy, o) => {
  const c = o.hatCol ?? "#e8cf86";
  g.save(); g.translate(cx, cy - 26); g.rotate(-4 * D2R);
  const cone = [[-132, -38], [0, -162], [132, -38], ...qc([132, -38], [0, -18], [-132, -38])];
  softShade(g, cone, 0, -96, 130, c, mulc(c, 0.72));
  clip(g, cone, () => {
    for (let i = -5; i <= 5; i++) line(g, [[0, -162], [i * 26, -24]], 2.2, mulc(c, 0.62));
    for (let y = -132; y <= -48; y += 22) line(g, qc([-120, y], [0, y + 10], [120, y]), 2, mulc(c, 0.68));
  });
  inkRing(g, cone, 9, 0.35, Math.PI * 0.5, FC);
  line(g, qc([-58, -32], [-66, 20], [-42, 66]), 4, "#d95b7a");
  line(g, qc([58, -32], [66, 20], [42, 66]), 4, "#d95b7a");
  g.restore();
};

HATS.taibeo = (g, cx, cy, o) => {
  const c = o.hatCol ?? "#4f683c";
  g.save(); g.translate(cx, cy - 22); g.rotate(-6 * D2R);
  const dome = [[-72, -52], ...qc([-72, -52], [-64, -124], [0, -126]), ...qc([0, -126], [64, -124], [72, -52])];
  softShade(g, dome, 0, -90, 76, c, mulc(c, 0.7));
  clip(g, dome, () => { g.fillStyle = mulc(c, 0.65); g.fillRect(-80, -76, 160, 14); });
  inkRing(g, dome, 9, 0.3, Math.PI * 0.5, FC);
  const brim = [...qc([-116, -40], [0, -74], [116, -40]), ...qc([116, -40], [0, -22], [-116, -40])];
  softShade(g, brim, 0, -48, 110, mulc(c, 1.08), mulc(c, 0.72));
  inkRing(g, brim, 8, 0.3, Math.PI * 0.5, FC);
  g.restore();
};

HATS.caverhelm = (g, cx, cy, o) => {
  const c = o.hatCol ?? "#f2a92c";
  g.save(); g.translate(cx, cy - 24); g.rotate(-2 * D2R);
  const dome = [[-86, -46], ...qc([-86, -46], [-86, -138], [0, -142]), ...qc([0, -142], [86, -138], [86, -46]), ...qc([86, -46], [0, -60], [-86, -46])];
  softShade(g, dome, -10, -100, 92, c, mulc(c, 0.7));
  clip(g, dome, () => { g.fillStyle = "#2b303a"; g.fillRect(-94, -74, 188, 16); });
  inkRing(g, dome, 9, 0.3, Math.PI * 0.5, FC);
  P(g, [[-26, -86], [26, -86], [26, -54], [-26, -54]]);
  fillLine(g, "#343a40", 5, FC);
  ell(g, 0, -70, 16, 12, "#fff7b8", 4);
  ell(g, 0, -70, 8, 6, "#ffffff", 0);
  g.restore();
};

OUTFIT.baba = (g, b, o) => {
  const c = o.top ?? "#2f7a78";
  g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  line(g, [[b.cx, b.y0], [b.cx, b.y1 + 10]], 4, mulc(c, 0.6));
  for (const k of [42, 74, 106, 138]) ell(g, b.cx + 4, b.y0 + k, 4.5, 4.5, "#f4ead6", 2.5);
  for (const s of [-1, 1]) {
    P(g, [[b.cx + s * 18, b.y0 + 132], [b.cx + s * 56, b.y0 + 132], [b.cx + s * 56, b.y0 + 168], [b.cx + s * 18, b.y0 + 168]]);
    fillLine(g, mulc(c, 0.88), 3, mulc(c, 0.55));
  }
};

OUTFIT.aodai = (g, b, o) => {
  const c = o.top ?? "#f4f1ea", sash = o.accent ?? "#c9382b";
  g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  // high mandarin collar + diagonal closure line
  g.fillStyle = mulc(c, 0.92); g.fillRect(b.cx - 26, b.y0 - 8, 52, 22);
  line(g, [[b.cx - 26, b.y0 + 14], [b.cx + 26, b.y0 + 14]], 3.5, FC);
  line(g, qc([b.cx + 22, b.y0 + 14], [b.cx + 46, b.y0 + 42], [b.cx + 48, b.y0 + 96]), 3, mulc(c, 0.65));
  // subtle decorative waist motif / slit
  g.fillStyle = sash; g.fillRect(b.x0 - 20, b.y0 + 114, b.w + 40, 10);
  line(g, [[b.cx, b.y0 + 134], [b.cx, b.y1 + 20]], 3.5, mulc(c, 0.62));
};

OUTFIT.jungle = (g, b, o) => {
  const c = o.top ?? "#7c6648";
  g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  for (const s of [-1, 1]) {
    P(g, [[b.cx, b.y0 + 14], [b.cx + s * 36, b.y0 - 6], [b.cx + s * 28, b.y0 + 30]]);
    fillLine(g, mulc(c, 0.85), 3.5, FC);
    P(g, [[b.cx + s * 14, b.y0 + 52], [b.cx + s * 48, b.y0 + 52], [b.cx + s * 48, b.y0 + 88], [b.cx + s * 14, b.y0 + 88]]);
    fillLine(g, mulc(c, 0.9), 3, FC);
  }
  line(g, [[b.cx, b.y0 + 16], [b.cx, b.y1 + 10]], 3.5, mulc(c, 0.6));
  g.fillStyle = "#3c2a1e"; g.fillRect(b.x0 - 20, b.y0 + 136, b.w + 40, 18);
  P(g, [[b.cx - 12, b.y0 + 134], [b.cx + 12, b.y0 + 134], [b.cx + 12, b.y0 + 156], [b.cx - 12, b.y0 + 156]]);
  fillLine(g, "#d4a64a", 3, FC);
};

OUTFIT.explorer = (g, b, o) => {
  const c = o.top ?? "#2b6aa3", acc = o.accent ?? "#f09c2b";
  g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  g.fillStyle = acc; g.fillRect(b.x0 - 20, b.y0 + 78, b.w + 40, 18);
  line(g, [[b.cx, b.y0], [b.cx, b.y1 + 10]], 4, FC);
  for (const s of [-1, 1]) line(g, [[b.cx + s * 32, b.y0 - 8], [b.cx + s * 28, b.y1 + 8]], 10, "#2b2f38");
  g.fillStyle = "#2b2f38"; g.fillRect(b.x0 - 20, b.y0 + 130, b.w + 40, 20);
  ell(g, b.cx, b.y0 + 140, 12, 10, "#e5c158", 3);
};

PROPS.torch = (g, x, y) => {
  g.save(); g.translate(x, y); g.rotate(-18 * D2R);
  P(g, [[28, -10], [140, -56], [140, 44], [28, 10]]);
  g.fillStyle = "rgba(255, 244, 170, 0.35)"; g.fill();
  P(g, [[-18, -9], [22, -9], [28, -15], [28, 15], [22, 9], [-18, 9]]);
  fillLine(g, "#3e4652", 4.5, FC);
  ell(g, 28, 0, 5, 13, "#fff6a8", 3);
  g.restore();
};

PROPS.map = (g, x, y) => {
  g.save(); g.translate(x, y);
  P(g, [[-44, -30], [-14, -36], [16, -28], [46, -34], [46, 30], [16, 36], [-14, 28], [-44, 34]]);
  fillLine(g, "#f2e5c4", 4.5, FC);
  line(g, [[-14, -36], [-14, 28]], 2.5, "#b8a27a");
  line(g, [[16, -28], [16, 36]], 2.5, "#b8a27a");
  line(g, qc([-30, 14], [0, -10], [26, 6]), 3.5, "#2f6f73");
  line(g, [[18, -12], [34, 4]], 4.5, "#c9382b");
  line(g, [[34, -12], [18, 4]], 4.5, "#c9382b");
  g.restore();
};

PROPS.camera = (g, x, y) => {
  g.save(); g.translate(x, y);
  P(g, [[-26, -18], [26, -18], [26, 18], [-26, 18]]);
  fillLine(g, "#2e323c", 4.5, FC);
  ell(g, 0, 2, 12, 12, "#6ec6e6", 4);
  P(g, [[-10, -26], [10, -26], [10, -18], [-10, -18]]);
  fillLine(g, "#d8dee6", 3.5, FC);
  g.restore();
};
