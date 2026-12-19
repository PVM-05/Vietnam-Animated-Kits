"""Three views of the asymmetric portrait with the regular live rig."""
import sys, math
from pathlib import Path
import bpy
code=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(code))
from pvm_engine import reference_cast,cast_rig,light_cel,camera_spline
out=code/'out'/'portrait_check'
out.mkdir(exist_ok=True,parents=True)
sc=light_cel.setup_v12_cycles_rtx(None,w=720,h=480,samples=10)
state=light_cel.setup_v12_lighting('day_crisp',with_cloud_gobo=False)
bpy.ops.mesh.primitive_plane_add(size=18,location=(0,3,1.5),rotation=(math.pi/2,0,0))
bpy.context.object.data.materials.append(reference_cast.paint("Studio",(.29,.42,.58)))
cam=camera_spline.FlyingCameraSpline(f_start=0,f_end=3)
cam.add_key(0,(0,-6,1.555),(0,0,1.555),8.6)
cam.bake(sc)
for tag,angles in [('boss',[0,35,-35]),('doctor',[0])]:
    ch=reference_cast.build(tag,tag,light_state=state)
    cast_rig.schedule_face_transitions(ch,[(0,'deadpan' if tag=='boss' else 'neutral')],0,3,auto_blink_interval=0)
    for i,a in enumerate(angles):
        cast_rig.set_v12_pose(ch,i,root_rot_z=math.radians(a),expected_ground_z=0.)
        sc.frame_set(i)
        sc.render.filepath=str(out/f'{tag}_{a}.png')
        bpy.ops.render.render(write_still=True)
    ch['root'].location.x=4
    for f in range(4):
        ch['root'].keyframe_insert('location',frame=f)
