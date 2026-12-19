"""Read two local vertical videos on the preview clock. Export measurements only."""
import argparse,json,math,subprocess
from pathlib import Path
import cv2 as cv
import numpy as np

def portrait(gray,hsv):
    # Approximate visible pale face region and contiguous outline. Reject open sky.
    mask=np.uint8((hsv[:,:,1]<64)&(gray>159))*255
    contours,_=cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    for c in sorted(contours,key=cv.contourArea,reverse=True):
        x,y,w,h=cv.boundingRect(c)
        if min(w,h)<21 or not .76<w/h<2.4 or h>225 or min(x,y,270-x-w,480-y-h)<4:continue
        if cv.contourArea(c)<.52*w*h:continue
        inside=np.zeros_like(gray)
        cv.drawContours(inside,[c],0,255,-1)
        dark=(gray<83)
        if not .012<dark[inside>0].mean()<.28:continue
        thickness=[]
        for row in range(y+round(.27*h),y+round(.77*h)):
            span=np.flatnonzero(inside[row])
            if not len(span):continue
            for direction,start in [(-1,span[0]),(1,span[-1])]:
                line=dark[row,start+direction::direction][:max(4,w//7)]
                hits=np.flatnonzero(line)
                if len(hits) and hits[0]<3:
                    width=int(np.cumprod(line[hits[0]:]).sum())
                    # Require a visible outer edge. A solid shadow or black background
                    # cannot be distinguished from a long ink run.
                    if hits[0]+width<len(line) and width<=max(3,w*.095):
                        thickness.append(width)
        if len(thickness)<.22*h:continue
        center=cv.moments(c)
        offset=(center["m10"]/center["m00"]-x-w/2)/w
        return dict(box=[x,y,w,h],face_fraction=h/480,ink_px=float(np.median(thickness)),
                    contour_offset=offset,white=float(gray[mask.astype(bool)&(inside>0)].mean()))
    return None

def measure(img,old):
    color=cv.resize(img,(270,480),interpolation=cv.INTER_AREA)
    gray=cv.cvtColor(color,cv.COLOR_BGR2GRAY)
    hsv=cv.cvtColor(color,cv.COLOR_BGR2HSV)
    face=portrait(gray,hsv)
    area=np.ones_like(gray,np.uint8)*255
    area[310:385]=0
    if face:
        x,y,w,h=face['box']
        area[max(0,y-h//2):min(480,y+4*h),max(0,x-w//3):x+w+w//3]=0
    visible=area>0
    result=dict(face=face,luma=float(gray.mean()),contrast=float(gray.std()),saturation=float(hsv[:,:,1].mean()),
                background_edges=float((cv.Canny(gray,70,140)[visible]>0).mean()) if visible.any() else None,
                camera_px=None,zoom=None,change=None,motion_px=None)
    if old is not None:
        result["change"]=float(cv.absdiff(gray,old).mean())
        corners=cv.goodFeaturesToTrack(old,200,.012,6,mask=area)
        if corners is not None and len(corners)>9:
            points,status,err=cv.calcOpticalFlowPyrLK(old,gray,corners,None)
            keep=((status==1)&(err<22)).ravel()
            p,q=corners[keep].reshape(-1,2),points[keep].reshape(-1,2)
            if len(p)>=10:
                aff,ok=cv.estimateAffinePartial2D(p,q,method=cv.RANSAC,ransacReprojThreshold=2.0)
                if aff is not None and ok.sum()>=max(9,.48*len(p)):
                    result["camera_px"]=float(np.linalg.norm(aff@[135,240,1]-[135,240]))
                    result["zoom"]=float(np.linalg.norm(aff[0,:2]))
        flow=cv.calcOpticalFlowFarneback(old[:310],gray[:310],None,.5,3,13,3,5,1.1,0)
        result["motion_px"]=float(np.percentile(np.linalg.norm(flow,axis=2),90))
    return gray,result

def read(path,start,count,rate):
    stream=cv.VideoCapture(str(path))
    fps=stream.get(cv.CAP_PROP_FPS)
    if not stream.isOpened() or start<0 or not fps:raise ValueError(path)
    stream.set(cv.CAP_PROP_POS_FRAMES,round(start*fps))
    frames=[]
    idx=-1
    old=None
    for i in range(count):
        while idx<round(i*fps/rate):
            ok,img=stream.read()
            if not ok:raise ValueError("Video shorter than requested interval")
            idx+=1
        if abs(img.shape[1]/img.shape[0]-9/16)>.025:raise ValueError("Use a portrait clip")
        old,data=measure(img,old)
        data.update(frame=i,source_frame=idx+round(start*fps))
        frames.append(data)
    stream.release()
    return frames

def stats(rows):
    def avg(values):
        return round(float(np.mean(values)),4) if values else None
    out={k:avg([r[k] for r in rows if r[k] is not None]) for k in
         ("luma","contrast","saturation","camera_px","motion_px","background_edges")}
    faces=[r["face"] for r in rows if r["face"]]
    out.update(face_samples=len(faces),camera_samples=sum(r["camera_px"] is not None for r in rows),
               possible_cuts=[r["frame"] for r in rows if (r["change"] or 0)>45])
    out.update({k:avg([r[k] for r in faces]) for k in ("face_fraction","ink_px","contour_offset","white")})
    return out

def main():
    p=argparse.ArgumentParser()
    p.add_argument("run",type=Path)
    p.add_argument("reference",type=Path)
    p.add_argument("--start",type=float,default=0)
    p.add_argument("--visual",action="store_true")
    a=p.parse_args()
    mode="visual" if a.visual else "preview"
    plan=json.loads((a.run/"plan.json").read_text(encoding="utf8"))
    fps=plan["fps"]
    result={"fps":fps,"units":"270x480 pixels, per preview frame","reference_start":a.start}
    for label,path,start in [(mode,a.run/mode/(mode+".mp4"),0),("reference",a.reference,a.start)]:
        rows=read(path,start,plan["frames"],fps)
        result[label]=dict(summary=stats(rows),frames=rows)
        print(label,stats(rows))
    voice=a.run/"voice.wav"
    if not a.visual and voice.exists():
        pcm=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",str(voice),"-ac","1","-ar",str(400*fps),"-f","s16le","-"]),dtype="<i2")
        timing=[]
        for scene in plan["scenes"]:
            for beat in scene["beats"]:
                f=scene["start"]+beat["first"]
                samples=pcm[f*400:(f+beat["frames"])*400]
                active=np.flatnonzero(np.abs(samples.astype(float))>350)
                timing.append(dict(frame=f,focus=beat["focus"],speech_onset_ms=round(active[0]*1000/(400*fps)) if active.size else None))
        result["beat_audio"]=timing
    (a.run/("visual_study.json" if a.visual else "frame_study.json")).write_text(json.dumps(result,ensure_ascii=False,allow_nan=False),encoding="utf8")

if __name__=="__main__":main()
