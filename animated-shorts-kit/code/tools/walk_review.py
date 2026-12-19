"""Compare rendered camera and planted-foot traces for a single walking take."""
from pathlib import Path
import argparse, math, json

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def inspect(run):
    plan=read(run/"plan.json")
    traces=read(run/"stride.json")
    result=[]
    for segment in traces:
        folder=run/"proof"/segment["scene"]
        samples=read(folder/"camera.json")
        silhouettes={v["frame"]:v for v in read(folder/"silhouettes.json") if v["actor"]==segment["actor"]}
        frames=[row["frame"] for row in segment["frames"]]
        poses=[silhouettes[i] for i in frames]
        p=[samples[i]["pos"] for i in frames]
        t=[samples[i]["target"] for i in frames]
        angles=[math.atan2(a[0]-b[0],b[1]-a[1]) for a,b in zip(p,t)]
        arc=sum(math.remainder(b-a,math.tau) for a,b in zip(angles,angles[1:]))
        drift=segment["max_drift_mm"]
        cropped=[v["frame"] for v in poses if v["vertical_crop"]]
        heights=[round(v["actor_fraction"]*100,2) for v in poses]
        lifts={}
        for side in ("l","r"):
            z=[v[side]["ankle"][2] for v in segment["frames"]]
            lifts[side]=round(100*(max(z)-min(z)),2)
        result.append(dict(scene=segment["scene"],actor=segment["actor"],
            frames=len(frames),start=frames[0],stance_pairs=segment["stance_pairs"],
            peak_drift_mm=drift,ankle_excursion_cm=lifts,cropped=cropped,
            actor_height_percent=[min(heights),max(heights)],camera_arc_deg=round(math.degrees(arc),2),
            max_camera_speed_m_s=round(max(math.dist(a,b) for a,b in zip(p,p[1:]))*plan["fps"],3),
            review=bool(cropped or drift is None or drift>2)))
    if not result:raise ValueError("No stride trace available")
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("run",type=Path)
    run=parser.parse_args().run
    data=json.dumps(inspect(run),indent=2)
    (run/"walk_review.json").write_text(data,encoding="utf8")
    print(data)

