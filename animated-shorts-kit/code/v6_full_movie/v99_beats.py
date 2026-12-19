"""Short, independent look and motion tests on two selected beats only."""
from pathlib import Path
import bpy, sys, math, csv
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import v99_study as study
from v98_quality import quality, enhance, ease

OUT = HERE.parent / 'out' / 'v99' / 'beats'
GROUPS = {'reaction': range(224,233), 'pan': range(238,259)}
TARGET = Vector((5.95,24.5,4.475))

def pan(f):
    # Symmetric speed ramps and a linear centre.
    t = min(max((f-237)/22,0),1)
    ramp = 0.21
    if t < ramp:
        return t*t/(2*ramp*(1-ramp))
    if t > 1-ramp:
        return 1-(1-t)**2/(2*ramp*(1-ramp))
    return (t-ramp*.5)/(1-ramp)


def compose(sc):
    camera = sc.camera
    lens = camera.data
    camera.animation_data_clear()
    lens.animation_data_clear()
    lens.dof.aperture_fstop=5.6
    sc.render.motion_blur_shutter=.18
    # A separate wide camera arc. Place the near pair and the tree on different thirds.
    rows=[]
    for f in range(176,290):
        t=pan(f)
        drift=(f-176)/113
        pos=Vector((1.54+.74*drift+.76*t, -4.17-1.84*t, 3.10+.54*t))
        mm=18.6+1.55*drift+7.95*t
        x=.88-.058*drift-.301*t
        y=.489-.035*drift-.085*t
        theta=math.atan2(TARGET.x-pos.x,TARGET.y-pos.y)-math.atan((x-.5)*20.25/mm)
        pitch=math.atan((TARGET.z-pos.z)/math.hypot(TARGET.x-pos.x,TARGET.y-pos.y))-math.atan((.5-y)*36/mm)
        camera.location=pos
        camera.rotation_euler=(math.pi/2+pitch,0,-theta)
        lens.lens=mm
        lens.shift_x=lens.shift_y=0
        camera.keyframe_insert('location',frame=f)
        camera.keyframe_insert('rotation_euler',frame=f)
        lens.keyframe_insert('lens',frame=f)
        near=(pos-Vector((-.14,.08,2.34))).length
        focus=ease((f-238)/21)
        lens.dof.focus_distance=1/((1-focus)/near+focus/(pos-TARGET).length)
        lens.dof.keyframe_insert('focus_distance',frame=f)
    for f in list(GROUPS['reaction'])+list(GROUPS['pan']):
        sc.frame_set(f)
        coords=[world_to_camera_view(sc,camera,p) for p in (TARGET,Vector((-.68,.16,2.34)),Vector((.38,.02,2.34)))]
        rows.append([f,*[round(v,5) for c in coords for v in (c.x,1-c.y)]])
    with (OUT/'framing.csv').open('w',newline='') as file:
        out=csv.writer(file)
        out.writerow(['frame','tree_x','tree_y','left_x','left_y','right_x','right_y'])
        out.writerows(rows)


def atmosphere(sc):
    sc.view_settings.exposure=-.06
    data=bpy.data.objects
    data['V9_Shot2Sun'].data.energy=5.65
    data['V9_S2TrenchBounce'].data.color=(1,.78,.58)
    data['V9_S2TrenchBounce'].data.energy=83
    haze=data['V9_S2GoldenHaze']
    haze.location=(.7,4.4,2.65)
    haze.scale=(4.2,3.0,2.2)
    for obj in sc.objects:
        if obj.name.startswith('V9_S2FgLipBags') and obj.parent is None:
            obj.location.y-=.57
            obj.location.z+=.02
    # Remove non-story clutter from this wide view.
    for name in ('V9_S2Barrel','V9_S2TinCan','V9_S2Spade'):
        root=data.get(name)
        if root:
            for item in [root,*root.children_recursive]:
                item.hide_render=True
    for n in sc.world.node_tree.nodes:
        if n.type=='MAP_RANGE' and abs(n.inputs['From Min'].default_value-.42)<.005:
            n.inputs['From Min'].default_value=.443
            n.inputs['From Max'].default_value=.492
        if n.type=='MAPPING' and abs(n.inputs['Scale'].default_value[0]-.58)<.01:
            n.inputs['Scale'].default_value=(.72,1.12,1)
    study.grass()


def main():
    mode=sys.argv[-1]
    picks={'review':[226,248,258], 'beats':[*GROUPS['reaction'],*GROUPS['pan']]}[mode]
    dest=OUT/mode
    dest.mkdir(parents=True,exist_ok=True)
    sc=study.build(hold_reaction=True)
    quality(sc,540 if mode=='review' else 1080,20 if mode=='review' else 32)
    enhance(sc)
    atmosphere(sc)
    compose(sc)
    for f in picks:
        sc.frame_set(f)
        sc.render.filepath=str(dest/f'f{f:04d}.png')
        bpy.ops.render.render(write_still=True)
        print('BEAT_OK',f,flush=True)

if __name__=='__main__':
    main()
