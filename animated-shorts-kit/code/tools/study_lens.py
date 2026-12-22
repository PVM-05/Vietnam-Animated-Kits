"""Constrained digital lens trim. Input pixels are exclusively rendered frames."""
import math
import numpy as np
import cv2 as cv
from scipy.optimize import minimize

def solve(z,ref,limit):
    n=len(z)
    if n<8:return np.zeros(n)
    v=np.array([math.log1p(np.clip(p['zoom'],-.15,.15)) if p else 0 for p in z])
    r=np.array([math.log1p(np.clip(p['zoom'],-.15,.15)) if p else 0 for p in ref])
    reliable=np.array([p is not None for p in z])
    # No pan compensation. Keep a matching source push intact and leave
    # unobserved regions alone. Filter changes of scale in log focal space.
    cap=np.full(n,.012)
    for i in range(n):
        window=r[max(0,i-2):i+3]*np.sign(v[i])
        cap[i]=max(cap[i],min(.014,float(np.median(window))))
    def objective(x):
        diff=np.diff(x)
        bend=np.diff(diff)
        err=v[1:]+diff
        excess=np.maximum(np.abs(err)-cap[1:],0)
        delta=.0045
        # Robust loss keeps a very large reveal from absorbing the whole margin.
        rate=(.097+1.8*(~reliable[1:]))*diff
        force=np.sign(err)*np.minimum(delta,excess)*reliable[1:]
        loss=(np.dot(rate,diff)+np.sum(np.where(excess<delta,excess**2,delta*(2*excess-delta))*reliable[1:])
              +.72*np.dot(bend,bend)+.00036*np.dot(x,x))
        g=.00036*x
        slope=force+rate
        slope[:-1]-=.72*bend;slope[1:]+=.72*bend
        g[:-1]-=slope;g[1:]+=slope
        return loss,2*g
    bounds=[(0,math.log1p(limit))]*n
    bounds[0]=bounds[-1]=(0,0)
    return minimize(objective,np.zeros(n),method='L-BFGS-B',jac=True,bounds=bounds,options={'ftol':1e-12,'maxiter':240}).x

def schedule(plan,motion,reference,limit=.105):
    if not 0<=limit<=.15:raise ValueError('Invalid crop margin')
    out=np.zeros(plan['frames'])
    for scene in plan['scenes']:
        a=scene['start']
        b=a+scene['frames']
        out[a:b]=solve(motion['background'][a:b],reference['background'][a:b],limit)
    return np.exp(out)

def trim(im,factor):
    if factor<1.0001:return im
    h,w=im.shape[:2]
    m=cv.getRotationMatrix2D(((w-1)/2,(h-1)/2),0,float(factor))
    return cv.warpAffine(im,m,(w,h),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)

if __name__=='__main__':
    import json,sys
    from pathlib import Path
    from collections import Counter
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
    from pvm_engine.screen_review import background,audit
    cv.setNumThreads(2)
    folder=Path(sys.argv[1])
    read=lambda path:json.loads(path.read_text(encoding='utf8'))
    plan=read(folder.parent/'plan.json')
    data=read(folder/'motion.json')
    ref=read(Path(sys.argv[2]))
    scales=schedule(plan,data,ref)
    cap=cv.VideoCapture(str(folder/'visual.mp4'))
    flow=[None]
    for f,k in enumerate(scales):
        ok,im=cap.read()
        assert ok
        small=cv.resize(trim(im,k),(180,320),interpolation=cv.INTER_AREA)
        gray=cv.cvtColor(small,cv.COLOR_BGR2GRAY)
        if f:flow.append(background(prev,gray))
        prev=gray
    result=audit(plan,data['mean_absolute_luma_delta'],flow)
    print('max / mean',scales.max(),scales.mean())
    print(Counter(z['kind'] for z in result['review']))
    print(Counter(z['scene'] for z in result['review'] if z['kind']=='zoom_spike'))
    np.save(folder/'lens.npy',scales)

