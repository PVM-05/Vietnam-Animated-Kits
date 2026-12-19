"""Curved, forked trees and layered foliage. Batch leaves per tree for Cycles."""
import math
import random
import bpy
from mathutils import Vector as V
from math import sin,cos,tau
from .flow_sets import material,part
from .art_direction import grain

class Mesh:
    def __init__(self):
        self.v,self.f,self.ids=[],[],[]
    def face(self,pts,idx):
        self.f.append(pts)
        self.ids.append(idx)
    def tube(self,path,radii,n=9,idx=0):
        # Hermite samples soften the forks without changing branch endpoints.
        if len(path)>=3:
            knots,thickness=path,radii
            path,radii=[],[]
            for i,(a,b) in enumerate(zip(knots,knots[1:])):
                u=.5*(b-knots[max(0,i-1)])
                v=.5*(knots[min(len(knots)-1,i+2)]-a)
                for t in (0,.333,.667):
                    path.append(a.lerp(b,t*t*(3-2*t))+u*t*(1-t)**2-v*t*t*(1-t))
                    radii.append(thickness[i]*(1-t)+thickness[i+1]*t)
            path.append(knots[-1])
            radii.append(thickness[-1])
        last=None
        normal=V((1,0,0))
        for i,p in enumerate(path):
            axis=(path[min(i+1,len(path)-1)]-path[max(0,i-1)]).normalized()
            normal=(normal-axis*axis.dot(normal)).normalized()
            if normal.length<.5:normal=axis.orthogonal().normalized()
            side=axis.cross(normal)
            start=len(self.v)
            for j in range(n):
                a=j*tau/n
                self.v.append(p+(normal*cos(a)+side*sin(a))*radii[i]*(1+.077*sin(a*5)))
            if last is not None:
                for j in range(n):
                    k=(j+1)%n
                    self.face((last+j,last+k,start+k,start+j),idx)
            last=start
        self.face(tuple(range(last,last+n)),idx)
    def leaf(self,p,a,length,width,lift,curve,idx):
        d=V((cos(a),sin(a),0))
        w=V((-d.y,d.x,0))*width
        z=V((0,0,1))
        # Curved midrib, twisted blade and a tapered tip, with shared normals.
        steps=7 if width>.06 else 4 if width>.025 else 3
        twist=.31*sin(3*a+p.x*4)
        base=len(self.v)
        self.v.append(p)
        for j in range(1,steps):
            t=j/steps
            bow=sin(math.pi*t)
            spread=bow**.68*(1.15-.38*t)
            center=p+d*(length*t)+z*(lift*t+curve*bow)+w*(twist*bow)
            edge=(w+z*(width*twist*(2*t-1)))*spread
            k=len(self.v)
            self.v.extend((center-edge,center+z*(.19*width*bow),center+edge))
            if j==1:
                self.face((base,k,k+1),idx)
                self.face((base,k+1,k+2),idx)
            else:
                self.face((k-3,k,k+1,k-2),idx)
                self.face((k-2,k+1,k+2,k-1),idx)
        self.v.append(p+d*length+z*lift)
        self.face((k,k+3,k+1),idx)
        self.face((k+1,k+3,k+2),idx)
    def build(self,name,mats):
        data=bpy.data.meshes.new(name)
        data.from_pydata(self.v,[],self.f)
        for m in mats:data.materials.append(m)
        data.polygons.foreach_set("material_index",self.ids)
        data.polygons.foreach_set("use_smooth",[True]*len(self.f))
        data.update()
        obj=bpy.data.objects.new(name,data)
        bpy.context.collection.objects.link(obj)
        return obj

def breeze(obj,sc,phase,sway):
    for f in range(0,sc.frame_end+6,5):
        t=f/sc.render.fps
        obj.rotation_euler.y=sway*(sin(2.4*t+phase)+.26*sin(5.1*t+phase))
        obj.keyframe_insert("rotation_euler",index=1,frame=f)

def build(scene,fg,mg,bg):
    rng=random.Random(scene.get("seed",17))
    rand=rng.uniform
    sc=bpy.context.scene
    bark=grain("Ash bark",(.066,.032,.021),(.32,.184,.081),(6.5,6.5,.39))
    from .reference_cast import paint
    far=paint("Mist bark",(.108,.165,.151))
    leaves=[material("Foliage",c) for c in [(.039,.132,.063),(.084,.219,.084),(.216,.36,.073),(.373,.475,.102),(.49,.577,.172)]]
    distant=[paint("Distant foliage",c) for c in [(.109,.194,.147),(.165,.256,.174),(.21,.307,.202)]]
    for m in leaves:
        bs=m.node_tree.nodes.get('Principled BSDF')
        bs.inputs["Emission Color"].default_value=bs.inputs["Base Color"].default_value
        bs.inputs["Emission Strength"].default_value=.17
    soil=grain("Loam",(.125,.067,.028),(.45,.295,.156),(.45,.58,.41))
    part("Path",(0,0,-.061),(23,23,.06),soil)
    for i in range(3):
        ridge=Mesh()
        for j in range(111):
            x=(j-55)*.36
            height=1.35+i*.95+.66*sin(.67*x+2.6*i)+.41*cos(1.56*x-i)+rand(-.065,.065)
            ridge.v.extend([(x,14+i*2,-1),(x,14+i*2,height),(x,15+i*2,height+.15)])
            if j:
                k=3*j
                for l in (k,k+1):ridge.face((l-3,l,l+1,l-2),0)
        bg.append(ridge.build("Haze",[paint("Haze",(.156+i*.086,.309+i*.06,.352+i*.069))]))
    layout=[(-2.23,.25),(1.68,1.85),(-1.37,3.12),(2.79,3.55),(-3.2,2.9),(-2.1,6.1),(1.59,5.69)]
    layout.extend((rand(-9,9),rand(7,13)) for _ in range(20))
    for j,(x,y) in enumerate(layout):
        near=y<7
        # Leave gaps onto the hills while preserving the seeded foreground layout.
        omit=not near and (abs(x)<1.8 or j%4==0)
        trunk=Mesh()
        foliage=Mesh()
        h=rand(3.35,4.83) if near else rand(2.6,5.24)
        r=rand(.139,.243) if near else rand(.09,.16)
        drift=rand(-.36,.36)
        def knot(t):
            return V((drift*t+.093*sin(t*6),.09*sin(t*5.4),h*t))
        trunk.tube([knot(t) for t in (-.034,.045,.15,.36,.57,.8,1)],
                   [r*s for s in (1.94,1.28,1,.91,.74,.43,.065)],14)
        if near:
            for n in range(6):
                a=n*tau/6+rand(-.34,.34)
                ray=V((cos(a),sin(a),0))
                trunk.tube([knot(.11),ray*.2+V((0,0,.13)),ray*.42+V((0,0,.049)),ray*.71-V((0,0,.034))],
                           [r*.47,r*.65,r*.36,.018])
        for n in range(8 if near else 5):
            a=n*2.4+j
            base=knot((.47 if near else .42)+n*.053)
            d=V((cos(a),sin(a),0))
            mid=base+d*.52+V((0,0,rand(.27,.57)))
            top=mid+d*rand(.38,.79)+V((0,0,rand(.25,.74)))
            trunk.tube([base,base.lerp(mid,.49)-V((0,0,.07)),mid,top],[r*.54,r*.39,r*.27,.018])
            for sign in (-1,1):
                other=top+V((-.42*d.y*sign,.42*d.x*sign,rand(-.21,.39)))
                trunk.tube([mid,other.lerp(mid,.39)+V((.05,.02,.09)),other],[r*.2,.039,.008],6)
                for _ in range(50 if near else 22):
                    ang=rand(0,tau)
                    radius=rand(.033,.61)
                    height=rand(-.22,.23)+.22*(1-radius/.61)
                    p=other+V((cos(ang)*radius,sin(ang)*radius,height))
                    shade=min(4,max(0,int(1.45+height*4+rand(-.9,1.4)))) if near else rng.randrange(3)
                    foliage.leaf(p,ang+rand(-.96,.96),rand(.154,.37),rand(.052,.127),rand(-.128,.1),.045,shade)
                if near:
                    # Secondary sprays anchored to the main branch.
                    for m in range(3):
                        ray=V((cos(a+sign*(.35+m*.5)),sin(a+sign*(.35+m*.5)),.35-.28*m))
                        tip=other+ray*.54
                        trunk.tube([other,tip],[.012,.003],5)
                        for q in range(7):
                            t=(q+1)/8
                            foliage.leaf(other.lerp(tip,t),a+sign*(.35+m*.5)+(-1)**q*.87,
                                         .21-.07*t,.062,.026-.076*t,.035,1+(q+m)%3)
        if "backdrop" in scene:
            # Leave a clear view of the story plane, without changing other seeds.
            if not near and y<11 and abs(x)<6:continue
            if near and j in (1,2,5,6):
                x={1:2.46,2:-2.12,5:-3.6,6:4.24}[j]
        if omit:continue
        tree=trunk.build("Forked trunk",[bark if near else far])
        crown=foliage.build("Leaf spray",leaves if near else distant)
        tree.location=crown.location=(x,y,0)
        (mg if near else bg).extend([tree,crown])
        breeze(crown,sc,x,.008 if near else .004)
    # Broken understory at the foot of the distant canopy.
    for layer in range(3):
        brush=Mesh()
        for i in range(94):
            x,y=rand(-10,10),8.5+layer*1.52+rand(-.34,.34)
            h=.265+layer*.208+.13*sin(x*2.14)+rand(0,.43)
            if scene.get("backdrop") and abs(x)<6:h*=.41
            for j in range(17):
                a=rand(0,tau)
                brush.leaf(V((x+rand(-.3,.3),y,0)),a,rand(.17,.65),rand(.09,.23),h*rand(.6,1.14),.16,rng.randrange(3))
        bg.append(brush.build("Woodland fringe",distant))
    # Keep sightlines to hands, the sweeping area and stall legs open.
    working=[a['at'] for a in scene['cast'].values() if a.get("chore")]
    def verge(x,y):
        for ax,ay,_ in working:
            if abs(x-ax)<1.15 and -.65<y<ay+.58:
                return ax+math.copysign(1.29+.22*abs(x-ax),ax)
        return x
    petals=material("Wildflower",(.91,.63,.095))
    dry=material("Dry litter",(.46,.229,.062))
    for row in range(6):
        plants=Mesh()
        for _ in range(72):
            x=rand(.88,4.3)*(-1 if rng.random()<.5 else 1)
            y=rand(-3,6)
            p=V((verge(x,y),y,0))
            size=rand(.09,.44)*min(1,abs(x)*.79)
            for j in range(6):
                plants.leaf(p,rand(0,tau),size*rand(.21,1),rand(.011,.044),size*rand(.31,1.25),size*.22,rng.randrange(4))
            if rng.random()<.15:
                for j in range(5):plants.leaf(p+V((0,0,size*.68)),j*tau/5,.047,.018,.013,.01,5)
        for _ in range(35):
            x,y=rand(-1.4,1.4),rand(-3.2,4)
            plants.leaf(V((x,y,.004)),rand(0,tau),rand(.049,.121),.023,.011,.01,rng.choice((2,4,6)))
        fg.append(plants.build("Meadow",leaves+[petals,dry]))
    for j in range(4):
        grasses=Mesh()
        for i in range(126):
            x=rand(.79,1.89)*(-1 if j%2 else 1)
            y=rand(-2.4,6.5)
            h=rand(.035,.154)
            for k in range(4):
                grasses.leaf(V((verge(x,y),y,0)),rand(0,tau),rand(.022,.1),.011,h,.024,rng.choice((0,1,2,3)))
        fg.append(grasses.build("Grass tips",leaves))
    for i in range(12):
        frond=Mesh()
        x=rand(.97,2.8)*(-1 if i%2 else 1)
        for j in range(6):
            a=j*2.4
            d=V((cos(a),sin(a),0))
            pts=[d*(t*.48)+V((0,0,.43*sin(1.96*t))) for t in [k/9 for k in range(10)]]
            frond.tube(pts,[.009]*10,5,1)
            for k,p in enumerate(pts[1:]):
                for sign in (-1,1):
                    frond.leaf(p,a+sign*1.16,.137-.011*k,.024,.024,.016,2 if k<6 else 3)
        obj=frond.build("Fern fronds",leaves)
        obj.location=(x,rand(-2.8,4),0)
        obj.location.x=verge(x,obj.location.y)
        breeze(obj,sc,i,.058)
        fg.append(obj)

