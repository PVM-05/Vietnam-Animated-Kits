"""Compare raw warnings, decoded exports and a time-aligned reference at unchanged thresholds."""
from pathlib import Path
import csv,json,sys,os,math
from collections import Counter
import cv2 as cv
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pvm_engine.screen_review import inspect

def read(path):return json.loads(path.read_text(encoding='utf8'))

def overlaps(a,b,tol):
    return a['scene']==b['scene'] and a['kind']==b['kind'] and a['last']+tol>=b['first'] and b['last']+tol>=a['first']

def observed(item,motion):
    if item['kind'] not in ('zoom_spike','reversal','camera_hold','multiple_peaks'):return True
    track=motion['background'][item['first']:item['last']+1]
    return bool(track) and sum(x is not None for x in track)/len(track)>=.6

def reconcile(old,motion,ref):
    rows=[]
    for a in old:
        same=[b for b in motion['review'] if overlaps(a,b,0)]
        near=[b for b in motion['review'] if overlaps(a,b,3)]
        sample=motion['background'][a['first']]
        if same:state='persists'
        elif not observed(a,motion):state='unknown'
        elif near:state='nearby'
        else:state='absent'
        comparable=[b for b in ref['review'] if overlaps(a,b,3) and
                     (a['kind']!='zoom_spike' or a['value']*b['value']>0)]
        rows.append(dict(scene=a['scene'],frame=a['first'],end=a['last'],kind=a['kind'],state=state,
                         old_value=a.get('value'),new_zoom=sample['zoom'] if sample is not None else None,
                         reference_near=bool(comparable)))
    return rows

def camera_stats(folder,plan):
    result={}
    for s in plan['scenes']:
        track=read(folder/s['id']/'camera.json')[:s['frames']]
        if len(track)!=s['frames']:raise ValueError('Missing pose')
        pose=np.array([x['matrix'] for x in track]).reshape(-1,4,4)
        lens=np.log([x['mm'] for x in track])
        if not np.isfinite(pose).all() or not np.isfinite(lens).all():raise ValueError('Nonfinite pose')
        pos=pose[:,:3,3]
        item={}
        for k,vec in [('dolly',pos),('orientation',pose[:,:3,:3].reshape(-1,9)),('log_lens',lens[:,None])]:
            item[k+'_jerk_rms']=float(np.sqrt(np.mean(np.sum(np.diff(vec,n=3,axis=0)**2,axis=1))))
        item['measured']=len(track)
        result[s['id']]=item
    return result

def counts(data):
    return dict(Counter(x['kind'] for x in data['review']))

def run(root,base,reference):
    folder=root/'visual'
    plan=read(root/'plan.json')
    old=read(base/'visual/quality.json')['findings']
    out=folder/'audit'
    out.mkdir(exist_ok=True)
    def scan(movie,label):
        dest=out/label
        dest.mkdir(exist_ok=True)
        return inspect(movie,plan,dest)
    if not all((a['start'],a['frames'],a['id'],a['pad'])==(b['start'],b['frames'],b['id'],b['pad'])
               for a,b in zip(plan['scenes'],read(base/'plan.json')['scenes'],strict=True)):
        raise ValueError('Mismatched cuts')
    ref=scan(reference,'reference')
    previous=scan(base/'visual/Tree-3D.mp4','previous')
    current=inspect(folder/'Tree-3D.mp4',plan,out)
    first=read(folder/'motion.json')
    n=plan['frames']
    if not all(len(m['background'])==n for m in (current,ref,previous,first)):raise ValueError('Timeline mismatch')
    rows=reconcile(old,current,ref)
    rawrows=reconcile(old,first,ref)
    for r,s in zip(rows,rawrows):r['render_state']=s['state']
    with (out/'warnings.csv').open('w',encoding='utf-8-sig',newline='') as fd:
        writer=csv.DictWriter(fd,fieldnames=rows[0].keys())
        writer.writeheader();writer.writerows(rows)
    result=dict(baseline=len(old),render=counts(first),reference=counts(ref),previous=counts(previous),final=counts(current),
        render_states=dict(Counter(x['render_state'] for x in rows)),final_states=dict(Counter(x['state'] for x in rows)),
        final_no_overlap=[x for x in current['review'] if not any(overlaps(x,y,3) for y in old)],
        camera_before=camera_stats(base/'visual',plan),camera_after=camera_stats(folder,plan))
    (out/'comparison.json').write_text(json.dumps(result,indent=2))
    print({k:v for k,v in result.items() if k not in ('camera_before','camera_after','final_no_overlap')})
    for k in ('dolly','orientation','log_lens'):
        print(k,[round(sum(v[k+'_jerk_rms'] for v in result['camera_'+side].values())/len(plan['scenes']),7) for side in ('before','after')])
    # Link to the three independent videos. No source frames are composited into the film.
    paths=[os.path.relpath(p,out).replace(chr(92),'/') for p in [reference,base/'visual/Tree-3D.mp4',folder/'Tree-3D.mp4']]
    html=Path(__file__).with_name('study_review.html').read_text(encoding='utf8')
    for key,data in [('MOVIES',paths),('ROWS',rows),('FPS',plan['fps']),('TOTAL',n),('NEWFLAGS',current['review'])]:
        html=html.replace('__'+key+'__',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c'))
    (out/'review.html').write_text(html,encoding='utf8')

if __name__=='__main__':
    cv.setNumThreads(2)
    run(*(Path(x).resolve() for x in sys.argv[1:]))
