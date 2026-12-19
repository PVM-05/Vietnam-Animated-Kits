"""Run with Blender --background --factory-startup --python-exit-code 1 --python."""
import json
import sys
from pathlib import Path
import bpy
from mathutils import Vector

code = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(code))
from pvm_engine import camera_spline, cast_rig, light_cel, walk_cards, scratch_world

out = code / "out" / "reference_motion"
out.mkdir(parents=True, exist_ok=True)
assert len(walk_cards.catalog()) == 40
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = light_cel.setup_v12_cycles_rtx(None, w=640, h=540, samples=6)
sc.frame_start, sc.frame_end = 0, 36
light = light_cel.setup_v12_lighting("day_crisp", with_cloud_gobo=False)
bpy.ops.mesh.primitive_plane_add(size=60)
ground = bpy.context.object
mat = bpy.data.materials.new("Ground")
mat.diffuse_color = (.22,.35,.44,1)
ground.data.materials.append(mat)
cloth = scratch_world.generate_wrapped_clothing_png("plaid_vest_tie", out/"plaid.png")
ch = cast_rig.build_v12_char("Walker", uni_png_path=cloth, helmet_style="cap_striped",
                             with_mustache=True, light_state=light, reference_style=True,
                             use_360_uv=True)
cast_rig.schedule_face_transitions(ch, [(0,"determined"),(22,"soft_smile")],
                                   f_start=0,f_end=36,auto_blink_interval=0)
cast_rig.walk_reference(ch, 0, 36, (0,0,0), yaw=.15)
cam = camera_spline.FlyingCameraSpline(f_start=0, f_end=36)
cam.add_beat(0,(0,-4.6,1.4),(0,0,1),32,drift_pos=(0,-5.05,1.36))
cam.add_beat(24,(1.5,-4.5,1.6),(.04,-.7,1),40,whip_frames=8,
             drift_pos=(1.55,-4.5,1.66),drift_fov=43)
cam.save_to_cameras_json(out/"beats.json","proof")
loaded = camera_spline.FlyingCameraSpline(f_start=0,f_end=36)
assert loaded.load_from_cameras_json(out/"beats.json","proof")
for f in range(37):
    p,t,l,r = cam.eval_at(f)
    q,u,m,s = loaded.eval_at(f)
    assert (p-q).length < .001 and (t-u).length < .001 and abs(l-m)<.01
assert (cam.eval_at(24)[0]-Vector((1.5,-4.5,1.6))).length < .0001
cam.bake(sc)
(out/"samples.json").write_text(json.dumps([
    [f, list(p), list(t), lens, roll] for f in range(37)
    for p,t,lens,roll in [cam.eval_at(f)]
]), encoding="utf8")
actors = []
for tag,x in [('boss',-1.0),('doctor',1.0)]:
    actor = walk_cards.add_walker(tag,0,36,(x,0,0),height=2.21,camera=sc.camera)
    actors.append(actor)
    for f in range(37):
        actor.location.y = -.8*f/24
        actor.keyframe_insert('location',frame=f)
for f in range(37):
    sc.frame_set(f)
    for actor in actors:
        visible = [o for o in actor.children if not o.hide_render]
        assert len(visible)==1 and visible[0].name.endswith(str((f//3)%8)), (f,visible)
    if f%12 == 0:
        foot = ch["v12"]["shoe_r" if f%24==0 else "shoe_l"]
        plant = foot.matrix_world.translation.copy()
    assert (foot.matrix_world.translation-plant).length < .0001, (f,plant,foot.matrix_world.translation)
print("PASS: 40 walks, 37 camera samples, 2 cards, 3D stance")
sc.render.image_settings.file_format = 'PNG'
for f in (0,6,15,24,36):
    sc.frame_set(f)
    sc.render.filepath = str(out/f"walk_{f:02}.png")
    bpy.ops.render.render(write_still=True)
