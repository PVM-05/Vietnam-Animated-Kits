"""Compare evaluated Blender hand curves to the actual handle and fruit transforms."""
import json,sys
from pathlib import Path
from tempfile import TemporaryDirectory
import bpy
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pvm_engine import flow_blender as fb, backdrop
from pvm_engine.social import clock

def inspect(scene,plan,tmp):
    fps=plan['fps']
    sc=fb.light_cel.setup_v12_cycles_rtx(None,w=270,h=480,samples=1)
    sc.render.fps=fps
    sc.frame_start=0
    sc.frame_end=scene["frames"]+scene["pad"]-1
    light=fb.light_cel.setup_v12_lighting(scene["light"],with_cloud_gobo=False)
    backdrop.build(scene,sc,fps,([],[],[]))
    cast={k:fb.actor(k,s,light,tmp,True) for k,s in scene['cast'].items()}
    fb.animate(scene,cast,{},fps)
    for k,a in scene['cast'].items():
        if not a.get('chore'):continue
        root=sc.objects[k+' work area']
        objects=sorted(root.children,key=lambda o:o.name)
        fruit=[o for o in objects if o.name.split('.')[0]=='Orange']
        errors=[]
        d=a.get("exchange")
        if d:
            sender=sc.objects[scene['pass_fruit'][0]+' work area']
            shared=next(o for o in sender.children if o.name.split('.')[0]=='Orange')
        def hand(side):
            limb=cast[k]['v9']['arm_'+side]['obj']
            return limb.matrix_world@Vector(limb.data.splines[0].points[2].co[:3])
        for f in range(scene["frames"]):
            sc.frame_set(f)
            bpy.context.view_layer.update()
            if a['chore']=='sweep':
                shaft=next(o for o in objects if o.name.startswith('Bamboo handle'))
                x,y=[shaft.matrix_world@Vector((0,0,z)) for z in (-.6,.6)]
                if d and f/fps>=d['catch']:
                    errors.append((shared.matrix_world.translation-hand('r')).length)
                for side in (('l',) if d and f/fps>d['release']-.28 else ('l','r')):
                    p=hand(side)
                    u=max(0,min(1,(p-x).dot(y-x)/(y-x).length_squared))
                    errors.append((p-x.lerp(y,u)).length)
            else:
                if d:
                    if d['release']-.87<=f/fps<=d['release']:
                        errors.append((shared.matrix_world.translation-hand('r')).length)
                    continue
                t=clock(a,f/fps)
                if 0<=t<8.16 and .42<=t%2.04<=1.4:
                    target=fruit[int(t/2.04)].matrix_world.translation
                    errors.append((target-hand('r')).length)
        yield dict(scene=scene['id'],actor=k,chore=a['chore'],samples=len(errors),
                   max_mm=max(errors)*1000 if errors else None,
                   status=('PASS' if max(errors)<.002 else 'FAIL') if errors else 'NOT_SAMPLED')

if __name__=='__main__':
    run=Path(sys.argv[sys.argv.index("--")+1]).resolve()
    plan=json.loads((run/'plan.json').read_text(encoding='utf8'))
    with TemporaryDirectory() as tmp:
        records=[row for scene in plan['scenes'] if any(a.get('chore') for a in scene.get('cast',{}).values())
                 for row in inspect(scene,plan,Path(tmp))]
    print('MARKET_GRIPS',records)
    (run/'market_grips.json').write_text(json.dumps(records,indent=2),encoding='utf8')
    if not records or any(r['status']!='PASS' for r in records):raise ValueError('Check market_grips.json')

