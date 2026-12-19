"""Clip-level daylight correction from frame_study --visual. Keeps the existing master."""
import json,sys,subprocess
from pathlib import Path
import cv2 as cv
from statistics import mean

def measure(file):
    cap=cv.VideoCapture(str(file))
    l,c,s=[],[],[]
    while True:
        ok,img=cap.read()
        if not ok:break
        gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
        l.append(float(gray.mean()))
        c.append(float(gray.std()))
        s.append(float(cv.cvtColor(img,cv.COLOR_BGR2HSV)[:,:,1].mean()))
    cap.release()
    return dict(frames=len(l),luma=mean(l),contrast=mean(c),saturation=mean(s))

def fit(run):
    stats=json.loads((run/'visual_study.json').read_text(encoding='utf8'))
    ref=stats['reference']['summary']
    directory=run/'visual'
    src=directory/'visual.mp4'
    old=measure(src)
    clamp=lambda a,m,M:min(M,max(m,a))
    # Match the clip as a whole. No frame-dependent corrections or reference pixels.
    c=clamp(ref['contrast']/max(1,old['contrast']),.85,1.1)
    b=clamp((ref['luma']-127.5-c*(old['luma']-127.5))/290,-.08,.08)
    s=clamp(ref['saturation']/max(1,old['saturation']),.91,1.23)
    dest=directory/'daylight.mp4'
    for _ in range(2):
        vf=f'eq=contrast={c}:brightness={b}:saturation={s}'
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(src),'-an','-vf',vf,'-pix_fmt','yuv420p','-c:v','libx264','-crf','13','-movflags','+faststart',str(dest)],check=True)
        new=measure(dest)
        if new['frames']!=old['frames']:raise ValueError('Frame mismatch')
        b=clamp(b+(ref['luma']-new['luma'])/290,-.08,.08)
        s=clamp(s*ref['saturation']/max(new['saturation'],1),.91,1.23)
    report=dict(original=old,goal={k:ref[k] for k in ('luma','contrast','saturation')},result=new,filter=vf)
    print(report)
    (directory/'daylight.json').write_text(json.dumps(report,indent=2),encoding='utf8')

if __name__=='__main__':fit(Path(sys.argv[1]))

