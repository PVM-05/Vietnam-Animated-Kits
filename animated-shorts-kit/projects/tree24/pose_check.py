from pathlib import Path
import numpy as np,json
root=Path(__file__).parent
a=json.loads((root/'pose_final/contacts.json').read_text())
assert len(a)==116 and all(i['frame']==j for j,i in enumerate(a))
def rows(k):
    return np.array([p[k] for p in a])
def travel(points):
    return float(np.max(np.linalg.norm(points-points[0],axis=1)))
left=rows('ankleL')
right=rows('ankleR')
metrics=dict(
    supporting_ankle_travel_m=travel(left[76:112]),
    landing_ankle_travel_m=travel(right[93:112]),
    right_step_m=float(np.linalg.norm(right[93,:2]-right[84,:2])),
    right_lift_m=float(right[84:94,2].max()-right[84,2]),
    left_grip_variation_m=travel(rows('gripL')[85:112]),
    right_grip_variation_m=travel(rows('gripR')[85:112]),
    swing_grip_variation_m=max(travel(rows('gripL')[:42]),travel(rows('gripR')[:42])))
print(metrics)
(root/'pose-check.json').write_text(json.dumps(metrics,indent=2))


