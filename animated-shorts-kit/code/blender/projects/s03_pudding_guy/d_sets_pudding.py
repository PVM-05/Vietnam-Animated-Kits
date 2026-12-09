# Blender stage, part 4 (s03_pudding_guy): 4 richly detailed 3D sets for "The Pudding Guy" (California 1999)
# Sets: 'supermarket' (X=0), 'livingroom' (X=60), 'foodbank' (X=120), 'sky_finale' (X=-60)
SETS = {}
SET_X = {}
SET_LOOK = {}

def _pudding_cup(parent, loc, scale=1.0, share_prefix='pud'):
    """Recognizable 3D chocolate pudding cup: tapered brown cup, red label band, shiny silver foil lid."""
    g = grp('pudding', loc, parent=parent)
    g.scale = (scale, scale, scale)
    obj('cup', g_cyl(0.085, 0.068, 0.11, 10), mat_toon('#6b3e26', 0.55), (0, 0.055, 0), parent=g, ink=0.005, share=share_prefix+'_c')
    obj('band', g_cyl(0.082, 0.075, 0.042, 10), mat_toon('#d63b2f', 0.5), (0, 0.06, 0), parent=g, ink=0, share=share_prefix+'_b')
    obj('lid', g_cyl(0.092, 0.092, 0.012, 10), mat_metal('#dce4ec', 0.25, 0.8), (0, 0.115, 0), parent=g, ink=0.004, share=share_prefix+'_l')
    return g

def _pudding_tower(parent, x, z, cols=3, rows=4, cup_scale=1.55):
    """Stacked pyramid of 3D pudding cups (each layer slightly offset with seeded variety)."""
    tg = grp('pud_tower', (x, 0, z), parent=parent)
    step = 0.19 * cup_scale
    h_step = 0.122 * cup_scale
    for r in range(rows):
        n = max(1, cols - (r // 2))
        for c in range(n):
            px = (c - (n - 1) * 0.5) * step + ((r * 7 + c * 3) % 3 - 1) * 0.012
            pz = ((r + c) % 2 - 0.5) * 0.04
            _pudding_cup(tg, (px, r * h_step, pz), scale=cup_scale)
    return tg

def _cart(parent, loc, ry=0.0):
    """3D metal supermarket shopping cart overflowing with a pyramid of pudding cups."""
    cg = grp('cart', loc, (0, ry, 0), parent=parent)
    met = mat_metal('#c8d4de', 0.25, 0.85)
    red = mat_toon('#d63b2f')
    # Basket frame + slatted bars
    obj('base', g_rbox(0.82, 0.06, 1.15, 0.02, 2), met, (0, 0.36, 0), parent=cg, ink=0.008)
    obj('b_back', g_box(0.82, 0.56, 0.05), met, (0, 0.66, -0.56), parent=cg, ink=0.006)
    obj('b_front', g_box(0.76, 0.48, 0.05), met, (0, 0.62, 0.56), parent=cg, ink=0.006)
    for sx in (-0.4, 0.4):
        obj('b_side', g_box(0.04, 0.52, 1.12), met, (sx, 0.64, 0), parent=cg, ink=0.006)
        obj('leg', g_cyl(0.022, 0.022, 0.36, 6), met, (sx * 0.88, 0.18, -0.45), parent=cg, ink=0.004)
        obj('legf', g_cyl(0.022, 0.022, 0.36, 6), met, (sx * 0.85, 0.18, 0.45), parent=cg, ink=0.004)
        for wz in (-0.45, 0.45):
            obj('whl', g_cyl(0.07, 0.07, 0.04, 10), mat_toon('#242228'), (sx * 0.86, 0.07, wz), (0, 0, P2), parent=cg, ink=0.004)
    obj('handle', g_cyl(0.028, 0.028, 0.86, 8), red, (0, 0.98, -0.62), (0, 0, P2), parent=cg, ink=0.006)
    # Overflowing pyramid of pudding cups inside the cart
    for layer, cnt in [(0, 4), (1, 3), (2, 2), (3, 1)]:
        for i in range(cnt):
            for j in range(2 if layer < 2 else 1):
                _pudding_cup(cg, ((i - (cnt - 1) * 0.5) * 0.19, 0.42 + layer * 0.19, (j - 0.5) * 0.28 if layer < 2 else 0.0), scale=1.45)
    return cg

# ==================== SET 1: SUPERMARKET (X = 0) ====================
SET_X['supermarket'] = 0
SM = grp('set_supermarket', (0, 0, 0))
SETS['supermarket'] = SM
SET_LOOK['supermarket'] = 'indoor'

# Bright tiled floor + clean pastel supermarket walls
obj('fl', g_plane(22, 18), mat_brick('#ebe4d4', '#ded5c2', '#b8ae9c', scale=2.2), (0, 0, 0), (-P2, 0, 0), SM, ink=0)
obj('wb', g_plane(22, 4.4), mat_toon('#d6ebe6', 0.72), (0, 2.2, -5.5), (0, 0, 0), SM, ink=0)
obj('stripe_b', g_box(22, 0.42, 0.08), mat_toon('#e85d44'), (0, 3.65, -5.45), parent=SM, ink=0.006)
obj('stripe_y', g_box(22, 0.18, 0.08), mat_toon('#f4c430'), (0, 3.32, -5.45), parent=SM, ink=0.005)
obj('wl', g_plane(18, 4.4), mat_toon('#e3efe8', 0.72), (-9.5, 2.2, 0), (0, P2, 0), SM, ink=0)
obj('wr', g_plane(18, 4.4), mat_toon('#e3efe8', 0.72), (9.5, 2.2, 0), (0, -P2, 0), SM, ink=0)
obj('NOCEIL', g_plane(22, 18), mat_toon('#f2efe8'), (0, 4.4, 0), (P2, 0, 0), SM, ink=0)

# Back & side supermarket shelves packed with multi-colored grocery boxes (5+ hue families)
BOX_COLS = ['#e04f3e', '#2c82c9', '#f2b705', '#34a853', '#9b59b6', '#f27830', '#2f9e95']
for sx_idx, sx in enumerate([-6.2, -3.2, -0.2, 2.8, 5.8]):
    sh = grp(f'aisle_{sx_idx}', (sx, 0, -4.85), parent=SM)
    obj('back', g_box(2.7, 2.75, 0.12), mat_toon('#f5f2eb'), (0, 1.38, -0.28), parent=sh, ink=0.01)
    for row in range(4):
        ry_ = 0.35 + row * 0.62
        obj('plk', g_box(2.7, 0.06, 0.56), mat_toon('#465866'), (0, ry_, 0), parent=sh, ink=0.005)
        for bi in range(7):
            bh = 0.28 + ((sx_idx * 3 + row * 5 + bi * 7) % 4) * 0.05
            bw = 0.28
            col = BOX_COLS[(sx_idx + row * 2 + bi) % len(BOX_COLS)]
            obj('item', g_rbox(bw, bh, 0.24, 0.02, 1), mat_toon(col), (-1.08 + bi * 0.36, ry_ + 0.03 + bh * 0.5, 0.08), parent=sh, ink=0.005)

# Checkout counter + glowing cash register
CHK = grp('checkout', (2.3, 0, -1.6), parent=SM)
obj('belt_base', g_rbox(2.5, 0.92, 0.95, 0.04, 2), mat_toon('#2f7a78'), (0, 0.46, 0), parent=CHK, ink=0.012)
obj('belt_top', g_box(1.9, 0.04, 0.72), mat_toon('#343a40'), (-0.2, 0.94, 0), parent=CHK, ink=0.005)
obj('reg_body', g_rbox(0.46, 0.36, 0.42, 0.03, 2), mat_toon('#e8e4dc'), (0.72, 1.1, 0.1), parent=CHK, ink=0.008)
obj('reg_scr', g_box(0.32, 0.18, 0.04), mat_emit('#6bff9c', 2.4), (0.72, 1.36, 0.22), parent=CHK, ink=0.004)
# Pudding cups lined up on the checkout belt
for pi in range(5):
    _pudding_cup(CHK, (-0.95 + pi * 0.28, 0.96, 0.05), scale=1.3)

# Hero 3D sign: "25¢ SALE!" hanging cleanly on steel rods from ceiling
SIGN_SALE = grp('sign_sale', (-0.3, 3.05, -2.2), parent=SM)
obj('s_frame', g_rbox(2.5, 1.05, 0.12, 0.03, 2), mat_toon('#d63b2f'), (0, 0, 0), parent=SIGN_SALE, ink=0.012)
obj('s_face', g_plane(2.3, 0.86), mat_tex('sign_sale', unlit=True), (0, 0, 0.07), parent=SIGN_SALE, ink=0)
for rx in (-0.9, 0.9):
    obj('rod', g_cyl(0.02, 0.02, 1.35, 6), mat_metal('#7a848e'), (rx, 1.15, 0), parent=SIGN_SALE, ink=0.004)

# Hanging fluorescent supermarket lamps
for lx in (-4.5, 0.0, 4.5):
    obj('l_rod', g_cyl(0.02, 0.02, 0.7, 6), mat_metal('#88929c'), (lx, 4.05, -1.5), parent=SM, ink=0.004)
    obj('l_bar', g_rbox(1.8, 0.12, 0.28, 0.02, 2), mat_emit('#fff8e6', 2.2), (lx, 3.68, -1.5), parent=SM, ink=0.006)
lamp(SM, 0.0, 3.2, 0.5, energy=115, col=(1.0, 0.96, 0.88))
lamp(SM, -3.5, 3.0, -2.0, energy=75, col=(1.0, 0.95, 0.88))
lamp(SM, 3.5, 3.0, -2.0, energy=75, col=(1.0, 0.95, 0.88))

# Hero animated shopping cart + foreground pudding towers for parallax!
CART_HERO = _cart(SM, (-1.8, 0, -0.75), ry=P2 * 0.85)
_cart(SM, (-3.6, 0, -2.6), ry=P2 * 0.45)
_pudding_tower(SM, -2.6, 2.2, cols=3, rows=5, cup_scale=1.7)  # foreground left parallax
_pudding_tower(SM, 2.9, 2.1, cols=3, rows=4, cup_scale=1.65)  # foreground right parallax

# ==================== SET 2: LIVING ROOM (X = 60) ====================
SET_X['livingroom'] = 60
LR = grp('set_livingroom', (60, 0, 0))
SETS['livingroom'] = LR
SET_LOOK['livingroom'] = 'indoor'

room(LR, 10, 8.5, 3.6, mat_brick('#e6c9a2', '#dbb98c', '#f2e6d4', scale=3.2), mat_planks('#d8b886', '#caa470', '#5a3e28', scale=3.5))
# Window on back wall showing bright California sky + palm frond
obj('win_sky', g_plane(2.4, 1.5), mat_emit('#8cd0ff', 1.45), (-2.2, 2.05, -4.22), parent=LR, ink=0)
obj('win_fr', g_box(2.56, 0.12, 0.12), mat_toon('#f7f3ea'), (-2.2, 2.82, -4.18), parent=LR, ink=0.006)
obj('win_fb', g_box(2.56, 0.12, 0.12), mat_toon('#f7f3ea'), (-2.2, 1.28, -4.18), parent=LR, ink=0.006)
obj('win_m1', g_box(0.08, 1.54, 0.10), mat_toon('#f7f3ea'), (-2.2, 2.05, -4.18), parent=LR, ink=0.005)
obj('win_m2', g_box(2.48, 0.08, 0.10), mat_toon('#f7f3ea'), (-2.2, 2.05, -4.18), parent=LR, ink=0.005)

# Wall Calendar "MAY 31" (animated jiggle during deadline beat)
CAL_SIGN = grp('cal_sign', (2.0, 2.15, -4.15), parent=LR)
obj('cal_b', g_rbox(1.35, 1.45, 0.08, 0.02, 2), mat_toon('#f8f4ec'), (0, 0, 0), parent=CAL_SIGN, ink=0.01)
obj('cal_f', g_plane(1.22, 1.32), mat_tex('sign_cal', unlit=True), (0, 0, 0.05), parent=CAL_SIGN, ink=0)

# Cozy sofa + study desk with calculator & glowing lamp
obj('sofa_b', g_rbox(2.6, 0.55, 1.0, 0.08, 2), mat_toon('#2f7a78'), (-2.8, 0.28, -2.9), parent=LR, ink=0.012)
obj('sofa_k', g_rbox(2.6, 0.72, 0.26, 0.08, 2), mat_toon('#256361'), (-2.8, 0.78, -3.28), parent=LR, ink=0.012)
desk(LR, 0.3, -1.8, col='#8a5a34', w=1.6, d=0.82)
obj('dlamp_b', g_cyl(0.08, 0.11, 0.04, 10), mat_metal('#b8c4d0'), (0.9, 0.75, -1.8), parent=LR, ink=0.004)
obj('dlamp_s', g_cyl(0.02, 0.02, 0.35, 8), mat_metal('#b8c4d0'), (0.9, 0.94, -1.8), parent=LR, ink=0.004)
obj('dlamp_h', g_cone(0.20, 0.22, 12), mat_emit('#ffe8a6', 2.4), (0.9, 1.15, -1.8), parent=LR, ink=0.005)
obj('calc', g_rbox(0.28, 0.05, 0.36, 0.01, 1), mat_toon('#343a40'), (-0.15, 0.77, -1.7), parent=LR, ink=0.005)
obj('calc_s', g_box(0.20, 0.02, 0.09), mat_emit('#78ff9b', 1.8), (-0.15, 0.80, -1.8), parent=LR, ink=0)

# Room BURIED in towering stacks of pudding cups (left, right, back, and foreground parallax!)
_pudding_tower(LR, -1.5, -2.0, cols=4, rows=7, cup_scale=1.65)
_pudding_tower(LR, 2.2, -2.2, cols=4, rows=8, cup_scale=1.7)
_pudding_tower(LR, 0.2, -3.4, cols=5, rows=8, cup_scale=1.65)
_pudding_tower(LR, -3.4, -0.5, cols=3, rows=6, cup_scale=1.6)
_pudding_tower(LR, 3.2, -0.3, cols=3, rows=6, cup_scale=1.6)
_pudding_tower(LR, -2.0, 2.3, cols=3, rows=5, cup_scale=1.8)  # foreground left parallax
_pudding_tower(LR, 2.1, 2.2, cols=3, rows=4, cup_scale=1.8)   # foreground right parallax
lamp(LR, 0.0, 3.1, -0.5, energy=110, col=(1.0, 0.92, 0.78))
lamp(LR, -3.0, 2.6, -2.2, energy=60, col=(1.0, 0.88, 0.72))

# ==================== SET 3: FOOD BANK (X = 120, GOLDEN SUNSET) ====================
SET_X['foodbank'] = 120
FB = grp('set_foodbank', (120, 0, 0))
SETS['foodbank'] = FB
SET_LOOK['foodbank'] = 'golden'

obj('fb_road', g_plane(56, 36), mat_toon('#9c8e7c', 0.86), (0, 0, 0), (-P2, 0, 0), FB, ink=0)
obj('fb_curb', g_box(42, 0.16, 4.2), mat_toon('#d6cab4'), (0, 0.08, -3.4), parent=FB, ink=0.008)

# Food Bank brick building with real architecture (6-10 parts: brick, roof, awning, mullions, door, porch lamp, sign)
FBH = grp('fb_house', (0, 0, -7.2), parent=FB)
obj('fb_wall', g_rbox(11.5, 4.8, 4.6, 0.06, 2), mat_brick('#c96448', '#b8563c', '#ebd9c5', scale=4.2), (0, 2.4, 0), parent=FBH, ink=0.016)
obj('fb_trim', g_box(11.8, 0.38, 4.9), mat_toon('#f2e6d0'), (0, 4.95, 0), parent=FBH, ink=0.012)
obj('fb_awn', g_rbox(6.4, 0.16, 1.5, 0.03, 2), mat_toon('#d63b2f'), (0, 3.05, 2.85), (0.32, 0, 0), parent=FBH, ink=0.012)
obj('fb_door', g_rbox(1.5, 2.4, 0.14, 0.03, 2), mat_toon('#5a3420'), (0, 1.2, 2.32), parent=FBH, ink=0.008)
for wx in (-3.6, 3.6):
    obj('fb_w', g_box(1.7, 1.4, 0.12), mat_emit('#ffe59e', 1.4), (wx, 2.2, 2.32), parent=FBH, ink=0.008)
    obj('fb_m1', g_box(0.08, 1.42, 0.15), mat_toon('#f5efe6'), (wx, 2.2, 2.35), parent=FBH, ink=0.004)
    obj('fb_m2', g_box(1.72, 0.08, 0.15), mat_toon('#f5efe6'), (wx, 2.2, 2.35), parent=FBH, ink=0.004)
obj('fb_sign_b', g_rbox(4.8, 1.15, 0.14, 0.03, 2), mat_toon('#f5efe6'), (0, 4.15, 2.42), parent=FBH, ink=0.012)
obj('fb_sign_f', g_plane(4.55, 0.96), mat_tex('sign_foodbank', unlit=True), (0, 4.15, 2.51), parent=FBH, ink=0)
obj('fb_lamp', g_sphere(0.22, 12, 8), mat_emit('#ffd275', 3.0), (0, 2.72, 2.65), parent=FBH, ink=0.005)

# Neighboring California buildings & trees extending past both frame edges
for nx, nc in [(-10.5, '#e8cda4'), (10.5, '#c4dcd6'), (-18.0, '#d8b48a'), (18.0, '#e6c2a8')]:
    obj('nb', g_rbox(6.4, 4.4, 4.2, 0.05, 2), mat_toon(nc), (nx, 2.2, -7.8), parent=FB, ink=0.016)
for tx in (-7.2, 7.2, -13.5, 13.5):
    tr = grp('tree', (tx, 0, -5.2), parent=FB)
    obj('trk', g_cyl(0.16, 0.22, 2.2, 8), mat_toon('#6b4426'), (0, 1.1, 0), parent=tr, ink=0.008)
    obj('crn', g_sphere(1.35, 14, 10), mat_toon('#4d9a48'), (0, 2.9, 0), parent=tr, ink=0.014, smooth=True)
vn_karst_skyline(FB, z=-38, count=13)

# Donation tables + brown cardboard boxes + parked delivery car
for tx in (-2.0, 2.0):
    desk(FB, tx, -2.0, col='#c9a675', w=2.2, d=0.9, h=0.82)
    for bx in (-0.65, 0.0, 0.65):
        obj('crate', g_rbox(0.52, 0.42, 0.46, 0.02, 2), mat_toon('#c48a4e'), (tx + bx, 1.05, -2.0), parent=FB, ink=0.007)
        _pudding_cup(FB, (tx + bx, 1.27, -1.95), scale=1.2)
FB_CAR, _ = make_car(FB, body='#e07a32', roof='#f6efe0', loc=(-6.2, 0, -0.2), ry=P2 * 0.8)

# Animated floating barcode slips peeled by volunteers!
BARCODES = []
for i in range(14):
    bc = obj('barcode', g_plane(0.24, 0.14), mat_toon('#f8f8f5'), ((i % 7 - 3) * 0.75, 1.3 + (i % 3) * 0.4, -1.8), parent=FB, ink=0.003)
    BARCODES.append(bc)

# ==================== SET 4: SKY FINALE (X = -60, BRIGHT BLUE DAY + 3D JET!) ====================
SET_X['sky_finale'] = -60
SF = grp('set_sky_finale', (-60, 0, 0))
SETS['sky_finale'] = SF
SET_LOOK['sky_finale'] = 'day'

# Giant golden-lit mountain of pudding cups emerging from a sea of 3D clouds!
obj('cloud_floor', g_plane(70, 50), mat_toon('#eef6ff', 0.9), (0, -0.4, 0), (-P2, 0, 0), SF, ink=0)
FIN_CLOUDS = []
for i in range(10):
    cx_ = -14 + (i % 5) * 7.0
    cz_ = -16 - (i // 5) * 8
    cy_ = 0.6 + (i % 3) * 1.4
    cl = grp(f'fcloud_{i}', (cx_, cy_, cz_), parent=SF)
    FIN_CLOUDS.append(cl)
    for k in range(3):
        obj('cp', g_sphere(1.7 - k * 0.28, 12, 8), mat_toon('#ffffff', 0.9), (k * 1.4 - 1.4, 0.25 * (k % 2), 0), parent=cl, ink=0.01, smooth=True)

# Giant terraced pyramid of pudding cups as the hero stage
obj('pud_mtn1', g_cyl(3.2, 5.2, 1.2, 12), mat_toon('#784528'), (0, 0.4, -2.5), parent=SF, ink=0.018)
obj('pud_mtn2', g_cyl(2.2, 3.2, 0.9, 12), mat_toon('#d63b2f'), (0, 1.25, -2.5), parent=SF, ink=0.016)
obj('pud_mtn3', g_cyl(1.8, 2.2, 0.35, 12), mat_metal('#dce4ec', 0.25, 0.8), (0, 1.82, -2.5), parent=SF, ink=0.012)
for ring_i in range(8):
    ang = ring_i * (2 * math.pi / 8)
    _pudding_cup(SF, (math.cos(ang) * 2.5, 1.0, -2.5 + math.sin(ang) * 2.5), scale=2.2)

# Giant 3D "1.25M MILES" Golden Billboard
MILES_SIGN = grp('miles_sign', (0, 6.0, -7.2), parent=SF)
obj('ms_frame', g_rbox(5.6, 1.7, 0.24, 0.05, 2), mat_toon('#f2b705'), (0, 0, 0), parent=MILES_SIGN, ink=0.016)
obj('ms_face', g_plane(5.2, 1.4), mat_tex('sign_miles', unlit=True), (0, 0, 0.14), parent=MILES_SIGN, ink=0)

# Hero 3D Stylized Jet Airplane (analogy + spectacle!)
JET = grp('hero_jet', (-5.0, 3.4, -4.2), (0, 0.3, 0.15), parent=SF)
obj('fuselage', g_cyl(0.45, 0.52, 4.2, 16), mat_toon('#f8f9fa', 0.35), (0, 0, 0), (0, 0, P2), parent=JET, ink=0.014, smooth=True)
obj('nose', g_cone(0.45, 1.15, 16), mat_toon('#f2b705', 0.3), (2.65, 0, 0), (0, 0, -P2), parent=JET, ink=0.012, smooth=True)
obj('cockpit', g_sphere(0.42, 14, 10), mat_emit('#6fd4ff', 1.6), (1.7, 0.24, 0), parent=JET, ink=0.008, smooth=True)
obj('wingL', g_rbox(1.3, 0.10, 3.2, 0.03, 2), mat_toon('#e85d44'), (0.2, -0.05, 1.75), (0, -0.25, 0), parent=JET, ink=0.01)
obj('wingR', g_rbox(1.3, 0.10, 3.2, 0.03, 2), mat_toon('#e85d44'), (0.2, -0.05, -1.75), (0, 0.25, 0), parent=JET, ink=0.01)
obj('tailfin', g_rbox(0.9, 1.3, 0.12, 0.03, 2), mat_toon('#f2b705'), (-1.85, 0.72, 0), (0, 0, 0.28), parent=JET, ink=0.01)
obj('engL', g_cyl(0.22, 0.24, 0.9, 12), mat_metal('#b8c4d0'), (0.3, -0.25, 1.25), (0, 0, P2), parent=JET, ink=0.008)
obj('engR', g_cyl(0.22, 0.24, 0.9, 12), mat_metal('#b8c4d0'), (0.3, -0.25, -1.25), (0, 0, P2), parent=JET, ink=0.008)

def animate_sets(f, setname):
    """Per-frame 3D animation & FX so EVERY frame is alive (Ricks Clips Layer E + F)."""
    # Hide FX pool by default, selectively reveal per set
    for o_ in FXG.children_recursive:
        o_.hide_render = True

    if setname == 'supermarket':
        # Cart rolls smoothly forward into frame during hook
        t = min(1.0, f / 90.0)
        CART_HERO.location = (-2.6 + t * 1.4, 0, -0.75 + math.sin(f * 0.25) * 0.02)
        SIGN_SALE.rotation_euler = (0, 0, math.sin(f * 0.09) * 0.04)
        for sp in AMB[:6]:
            show(sp['o'], True)
            sp['o'].location = (sp['p'][0] * 0.7, 1.8 + math.sin(f * 0.12 + sp['k']) * 0.35, -1.5)
            s_ = 0.05 + 0.03 * abs(math.sin(f * 0.15 + sp['k']))
            sp['o'].scale = (s_, s_, s_)

    elif setname == 'livingroom':
        # Calendar jiggles urgently + coins pop up during math beat + sweat drops during deadline!
        CAL_SIGN.rotation_euler = (0, 0, math.sin(f * 0.45) * 0.07)
        for i, c in enumerate(COINS[:24]):
            show(c['o'], True)
            ph = ((f * 0.06 + i * 0.23) % 1.0)
            c['o'].location = ((i % 6 - 2.5) * 0.72, 0.8 + ph * 2.2, -1.6 + math.sin(i) * 0.6)
            c['o'].rotation_euler = (f * 0.18 + i, f * 0.14, 0)
            c['o'].scale = (1.6, 1.6, 1.6)
        if f >= 536:
            for i, sw in enumerate(SWEAT):
                show(sw, True)
                sw.location = (-0.5 + i * 1.1, 2.35 - ((f * 0.04 + i * 0.5) % 0.6), -0.6)
                sw.scale = (2.0, 2.0, 2.0)

    elif setname == 'foodbank':
        # Peeled barcode slips flutter upward from donation tables!
        for i, bc in enumerate(BARCODES):
            ph = ((f * 0.025 + i * 0.17) % 1.0)
            bc.location = ((i % 7 - 3) * 0.82 + math.sin(f * 0.12 + i) * 0.22, 1.2 + ph * 2.4, -1.9 + math.cos(f * 0.1 + i) * 0.3)
            bc.rotation_euler = (math.sin(f * 0.15 + i) * 0.6, f * 0.08 + i, math.cos(f * 0.12 + i) * 0.5)

    elif setname == 'sky_finale':
        # Clouds drift, Jet soars in a heroic arc, golden coins & boarding bills rain down!
        for i, cl in enumerate(FIN_CLOUDS):
            cl.location = ((-14 + (i % 5) * 7.0) + math.sin(f * 0.015 + i) * 1.2, cl.location[1], cl.location[2])
        ang = (f * 0.028)
        JET.location = (math.sin(ang) * 3.2, 4.55 + math.sin(ang * 2) * 0.35, -4.6 + math.cos(ang) * 0.8)
        JET.rotation_euler = (math.sin(ang) * 0.16, -math.cos(ang) * 0.22, 0.10)
        MILES_SIGN.location = (0, 6.0 + math.sin(f * 0.08) * 0.14, -7.2)
        for i, c in enumerate(COINS[:36]):
            show(c['o'], True)
            ph = ((f * 0.035 + i * 0.19) % 1.0)
            c['o'].location = ((i % 9 - 4) * 0.95, 5.2 - ph * 4.2, -2.5 + ((i * 7) % 5 - 2) * 0.65)
            c['o'].rotation_euler = (f * 0.2 + i, f * 0.16, 0)
            c['o'].scale = (1.8, 1.8, 1.8)
        for i, b in enumerate(BILLS):
            show(b['o'], True)
            ph = ((f * 0.028 + i * 0.21) % 1.0)
            b['o'].location = ((i % 6 - 2.5) * 1.3 + math.sin(f * 0.1 + i) * 0.4, 5.0 - ph * 3.8, -2.0 + (i % 3 - 1) * 0.7)
            b['o'].rotation_euler = (math.sin(f * 0.12 + i), f * 0.07 + i, 0.3)
            b['o'].scale = (2.2, 2.2, 2.2)
