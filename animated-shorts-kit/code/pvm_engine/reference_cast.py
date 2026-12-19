"""Two articulated 3D costumes. Only the jacket print uses the supplied RGBA sheets."""
import math
import bpy
from . import cast_rig as rig, walk_cards


def paint(name, rgb):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    node = nt.nodes.new('ShaderNodeEmission')
    node.inputs[0].default_value = (*rgb, 1)
    nt.links.new(node.outputs[0], nt.nodes.get("Material Output").inputs[0])
    return mat


def jacket(ch, path, base):
    obj = ch["torso"]
    mesh = obj.data
    # Map the jacket front once. Keep lapels off the back and sides.
    uv = mesh.uv_layers.active.data
    for v in mesh.vertices:
        x,y,z = v.co
        h = z/.70
        radius = max(.001, math.hypot(x,y/.82))
        width = .233*(1-.11*h-.13*(2*h-1)**4)*min(1., .60+6*h, .43+3*(1-h))
        v.co = (x*width/radius, y*width/radius, z)
    for face in mesh.polygons:
        front = face.center.y < 0
        for i in face.loop_indices:
            x,y,z = mesh.vertices[mesh.loops[i].vertex_index].co
            uv[i].uv = ((376 + 767*x)/740, (450 + 504*z/.70)/1600) if front and abs(face.center.x)<.193 else (0,0)
    # Keep the shoulder seam behind the ink under the chin.
    for v in mesh.vertices:
        v.co.z -= .047*max(0,(v.co.z-.49)/.21)**1.25
    mesh.update()
    mat = paint("Tailored jacket", base)
    nt = mat.node_tree
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(str(path), check_existing=True)
    tex.extension = 'CLIP'
    mix = nt.nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value = (*base,1)
    nt.links.new(tex.outputs['Alpha'],mix.inputs[0])
    nt.links.new(tex.outputs['Color'],mix.inputs[2])
    nt.links.new(mix.outputs[0],nt.nodes.get('Emission').inputs[0])
    diffuse = nt.nodes.new('ShaderNodeBsdfDiffuse')
    nt.links.new(mix.outputs[0], diffuse.inputs[0])
    layer = nt.nodes.new("ShaderNodeMixShader")
    layer.inputs[0].default_value = .24
    nt.links.new(nt.nodes.get("Emission").outputs[0], layer.inputs[1])
    nt.links.new(diffuse.outputs[0], layer.inputs[2])
    nt.links.new(layer.outputs[0], nt.nodes.get("Material Output").inputs[0])
    mesh.materials[0] = mat


def sculpt_portrait(obj):
    """Sections measured in the supplied portrait. Last two values are ink widths."""
    # y, inner left/right, depth, left/right outline in portrait pixels
    rows = [(23,88,110,7,4,3),(26,48,149,25,6,3),(32,36,166,38,8,3),
            (46,29,177,54,9,3),(60,25,182,62,10,3),(74,24,182,64,9,3),
            (89,27,179,63,9,3),(103,34,172,59,9,3),(117,44,161,51,10,4),
            (129,56,148,42,11,6),(139,69,134,33,10,8),(145,80,124,20,8,8),
            (147,101,104,2,7,7)]
    group = obj.vertex_groups.new(name="PortraitInk")
    for v in obj.data.vertices:
        x,y,z = v.co
        # Recover latitude before the old temple taper and crown flattening.
        lat = max(-1.,min(1.,(z+.014*(x/.345)**2)/.302))
        row = 85-62*lat
        a,b = next((a,b) for a,b in zip(rows,rows[1:]) if a[0]<=row<=b[0])
        t=(row-a[0])/(b[0]-a[0])
        left,right,depth,wl,wr=[i+(j-i)*t for i,j in zip(a[1:],b[1:])]
        theta=math.atan2(y/.275,x/.345)
        u=math.cos(theta) if abs(lat)<.9999 else 0
        d=math.sin(theta) if abs(lat)<.9999 else 0
        v.co=((.5*(left+right+u*(right-left))-103)*.00425,
              depth*d*.00425,(82-row-1.8*u*min(1,(147-row)/24)+.055*max(0,row-141)**2)*.00425)
        group.add([v.index],(wl+(wr-wl)*(.5+.5*u))/11,'REPLACE')
    obj.data.update()
    smooth=obj.modifiers.new("Smooth portrait","SUBSURF")
    smooth.levels=smooth.render_levels=1
    obj.modifiers.move(len(obj.modifiers)-1,0)
    for mod in obj.modifiers:
        if mod.type=="SOLIDIFY":
            mod.thickness=.04675
            mod.vertex_group=group.name
            mod.thickness_vertex_group=0.


def build(role, name, loc=(0,0,0), light_state=None, scale=.96):
    if role not in ("boss","doctor"):
        raise ValueError(role)
    doctor = role == "doctor"
    path = walk_cards.catalog()[role][0].with_name(role+"_torso.png")
    if not path.is_file():
        raise FileNotFoundError(path)
    ch = rig.build_v12_char(name, loc=loc, scale=scale, helmet_style="none",
                            reference_style=True, unique_head_mat=True,
                            light_state=dict(light_state or rig.lcel.ACTIVE_LIGHT_STATE,
                                             portrait_tint=(.91,.87,.94)))
    sculpt_portrait(ch["head_mesh"])
    for node in ch["head_mesh"].data.materials[0].node_tree.nodes:
        if node.type == "MIX_SHADER":
            node.inputs[0].default_value = .79
    jacket(ch,path,(.91,.87,.91) if doctor else (.063,.045,.08))
    ch["v9"]["head_base_loc"].z -= .095
    ch["torso"].location.z -= .093
    ch["torso"].scale.x = 1.17
    ch["reference_role"] = role
    head = ch["head"]
    face = ch["v12"]["face_rig"]
    face["root"].location.z += .049
    face["root"].rotation_euler.y = -.023
    face["root"].location.y += .004
    face["role"] = role
    ink = paint("Mulberry",(.019,.009,.026))
    silver = paint("Pewter",(.32,.31,.37))
    glass = paint("Reflector",(.68,.85,.91))
    for o in list(head.children):
        if any(s in o.name.lower() for s in ("hair","ear","tuft")):
            o.hide_render = o.hide_viewport = True
    for side in ("l","r"):
        leg = ch["v9"]["leg_"+side]["obj"]
        leg.data.bevel_depth = .022
        leg.data.materials[0] = ink
        shoe = ch["v12"]["shoe_"+side]
        shoe.scale = (1.01,.76,.31)
        shoe.data.materials[0] = ink
        sign = -1 if side == "l" else 1
        for v in shoe.data.vertices:
            v.co.x += sign*.045
            v.co.y -= .042
            v.co.z += .019
    def oval(label, pos, size, mat, parent=head, outline=0):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=18)
        o = bpy.context.object
        o.name, o.parent, o.location = name+"_"+label, parent, pos
        for v in o.data.vertices:
            for i in range(3):
                v.co[i] *= size[i]
        for poly in o.data.polygons:
            poly.use_smooth = True
        o.data.materials.append(mat)
        o.visible_shadow = False
        if outline:
            rig.v6.add_solidify_ink(o, thickness=outline)
        return o
    def line(label, pts, radius):
        return rig._make_curve_bar(name+label,pts,radius=radius,mat=ink,parent=head)
    # Sculpt a low, flattened crown with a curved hairline and deeper nape.
    cap = oval("Hair",(0,0,0),(.348 if doctor else .327,.292 if doctor else .274,.30),ink if doctor else silver,outline=.014)
    for v in cap.data.vertices:
        x,y,z = v.co
        edge = (.218 if doctor else .231) - .065*(x/.36)**2 - .235*max(0,y/.292)**2
        v.co.z = edge + ((.407 if doctor else .257)-edge)*max(0,z/.3)**.72
        if z < 0:
            v.co.z -= .01
        if not doctor:
            v.co.x -= .012
            v.co.z = .229-.082*(x/.327)**2-.012*x/.327-.20*max(0,y/.292)**2
            if z>0:
                v.co.z += (.257-.012*x/.327-v.co.z)*(z/.30)**.42
            else:
                v.co.z -= .007
    if doctor:
        for sign in (-1,1):
            for z in (.298,.33):
                rig._make_curve_bar(name+"Part",[(sign*.03,-.291,z),(sign*.15,-.259,z-.005),(sign*.26,-.19,z-.027)],radius=.004,mat=paint("Hair light",(.066,.031,.084)),parent=head)
    for sign,side in [(-1,"L"),(1,"R")]:
        brow = face["brows"][side]
        brow.scale = (1.75,1,1.34)
        old = brow.children[0]
        old.hide_render = old.hide_viewport = True
        oval("Brow", (0,-.004,0), (.038,.006,.011), ink, parent=brow)
        if doctor:
            line("SpectacleArm",[(sign*.158,-.294,.070),(sign*.30,-.17,.087),(sign*.345,.01,.091)],.006)
            ring = [(sign*.097+.067*math.cos(i*math.tau/40),-.294,.064+.066*math.sin(i*math.tau/40)) for i in range(40)]
            rig._make_curve_bar(name+"Lens",ring,radius=.006,mat=ink,parent=head,cyclic=True)
            face["eye_shapes_side"][side]["pill"].scale = (.55,.3,.62)
        else:
            tuft = oval("Whisker",(sign*.046,-.293,-.010),(.058,.013,.021),silver,outline=.005)
            tuft.rotation_euler.y = -.19*sign
            face["eye_shapes_side"][side]["squint"].scale = (1.31,1,1.88)
    if doctor:
        line("Bridge",[(-.03,-.294,.064),(0,-.296,.076),(.03,-.294,.064)],.006)
        oval("Mirror",(0,-.294,.342),(.053,.019,.053),glass,outline=.007)
        oval("Shine",(-.014,-.313,.358),(.012,.004,.012),paint("Glint",(1,1,1)))
    else:
        # Follow the actual lower ring so the hairline stays attached in profile.
        rim=sorted((v.co.copy() for v in cap.data.vertices
                    if abs(math.hypot((v.co.x+.012)/.327,v.co.y/.274)-1)<.001),
                   key=lambda v: math.atan2(v.y,v.x+.012))
        rig._make_curve_bar(name+"Hairline",rim,radius=.0055,mat=ink,parent=head,cyclic=True)
        for x in (-.195,-.13,-.065,0,.065,.13,.195):
            y = -.274*math.sqrt(1-(x/.327)**2)
            z = .229-.082*(x/.327)**2-.012*x/.327
            rig._make_curve_bar(name+"Comb",[(x-.012,y-.002,z+.004),
                (x-.017,y*.982,z+.011),(x-.024,y*.945,z+.017)],
                radius=.0028,mat=glass,parent=head)
    face["mouth_piv"].scale.x = 2.21
    face["mouth_modes"]["line"].data.bevel_depth=.016
    face["mouth_piv"].location.z = -.109
    for i,p in enumerate(face["mouth_modes"]["line"].data.splines[0].points):
        p.radius = (.12,1,1.15,1,.12)[i]
    for side in ("l","r"):
        arm=ch["v9"]["arm_"+side]
        arm["obj"].data.bevel_depth=.025
        arm["hand"].scale *= .78
    return ch


def walking_take(ch, first, last, origin, camera_at, glance_at=None, yaw=0.,
                 period=26, stride=.21, lift=.145, phase=0.):
    """Level walk. camera_at returns world XYZ, glance_at adds expressive yaw/roll in radians."""
    from mathutils import Vector
    root = ch["root"]
    if last < first or period < 8 or root.parent or max(root.scale)-min(root.scale)>1e-5:
        raise ValueError("Use an unparented uniform rig and at least eight frames per cycle")
    forward = Vector((math.sin(yaw),-math.cos(yaw),0))
    for f in range(first,last+1):
        cycles = (f-first)/period
        angle = math.tau*(cycles+phase)
        loc = Vector(origin)+forward*(4*stride*cycles*root.scale.x)
        p = rig.pose_walk_reference(angle,stride,lift)
        cam = Vector(camera_at(f))-loc
        view = math.atan2(cam.x,-cam.y)-yaw
        view = math.atan2(math.sin(view),math.cos(view))
        glance, tilt = glance_at(f) if glance_at else (0.,0.)
        # Turn the entire skull, including glasses and moustache, towards the lens.
        # Fade camera influence behind the character to avoid a discontinuity at pi.
        follow = .43*view*min(1.,(math.pi-abs(view))/1.65)
        pitch, bank, twist = p["head_rot"]
        hip = p["hip_rot"]
        target = follow + glance + twist*.42
        p["head_rot"] = (pitch-.025, bank+tilt, .94*math.tanh(target/.94)-hip[2])
        rig.set_v12_pose(ch,f,root_loc=loc,root_rot_z=yaw,
                         expected_ground_z=origin[2],**p)
