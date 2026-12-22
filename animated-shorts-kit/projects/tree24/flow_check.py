from pathlib import Path
import numpy as np, cv2, json, sys
base=Path(__file__).parent
cv2.setNumThreads(3)
def motion(path,start):
    cap=cv2.VideoCapture(str(base/path))
    cap.set(cv2.CAP_PROP_POS_FRAMES,start)
    prev=None
    steps=[]
    for i in range(78):
        ok,bgr=cap.read()
        if not ok:raise RuntimeError((path,i))
        gray=cv2.cvtColor(cv2.resize(bgr,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
        if prev is not None:
            mask=np.zeros_like(gray)
            mask[55:212]=255
            mask[176:212,109:162]=0
            pts=cv2.goodFeaturesToTrack(prev,250,.004,6,mask=mask,blockSize=5)
            future,status,_=cv2.calcOpticalFlowPyrLK(prev,gray,pts,None,winSize=(23,23),maxLevel=3)
            back,valid,_=cv2.calcOpticalFlowPyrLK(gray,prev,future,None,winSize=(23,23),maxLevel=3)
            sel=((status*valid).ravel()==1)&(np.linalg.norm((back-pts)[:,0,:],axis=1)<1.4)
            flow=(future-pts)[sel,0,:]
            row={'frame':i+98,'count':len(flow)}
            if len(flow)>=6:
                row.update(dx=round(float(np.median(flow[:,0])),3),speed=round(float(np.median(np.linalg.norm(flow,axis=1))),3))
            steps.append(row)
        prev=gray
    cap.release()
    return steps
paths={'reference':('../tree155/Strangest-Tree-1080p-silent.mp4',98),'tree23':('../tree23/Tree23-Sun.mp4',0),'tree24':('Tree24-Weight.mp4',98)}
report={}
for name,(path,start) in paths.items():
    if not (base/path).exists():continue
    report[name]=rows=motion(path,start)
    for a,b in [(110,126),(127,143),(144,175)]:
        take=[r for r in rows if a<=r['frame']<=b and 'speed' in r]
        print(name,a,b,len(take), 'median dx, speed',np.round([np.median([r[k] for r in take]) for k in ('dx','speed')],2))
(base/'flow-check.json').write_text(json.dumps(report,indent=2))
