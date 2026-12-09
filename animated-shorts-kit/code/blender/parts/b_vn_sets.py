# Blender stage reusable Vietnamese 3D environment builders (Ricks Clips inked EEVEE look)
# Import/include in build.py after b_props.py so any Vietnamese Short (9:16) or Long-form (16:9) set can drop in
# authentic Vietnamese architecture, sidewalk cafes, village houses, karst mountains, and Vietnamese 3D signposts.

def vn_signpost(parent, x, y, z, ry, tex_name, w=2.5, h=1.25):
    sg = grp('vn_sign_' + tex_name, (x, y, z), (0, ry, 0), parent=parent)
    obj('postL', g_cyl(0.07, 0.09, 2.2, 8), mat_toon('#5c3a1e'), (-w * 0.36, 1.1, 0), parent=sg, ink=0.008)
    obj('postR', g_cyl(0.07, 0.09, 2.2, 8), mat_toon('#5c3a1e'), (w * 0.36, 1.1, 0), parent=sg, ink=0.008)
    obj('board', g_rbox(w + 0.14, h + 0.14, 0.14, 0.03, 2), mat_toon('#6b4426'), (0, 1.9, 0), parent=sg, ink=0.012)
    obj('face', g_plane(w, h), mat_tex(tex_name, unlit=True), (0, 1.9, 0.08), parent=sg, ink=0)
    return sg

def vn_tube_house(parent, x, z, floors=3, col='#f0dfb8', awning='#c94a34', ry=0):
    """Authentic Vietnamese narrow tube house (nhà ống) with balcony, AC unit, shuttered windows, and striped awning."""
    hg = grp('vn_tube_house', (x, 0, z), (0, ry, 0), parent=parent)
    w, d, fh = 3.4, 4.2, 2.8
    h = floors * fh
    obj('body', g_rbox(w, h, d, 0.05, 2), mat_toon(col), (0, h * 0.5, 0), parent=hg, ink=0.016)
    # Recessed ground-floor storefront opening (deep recess, not flat sticker!)
    obj('shopDark', g_box(2.5, 2.3, 0.8), mat_toon('#2d3a42'), (0, 1.15, d * 0.5 - 0.35), parent=hg, ink=0.008)
    obj('awning', g_rbox(w + 0.1, 0.14, 1.1, 0.03, 2), mat_toon(awning), (0, 2.55, d * 0.5 + 0.45), (0.35, 0, 0), parent=hg, ink=0.01)
    # Upper floors: balconies + metal railings + AC condenser + windows
    for fl in range(1, floors):
        fy = fl * fh
        obj('balc', g_box(w - 0.2, 0.14, 0.75), mat_toon('#d8cbb0'), (0, fy + 0.08, d * 0.5 + 0.35), parent=hg, ink=0.008)
        obj('rail', g_box(w - 0.24, 0.78, 0.06), mat_toon('#343a40'), (0, fy + 0.52, d * 0.5 + 0.70), parent=hg, ink=0.006)
        obj('winL', g_box(0.85, 1.15, 0.08), mat_toon('#2f7a78'), (-0.75, fy + 1.45, d * 0.5 + 0.02), parent=hg, ink=0.007)
        obj('winR', g_box(0.85, 1.15, 0.08), mat_toon('#ffe9a8', 0.3, 0.3, '#ffe9a8', 0.35), (0.75, fy + 1.45, d * 0.5 + 0.02), parent=hg, ink=0.007)
        if fl == 1:
            obj('acBox', g_rbox(0.62, 0.44, 0.3, 0.02, 2), mat_toon('#e6e8eb'), (1.1, fy + 0.55, d * 0.5 + 0.25), parent=hg, ink=0.007)
    # Rooftop water tank (bồn nước inox) + parapet
    obj('parapet', g_box(w + 0.08, 0.45, d + 0.08), mat_toon(col), (0, h + 0.22, 0), parent=hg, ink=0.012)
    obj('tank', g_cyl(0.42, 0.42, 1.05, 12), mat_toon('#cdd8e0', 0.3, 0.7), (-0.7, h + 0.95, -0.4), parent=hg, ink=0.008)
    return hg

def vn_cafe_sidewalk(parent, x, z, ry=0):
    """Vietnamese sidewalk iced-coffee / trà đá setup: low table, red/blue plastic stools, umbrella, iced coffee cups."""
    cg = grp('vn_cafe', (x, 0, z), (0, ry, 0), parent=parent)
    obj('table', g_rbox(0.85, 0.08, 0.65, 0.02, 2), mat_toon('#3885b8'), (0, 0.52, 0), parent=cg, ink=0.007)
    for lx in (-0.34, 0.34):
        for lz in (-0.24, 0.24):
            obj('tleg', g_cyl(0.03, 0.03, 0.52, 6), mat_toon('#3885b8'), (lx, 0.26, lz), parent=cg, ink=0.004)
    for sx, sz, col in [(-0.72, 0.1, '#d04a34'), (0.72, 0.1, '#d04a34'), (0.0, 0.68, '#2b6aa3')]:
        obj('stool', g_cyl(0.18, 0.22, 0.34, 8), mat_toon(col), (sx, 0.17, sz), parent=cg, ink=0.007)
    # Iced coffee glasses + umbrella
    obj('cup1', g_cyl(0.055, 0.045, 0.14, 8), mat_toon('#8a5228'), (-0.18, 0.63, 0.05), parent=cg, ink=0.004)
    obj('cup2', g_cyl(0.055, 0.045, 0.14, 8), mat_toon('#d6b85a'), (0.18, 0.63, -0.05), parent=cg, ink=0.004)
    obj('pole', g_cyl(0.035, 0.04, 2.35, 8), mat_toon('#555860'), (0, 1.18, -0.45), parent=cg, ink=0.005)
    obj('umb', g_cyl(0.05, 1.35, 0.55, 10), mat_toon('#e07a32'), (0, 2.45, -0.45), parent=cg, ink=0.012)
    return cg

def vn_village_house(parent, x, z, ry=0):
    """Traditional Vietnamese countryside house (nhà cấp 4 mái ngói đỏ có hiên & đèn lồng)."""
    hg = grp('vn_village_house', (x, 0, z), (0, ry, 0), parent=parent)
    obj('wall', g_rbox(6.2, 3.2, 4.2, 0.05, 2), mat_toon('#f2e2c2'), (0, 1.6, 0), parent=hg, ink=0.016)
    obj('roofF', g_rbox(7.0, 0.25, 3.1, 0.05, 2), mat_toon('#c45032'), (0, 3.75, 1.05), (0.42, 0, 0), parent=hg, ink=0.014)
    obj('roofB', g_rbox(7.0, 0.25, 3.1, 0.05, 2), mat_toon('#b5462b'), (0, 3.75, -1.05), (-0.42, 0, 0), parent=hg, ink=0.014)
    obj('porch', g_box(6.4, 0.16, 1.7), mat_toon('#8c6239'), (0, 0.08, 2.8), parent=hg, ink=0.01)
    for px in (-2.7, 0.0, 2.7):
        obj('col', g_cyl(0.1, 0.11, 3.0, 8), mat_toon('#6b4426'), (px, 1.5, 3.4), parent=hg, ink=0.008)
    obj('door', g_box(1.3, 2.1, 0.12), mat_toon('#5c381e'), (0, 1.05, 2.12), parent=hg, ink=0.008)
    for wx in (-1.85, 1.85):
        obj('win', g_box(1.05, 1.05, 0.12), mat_toon('#2f7a78'), (wx, 1.85, 2.12), parent=hg, ink=0.008)
    obj('lantern', g_sphere(0.22, 10, 8), mat_emit('#ffbc42', 2.8), (0, 2.85, 3.1), parent=hg, ink=0.005)
    return hg

def vn_street_row(parent, z=-7.5, count=7, seed=42):
    """Row of varied Vietnamese tube houses extending past both frame edges + power poles & sidewalk curb."""
    r = random.Random(seed)
    cols = ['#f0dfb8', '#e6c89c', '#cfe2de', '#eed6c4', '#dde4c8', '#e8d2b4']
    awns = ['#c94a34', '#2f7a78', '#d98a2b', '#2b6aa3']
    row = grp('vn_street_row', (0, 0, z), parent=parent)
    start_x = -(count - 1) * 1.9
    for i in range(count):
        x = start_x + i * 3.8
        fl = 2 + (i + r.randint(0, 2)) % 3
        vn_tube_house(row, x, (i % 2) * 0.35, floors=fl, col=cols[i % len(cols)], awning=awns[i % len(awns)])
    # Yellow-black curb & utility poles
    obj('curb', g_box(count * 4.4, 0.16, 2.6), mat_toon('#c9c0ae'), (0, 0.08, 3.8), parent=row, ink=0.008)
    for px in (-8.5, 0.0, 8.5):
        obj('epole', g_cyl(0.11, 0.14, 7.2, 8), mat_toon('#6e7075'), (px, 3.6, 4.7), parent=row, ink=0.01)
    return row

def vn_karst_skyline(parent, z=-38, count=13):
    """Limestone karst mountain range wrapping wide beyond both frame edges (zero empty horizon)."""
    kg = grp('vn_karst', (0, 0, z), parent=parent)
    half = count // 2
    for i in range(-half, half + 1):
        mh = 16 + (abs(i * 7) % 14)
        obj('peak', g_cyl(0.6, 10.5, mh, 7), mat_toon('#557f73' if i % 2 else '#6e9696'),
            (i * 11.5, mh * 0.48, -(abs(i) % 3) * 7), parent=kg, ink=0.024)
    return kg
