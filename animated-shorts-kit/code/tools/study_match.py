"""Opt-in calibration of an already rendered PVM visual. No reference pixels
are written to the movie. Only numerical descriptors cross the two stages."""
import argparse,json,sys,subprocess
from pathlib import Path
import cv2 as cv
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pvm_engine.screen_review import background

def descriptor(im,prev):
    small=cv.resize(im,(180,320),interpolation=cv.INTER_AREA)
    gray=cv.cvtColor(small,cv.COLOR_BGR2GRAY)
    # Exclude the caption band even when a reference has burnt-in captions.
    gray[198:248]=0
    motion=background(prev,gray) if prev is not None else None
    stats=[]
    for a,b in ((0,110),(110,198),(248,320)):
        band=small[a:b]
        luma=gray[a:b]
        stats.append([*band.mean((0,1)),luma.std(),np.ptp(band,axis=2).mean(),
                      np.abs(cv.Laplacian(luma,cv.CV_32F)).mean()])
    return dict(bands=np.asarray(stats).tolist(),motion=motion),gray

def analyse(path,plan):
    vid=cv.VideoCapture(str(path))
    if abs(vid.get(cv.CAP_PROP_FPS)-plan['fps'])>.001:raise ValueError('FPS mismatch')
    data=[]
    for scene in plan['scenes']:
        prev=None
        for i in range(scene['frames']):
            ok,im=vid.read()
            if not ok:raise ValueError('Missing frame '+str(len(data)))
            record,prev=descriptor(im,prev)
            data.append(record)
    if vid.grab():raise ValueError('Extra frames')
    vid.release()
    return data

def learn(target,render,plan):
    if len(render)!=len(target) or len(target)!=plan['frames']:raise ValueError('Length mismatch')
    out=[]
    for scene in plan['scenes']:
        a=scene['start']
        b=a+scene['frames']
        ref,src=[np.array([v['bands'] for v in seq[a:b]]) for seq in [target,render]]
        # Learn three vertically blended colour offsets, contrast and chroma.
        diff=ref-src
        values=np.clip(diff,[-35,-35,-35,-16,-20,-4],[35,35,35,16,20,4])
        for i in range(b-a):
            weights=np.exp(-.5*((np.arange(b-a)-i)/14.)**2)
            local=np.average(values,axis=0,weights=weights)
            out.append(.78*local+.22*np.median(values,axis=0))
    return np.array(out,dtype=np.float32)

def correct(im,model):
    h,w=im.shape[:2]
    fields=np.array([np.interp(np.arange(h)/h,[.17,.48,.89],v) for v in model.T],np.float32).T
    delta=fields[:,:3,None].transpose(0,2,1)
    rgb=im.astype(np.float32)
    y=cv.cvtColor(rgb,cv.COLOR_BGR2GRAY)[:,:,None]
    mid=np.clip(y*(255.-y)/15300.,0,1)
    # Protect ink, bright faces and specular highlights.
    rgb+=delta*(.67*mid+.13)
    rgb+=(rgb-y)*(fields[:,4,None,None]*.009*mid)
    rgb+=(y-128.)*(fields[:,3,None,None]*.009*mid)
    detail=y-cv.GaussianBlur(y[:,:,0],(0,0),1.25)[:,:,None]
    rgb+=np.clip(detail,-16,16)*(.14+fields[:,5,None,None]*.025)
    return np.clip(rgb+.5,0,255).astype(np.uint8)

def compare(target,other,plan):
    report=[]
    for s in plan['scenes']:
        a=s['start']
        b=a+s['frames']
        err=np.abs(np.subtract([x['bands'] for x in target[a:b]],[x['bands'] for x in other[a:b]]))
        pairs=[(x['motion'],y['motion']) for x,y in zip(target[a:b],other[a:b]) if x['motion'] and y['motion']]
        motion={k:float(np.mean([abs(x[k]-y[k]) for x,y in pairs])) for k in ('dx','dy','zoom','roll')} if pairs else None
        report.append(dict(scene=s['id'],rgb_mae=float(err[:,:,:3].mean()),contrast_mae=float(err[:,:,3].mean()),
                           detail_mae=float(err[:,:,5].mean()),motion_mae=motion,matched=len(pairs),frames=b-a))
    return report

def lens_reveal(scene,field,t):
    """Reveal the next rendered take through the eyepiece, in sensor space."""
    h,w=scene.shape[:2]
    yy,xx=np.ogrid[:h,:w]
    ease=t*t*(3-2*t)
    x=xx/w-(.23+.27*ease)
    y=(yy/h-(.42+.08*ease))*h/w
    angle=np.arctan2(y,x)
    d=np.hypot(x,y)
    r=.006+.20*t+.98*t**4
    gap=d-r*(1+.021*np.sin(angle*7+.43)+.012*np.cos(angle*11))
    alpha=np.clip(.5-gap*w/2,0.,1.)[:,:,None]
    # Shadow, bevel and hairline on the field-glass rim.
    blend=scene*(1-alpha)+field*alpha
    shadow=.54*np.exp(-np.abs(gap)*42)
    rim=np.exp(-(gap*w/2.9)**2)
    blend*=1.-shadow[:,:,None]
    blend+=(rim*(.84+.16*np.sin(angle)))[:,:,None]*np.array([76,152,226])
    return np.clip(blend,0,255).astype(np.uint8)

def apply(source,output,params,fps,plan,scales=None):
    if scales is not None:
        from study_lens import trim
        if len(scales)!=len(params):raise ValueError('Mismatched trim timeline')
    if output.resolve()==source.resolve():raise ValueError('Use a new file')
    cap=cv.VideoCapture(str(source))
    w,h=[int(cap.get(k)) for k in (cv.CAP_PROP_FRAME_WIDTH,cv.CAP_PROP_FRAME_HEIGHT)]
    temp=output.with_suffix('.part.mp4')
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-',
         '-an','-c:v','libx264','-threads','5','-preset','fast','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart',str(temp)]
    reveals={}
    for left,right in zip(plan['scenes'],plan['scenes'][1:]):
        if (left.get('antigravity'),right.get('antigravity'))==('6b','6c') and right['in_frame']==1859 and left['out_frame']==1858:
            # Hold the first frame of the flight behind the iris during pre-roll.
            for j in range(-14,left['pad']):
                reveals[right['start']+j]=(right['id'],max(0,j),j)
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for f,model in enumerate(params):
            ok,im=cap.read()
            if not ok:raise ValueError('Unexpected end')
            if f in reveals:
                take,i,j=reveals[f]
                field=cv.imread(str(source.parent/take/f'{i:06}.png'))
                if field is None or field.shape!=im.shape:raise ValueError('Invalid reveal plate')
                im=field if j>=0 else lens_reveal(im,field,(j+15)/14.)
            if scales is not None:im=trim(im,scales[f])
            proc.stdin.write(correct(im,model).tobytes())
    cap.release()
    if proc.returncode:raise RuntimeError('Encode failed')
    temp.replace(output)

def main():
    args=argparse.ArgumentParser()
    args.add_argument('run',type=Path)
    args.add_argument('--reference',type=Path)
    args.add_argument('--measure-only',action='store_true')
    a=args.parse_args()
    folder=a.run/'visual'
    plan=json.loads((a.run/'plan.json').read_text(encoding='utf8'))
    metrics=folder/'study-target.json'
    if a.reference:
        metrics.write_text(json.dumps(analyse(a.reference,plan)))
    if a.measure_only:return
    target=json.loads(metrics.read_text())
    source=folder/'visual.mp4'
    rendered=analyse(source,plan)
    params=learn(target,rendered,plan)
    np.save(folder/'colour.npy',params)
    dest=folder/'Tree-3D.mp4'
    scales=None
    if any(s.get('study_polish') for s in plan['scenes']):
        from study_lens import schedule
        motion=json.loads((folder/'motion.json').read_text(encoding='utf8'))
        scales=schedule(plan,motion,dict(background=[x['motion'] for x in target]))
        np.save(folder/'lens.npy',scales)
    apply(source,dest,params,plan['fps'],plan,scales)
    report={name:compare(target,data,plan) for name,data in [('before',rendered),('after',analyse(dest,plan))]}
    (folder/'study-review.json').write_text(json.dumps(report,indent=2))
    print(dest)
if __name__=='__main__':
    cv.setNumThreads(2)
    main()

