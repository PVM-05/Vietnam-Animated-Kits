from pathlib import Path
import json, cv2, numpy as np
base=Path(__file__).resolve().parent
def inspect(path,start):
    cap=cv2.VideoCapture(str(base/path))
    cap.set(cv2.CAP_PROP_POS_FRAMES,start)
    frames=[]
    for i in range(78):
        ok,im=cap.read()
        if not ok: raise RuntimeError((path,i))
        frames.append(cv2.resize(im,(180,320),interpolation=cv2.INTER_AREA))
    cap.release()
    a=np.stack(frames).astype('float32')
    step=np.abs(np.diff(a,axis=0)).mean(axis=(1,2,3))
    ground=a[52:,163:280]
    sky=a[52:,:75]
    return dict(identical=int((step==0).sum()),max_delta=float(step.max()),max_delta_at=int(99+step.argmax()),ground_rgb=ground.mean(axis=(0,1,2))[::-1].round(1).tolist(),sky_rgb=sky.mean(axis=(0,1,2))[::-1].round(1).tolist(),white_pct=float((a.min(axis=3)>=250).mean()*100))
report={k:inspect(*v) for k,v in {
    'reference':('../tree155/Strangest-Tree-1080p-silent.mp4',98),
    'tree20':('../tree20/runs/5f521db05454c3b3/visual/Tree-3D.mp4',98),
    'tree22':('Tree22-Sun.mp4',0)}.items()}
cam=json.loads((base/'final/1a/camera.json').read_text())[98:176]
pose=np.array([r['matrix'] for r in cam]).reshape(-1,4,4)
assert len(cam)==78 and np.isfinite(pose).all()
report['camera']={'max_step_m':float(np.linalg.norm(np.diff(pose[:,:3,3],axis=0),axis=1).max()),'height_at_155':float(pose[57,2,3])}
(base/'qa.json').write_text(json.dumps(report,indent=2))
print(report)
