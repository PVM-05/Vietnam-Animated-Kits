"""Measure reference palette and motion without writing any source pictures."""
from pathlib import Path
import cv2
import numpy as np
import csv
from v10_plan import SCENES

REF=Path('E:/remotion-tmp/study_tree/all_frames')
PRIVATE=Path(__file__).resolve().parents[2]/'reference'/'private-study'
if not (REF/'f_0000.jpg').exists() or not (REF/'f_1999.jpg').exists():
    REF=PRIVATE/'tree-v10-study'
ROOT=Path(__file__).resolve().parents[1]/'out'/'v10'

def ensure_reference(frames):
    import subprocess
    missing=[f for f in frames if not (REF/f'f_{f:04d}.jpg').is_file()]
    if not missing:return
    if REF.parent!=PRIVATE:raise FileNotFoundError(missing)
    REF.mkdir(exist_ok=True)
    source=PRIVATE/'The Strangest Tree of World War I_1080p.mp4'
    select='+'.join(f'eq(n,{f})' for f in missing)
    subprocess.run(['ffmpeg','-v','error','-n','-i',str(source),'-an','-vf',
                    f"select='{select}',scale=270:480",'-fps_mode','passthrough',
                    '-frame_pts','1','-q:v','2',str(REF/'f_%04d.jpg')],check=True)

def stats(bgr):
    rgb=cv2.resize(bgr,(270,480),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255
    # Keep the caption band out of both populations.
    crop=np.concatenate((rgb[:295],rgb[371:]),axis=0)
    y=crop@np.array([.2126,.7152,.0722],np.float32)
    sat=(crop.max(2)-crop.min(2)).mean()
    red,green,blue=crop.mean((0,1))
    return np.array([y.mean(),*np.percentile(y,[5,95]),sat,red-blue,green-(red+blue)*.5]),y

def measure():
    movie=cv2.VideoCapture(str(PRIVATE/'The Strangest Tree of World War I_1080p.mp4')) if REF.parent==PRIVATE else None
    ROOT.mkdir(exist_ok=True,parents=True)
    tmp=ROOT/'reference.tmp'
    with tmp.open('w',newline='') as fd:
        table=csv.writer(fd)
        table.writerow(['frame','scene','luma','p05','p95','chroma','warm','green','delta'])
        for s in SCENES:
            previous=None
            for f in range(s.start,s.end+1):
                frame=movie.read()[1] if movie is not None else cv2.imread(str(REF/f'f_{f:04d}.jpg'))
                if frame is None: raise FileNotFoundError(f)
                values,y=stats(frame)
                delta=np.mean(abs(y-previous)) if previous is not None else 0
                table.writerow([f,s.name,*np.round(values,6),round(float(delta),6)])
                previous=y
    if movie is not None:movie.release()
    tmp.replace(ROOT/'reference.csv')

if __name__=='__main__':
    measure()
