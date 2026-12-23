"""Performance, ink, surface and optical pass for PVM Blender story studies."""
import math
from contextlib import contextmanager

@contextmanager
def acting(weighted=False):
    """Filter before IK so world-space targets and hand contacts are unchanged."""
    import v9_anim_rig as rig
    original=rig.set_v9_pose
    states={}
    def follow(ch,frame,*args,**kw):
        if args:return original(ch,frame,*args,**kw)
        name=ch['root'].name
        if weighted and 'BritishHero' in name:
            from .study_weight import pose
            pose(frame,kw)
        phase=.53*sum(map(ord,name))
        prev=states.get(name,{})
        if prev.get('frame')!=frame-1:prev={}
        state={'frame':frame}
        for key,lag in [('hip_rot',.18),('hip_offset',.15),('head_rot',.32),
                        ('head_offset',.24),('helmet_rot',.39),('helmet_offset',.32)]:
            v=kw.get(key,(0.,0.,0.))
            last=prev.get(key,v)
            vals=[x+(a-x)*lag if abs(a-x)<.49 else x for x,a in zip(v,last)]
            state[key]=tuple(vals)
            if key=='head_rot':
                vals[0]+=.026*math.sin(.119*frame+phase)
                vals[1]+=.047*math.sin(.082*frame+phase)
                vals[2]+=.065*math.sin(.093*frame+phase*.5)
            if key=='hip_offset':vals[2]+=.008*math.sin(.135*frame+phase)
            if key=='helmet_rot':vals[1]+=.022*math.sin(.112*(frame-2)+phase)
            kw[key]=tuple(vals)
        states[name]=state
        return original(ch,frame,**kw)
    rig.set_v9_pose=follow
    try:yield
    finally:rig.set_v9_pose=original

def portrait(sc):
    # Warp the head and every expression with the same mapping in pivot space.
    count=0
    for ob in sc.objects:
        if ob.type!='MESH' or not ob.parent or '_HeadPiv' not in ob.parent.name:continue
        skin='_Head3D' in ob.name
        if not skin and '_FaceDecal' not in ob.name and '_Face_' not in ob.name:continue
        if ob.data.users>1:ob.data=ob.data.copy()
        mesh=ob.data
        variation=(sum(map(ord,ob.parent.name))%9-4)*.005
        for v in mesh.vertices:
            x,y,z=v.co
            u,h=x/.345,z/.302
            jaw=max(0.,-h)
            v.co.x=x*(1.065+variation-.104*jaw*jaw)+.019*h-.008*jaw
            v.co.z=z*(.952+variation)+.008*u-.009*u*u+.009*jaw*jaw
            v.co.y=y*(1.-.034*jaw)
        if skin:
            count+=1
            group=ob.vertex_groups.new(name='Ink pressure')
            for v in mesh.vertices:
                x,y,z=v.co
                weight=min(1.,max(.22,.49-.99*x-.69*z))
                group.add([v.index],weight,'REPLACE')
            for mod in ob.modifiers:
                if mod.type=='SOLIDIFY':
                    mod.thickness=.033
                    mod.vertex_group=group.name
                    mod.thickness_vertex_group=.16
        elif mesh.uv_layers.active:
            for loop in mesh.uv_layers.active.data:
                x,y=loop.uv
                loop.uv=(.504+(x-.5)*.937,.493+(y-.5)*.938+.012*(x-.5))
        mesh.update()
    return count

def surface(sc):
    import bpy
    touched=0
    for mat in bpy.data.materials:
        if not mat.node_tree:continue
        tag=mat.name.lower()
        tree=mat.node_tree
        node=tree.nodes.new
        link=tree.links.new
        bs=next((x for x in tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
        if bs is None:continue
        if 'reallithead' in tag:
            # Warm paper-white centre and a cool crescent on the left cheek.
            bs.inputs['Subsurface Weight'].default_value=0.
            tex=node('ShaderNodeTexCoord')
            sep=node('ShaderNodeSeparateXYZ')
            link(tex.outputs['Generated'],sep.inputs[0])
            ramp=node('ShaderNodeValToRGB')
            ramp.color_ramp.interpolation='EASE'
            a,b=ramp.color_ramp.elements
            a.position=.025;a.color=(.34,.28,.44,1)
            b.position=.195;b.color=(1.,.94,.896,1)
            link(sep.outputs['X'],ramp.inputs[0])
            link(ramp.outputs[0],bs.inputs['Base Color'])
            link(ramp.outputs[0],bs.inputs['Emission Color'])
            bs.inputs['Emission Strength'].default_value=.56
            continue
        if 'reallitface' in tag:
            bs.inputs['Emission Strength'].default_value=1.55
            continue
        if any(k in tag for k in ('stahlhelm','brodie','helmet','kepicloth')):
            bs.inputs['Roughness'].default_value=.63
            bs.inputs['Metallic'].default_value=.12
            if 'Coat Weight' in bs.inputs:bs.inputs['Coat Weight'].default_value=.09
        wood=any(k in tag for k in ('bark','plank','timber','trunk','wood','oak'))
        soil=any(k in tag for k in ('earth','clay','mud','soil','stone','strata','terrain','ground'))
        cloth=any(k in tag for k in ('sandbag','burlap','linen','uniform','torso'))
        if not (wood or soil or cloth):continue
        coord=node('ShaderNodeTexCoord')
        mul=node('ShaderNodeVectorMath');mul.operation='MULTIPLY'
        mul.inputs[1].default_value=(19,19,2.1) if wood else ((6.,6.,6.) if soil else (45.,39.,43.))
        link(coord.outputs['Object'],mul.inputs[0])
        noise=node('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value=1.
        noise.inputs['Detail'].default_value=3.5
        noise.inputs['Roughness'].default_value=.66
        link(mul.outputs[0],noise.inputs['Vector'])
        ramp=node('ShaderNodeValToRGB')
        a,b=ramp.color_ramp.elements
        a.position=.29;b.position=.71
        a.color=(.53,.455,.42,1.) if wood else (.57,.53,.55,1.)
        b.color=(1.32,1.24,1.16,1.) if wood else (1.18,1.14,1.13,1.)
        link(noise.outputs['Fac'],ramp.inputs[0])
        mix=node('ShaderNodeMixRGB');mix.blend_type='MULTIPLY'
        mix.inputs[0].default_value=.39 if cloth else .79
        base=bs.inputs['Base Color']
        if base.is_linked:link(base.links[0].from_socket,mix.inputs[1])
        else:mix.inputs[1].default_value=base.default_value[:]
        link(ramp.outputs[0],mix.inputs[2]);link(mix.outputs[0],base)
        bump=node('ShaderNodeBump')
        bump.inputs['Strength'].default_value=.19 if not cloth else .1
        bump.inputs['Distance'].default_value=.009 if wood else .005
        normal=bs.inputs['Normal']
        if normal.is_linked:link(normal.links[0].from_socket,bump.inputs['Normal'])
        link(noise.outputs['Fac'],bump.inputs['Height']);link(bump.outputs[0],normal)
        touched+=1
    return touched

def camera(sc,p):
    """Smooth location and shortest-arc rotations in camera space before rendering."""
    from mathutils import Quaternion,Vector
    cam=sc.camera
    # Round out the daytime cloud masses and break up straight horizon bands.
    if p.name in ('1b','4b','4c','5a','5f','6a','6c'):
        for node in sc.world.node_tree.nodes:
            if node.type=='MAPPING' and node.inputs['Scale'].default_value[1]>1.2:
                x,y,z=node.inputs['Scale'].default_value
                node.inputs['Scale'].default_value=(x*.86,y*.54,z)
            if node.type=='TEX_NOISE':
                node.inputs['Distortion'].default_value=.77
                node.inputs['Roughness'].default_value=.47
            if node.type=='MAP_RANGE':
                a,b=node.inputs['From Min'],node.inputs['From Max']
                if .435<a.default_value<.5 and .49<b.default_value<.57:
                    a.default_value-=.055;b.default_value+=.023
    take=[]
    for f in range(p.start,p.end+1):
        sc.frame_set(f)
        rot=cam.rotation_euler.to_quaternion() if cam.rotation_mode!='QUATERNION' else cam.rotation_quaternion.copy()
        take.append((cam.location.copy(),rot,math.log(cam.data.lens),cam.data.shift_x,cam.data.shift_y))
    sigma={'1a':5.3,'3':4.8,'4c':5.2,'5b':4.,'5d':5.5,'5f':6.4,'6a':3.4,'6c':3.7}.get(p.name,3.1)
    # On the eye insert the old camera teleported through the set.
    # Keep the medium framing until the FX reveal, then settle into a hold.
    if p.name=='5d':
        start=take[11];end=take[33]
        for j in range(12,len(take)):
            t=min(1.,(j-11)/9.)
            t=t*t*(3-2*t)
            # Exponential distance makes screen magnification change evenly.
            w=(1.-.235**t)/.765
            take[j]=(start[0].lerp(end[0],w),start[1].slerp(end[1],t),
                     start[2]*(1-t)+end[2]*t+.026*max(0.,(j-20)/22.),0.,0.)
        sigma=1.45
    if p.name=='5b':
        # Start moving in on the general before the map slam.
        a,b=take[44],take[-1]
        for j in range(45,len(take)):
            t=(j-44)/(len(take)-45)
            w=t*t*(3-2*t)
            take[j]=(a[0].lerp(b[0],w),a[1].slerp(b[1],w),*[x+(y-x)*w for x,y in zip(a[2:],b[2:])])
    prev=None
    for i,(pos,q,mm,x,y) in enumerate(take):
        f=i+p.start
        # Preserve exact endpoints, keep the actor and target on screen.
        radius=min(int(sigma*3),i,len(take)-i-1)
        weights=[math.exp(-.5*(j/sigma)**2) for j in range(-radius,radius+1)]
        total=sum(weights)
        p0=Vector((0.,0.,0.));r0=Vector((0.,0.,0.,0.))
        m0=x0=y0=0.
        for w,(v,r,m,xx,yy) in zip(weights,take[i-radius:i+radius+1]):
            w/=total
            p0+=v*w;r0+=Vector(r)*(w if r.dot(q)>0 else -w)
            m0+=m*w;x0+=xx*w;y0+=yy*w
        # Attenuate only the rigid shake, retaining a short impact cue.
        u=.90
        if p.name=='1a' and min(abs(f-k) for k in (8,25,70))<=3:u=.55
        cam.location=pos.lerp(p0,u)
        rot=q.slerp(Quaternion(r0.normalized()),u)
        if cam.rotation_mode=='QUATERNION':
            cam.rotation_quaternion=rot
            cam.keyframe_insert('rotation_quaternion',frame=f)
        else:
            prev=rot.to_euler(cam.rotation_mode,prev) if prev is not None else rot.to_euler(cam.rotation_mode)
            cam.rotation_euler=prev
            cam.keyframe_insert('rotation_euler',frame=f)
        cam.keyframe_insert('location',frame=f)
        if p.name=='5d':
            # The dolly carries the eye reveal. Spread optical change over
            # the entire insert instead of doubling the short forward surge.
            t=i/(len(take)-1)
            m0=take[0][2]+(take[-1][2]-take[0][2])*t*t*(3-2*t)
        cam.data.lens=math.exp(m0)
        cam.data.shift_x=x0;cam.data.shift_y=y0
        for path in ('lens','shift_x','shift_y'):cam.data.keyframe_insert(path,frame=f)
