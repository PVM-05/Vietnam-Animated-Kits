"""Blender mesh collision check for a rigid prop and a character's headgear."""
import json


def check_clearance(scene, prop, obstacles, start, end, subdivisions=2):
    import bpy
    from mathutils.bvhtree import BVHTree
    from mathutils import Matrix
    def geometry(obj):
        evaluated=obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        mesh=evaluated.to_mesh()
        try:
            return [v.co.copy() for v in mesh.vertices],[tuple(f.vertices) for f in mesh.polygons]
        finally:
            evaluated.to_mesh_clear()
    def tree(obj,world):
        vertices,faces=meshes[obj]
        return BVHTree.FromPolygons([world @ v for v in vertices],faces,epsilon=.002)
    parts=[o for o in [prop,*prop.children_recursive] if o.type=='MESH']
    if not parts or not obstacles:raise ValueError('Empty prop or obstacle list')
    previous=(scene.frame_current,scene.frame_subframe)
    meshes={o:geometry(o) for o in parts+obstacles}
    local={o:tree(o,Matrix.Identity(4)) for o in parts}
    hits=[]
    try:
        for index in range(start*subdivisions,end*subdivisions+1):
            frame,sub=divmod(index,subdivisions)
            scene.frame_set(frame,subframe=sub/subdivisions)
            for obstacle in obstacles:
                if obstacle.hide_render:continue
                for part in parts:
                    if part.hide_render:continue
                    transform=part.matrix_world.inverted() @ obstacle.matrix_world
                    if local[part].overlap(tree(obstacle,transform)):
                        hits.append([index/subdivisions,part.name,obstacle.name])
    finally:
        scene.frame_set(previous[0],subframe=previous[1])
    return dict(samples=(end-start)*subdivisions+1,parts=[o.name for o in parts],
                obstacles=[o.name for o in obstacles],intersections=hits)


def axe_check(scene,folder):
    obstacles=[o for o in scene.objects if o.type=='MESH' and (
        o.name.startswith('V9_BritishHero_Head3D') or o.name.startswith('Brodie3D'))]
    if not any('Head3D' in o.name for o in obstacles) or not any('Brodie3D' in o.name for o in obstacles):
        raise ValueError('Missing hero head or helmet')
    result=check_clearance(scene,scene.objects['V9_HeroAxe'],obstacles,0,45)
    (folder/'axe-clearance.json').write_text(json.dumps(result,indent=2))
    print('AXE_CLEARANCE',result,flush=True)
    if result['intersections']:raise ValueError('Axe collision, inspect axe-clearance.json')
