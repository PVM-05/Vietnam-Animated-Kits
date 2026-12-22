"""V18. Shared analytic paths, sub-shot diagnostics and camera-relative portrait controls."""
import math
from .direction import need

def travel(yaw,turn,length,t):
    theta=yaw+turn*t
    if abs(turn)<1e-7:return length*t*math.sin(yaw),-length*t*math.cos(yaw),theta
    r=length/turn
    return r*(math.cos(yaw)-math.cos(theta)),r*(math.sin(yaw)-math.sin(theta)),theta

def foot_path(phase,side,stride,lift,heading,turn,cycles):
    # Half cycles alternate support. Interpolate only the shoe in flight.
    k=phase*2
    start=math.floor((k-(side>0))/2)*2+(side>0)
    f=k-start
    def plant(j):
        step=min(cycles*2,max(0,j-.5))
        x,y,a=travel(heading,turn,4*stride*cycles,step/(2*cycles))
        return x+side*.177*math.cos(a),y+side*.177*math.sin(a),a
    p,q=plant(start),plant(start+2)
    u=min(1,f)
    w=u**3*(10+u*(-15+6*u))
    a,b,target=[v+(z-v)*w for v,z in zip(p,q)]
    x,y,angle=travel(heading,turn,4*stride*cycles,k/(2*cycles))
    h=math.sin(math.pi*u)**2
    return ((a-x)*math.cos(angle)+(b-y)*math.sin(angle)+side*.013*h,
            (b-y)*math.cos(angle)-(a-x)*math.sin(angle),.015+lift*h),target-angle

def camera_metrics(samples,fps):
    need(len(samples)>0,'No camera samples')
    def unit(a):
        d=math.hypot(*a)
        need(d>1e-9,'Degenerate camera basis')
        return [x/d for x in a]
    def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
    def basis(s):
        f=unit([b-a for a,b in zip(s['pos'],s['target'])])
        r=unit(cross(f,(0,0,1) if abs(f[2])<.999999 else (0,1,0)))
        u=cross(r,f)
        t=math.radians(s.get('roll',0))
        r=[x*math.cos(t)+y*math.sin(t) for x,y in zip(r,u)]
        return r,cross(r,f),f
    def diff(v):return [[(y-x)*fps for x,y in zip(p,q)] for p,q in zip(v,v[1:])]
    v=diff([s['pos'] for s in samples])
    a=diff(v)
    j=diff(a)
    matrices=[basis(s) for s in samples]
    angles=[math.degrees(math.acos(max(-1,min(1,(sum(x*y for u,w in zip(m,n) for x,y in zip(u,w))-1)/2)))) for m,n in zip(matrices,matrices[1:])]
    result=dict(speed=[math.hypot(*x) for x in v],accel=[math.hypot(*x) for x in a],
                jerk=[math.hypot(*x) for x in j],degrees=angles,review=[])
    for k,shift in [('jerk',3),('degrees',1)]:
        values=result[k]
        tol=.1 if k=='degrees' else max(.01,.05*max(values,default=0))
        for i in range(1,len(values)-1):
            if values[i]-max(values[i-1],values[i+1])>tol:result['review'].append(dict(frame=i+shift,kind=k))
    return result

def cheek_keys(ch):
    head=ch['head_mesh']
    if not head.data.shape_keys:head.shape_key_add(name='Basis',from_mix=False)
    pair=[]
    for sign in (-1,1):
        key=head.shape_key_add(name='Cheek '+str(sign),from_mix=False)
        for v in key.data:
            x,y,z=v.co
            weight=math.exp(-((z+.068)/.126)**2)*max(0,sign*x/.35)**1.3
            v.co.x+=sign*.029*weight
            v.co.y-=.017*weight
        pair.append(key)
    return pair

def observe(sc,cam,chars,keys,f,project,feet,stats):
    from mathutils import Vector
    for k,ch in chars.items():
        head=ch['head_mesh']
        local=head.matrix_world.inverted_safe()@cam.matrix_world.translation
        turn=local.x/max(.001,math.hypot(local.x,local.y))
        for sign,key in zip((-1,1),keys[k]):
            key.value=max(0,-sign*turn)**1.5
            key.keyframe_insert('value',frame=f)
        # Use corresponding heel and toe points under the CURRENT camera.
        for side in ('l','r'):
            shoe=ch['v12']['shoe_'+side]
            tag=k+':'+side
            planted=abs(shoe.rotation_euler.x)<.0005 and shoe.location.z<.045
            if not planted:
                feet.pop(tag,None)
                continue
            points=[shoe.matrix_world@Vector((0,y,0)) for y in (-.13,.07)]
            if tag in feet:
                for p,q in zip(feet[tag],points):
                    a,b=project(sc,cam,p),project(sc,cam,q)
                    if min(a.z,b.z)>0 and 0<b.x<1 and 0<b.y<1:
                        drift=math.hypot((a.x-b.x)*1080,(a.y-b.y)*1920)
                        stats['samples']+=1
                        if drift>stats['max_px']:stats.update(max_px=drift,worst=f,shoe=tag)
            else:feet[tag]=points
        if f%6==0:
            pts=[project(sc,cam,head.matrix_world@v.co) for v in head.data.vertices]
            xs=[p.x for p in pts]; ys=[1-p.y for p in pts]
            stats['heads'].append(dict(frame=f,actor=k,turn=turn,rect=[min(xs),min(ys),max(xs),max(ys)],
                ratio=(max(xs)-min(xs))*sc.render.resolution_x/max(.0001,(max(ys)-min(ys))*sc.render.resolution_y)))


def face_light(movie,plan,folder):
    """Estimate ink coverage and paired light on bright cheek pixels inside a tracked head ROI."""
    import cv2 as cv
    import numpy as np
    from .schema import load_json,save_json
    todo={}
    for scene in plan['scenes']:
        data=load_json(folder/scene['id']/'performance.json',{})
        for head in data.get('heads',[]):
            if head['frame']<scene['frames']:
                todo.setdefault(scene['start']+head['frame'],[]).append(head)
    if not todo:return
    cap=cv.VideoCapture(str(movie))
    records=[]
    try:
        for frame in range(max(todo)+1):
            need(cap.grab(),'Cannot inspect portrait')
            if frame not in todo:continue
            ok,image=cap.retrieve()
            need(ok,'Missing portrait frame')
            h,w=image.shape[:2]
            for head in todo[frame]:
                a,b,c,d=head['rect']
                x0,y0,x1,y1=round(a*w),round(b*h),round(c*w),round(d*h)
                row=dict(actor=head['actor'],frame=frame,aspect=head['ratio'],turn=head['turn'],state='NO_SAMPLE')
                records.append(row)
                if x0<0 or y0<0 or x1>w or y1>h or min(x1-x0,y1-y0)<26:continue
                roi=image[y0:y1,x0:x1,::-1].astype(float)/255.
                lum=np.where(roi<.081,roi/4.5,((roi+.099)/1.099)**(1/.45))@[.2126,.7152,.0722]
                H,W=lum.shape
                gains=[];ink=[]
                for scan in lum[round(H*.46):round(H*.76)]:
                    bright=np.flatnonzero(scan>.42)
                    if len(bright)<W*.3:continue
                    for pixels in (scan,scan[::-1]):
                        i=np.argmax(pixels>.42)
                        if i>.28*W:continue
                        inside=np.median(pixels[i+round(.08*W):i+round(.16*W)])
                        if inside>.42:
                            gains.append(pixels[i+1]/inside-1)
                            ink.append(int((pixels[:i]<.09).sum()))
                if len(gains)>=6:
                    row.update(state='ESTIMATE',gain_pct=round(float(np.median(gains))*100,2),
                               ink_px=round(float(np.median(ink)),2),pairs=len(gains))
    finally:cap.release()
    save_json(folder/'portrait.json',records)

