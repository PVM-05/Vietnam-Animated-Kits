"""Run in a fresh factory Blender process."""
from pathlib import Path
import math, sys
import bpy
code=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(code))
from pvm_engine import reference_fx as fx, reference_cast, cast_rig, light_cel, walk_cards, camera_spline
out=code/'out'/'reference_cast'
out.mkdir(parents=True,exist_ok=True)
sc=light_cel.setup_v12_cycles_rtx(None,w=1120,h=580,samples=8)
sc.frame_start=0
sc.frame_end=24
light=light_cel.setup_v12_lighting("day_crisp",with_cloud_gobo=False)
bpy.ops.mesh.primitive_plane_add(size=60)
floor=bpy.context.object
floor.data.materials.append(reference_cast.paint("Studio",(.29,.42,.58)))
bpy.ops.mesh.primitive_plane_add(size=20,location=(0,3,3),rotation=(math.pi/2,0,0))
bpy.context.object.data.materials.append(reference_cast.paint("Backdrop",(.29,.42,.58)))
cam=camera_spline.FlyingCameraSpline(f_start=0,f_end=24)
cam.add_key(0,(0,-10,1.3),(0,0,1.04),14)
cam.bake(sc)
for tag,x in [('boss',-1.62),('doctor',.54)]:
    actor=walk_cards.add_walker(tag,0,24,(x,0,0),height=2.24)
    ch=reference_cast.build(tag,tag,(x+1.08,0,0),light_state=light)
    cast_rig.schedule_face_transitions(ch,[(0,'deadpan' if tag=='boss' else 'neutral')],f_start=0,f_end=24,auto_blink_interval=0,blink_frames=(15,16,17))
    for f in range(25):
        p=cast_rig.pose_walk_reference(math.tau*f/24)
        p['root_rot_z']=math.radians(max(0,f-6)*5)
        cast_rig.set_v12_pose(ch,f,**p,expected_ground_z=0.)
sc.render.image_settings.file_format='PNG'
for f in (0,6,12,15,24):
    sc.frame_set(f)
    sc.render.filepath=str(out/f'pair_{f:02}.png')
    bpy.ops.render.render(write_still=True)

# Independent storm fixture. Keep the comparison images clean.
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=light_cel.setup_v12_cycles_rtx(None,w=360,h=640,samples=6)
sc.render.fps=30
light_cel.setup_v12_lighting("day_crisp",with_cloud_gobo=False)
cam=camera_spline.FlyingCameraSpline(f_start=0,f_end=30)
cam.add_key(0,(0,-4,1.4),(0,0,.65),43).bake(sc)
fx.water((0,0,0),0,30)
fx.rain((0,0,0),0,30)
fx.burst('splash',lambda f:(0,0,.06),5)
fx.pour(lambda f:(-.45+.003*f,0,1.5),lambda f:(0,0,0),0,30)
for kind in ('dust','spark','smoke'):
    fx.burst(kind,lambda f:(0,0,0),40,count=3)
sc.frame_set(12)
sc.render.filepath=str(out/'effects.png')
bpy.ops.render.render(write_still=True)
