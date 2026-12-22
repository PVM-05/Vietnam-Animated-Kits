"""Headless Blender smoke test. Run with factory startup in a new process."""
from pathlib import Path
import sys
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pvm_engine.prop_clearance import check_clearance

scene=bpy.context.scene
root=bpy.data.objects.new('Rigid prop',None)
scene.collection.objects.link(root)
bpy.ops.mesh.primitive_cube_add(size=.20)
prop=bpy.context.object
prop.parent=root
bpy.ops.mesh.primitive_uv_sphere_add(radius=.116,location=(.035,0,0))
target=bpy.context.object
for frame,x in [(1,-1),(2,1)]:
    root.location.x=x
    root.keyframe_insert('location',frame=frame)
scene.frame_set(1)
assert not check_clearance(scene,root,[target],1,2,1)['intersections']
hits=check_clearance(scene,root,[target],1,2,2)['intersections']
assert len(hits)==1 and hits[0][0]==1.5,hits
assert scene.frame_current==1
print('PASS: midpoint collision detected and timeline restored')
