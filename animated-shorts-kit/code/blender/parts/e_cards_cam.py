# Blender stage, part 5: unlit 2D character cards (pure white face ~0.97, emission + alpha, billboarded),
# soft elliptical blob shadows under feet (Ricks Clips rule: no hard full-body cast shadows for 2D cards), and camera.
CM = 2.25
CARDS = []
BLOBS = []

def card_mat(i):
    m = bpy.data.materials.new(f'card{i}')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial')
    t = nt.nodes.new('ShaderNodeTexImage')
    t.name = 'IMG'
    t.interpolation = 'Linear'
    e = nt.nodes.new('ShaderNodeEmission')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(t.outputs['Color'], e.inputs[0])
    # Calibrated for AgX - Punchy (exposure -0.22 -> 1.65 keeps #ffffff crisp pure white without blooming Fog Glow >= 1.95!)
    e.inputs[1].default_value = 1.65 if PBR_MODE else (2 ** -0.08)
    nt.links.new(t.outputs['Alpha'], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(e.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], o.inputs[0])
    try:
        m.surface_render_method = 'DITHERED'
    except Exception:
        pass
    return m

def _make_blob_mat():
    """Soft radial elliptical foot shadow (warm dark tint, alpha falloff, zero hard silhouette)."""
    m = bpy.data.materials.new('blob_shadow')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = hexc('#0e0a0e') if PBR_MODE else hexc('#231314')
    em.inputs[1].default_value = 0.0
    mx = nt.nodes.new('ShaderNodeMixShader')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Location'].default_value = (-1.0, -1.0, 0.0)
    mp.inputs['Scale'].default_value = (2.0, 2.0, 1.0)
    grad = nt.nodes.new('ShaderNodeTexGradient')
    grad.gradient_type = 'QUADRATIC_SPHERE'
    mul = nt.nodes.new('ShaderNodeMath')
    mul.operation = 'MULTIPLY'
    mul.inputs[1].default_value = 0.42
    nt.links.new(tc.outputs['UV'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], grad.inputs['Vector'])
    nt.links.new(grad.outputs['Fac'], mul.inputs[0])
    nt.links.new(mul.outputs['Value'], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = 'BLENDED'
    except Exception:
        pass
    return m

BLOB_MAT = _make_blob_mat()

def make_projected_shadow_mat(name='char_proj_shadow', tint_hex='#121b2e', opacity=0.46):
    """Real sun-projected moving silhouette shadow for a 2D character card (uses the character's own alpha!)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; n = nt.nodes; l = nt.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial')
    tr = n.new('ShaderNodeBsdfTransparent')
    dk = n.new('ShaderNodeBsdfDiffuse')
    dk.inputs[0].default_value = hexc(tint_hex)
    tx = n.new('ShaderNodeTexImage'); tx.name = 'SHADOW_IMG'
    mul = n.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
    mul.inputs[1].default_value = opacity
    mx = n.new('ShaderNodeMixShader')
    l.new(tx.outputs['Alpha'], mul.inputs[0])
    l.new(mul.outputs['Value'], mx.inputs[0])
    l.new(tr.outputs[0], mx.inputs[1])
    l.new(dk.outputs[0], mx.inputs[2])
    l.new(mx.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = 'BLENDED'
    except Exception:
        pass
    return m, tx

def get_card(i):
    while len(CARDS) <= i:
        k = len(CARDS)
        bm = g_plane(CM * 0.6, CM)
        bmesh.ops.translate(bm, vec=(0, CM / 2 - CM * 0.025, 0), verts=bm.verts)
        o = obj(f'card{k}', bm, card_mat(k), parent=ROOT, ink=0, shadow=False)
        CARDS.append(o)
        bbm = g_plane(0.95, 0.55)
        b = obj(f'blob{k}', bbm, BLOB_MAT, loc=(0, 0.012, 0), rot=(-P2, 0, 0), parent=ROOT, ink=0, shadow=False)
        BLOBS.append(b)
    return CARDS[i], BLOBS[i]

# ---------------- camera ----------------
camd = bpy.data.cameras.new('cam')
cam = bpy.data.objects.new('cam', camd)
S.collection.objects.link(cam)
S.camera = cam
camd.sensor_fit = 'VERTICAL'
camd.clip_start = 0.05
camd.clip_end = 400
camd.dof.use_dof = True

def B(p):
    return Vector((p[0], -p[2], p[1]))
