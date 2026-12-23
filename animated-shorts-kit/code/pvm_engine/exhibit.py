"""Optional GPU tabletop sets within the existing flow timeline."""
from .direction import need,ident
from .schema import save_json
from .performance import camera_metrics
from pathlib import Path
import subprocess,math

def compile_exhibit(doc):
    cursor=0
    caps=[]
    ids=set()
    for i,s in enumerate(doc['scenes']):
        key=ident(s['id'])
        need(key not in ids and s['start']==cursor,'Exhibit timeline mismatch')
        ids.add(key)
        start=cursor
        n=s['frames']
        need(n>=12 and s['set'] in ('pass','map','gallery'),'Invalid set')
        checks={0,n//2,n-1}
        beats=[]
        for line in s['cards']:
            a,z,words=line
            need(a==cursor and a<z<=start+n,'Invalid exhibit card')
            caps.append(dict(text=words,start=a/doc['fps'],end=z/doc['fps']))
            beats.append(dict(first=a-start,last=z-1-start,frames=z-a,line=words,actions={},lens=dict(path=key),shot='exhibit',focus='object'))
            checks.add((a+z)//2-start)
            cursor=z
        need(cursor==start+n,'Missing caption interval')
        path=s['path']
        need(path[0][0]==0 and path[-1][0]==n-1 and all(len(x)==8 and 12<=x[7]<=95 for x in path)
             and all(a[0]<b[0] for a,b in zip(path,path[1:])),'Invalid shot path')
        tr='end' if i==len(doc['scenes'])-1 else s.get('transition','dissolve')
        s.update(exhibit=True,beats=beats,checks=sorted(checks),transition=tr,pad=round(7*doc['fps']/30) if tr=='dissolve' else 0)
    need(sum(s['transition']=='cut' for s in doc['scenes'])<=2,'Too many cuts')
    doc.update(cues=[],caps=caps,frames=cursor,version=18,warnings=[],max_cuts=2)
    return doc

def camera(s,f):
    if not s.get("glide"):
        return hermite(s,f)
    # Filter the dolly and aim together. Average lens magnification in log
    # space so an orbit cannot inadvertently close the subject distance.
    end=s["frames"]-1
    f0=min(end,max(0,f))
    radius=min(18,f0,end-f0)
    samples=[hermite(s,f0+k) for k in range(-radius,radius+1)]
    weights=[math.exp(-.5*(k/8.5)**2) for k in range(-radius,radius+1)]
    def mean(items):
        return sum(x*w for x,w in zip(items,weights))/sum(weights)
    aim=[mean(a["target"][i] for a in samples) for i in range(3)]
    vec=[mean(a["pos"][i]-a["target"][i] for a in samples) for i in range(3)]
    lens=mean(a["fov"] for a in samples)
    size=math.exp(mean(math.log(math.dist(a["pos"],a["target"])*math.tan(math.radians(a["fov"]*.5))) for a in samples))
    scale=size/(max(math.hypot(*vec),1e-8)*math.tan(math.radians(lens*.5)))
    return dict(frame=f,pos=[a+b*scale for a,b in zip(aim,vec)],target=aim,fov=lens,roll=0)

def hermite(s,f):
    path=s['path']
    for j,(a,b) in enumerate(zip(path,path[1:])):
        if f<=b[0]:break
    t=min(1,max(0,(f-a[0])/(b[0]-a[0])))
    # Continuous Hermite velocities at interior anchors.
    l,r=path[max(0,j-1)],path[min(len(path)-1,j+2)]
    d=b[0]-a[0]
    def coord(i):
        m=(b[i]-l[i])*d/(b[0]-l[0])*(.32 if l is a else .76)
        n=(r[i]-a[i])*d/(r[0]-a[0])*(.32 if r is b else .76)
        return a[i]+(b[i]-a[i])*t*t*(3-2*t)+t*(1-t)*((1-t)*m-t*n)
    return dict(frame=f,pos=list(map(coord,(1,2,3))),target=list(map(coord,(4,5,6))),fov=coord(7),roll=0)

def render_set(run,plan,mode):
    from .tabletop import Table
    from .flow_qa import GATES,gate_result
    from .workflow import report,motion_review
    from .titles import captions
    from PIL import Image
    import numpy as np
    import cv2
    need(mode in ('proof','visual'),'Exhibit supports proof and silent visual')
    dest=run/mode
    dest.mkdir(exist_ok=True)
    w,h=plan['resolution']
    fps=plan['fps']
    stage=Table(w,h,plan.get('company')=='827')
    out=dest/'visual.mp4'
    pipe=None
    if mode=='visual':
        pipe=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
    prev=None
    try:
        for s in plan['scenes']:
            root=dest/s['id']
            root.mkdir(exist_ok=True)
            n=s['frames']
            poses=[camera(s,i) for i in range(n+s['pad'])]
            errors=[]
            for i in (range(n) if pipe else s['checks']):
                frame=s['start']+i
                pic=stage.frame(s,poses[i],frame)
                if prev and i<prev['pad']:
                    mix=(i+1)/(prev['pad']+1) if pipe else 1.
                    old=stage.frame(prev,camera(prev,prev['frames']-1),frame-1-i)
                    pic=cv2.addWeighted(old,1-mix,pic,mix,0)
                captions(pic,s,frame)
                if i in s['checks']:
                    if pic.std()<8:errors.append(f'blank frame {i}')
                    Image.fromarray(pic).save(root/f'{i:06}.png')
                if pipe:pipe.stdin.write(pic.tobytes())
            save_json(root/'camera.json',poses)
            if pipe:save_json(root/'performance.json',dict(camera=camera_metrics(poses[:n],fps)))
            checks=dict.fromkeys(GATES,'NOT_APPLICABLE')
            checks['G9_RICKS_PROFILE']=errors+(['invalid path'] if any(math.dist(p['pos'],p['target'])<.05 for p in poses) else [])
            rec=gate_result(s['id'],checks)
            rec.update(camera_frames=len(poses),scope='exhibit path and sample integrity only')
            save_json(root/'gates.json',rec)
            print(s['id'],n,flush=True)
            prev=s
    finally:
        if pipe:
            pipe.stdin.close()
            need(pipe.wait()==0,'Encoding failed')
    need(report(run,plan,mode)['ok'],'Review failed')
    if pipe:
        findings=motion_review(out,plan)
        save_json(dest/'media.json',dict(status='PASS',frames=plan['frames'],audio=False,review=findings))
        if plan.get("foley"):
            soundscape(dest,fps,plan['frames'],plan['foley'])
            save_json(dest/'film.json',dict(filename='film.mp4',audio='music+foley' if plan['foley'].get('music') else 'foley',voice=False,frames=plan['frames']))
        print(out)


def soundscape(folder,fps,n,score):
    """Original foley only. Entire track is locked to shot frames, with no speech synthesis."""
    import numpy as np
    from scipy.signal import butter,sosfilt
    from scipy.io import wavfile
    rate=48000
    samples=round(rate*n/fps)
    rand=np.random.default_rng(827)
    mix=np.zeros((samples,2),'f4')
    def sound(f,seconds,amp,low,high,pan=0,decay=0,hz=0):
        begin=round(rate*f/fps)
        count=min(round(seconds*rate),samples-begin)
        t=np.arange(count)/rate
        noise=sosfilt(butter(3,(low,high),fs=rate,btype='bandpass',output='sos'),rand.normal(size=count))
        y=noise/max(.001,noise.std())
        if hz:y+=2*np.sin(2*np.pi*hz*t)+.6*np.sin(2*np.pi*hz*2.053*t)
        env=np.exp(-decay*t)*np.minimum(1,t*(600 if decay else 2))*np.minimum(1,(count/rate-t)*4)
        if not decay:env*=.66+.21*np.sin(t*1.92)+.1*np.cos(t*4.1)
        mix[begin:begin+count]+=amp*(env*y)[:,None]*np.array([[1-pan,1+pan]])
    sound(0,n/fps,.023,75,370)
    sound(0,n/fps,.005,740,2600,.25)
    for start,end in score['roll']:
        sound(start,(end-start)/fps,.045,46,215)
        f=start
        while f<end:
            sound(f,.4,.042,180,690,rand.uniform(-.32,.32),13)
            sound(f+1,.22,.012,1600,5300,0,18,rand.uniform(470,590))
            f+=max(3,int(13-10*(f-start)/(end-start)))
    for f in score['snap']:
        sound(f,.42,.158,500,8900,.16,20)
        sound(f,.54,.104,62,321,-.21,10,113)
    for f in score['hit']:
        sound(f,1.38,.155,38,227,0,5,58)
        sound(f,.9,.058,430,1640,.23,8,373)
        for j in range(14):sound(f+2*j,.35,.026,510,3900,rand.uniform(-.55,.55),24)
    for f in score['chime']:sound(f,3.9,.017,280,690,0,1.17,293.66)
    if score.get("music"):
        from .campaign import music
        music(mix,rate)
    mix[-rate:]*=np.linspace(1,0,rate)[:,None]
    path=folder/'foley.wav'
    wavfile.write(path,rate,(np.tanh(mix*1.54)*28400).astype('int16'))
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(folder/'visual.mp4'),'-i',str(path),'-c:v','copy',
                    '-c:a','aac','-b:a','192k','-movflags','+faststart',str(folder/'film.mp4')],check=True)

