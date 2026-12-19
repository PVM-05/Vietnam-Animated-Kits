"""Temporal colour profiles for the six acts. No reference imagery enters the render."""
import csv, json, subprocess
from pathlib import Path
import numpy as np
import cv2 as cv
from v10_measure import ROOT,stats
from v10_plan import SCENES, STUDIES, profile

cv.setNumThreads(3)
RAW=ROOT/'raw'
GRADE=ROOT/'frames'
MOV=ROOT/'clips'
SPECS={
    'clay':(.14, .018, .055),
    'room':(.105,.024,.04),
    'dawn':(.125,.022,.065),
    'moon':(.16,.030,.08),
    'gold':(.13,.022,.072),
    'interior':(.1,.018,.046),
}


def recipe(style,observed,target):
    detail,lift,glow=SPECS[style]
    err=target-observed
    bias=float(np.clip(err[0]*.54,-.062,.065))
    contrast=float(np.clip((err[2]-err[1])*.48,-.105,.12))
    chroma=float(np.clip(err[3]*1.8,-.17,.18))
    temperature=float(np.clip(err[4]*.36,-.042,.042))
    green=float(np.clip(err[5]*.30,-.019,.019))
    shadow=float(np.clip((err[0]-.04)*1.65,0,.105)) if style=='moon' else 0.
    return dict(bias=bias,contrast=contrast,chroma=chroma,temperature=temperature,shadow=shadow,
                green=green,detail=detail,lift=lift,glow=glow)


def grade(bgr,p):
    # Luminance detail band leaves chroma and the dark ink contour intact.
    rgb=cv.cvtColor(bgr,cv.COLOR_BGR2RGB).astype('float32')*(1/255)
    y=cv.cvtColor(rgb,cv.COLOR_RGB2GRAY)
    band=y-cv.GaussianBlur(y,(0,0),1.55)
    mid=4*y*(1-y)
    neutral=np.clip((rgb.max(2)-rgb.min(2))*4,0,1)
    skin_guard=1-np.clip((y-.68)*4,0,1)*(1-neutral)*.85
    tone=(p['bias']+p['contrast']*(y-.46))*mid
    tone+=np.clip(band,-.065,.065)*p['detail']*mid
    shade=(1-y)**3*np.minimum(y*5,1)
    tone+=shade*p.get('shadow',0.)
    rgb+=(rgb-y[:,:,None])*p['chroma']*skin_guard[:,:,None]
    rgb+=tone[:,:,None]
    rgb+=(mid*skin_guard)[:,:,None]*np.array([p['temperature'],p['green'],-p['temperature']],np.float32)
    rgb+=shade[:,:,None]*np.array([.12,.40,1.0],np.float32)*p['lift']
    # Small local highlight bloom, attenuated on bright regions to avoid clipping.
    lit=cv.resize(np.maximum(y-.82,0),None,fx=.25,fy=.25,interpolation=cv.INTER_AREA)
    bloom=cv.resize(cv.GaussianBlur(lit,(0,0),3.1),(y.shape[1],y.shape[0]))
    rgb+=((1-y)*bloom*p['glow'])[:,:,None]
    return cv.cvtColor(np.clip(rgb*255+.5,0,255).astype(np.uint8),cv.COLOR_RGB2BGR)


def encode(name,frames,dest,repeat=1):
    temp=dest.with_suffix('.part.mp4')
    cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','png','-i','pipe:0',
         '-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709',
         '-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','4','-crf','14','-preset','fast',
         '-movflags','+faststart',str(temp)]
    if repeat!=1:
        cmd[cmd.index('-framerate')+1]=f'30/{repeat}'
        vf=cmd.index('-vf')+1
        cmd[vf]='fps=30,'+cmd[vf]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for f in frames:
            proc.stdin.write((GRADE/f'f{f:04d}.png').read_bytes())
        proc.stdin.close()
        if proc.wait(): raise RuntimeError(name)
    stream=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_entries',
          'stream=width,height,r_frame_rate,nb_read_frames','-of','json',str(temp)]))['streams'][0]
    if (stream['width'],stream['height'],stream['r_frame_rate'],int(stream['nb_read_frames']))!=(1080,1920,'30/1',len(frames)*repeat):
        raise RuntimeError(stream)
    temp.replace(dest)


def groups(frames):
    groups=[]
    for f in frames:
        if not groups or f!=groups[-1][-1]+1: groups.append([])
        groups[-1].append(f)
    return groups


def profile_at(blocks,f):
    """Lock colour during each study, ease between studies within a single scene."""
    from v10_plan import smooth
    prev=blocks[0]
    for block in blocks:
        if f<block['frames'][0]:
            if prev is block: return block['profile']
            start=prev['frames'][-1]
            t=smooth((f-start)/(block['frames'][0]-start))
            return {k:v+(block['profile'][k]-v)*t for k,v in prev['profile'].items()}
        if f<=block['frames'][-1]:return block['profile']
        prev=block
    return prev['profile']


def process(key,ref,force=False):
    frames=STUDIES[key]
    files=[RAW/f'f{f:04d}.png' for f in frames]
    if not all(p.exists() for p in files): return False
    rec=ROOT/f'{key}.json'
    ready=all((MOV/f'{key}_{b[0]:04d}.mp4').exists() for b in groups(frames) if len(b)>1)
    if not force and ready and rec.exists() and rec.stat().st_mtime>max(p.stat().st_mtime for p in files) and all((GRADE/p.name).exists() for p in files):return True
    info=[]
    for block in groups(frames):
        measured=np.array([stats(cv.imread(str(RAW/f'f{f:04d}.png')))[0] for f in block])
        target=np.median(ref[block],axis=0)
        p=recipe(profile(block[0]).style,np.median(measured,axis=0),target)
        result=[]
        for f in block:
            name=f'f{f:04d}.png'
            raw=cv.imread(str(RAW/name))
            if raw.shape!=(1920,1080,3): raise ValueError(name)
            final=grade(raw,p)
            if not cv.imwrite(str(GRADE/name),final,[cv.IMWRITE_PNG_COMPRESSION,2]):raise IOError(name)
            result.append(stats(final)[0])
        if len(block)>1: encode(key,block,MOV/f'{key}_{block[0]:04d}.mp4')
        info.append(dict(frames=block,profile=p,target=target.tolist(),before=np.median(measured,axis=0).tolist(),after=np.median(result,axis=0).tolist()))
    rec.write_text(json.dumps(info,indent=2))
    print('Graded',key,len(frames),flush=True)
    return True


if __name__=='__main__':
    import sys
    for d in (GRADE,MOV):d.mkdir(exist_ok=True)
    with (ROOT/'reference.csv').open() as fd:
        ref=np.array([[float(r[k]) for k in ('luma','p05','p95','chroma','warm','green')] for r in csv.DictReader(fd)])
    if ref.shape!=(2000,6):raise RuntimeError(ref.shape)
    for s in SCENES:
        if not process(s.name,ref,'--force' in sys.argv): print('Pending',s.name)
