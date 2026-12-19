"""
PVM Studio — Toon World (`toon_world.py`): hand-painted flat 3D world like @RicksClips3000.

Why this exists (measured in reference/mromidev-repo/references/reports, NOT guessed):
  - Surfaces are a few FLAT colour fields, thin dark painted lines, no photographic grain/PBR.
  - 74% of geometry edges carry a ~3px near-black ink line (#0b0a0c); characters are NOT inked by the world.
  - Light is two/three-tone (lit / shade tinted violet-blue), sky is a 4-stop gradient + 3-tone flat clouds.
Everything here runs in EEVEE (Shader-to-RGB toon ramps + inverted-hull ink) so it also renders ~10x faster.
"""
import bpy, math, colorsys
from mathutils import Vector

INK_HEX = "#0b0a0c"
_AVG = {}
_MATS = {}


# ---------------------------------------------------------------- colour helpers
def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _srgb(c):
    c = max(0.0, min(1.0, c))
    return c * 12.92 if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def hex_lin(h, a=1.0):
    h = h.lstrip('#')
    r, g, b = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    return (_lin(r), _lin(g), _lin(b), a)


def paint_boost(rgb_lin, sat=1.28, val=1.12, lift=0.03):
    """Reference albedo is more saturated/lighter than photo textures: boost in sRGB-HSV space."""
    r, g, b = [_srgb(x) for x in rgb_lin[:3]]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    s = min(1.0, s * sat)
    v = min(1.0, v * val + lift)
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return (_lin(r), _lin(g), _lin(b), 1.0)


def img_avg_lin(img):
    """Average colour of an image (linear). Cached; uses an 8x8 downscaled copy."""
    if img is None:
        return None
    if img.name in _AVG:
        return _AVG[img.name]
    c = None
    try:
        tmp = img.copy()
        tmp.scale(8, 8)
        px = tmp.pixels[:]
        n = max(1, len(px) // 4)
        r = sum(px[0::4]) / n; g = sum(px[1::4]) / n; b = sum(px[2::4]) / n
        bpy.data.images.remove(tmp)
        c = (r, g, b) if img.is_float else (_lin(r), _lin(g), _lin(b))
    except Exception:
        c = None
    _AVG[img.name] = c
    return c


# ---------------------------------------------------------------- node helpers
def _s(socks, name):
    for s in socks:
        if s.name == name and s.enabled:
            return s
    for s in socks:
        if s.name == name:
            return s
    raise KeyError(name)


def _mix_rgba(nt, op='MULTIPLY', fac=1.0):
    n = nt.nodes.new('ShaderNodeMix')
    n.data_type = 'RGBA'; n.blend_type = op
    _s(n.inputs, 'Factor').default_value = fac
    return n


def toon_shade_chain(nt, base_socket, tone=(0.56, 0.55, 0.76), mid=(0.88, 0.86, 0.95), lit=(1.08, 1.04, 0.97),
                     thr=(0.16, 0.36), scale=0.22, alpha_socket=None):
    """base colour -> 3-tone (shade/mid/lit) light ramp from Shader-to-RGB -> emission (-> optional alpha mix)."""
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
    diff.inputs['Color'].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new('ShaderNodeShaderToRGB')
    bw = nt.nodes.new('ShaderNodeRGBToBW')
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = scale
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
    e = ramp.color_ramp.elements
    e[0].position = 0.0; e[0].color = (tone[0], tone[1], tone[2], 1)
    e[1].position = thr[0]; e[1].color = (mid[0], mid[1], mid[2], 1)
    e3 = e.new(thr[1]); e3.color = (lit[0], lit[1], lit[2], 1)
    nt.links.new(diff.outputs['BSDF'], s2r.inputs['Shader'])
    nt.links.new(s2r.outputs['Color'], bw.inputs['Color'])
    nt.links.new(bw.outputs['Val'], mul.inputs[0])
    nt.links.new(mul.outputs['Value'], ramp.inputs['Fac'])
    mix = _mix_rgba(nt, 'MULTIPLY', 1.0)
    nt.links.new(base_socket, _s(mix.inputs, 'A'))
    # global per-scene tint (night = blue, sunset = warm) driven by set_toon_tint()
    tint = nt.nodes.new('ShaderNodeRGB'); tint.name = 'ToonTint'; tint.outputs[0].default_value = (1, 1, 1, 1)
    mixt = _mix_rgba(nt, 'MULTIPLY', 1.0)
    nt.links.new(ramp.outputs['Color'], _s(mixt.inputs, 'A'))
    nt.links.new(tint.outputs[0], _s(mixt.inputs, 'B'))
    nt.links.new(_s(mixt.outputs, 'Result'), _s(mix.inputs, 'B'))
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 1.0
    nt.links.new(_s(mix.outputs, 'Result'), em.inputs['Color'])
    if alpha_socket is not None:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent')
        mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(alpha_socket, mx.inputs['Fac'])
        nt.links.new(tr.outputs['BSDF'], mx.inputs[1])
        nt.links.new(em.outputs['Emission'], mx.inputs[2])
        nt.links.new(mx.outputs['Shader'], out.inputs['Surface'])
    else:
        nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
    return out


def make_toon_mat(name, rgb=None, color_fn=None, alpha_image=None, **shade):
    """Flat painted material. rgb = linear tuple; color_fn(nt)->colour socket for painted lines/dabs."""
    key = (name, tuple(round(x, 3) for x in (rgb or (0, 0, 0))[:3]), alpha_image.name if alpha_image else None)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(name if name.startswith('Toon_') else 'Toon_' + name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    alpha_socket = None
    if alpha_image is not None:
        tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = alpha_image
        alpha_socket = tx.outputs['Alpha']
    if color_fn is not None:
        base = color_fn(nt)
    else:
        rgbn = nt.nodes.new('ShaderNodeRGB')
        rgbn.outputs[0].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
        base = rgbn.outputs[0]
    toon_shade_chain(nt, base, alpha_socket=alpha_socket, **shade)
    try:
        m.surface_render_method = 'DITHERED'
    except Exception:
        pass
    _MATS[key] = m
    return m


def set_toon_tint(rgb=(1.0, 1.0, 1.0)):
    """Grade every toon material at once (night blue / golden warm / interior brown)."""
    for m in bpy.data.materials:
        if m.use_nodes and m.node_tree:
            n = m.node_tree.nodes.get('ToonTint')
            if n is not None:
                n.outputs[0].default_value = (rgb[0], rgb[1], rgb[2], 1.0)


def ink_mat():
    m = bpy.data.materials.get('InkLine')
    if m:
        return m
    m = bpy.data.materials.new('InkLine'); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = hex_lin(INK_HEX); em.inputs['Strength'].default_value = 1.0
    nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
    try:
        m.use_backface_culling = True
    except Exception:
        pass
    return m


def add_ink(obj, thick=0.012):
    """Inverted-hull ink: shell pushed outward, normals flipped, back-face culling hides the near side."""
    if obj.type != 'MESH' or obj.get('has_ink'):
        return
    if not obj.data.materials:
        obj.data.materials.append(make_toon_mat('Toon_default', rgb=hex_lin('#b9a07a')))
    n = len(obj.data.materials)
    for _ in range(n):
        obj.data.materials.append(ink_mat())
    sc = max(1e-4, sum(obj.matrix_world.to_scale()) / 3.0)
    md = obj.modifiers.new('InkHull', 'SOLIDIFY')
    md.thickness = thick / sc
    md.offset = 1.0
    md.use_flip_normals = True
    md.use_rim = True
    md.material_offset = n
    md.material_offset_rim = n
    obj['has_ink'] = True


# ---------------------------------------------------------------- converting imported (photo) models
def _find_tex(sock, depth=0):
    if depth > 6 or not sock.is_linked:
        return None
    node = sock.links[0].from_node
    if node.type == 'TEX_IMAGE':
        return node
    for i in node.inputs:
        if i.is_linked:
            r = _find_tex(i, depth + 1)
            if r:
                return r
    return None


def toon_from_material(m, sat=1.28, val=1.12):
    if m.name.startswith('Toon_') or m.name == 'InkLine':
        return m, False
    rgb = None; alpha_img = None
    bsdf = None
    if m.use_nodes and m.node_tree:
        for n in m.node_tree.nodes:
            if n.type == 'BSDF_PRINCIPLED':
                bsdf = n; break
    if bsdf:
        tn = _find_tex(bsdf.inputs['Base Color'])
        if tn is not None and tn.image is not None:
            rgb = img_avg_lin(tn.image)
        if rgb is None:
            bc = bsdf.inputs['Base Color'].default_value
            rgb = (bc[0], bc[1], bc[2])
        if bsdf.inputs['Alpha'].is_linked:
            an = _find_tex(bsdf.inputs['Alpha'])
            if an is not None and an.image is not None:
                alpha_img = an.image
    if rgb is None:
        d = m.diffuse_color
        rgb = (d[0], d[1], d[2])
    col = paint_boost(rgb, sat=sat, val=val)
    return make_toon_mat('Toon_' + m.name, rgb=col, alpha_image=alpha_img), alpha_img is not None


def toonify_objects(objs, ink=0.012, sat=1.28, val=1.12, skip=('Gnd', 'Char', 'Sky', 'Haze', 'Puddle', 'Beam', 'Twin', 'Glow')):
    """Replace every photo material with a flat painted toon material + add world ink."""
    for o in objs:
        if o.type != 'MESH' or o.get('toon_done'):
            continue
        if any(k in o.name for k in skip):
            continue
        has_alpha = False
        for slot in o.material_slots:
            if slot.material is None:
                continue
            nm, a = toon_from_material(slot.material, sat, val)
            slot.material = nm
            has_alpha = has_alpha or a
        o['toon_done'] = True
        if ink and not has_alpha:
            add_ink(o, ink)


# ---------------------------------------------------------------- painted surfaces
def toon_wood_mat(name='Wood', base='#c68e55', line='#4a2a18', stripes=26.0, tone=None):
    def fn(nt):
        tc = nt.nodes.new('ShaderNodeTexCoord')
        mp = nt.nodes.new('ShaderNodeMapping')
        wv = nt.nodes.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'X'
        wv.inputs['Scale'].default_value = stripes; wv.inputs['Distortion'].default_value = 0.9
        wv.inputs['Detail'].default_value = 0.0; wv.inputs['Detail Scale'].default_value = 1.0
        rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.interpolation = 'CONSTANT'
        rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (0, 0, 0, 1)
        rp.color_ramp.elements[1].position = 0.94; rp.color_ramp.elements[1].color = (1, 1, 1, 1)  # thin line mask
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
        nt.links.new(mp.outputs['Vector'], wv.inputs['Vector'])
        nt.links.new(wv.outputs['Fac'], rp.inputs['Fac'])
        mix = _mix_rgba(nt, 'MIX', 1.0)
        _s(mix.inputs, 'A').default_value = hex_lin(base)
        _s(mix.inputs, 'B').default_value = hex_lin(line)
        nt.links.new(rp.outputs['Color'], _s(mix.inputs, 'Factor'))
        return _s(mix.outputs, 'Result')
    return make_toon_mat('Toon_' + name, rgb=hex_lin(base), color_fn=fn)


def toon_ground_mat(name, a='#c99a62', b='#b78853', dab='#efdcae', drift=0.35, dab_scale=7.0, dab_amt=0.80):
    """Flat colour fields with gentle broad drift + sparse pale pebble dabs (reference: flat slabs/dirt + pebble dabs)."""
    def fn(nt):
        tc = nt.nodes.new('ShaderNodeTexCoord')
        ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = drift
        ns.inputs['Detail'].default_value = 1.0
        nt.links.new(tc.outputs['Object'], ns.inputs['Vector'])
        r1 = nt.nodes.new('ShaderNodeValToRGB')
        r1.color_ramp.elements[0].position = 0.42; r1.color_ramp.elements[1].position = 0.58
        nt.links.new(ns.outputs['Fac'], r1.inputs['Fac'])
        m1 = _mix_rgba(nt, 'MIX', 1.0)
        _s(m1.inputs, 'A').default_value = hex_lin(a); _s(m1.inputs, 'B').default_value = hex_lin(b)
        nt.links.new(r1.outputs['Color'], _s(m1.inputs, 'Factor'))
        vr = nt.nodes.new('ShaderNodeTexVoronoi'); vr.inputs['Scale'].default_value = dab_scale
        vr.feature = 'F1'
        nt.links.new(tc.outputs['Object'], vr.inputs['Vector'])
        r2 = nt.nodes.new('ShaderNodeValToRGB'); r2.color_ramp.interpolation = 'CONSTANT'
        r2.color_ramp.elements[0].position = 0.0; r2.color_ramp.elements[0].color = (1, 1, 1, 1)
        r2.color_ramp.elements[1].position = 0.10; r2.color_ramp.elements[1].color = (0, 0, 0, 1)
        nt.links.new(vr.outputs['Distance'], r2.inputs['Fac'])
        # keep only a sparse subset of cells: randomise by voronoi colour channel
        rnd = nt.nodes.new('ShaderNodeValToRGB'); rnd.color_ramp.interpolation = 'CONSTANT'
        rnd.color_ramp.elements[0].position = 0.0; rnd.color_ramp.elements[0].color = (0, 0, 0, 1)
        rnd.color_ramp.elements[1].position = dab_amt; rnd.color_ramp.elements[1].color = (1, 1, 1, 1)
        sp = nt.nodes.new('ShaderNodeSeparateColor')
        nt.links.new(vr.outputs['Color'], sp.inputs['Color'])
        nt.links.new(sp.outputs['Red'], rnd.inputs['Fac'])
        mk = nt.nodes.new('ShaderNodeMath'); mk.operation = 'MULTIPLY'
        nt.links.new(r2.outputs['Color'], mk.inputs[0])  # colour->float uses luminance
        nt.links.new(rnd.outputs['Color'], mk.inputs[1])
        m2 = _mix_rgba(nt, 'MIX', 1.0)
        nt.links.new(_s(m1.outputs, 'Result'), _s(m2.inputs, 'A'))
        _s(m2.inputs, 'B').default_value = hex_lin(dab)
        nt.links.new(mk.outputs['Value'], _s(m2.inputs, 'Factor'))
        return _s(m2.outputs, 'Result')
    return make_toon_mat('Toon_' + name, rgb=hex_lin(a), color_fn=fn)


def flat_water_mat(name='Water', top='#4f86d6', low='#8fb7ea'):
    def fn(nt):
        tc = nt.nodes.new('ShaderNodeTexCoord')
        sp = nt.nodes.new('ShaderNodeSeparateXYZ')
        nt.links.new(tc.outputs['UV'], sp.inputs['Vector'])
        rp = nt.nodes.new('ShaderNodeValToRGB')
        rp.color_ramp.elements[0].color = hex_lin(low); rp.color_ramp.elements[1].color = hex_lin(top)
        nt.links.new(sp.outputs['Y'], rp.inputs['Fac'])
        return rp.outputs['Color']
    return make_toon_mat('Toon_' + name, rgb=hex_lin(top), color_fn=fn, tone=(0.85, 0.85, 0.95), mid=(0.95, 0.95, 1.0), lit=(1.05, 1.05, 1.05))


def add_flat_puddle(loc, size_x, size_y, collection, top='#4f86d6', low='#a8c8f0'):
    bpy.ops.mesh.primitive_circle_add(vertices=48, radius=1.0, fill_type='NGON', location=loc)
    o = bpy.context.active_object; o.name = 'Puddle_flat'
    o.scale = (size_x, size_y, 1.0)
    o.data.materials.append(flat_water_mat('Puddle', top, low))
    for c in list(o.users_collection):
        if c != collection: c.objects.unlink(o)
    if collection not in o.users_collection: collection.objects.link(o)
    return o


# ---------------------------------------------------------------- engine + sky
def setup_ricks_toon_eevee(res_x=1080, res_y=1920, pct=100, samples=24, fps=24):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'BLENDER_EEVEE'
    S.render.fps = fps
    S.eevee.taa_render_samples = samples
    for a, v in (('use_raytracing', False), ('use_shadows', True), ('shadow_ray_count', 2),
                 ('shadow_step_count', 6), ('use_gtao', False)):
        try:
            setattr(S.eevee, a, v)
        except Exception:
            pass
    S.render.resolution_x = res_x; S.render.resolution_y = res_y; S.render.resolution_percentage = pct
    S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 94
    try:
        S.view_settings.view_transform = 'Khronos PBR Neutral'
    except Exception:
        S.view_settings.view_transform = 'Standard'
    try:
        S.view_settings.look = 'None'
    except Exception:
        pass
    S.view_settings.exposure = 0.0
    return S


SKY_PRESETS = {
    #            horizon     mid        top        cloud hi   cloud mid  cloud lo (lavender belly)  ambient
    'day':     ('#cfe0f3', '#82b4ea', '#3d95ee', '#ffffff', '#e6eefa', '#b9b4de', 0.85),
    'golden':  ('#ffd08a', '#e9a08a', '#6a4f8c', '#ffd8b0', '#f2a98e', '#8a6f8a', 0.55),
    'night':   ('#4b5a9e', '#2e3b78', '#161c45', '#7b86c9', '#4a5596', '#2c3470', 0.60),
    'interior': ('#3a2a22', '#2c2019', '#241a14', '#3a2a22', '#3a2a22', '#3a2a22', 0.55),
}


def set_toon_sky(preset='day', cloud_amt=0.50, rot_z_deg=0.0):
    hz, md, tp, c1, c2, c3, amb = SKY_PRESETS[preset]
    S = bpy.context.scene
    W = S.world or bpy.data.worlds.new('ToonSky'); S.world = W
    W.use_nodes = True
    nt = W.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground')
    bg.inputs['Strength'].default_value = amb
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(rot_z_deg))
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector'])
    sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(mp.outputs['Vector'], sp.inputs['Vector'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.clamp = True
    mr.inputs['From Min'].default_value = 0.0; mr.inputs['From Max'].default_value = 0.85
    nt.links.new(sp.outputs['Z'], mr.inputs['Value'])
    gr = nt.nodes.new('ShaderNodeValToRGB')
    e = gr.color_ramp.elements
    e[0].position = 0.0; e[0].color = hex_lin(hz)
    e[1].position = 1.0; e[1].color = hex_lin(tp)
    em = e.new(0.35); em.color = hex_lin(md)
    nt.links.new(mr.outputs['Result'], gr.inputs['Fac'])
    # 3-tone flat clouds (vector squashed vertically so they read as layered banks)
    sc = nt.nodes.new('ShaderNodeMapping'); sc.inputs['Scale'].default_value = (1.0, 1.0, 2.6)
    nt.links.new(mp.outputs['Vector'], sc.inputs['Vector'])
    ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 2.4
    ns.inputs['Detail'].default_value = 3.0; ns.inputs['Roughness'].default_value = 0.55
    try:
        ns.inputs['Distortion'].default_value = 0.35
    except Exception:
        pass
    nt.links.new(sc.outputs['Vector'], ns.inputs['Vector'])
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'
    ce = cr.color_ramp.elements
    base = 1.0 - cloud_amt
    ce[0].position = 0.0; ce[0].color = (0, 0, 0, 0)
    ce[1].position = base; ce[1].color = hex_lin(c3, 1.0)
    e2 = ce.new(base + 0.07); e2.color = hex_lin(c2, 1.0)
    e3 = ce.new(base + 0.15); e3.color = hex_lin(c1, 1.0)
    nt.links.new(ns.outputs['Fac'], cr.inputs['Fac'])
    fade = nt.nodes.new('ShaderNodeMapRange'); fade.clamp = True
    fade.inputs['From Min'].default_value = 0.04; fade.inputs['From Max'].default_value = 0.28
    nt.links.new(sp.outputs['Z'], fade.inputs['Value'])
    am = nt.nodes.new('ShaderNodeMath'); am.operation = 'MULTIPLY'
    nt.links.new(cr.outputs['Alpha'], am.inputs[0]); nt.links.new(fade.outputs['Result'], am.inputs[1])
    mx = _mix_rgba(nt, 'MIX', 1.0)
    nt.links.new(gr.outputs['Color'], _s(mx.inputs, 'A'))
    nt.links.new(cr.outputs['Color'], _s(mx.inputs, 'B'))
    nt.links.new(am.outputs['Value'], _s(mx.inputs, 'Factor'))
    nt.links.new(_s(mx.outputs, 'Result'), bg.inputs['Color'])
    nt.links.new(bg.outputs['Background'], out.inputs['Surface'])
    return W
