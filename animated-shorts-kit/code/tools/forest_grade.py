"""Optional canopy grade for a silent visual run. Preserve the original grade."""
from pathlib import Path
import argparse,subprocess,json

CANOPY=("format=yuv444p,eq=saturation=.60:gamma=1.21,"
        "curves=all='0/0.018 0.075/0.124 0.22/0.345 0.42/0.565 0.74/0.821 1/0.986',"
        "colorbalance=rs=.015:gs=.005:bs=.025:rh=.020:bh=-.016,"
        "vignette=angle=PI/11,format=yuv420p")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("run",type=Path)
    run=p.parse_args().run
    visual=run/"visual"
    plan=json.loads((run/"plan.json").read_text(encoding="utf8"))
    if not json.loads((visual/"report.json").read_text(encoding="utf8"))["ok"]:
        raise ValueError("Check scene results first")
    tmp=visual/"canopy.tmp.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(visual/"draft.mp4"),"-an","-vf",CANOPY,
                    "-c:v","libx264","-crf","15","-movflags","+faststart",str(tmp)],check=True)
    info=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-of","json",str(tmp)]))["streams"]
    if len(info)!=1 or info[0]["codec_type"]!="video" or int(info[0]["nb_read_frames"])!=plan["frames"]:
        raise ValueError("Stream mismatch")
    tmp.replace(visual/"canopy.mp4")

if __name__=="__main__":main()
