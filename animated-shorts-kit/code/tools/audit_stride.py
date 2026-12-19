"""Measure planted ankle drift from actual evaluated Blender curves, without rendering."""
import sys,json,math
from pathlib import Path
import bpy
from mathutils import Vector
from tempfile import TemporaryDirectory
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pvm_engine import flow_blender as fb

def inspect(scene,plan,temp):
    fps=plan['fps']
    sc=fb.light_cel.setup_v12_cycles_rtx(None,w=270,h=480,samples=1)
    sc.render.fps=fps
    sc.frame_start=0
    sc.frame_end=scene["frames"]+scene["pad"]-1
    light=fb.light_cel.setup_v12_lighting(scene["light"],with_cloud_gobo=False)
    cast={k:fb.actor(k,s,light,temp,scene.get("director",False)) for k,s in scene["cast"].items()}
    _,poses,_=fb.tracks(scene,fps)
    fb.animate(scene,cast,{},fps)
    results=[]
    for key,ch in cast.items():
        for b in scene["beats"]:
            act=b["actions"].get(key,{})
            if act.get("pose")!="walk":continue
            last={}
            slips=[]
            frames=[]
            for f in range(b["first"],b["last"]+1):
                sc.frame_set(f)
                bpy.context.view_layer.update()
                cycle=poses[key][f][2]
                sample={"frame":f}
                for side,shift in (("l",0),("r",.5)):
                    o=ch["v9"]["leg_"+side]["obj"]
                    point=o.matrix_world@Vector(o.data.splines[0].points[2].co[:3])
                    planted=(cycle+shift)%1>=.5
                    sample[side]=dict(ankle=list(point),stance=planted)
                    if planted and side in last:
                        slips.append((point-last[side]).xy.length)
                    if planted:last[side]=point
                    else:last.pop(side,None)
                frames.append(sample)
            results.append(dict(scene=scene["id"],actor=key,start=b["first"],frames=frames,
                    stance_pairs=len(slips),max_drift_mm=max(slips)*1000 if slips else None,
                    mean_drift_mm=sum(slips)*1000/len(slips) if slips else None))
    return results

if __name__=="__main__":
    run=Path(sys.argv[sys.argv.index("--")+1]).resolve()
    plan=json.loads((run/"plan.json").read_text(encoding="utf8"))
    results=[]
    with TemporaryDirectory() as tmp:
        for scene in plan["scenes"]:
            if any(a.get("pose")=="walk" for b in scene["beats"] for a in b["actions"].values()):
                results.extend(inspect(scene,plan,Path(tmp)))
    (run/"stride.json").write_text(json.dumps(results,indent=2),encoding="utf8")
    for record in results: print("ANKLE",record["actor"],record["stance_pairs"],record["max_drift_mm"])

