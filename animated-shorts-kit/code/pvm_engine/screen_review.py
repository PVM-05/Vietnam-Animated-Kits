"""Review the encoded, graded picture. Confidence failures are never counted as holds."""
import math
import cv2 as cv
import numpy as np
from .direction import need
from .schema import save_json

def background(prev,cur):
    h,w=cur.shape
    mask=np.full_like(cur,255)
    mask[h//5:4*h//5,w//5:4*w//5]=0
    p=cv.goodFeaturesToTrack(prev,180,.008,5,mask=mask)
    if p is None or len(p)<10:return None
    q,ok,err=cv.calcOpticalFlowPyrLK(prev,cur,p,None,winSize=(15,15),maxLevel=2)
    good=(ok.ravel()==1)&(err.ravel()<22)
    p,q=p[good,0],q[good,0]
    if len(p)<9:return None
    mat,inliers=cv.estimateAffinePartial2D(p,q,method=cv.RANSAC,ransacReprojThreshold=1.1)
    if mat is None or inliers.sum()<max(8,.54*len(p)):return None
    spread=np.ptp(p[inliers.ravel()==1],axis=0)
    if min(spread/[w,h])<.29:return None
    dx,dy=mat@[w/2,h/2,1]-[w/2,h/2]
    zoom=np.linalg.norm(mat[:,0])-1
    roll=math.atan2(mat[1,0],mat[0,0])
    return dict(dx=round(float(dx/w),6),dy=round(float(dy/h),6),zoom=round(float(zoom),6),
                roll=round(roll,6),support=int(inliers.sum()))

def spans(indices):
    start=prev=None
    for f in indices:
        if prev is not None and f!=prev+1:
            yield start,prev
            start=None
        if start is None:start=f
        prev=f
    if start is not None:yield start,prev

def audit(plan,scores,flow):
    fps=plan['fps']
    issues=[]
    windows=[]
    beats=[]
    skipped=0
    def flag(code,i,j,value=None):
        issues.append(dict(scene=s['id'],first=i,last=j,kind=code,value=value))
    for s in plan['scenes']:
        base=s['start']
        end=base+s['frames']
        first=base+max(1,skipped)
        skipped=s.get('pad',0)
        for a,b in spans(i for i in range(first,end) if scores[i]<=.22):
            if b-a+1>=math.ceil(.4*fps):flag('still',a-1,b)
        for interval in (.5,1):
            j=0
            while base+round(fps*j*interval)<end:
                lo=max(first,base+round(fps*j*interval))
                j+=1
                hi=min(end,base+round(fps*j*interval))
                if hi-lo<.65*fps*interval:continue
                delta=round(float(np.mean(scores[lo:hi]))*fps/30,3)
                windows.append(dict(scene=s['id'],first=lo,last=hi-1,seconds=interval,delta=delta))
                if delta<(.95 if lo<3*fps else .55):flag('quiet_hook' if lo<3*fps else 'quiet',lo,hi-1,delta)
        for b in s['beats']:
            lo=max(first,base+b['first'])
            hi=base+b['last']+1
            if hi<=lo:continue
            values={}
            hit=base+b['first']+round(b.get('hit',.5)*(b['frames']-1)) if b.get('impact') else -100
            for i in range(lo,hi):
                x=flow[i]
                if x is None:continue
                v=np.array([x['dx'],x['dy'],.5*x['zoom'],.5*x['roll']])*fps/30
                values[i]=v
                if abs(v[2])>.009 and i!=hit:flag('zoom_spike',i,i,round(x['zoom'],5))
                if i-1 in values and i!=hit and i-1!=hit:
                    prev=values[i-1]
                    if min(np.linalg.norm(prev),np.linalg.norm(v))>.003 and prev@v<-.6*np.linalg.norm(prev)*np.linalg.norm(v):
                        flag('reversal',i-1,i)
            coverage=len(values)/(hi-lo)
            if coverage<.6:flag('camera_uncertain',lo,hi-1,round(coverage,2))
            speed={i:float(np.linalg.norm(v)) for i,v in values.items()}
            for a,z in spans(i for i,v in speed.items() if v<.00032):
                if z-a+1>round(13*fps/30):flag('camera_hold',a,z)
            peaks=[]
            for a,z in spans(speed):
                if z-a+1<max(9,.5*fps):continue
                smooth=np.convolve([speed[i] for i in range(a,z+1)],np.ones(5)/5,'valid')
                floor=max(.0015,.45*max(smooth))
                previous=None
                for j in range(1,len(smooth)-1):
                    if smooth[j-1]<smooth[j]>=smooth[j+1] and smooth[j]>floor:
                        i=a+j+2
                        # Consecutive local maxima on one plateau are a single move.
                        if previous is None or (j-previous>.24*fps and
                                min(smooth[previous:j])<.76*min(smooth[previous],smooth[j])):
                            peaks.append(i)
                            previous=j
                        elif smooth[j]>smooth[previous]:
                            peaks[-1]=i
                            previous=j
                if np.mean(smooth)>.002 and np.std(smooth)<.06*np.mean(smooth):flag('linear_crawl',a,z)
            if len(peaks)>1:flag('multiple_peaks',peaks[0],peaks[-1],len(peaks))
            beats.append(dict(scene=s['id'],first=lo,last=hi-1,coverage=round(coverage,3),peaks=peaks))
    return dict(mean_absolute_luma_delta=scores,background=flow,windows=windows,beats=beats,review=issues)

def inspect(movie,plan,folder):
    cap=cv.VideoCapture(str(movie))
    fps=plan['fps']
    scores=[]
    flow=[]
    strip=[]
    pages=[]
    def flush():
        if not strip:return
        while len(strip)%5:strip.append(np.zeros_like(strip[0]))
        page=np.vstack([np.hstack(strip[j:j+5]) for j in range(0,len(strip),5)])
        name=f'strip_{len(pages)+1:03}.jpg'
        need(cv.imwrite(str(folder/name),page),'Cannot write strip')
        pages.append(name)
        strip.clear()
    try:
        need(cap.isOpened() and abs(cap.get(cv.CAP_PROP_FPS)-fps)<.05,'Invalid picture or FPS')
        while True:
            ok,image=cap.read()
            if not ok:break
            f=len(scores)
            h,w=image.shape[:2]
            scale=320/max(h,w)
            sample=cv.resize(image,(round(w*scale),round(h*scale)),interpolation=cv.INTER_AREA)
            gray=cv.cvtColor(sample,cv.COLOR_BGR2GRAY)
            thumb=cv.resize(gray,(48,80),interpolation=cv.INTER_AREA)
            scores.append(round(float(cv.absdiff(thumb,last).mean()),4) if f else 0.)
            flow.append(background(prev,gray) if f else None)
            prev,last=gray,thumb
            if f==round((len(pages)*20+len(strip))*fps/2) or f==plan['frames']-1:
                tile=cv.copyMakeBorder(sample,0,24,0,0,cv.BORDER_CONSTANT)
                cv.putText(tile,f'{f} / {f/fps:.2f}s',(5,len(tile)-6),cv.FONT_HERSHEY_SIMPLEX,.43,(245,245,245),1,cv.LINE_AA)
                strip.append(tile)
                if len(strip)==20:flush()
    finally:cap.release()
    need(len(scores)==plan['frames'] and len(scores)>1,'Incomplete visual review')
    flush()
    data=audit(plan,scores,flow)
    data['strips']=pages
    save_json(folder/'motion.json',data)
    return data

