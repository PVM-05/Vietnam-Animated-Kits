import json
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
def camera(folder):
    track=json.loads((folder/('master' if folder.name=='tree24' else 'final')/'1a/camera.json').read_text())[98:176]
    pose=np.array([i['matrix'] for i in track]).reshape(-1,4,4)
    xyz=pose[:,:3,3]
    R=pose[:,:3,:3]
    distances=np.linalg.norm(np.diff(xyz,axis=0),axis=1)
    angle=np.degrees(np.arccos(np.clip(((R[1:]*R[:-1]).sum((1,2))-1)*.5,-1,1)))
    assert np.allclose(np.linalg.det(R),1,atol=1e-4)
    lens=np.array([i['mm'] for i in track])
    target=np.array([-.82,.85,2.34])
    coords=np.einsum('nji,nj->ni',R,target-xyz)
    assert np.all(coords[:,2]<0)
    return dict(peak_step=float(distances.max()),peak_frame=int(99+distances.argmax()),
        peak_rotation_deg=float(angle.max()),peak_rotation_at=int(99+angle.argmax()),
        peak_lens_change_pct=float(100*np.max(np.abs(np.diff(np.log(lens))))),
        peak_accel=float(np.linalg.norm(np.diff(xyz,n=2,axis=0),axis=1).max()),
        turn_steps_m=distances[15:22].round(3).tolist(),
        turn_degrees=angle[15:22].round(3).tolist(),
        min_target_depth=float(-coords[:,2].max()))
report={k:camera(root.parent/k) for k in ['tree23','tree24']}
print(report)
(root/'camera-check.json').write_text(json.dumps(report,indent=2))

