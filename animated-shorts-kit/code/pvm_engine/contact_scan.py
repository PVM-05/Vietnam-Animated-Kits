"""Frame-level blocking checks. Distances are measured in Blender world metres."""
from itertools import combinations
from math import dist, isfinite
from .direction import need

def validate(scene):
    if 'antigravity' in scene:
        need('plant' not in scene and 'obstacles' not in scene,'Archive has no live rig')
        return
    for name in ('plant','obstacles'):
        if name in scene:need(isinstance(scene[name],list) and scene[name],f'Empty {name} specification')
    for rule in scene.get('plant',[]):
        need(rule.get('actor') in scene['cast'] and rule.get('side') in ('l','r','either'),'Unknown planted foot')
        a,b=rule.get('first'),rule.get('last')
        need(type(a)==type(b)==int and 0<=a<=b<scene['frames'],'Invalid foot span')
        need(0<rule.get('min_fraction',1)<=1 and isfinite(rule.get('floor',0)),'Invalid ground threshold')
    for box in scene.get('obstacles',[]):
        need(box.get('id') and all(len(box.get(k,[]))==3 and all(isfinite(n) for n in box[k])
             for k in ('min','max')) and all(x<y for x,y in zip(box['min'],box['max'])),'Invalid obstacle')

def gap(center,r,lo,hi):
    return sum(max(a-x,0,x-b)**2 for x,a,b in zip(center,lo,hi))**.5-r

def bounds(o):
    from mathutils import Vector
    axes=list(zip(*(o.matrix_world@Vector(v) for v in o.bound_box)))
    return tuple(map(min,axes)),tuple(map(max,axes))

def ball(o):
    lo,hi=bounds(o)
    return tuple((a+b)*.5 for a,b in zip(lo,hi)),min(b-a for a,b in zip(lo,hi))*.48

class Scan:
    def __init__(self,scene,objects):
        self.scene=scene
        self.count=0
        self.last_plant={}
        self.feet={}
        self.flags={}
        self.ranges=[]
        self.boxes=[(o.name,*bounds(o),False) for o in objects if not o.hide_render and
                    o.type=='MESH' and o.name.split('.')[0] in {'Post','Beam','Bench','Shelf','Rail','Pole','Panel','Mullion','Transom'}]
        self.boxes.extend((o['id'],o['min'],o['max'],True) for o in scene.get('obstacles',[]))

    def flag(self,key,f,value,strict=False):
        rec=self.flags.get(key)
        if rec is None or f>rec['last']+1:
            rec=dict(issue=key,first=f,last=f,worst=f,depth_m=0,blocking=strict)
            self.flags[key]=rec
            self.ranges.append(rec)
        rec['last']=f
        if value>rec['depth_m']:rec.update(worst=f,depth_m=round(value,5))

    def frame(self,f,beat,chars,props):
        if f>=self.scene['frames']:return
        self.count+=1
        spheres={}
        for k,ch in chars.items():
            feet=self.feet.setdefault(k,[])
            z=[]
            for side in ('l','r'):
                shoe=ch['v12']['shoe_'+side]
                row=shoe.matrix_world[2]
                z.append(min(row[0]*v.co.x+row[1]*v.co.y+row[2]*v.co.z+row[3] for v in shoe.data.vertices))
                point=tuple(shoe.matrix_world.translation)
                tag=(k,side)
                if abs(z[-1]-self.scene['cast'][k]['at'][2])<=.018:
                    if tag in self.last_plant:
                        slip=dist(point[:2],self.last_plant[tag][:2])
                        if slip>.045:self.flag(k+'/foot_slide_'+side,f,slip)
                    self.last_plant[tag]=point
                else:self.last_plant.pop(tag,None)
                hand=ch['v9']['arm_'+side]['hand']
                spheres[k,'hand_'+side]=(tuple(hand.matrix_world.translation),.035*self.scene['cast'][k]['scale'])
            feet.append(z)
            pose=beat['actions'].get(k,{}).get('pose','idle')
            h=min(z)-self.scene['cast'][k]['at'][2]
            if pose not in ('jump','run') and abs(h)>.035:self.flag(k+('/float' if h>0 else '/sink'),f,abs(h))
            spheres[k,'head']=ball(ch['head_mesh'])
            spheres[k,'body']=ball(ch['torso'])
        for k,obj in props.items():
            spheres[k,'prop']=(tuple(obj.matrix_world.translation),self.scene['props'][k]['radius'])
        for (k,part),(pos,r) in spheres.items():
            for name,lo,hi,strict in self.boxes:
                g=gap(pos,r,lo,hi)
                if g<-.008:self.flag(f'{k}/{part} vs {name}',f,-g,strict)
        for ((k,a),(p,r)),((j,b),(q,t)) in combinations(spheres.items(),2):
            if k==j:continue
            if a.startswith('hand') and b=='prop':
                e=beat.get('event',{})
                if beat['actions'].get(k,{}).get('hold')==j:continue
                if j==e.get('prop') and k in (e['actor'],e['receiver']):continue
            overlap=r+t-dist(p,q)
            if overlap>.02:self.flag(f'{k}/{a} vs {j}/{b}',f,overlap)

    def finish(self):
        need(self.count==self.scene['frames'] and self.count>0,'Incomplete contact scan')
        rows=[]
        for rule in self.scene.get('plant',[]):
            a,b=rule['first'],rule['last']
            heights=self.feet[rule['actor']][a:b+1]
            side=rule['side']
            z=[(min(pair) if side=='either' else pair[int(side=='r')])-rule.get('floor',0) for pair in heights]
            rows.append(dict(rule=rule,**plant_result(z,a,rule.get('min_fraction',1))))
        issues=self.ranges
        return dict(frames=self.count,plants=rows,obstacles=len(self.boxes),issues=issues,
                    ok=all(r['ok'] for r in rows) and not any(r['blocking'] for r in issues))

def plant_result(z,start,minimum):
    need(bool(z),'Empty ground sample')
    ratio=sum(abs(x)<=.012 for x in z)/len(z)
    return dict(samples=len(z),on_ground=ratio,highest=max(z),lowest=min(z),
                worst=start+max(range(len(z)),key=lambda i:abs(z[i])),
                ok=ratio>=minimum and min(z)>=-.012)

