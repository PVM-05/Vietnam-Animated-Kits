"""GPU miniature renderer for object-led historical exhibits. Units are metres, +Z up."""
import math,random
import moderngl as gl
import numpy as np
import trimesh as tm
from functools import lru_cache
from math import cos,sin,pi
from .direction import ease

def T(x=0,y=0,z=0):
    a=np.eye(4);a[:3,3]=[x,y,z];return a
def S(x,y,z):return np.diag([x,y,z,1.])
def R(a,axis=(0,0,1)):return tm.transformations.rotation_matrix(a,axis)
def unit(v):return v/max(.00001,np.linalg.norm(v))
def color(c):return np.array(list(bytes.fromhex(c)))/255 if isinstance(c,str) else np.array(c)
def look(eye,target):
    f=unit(np.subtract(target,eye));r=unit(np.cross(f,[0,0,1]));u=np.cross(r,f)
    a=np.eye(4);a[:3,:3]=[r,u,-f]
    return a@T(*-np.array(eye))
@lru_cache(None)
def primitive(k,n):
    if k=='box':o=tm.creation.box()
    elif k=='ball':o=tm.creation.icosphere(subdivisions=n)
    elif k=='ring':o=tm.creation.torus(major_radius=.78,minor_radius=.22,major_sections=n,minor_sections=10)
    elif k=='cone':o=tm.creation.cone(1,1,sections=n);o.apply_translation([0,0,-.5])
    else:o=tm.creation.cylinder(1,1,sections=n)
    return np.asarray(o.triangles).reshape(-1,3)
class Batch:
    def __init__(self):self.v=[]
    def mesh(self,p,c):
        faces=p.reshape(-1,3,3)
        normals=np.cross(faces[:,1]-faces[:,0],faces[:,2]-faces[:,0])
        normals/=np.maximum(np.linalg.norm(normals,axis=1,keepdims=True),1e-8)
        self.v.append(np.column_stack([p,normals.repeat(3,axis=0),np.broadcast_to(color(c),p.shape)]).astype('f4'))
    def item(self,k,loc,size,c,n=16,rot=None):
        p=primitive(k,n)*size
        if rot is not None:p=p@rot[:3,:3].T
        self.mesh(p+loc,c)
    def box(self,p,s,c,rot=None):self.item('box',p,s,c,rot=rot)
    def rock(self,p,s,c,n=1):self.item('ball',p,s,c,n)
    def rod(self,a,b,r,c,n=12,k='cyl'):
        d=np.subtract(b,a)
        self.item(k,np.add(a,b)*.5,(r,r,np.linalg.norm(d)),c,n,tm.geometry.align_vectors([0,0,1],unit(d)))
    def disc(self,p,r,h,c,n=24):self.item('cyl',p,(r,r,h),c,n)
    def wheel(self,p,r,c):
        self.item('ring',p,(r,r,r*.92),c,40,R(pi/2,(0,1,0)))
    def finish(self,ctx,prog):
        buf=ctx.buffer(np.concatenate(self.v).tobytes())
        return ctx.vertex_array(prog,[(buf,'3f 3f 3f','xyz','normal','albedo')])

def cannon():
    b=Batch();olive='748054';dark='354639';black='202628';lit='a0a572';iron='667265';brass='c19c54'
    b.box((0,0,.54),(1.03,2.64,.19),dark)
    for y in (-1.13,1.13):
        b.rod((-.96,y,.49),(.96,y,.49),.098,black)
        b.box((0,y,.68),(1.48,.31,.14),olive)
    b.box((0,0,.79),(1.63,2.28,.11),olive)
    for z,r,h,c in [(.87,.74,.12,dark),(.96,.65,.07,lit),(1.16,.44,.36,olive),(1.35,.53,.09,dark)]:
        b.disc((0,0,z),r,h,c,36)
    for j in range(24):
        a=pi*j/12;b.disc((.68*cos(a),.68*sin(a),.94),.025,.034,iron,8)
    for d in (-1,1):
        x=d*.53
        b.box((x,-.26,1.25),(.12,1.17,.65),olive)
        b.box((d*.62,-.79,1.13),(.4,.39,.09),dark)
        b.rod((x,-.81,.85),(x,-.81,1.14),.04,iron)
        b.wheel((d*.69,-.32,1.54),.208,brass)
        for a in (0,pi/2):
            b.rod((d*.69,-.32-.158*cos(a),1.54-.158*sin(a)),(d*.69,-.32+.158*cos(a),1.54+.158*sin(a)),.016,iron)
        b.rod((d*.38,-1.22,.59),(d*.68,-3.02,.34),.082,olive)
        b.rod((d*.68,-2.9,.36),(d*.68,-3.3,.3),.061,dark)
        b.box((d*.68,-3.19,.28),(.21,.22,.112),iron)
        b.rod((x,.41,1.34),(d*.85,.41,1.95),.04,dark)
        for xx in (.12,.78,.99):
            for zz in (1.14,1.56):
                b.rock((d*xx,.571,zz),(.022,.014,.022),'40432a')
        b.box((d*.86,.52,1.61),(.35,.08,1.03),olive)
        b.box((d*.355,.52,1.86),(.31,.08,.54),olive)
        b.box((d*.62,.52,1.46),(.265,.08,.64),olive)
        for z in (1.78,2.07):
            b.box((d*.625,.57,z),(.24,.038,.036),dark)
        b.box((d*.62,.52,2.103),(.85,.08,.073),olive)
        for z in (1.22,1.63,2.0):
            b.rock((d*.947,.574,z),(.026,.015,.026),lit)
        b.rod((d*.53,.19,1.61),(d*.74,.13,2.29),.024,iron)
        b.rod((d*.74,.11,2.3),(d*.74,.32,2.3),.066,black)
    b.box((0,.52,1.34),(1.79,.082,.51),olive)
    # Continuous paint on the lower armour. No extruded type.
    from PIL import Image,ImageFont,ImageDraw
    img=Image.new('1',(216,52));dr=ImageDraw.Draw(img)
    dr.text((108,23),'510681',font=ImageFont.truetype('arialbd.ttf',53),fill=1,anchor='mm')
    for y,row in enumerate(np.asarray(img,dtype=int)):
        xs=np.where(np.diff(np.r_[0,row,0]))[0]
        for l,r in xs.reshape(-1,2):
            b.box(((108-(l+r)/2)*.0065,.563,1.355+(26-y)*.0065),((r-l)*.0065,.001,.0066),'fff3cd')
    b.box((0,-.34,1.79),(.36,1.22,.32),dark)
    b.box((0,-.55,1.985),(.44,.64,.085),iron)
    for i in range(5):
        x=(i-2)*.076;b.rod((x,-.81,2.075),(x,-.45,2.075),.034,brass)
        b.rod((x,-.45,2.075),(x,-.33,2.075),.034,'b07947',12,'cone')
    def tube(a,z,r,c,n=24):
        b.rod((0,a,1.81+.134*a),(0,z,1.81+.134*z),r,c,n)
    tube(-.1,1.15,.128,olive);tube(1.15,3.02,.062,iron)
    for y in (.78,1.08,1.34,2.89):tube(y,y+.074,.093,dark)
    b.rod((0,3.27,2.248),(0,2.86,2.193),.142,dark,24,'cone')
    tube(3.259,3.29,.144,iron);tube(3.29,3.295,.116,'10151b')
    b.rod((0,1.16,.59),(0,1.7,.52),.065,dark)
    return b
def tire():
    b=Batch();b.wheel((0,0,0),.487,'292a2a')
    b.rod((-.094,0,0),(.094,0,0),.31,'4f583e',36)
    for d in (-1,1):
        b.rod((d*.092,0,0),(d*.11,0,0),.266,'81805b',32)
        b.rod((d*.11,0,0),(d*.157,0,0),.13,'42493b',24)
        for j in range(8):
            y=.204*sin(j*pi/4);z=.204*cos(j*pi/4)
            b.rod((d*.108,y,z),(d*.115,y,z),.043,'282c25')
            b.rock((d*.15,y*.49,z*.49),(.018,)*3,'9c8c6a')
    for j in range(38):
        a=j*2*pi/38
        b.box((0,-.476*sin(a),.476*cos(a)),(.182,.051,.029),'705039' if j%7 in (0,1,3) else '383531',R(a,(1,0,0)))
        if j%5==0:b.rock((.068,-.444*sin(a),.444*cos(a)),(.057,.057,.044),'835837')
    return b

def landscape(kind):
    b=Batch();rng=random.Random(1954);u=rng.uniform
    if kind=='gallery':
        b.box((0,0,-.38),(60,60,.47),'303f4f')
        b.disc((0,0,-.09),3.7,.18,'928578',80)
        b.disc((0,0,-.125),3.72,.044,'f9bb50',80)
        for y in (-6,12):
            b.box((0,y,3),(24,.24,8),'3c5361')
            for x in range(-11,12):
                b.box((x,y*.965,2.8),(.05,.1,6),'958565')
        return b
    if kind=='map':
        b.box((0,0,-.3),(19,24,.55),'b6a471')
        for _ in range(700):
            x,y=u(-9,9),u(-12,12)
            if abs(x)<1.7+.68*cos(y):continue
            b.rock((x,y,.01),(u(.45,1.1),u(.48,1.21),u(.25,1.23)),rng.choice(['647955','608365','94a060','74844f']))
        for j in range(65):
            y=-8+j*.25
            b.rod((.42*sin(y)-.6,y,.031),(.42*sin(y+.25)-.6,y+.25,.031),.095,'448d9c')
        for x,y in [(0,0),(.97,1.2),(.4,-1.25),(-.26,2.58),(.17,-3.25),(-.8,-1.74)]:
            b.disc((x,y,.09),.27,.18,'974734');b.rod((x,y,.12),(x,y,.88),.027,'f6d595')
            for j,shade in enumerate(('31519a','fff2d2','c53022')):
                b.box((x+.066+.132*j,y,.75),(.132,.042,.225),shade)
        return b
    b.box((0,0,-.28),(6.8,54,.55),'805644')
    for x in (-.91,.91):
        for k in range(4):
            xx=x+u(-.115,.115)
            b.box((xx,0,.002),(.018,44,.006),'553b34')
    for i in range(470):
        x,y=u(-2.8,2.9),u(-7,14)
        r=u(.018,.094)
        b.rock((x,y,.004),(r,r*u(.8,2.4),r*u(.12,.45)),rng.choice(['5c423a','966850','a07254','6b4939']),0)
    for i in range(140):
        x,y=u(-6,-3.83),u(-19,24)
        b.rock((x,y,u(-1.5,3.2)),(u(.8,1.67),u(1,3),u(.9,2.8)),rng.choice(['435362','586679','374856','434e54']))
    b.rock((-3.37,-2.05,.34),(1.02,1.65,1.56),'647183',1)
    for i in range(22):
        yy=u(-3.2,-.85)
        b.rock((-2.8,yy,u(.08,1.44)),(.36,u(.18,.54),u(.21,.58)),rng.choice(['4b5159','646a73','484d58']),0)
    for i in range(85):
        x,y=u(13,32),u(-30,38)
        b.rock((x,y,-6),(u(3,6),u(3,6),u(3,10)),rng.choice(['22465b','365a6a','294f66']))
    for i in range(90):
        x,y=rng.choice([u(-5.5,-2.76),u(8.7,17)]),u(-18,23)
        z=0 if x<0 else -max(0,x-3)*.48
        h=u(3,8)
        b.rod((x,y,z-.9),(x+.25,y,z+h),u(.065,.18),'383832',8)
        for k in range(4):
            b.rock((x+u(-.69,.7),y+u(-.6,.6),z+h+u(-.8,.6)),(1.43,1.45,1.17),rng.choice(['245443','316954','486941','39715a']),1)
    for _ in range(160):
        x,y,z=u(7.5,15),u(-15,22),u(-2,5)
        b.rock((x,y,z),(1.14,1.21,.92),rng.choice(['265040','326750','285762']))
    for i in range(160):
        x=rng.choice([-1,1])*u(1.94,3.2);y=u(-9,14)
        for k in range(5):
            b.rod((x,y,.005),(x+u(-.33,.32),y+u(-.29,.29),u(.1,.56)),.044,rng.choice(['5b883b','567437','809144']),4,'cone')
    # Root buttresses beside the outside trail.
    x,y=1.61,-1.15
    b.rod((x,y,0),(x-.08,y,.92),.307,'69452b')
    b.disc((x-.08,y,.925),.293,.024,'c69155')
    for j in range(9):
        a=j*2*pi/9
        b.rod((x+.19*cos(a),y+.19*sin(a),.43),(x+.79*cos(a),y+.79*sin(a),.035),.155,'75482a',9,'cone')
        b.rod((x+.27*cos(a),y+.27*sin(a),.03),(x-.08+.29*cos(a),y+.29*sin(a),.89),.037,'462c21',6)
    for x,y in [(2.56,-1.03),(-1.8,3.4),(1.99,7.8)]:
        b.rod((x,y,0),(x,y,1.45),.045,'56422e')
        b.disc((x,y,1.32),.106,.22,'ffdd68')
        for z in (1.18,1.46):b.disc((x,y,z),.143,.06,'333226')
    for x in (-.39,.39):b.rod((x,10,0),(x,10,.92),.118,'503526')
    b.rod((-.61,10,.62),(.61,10,.62),.29,'976143')
    for d in (-1,1):
        b.rod((.41*d,10,.62),(.48*d,10,.62),.44,'53422e',32)
        b.rod((.48*d,10,.62),(.60*d,10,.62),.13,'262626')
        for j in range(10):
            a=j*.2*pi
            b.rock((.49*d,10+.35*cos(a),.62+.35*sin(a)),(.024,.027,.027),'bd9367')
    for i in range(12):b.wheel((-.32+i*.056,10,.62),.38,'be9552')
    return b

VERT="""#version 330
in vec3 xyz,normal,albedo;
uniform mat4 world,view;
out vec3 p,n,c,loc;
void main(){
p=(world*vec4(xyz,1)).xyz;loc=xyz;
n=normalize(transpose(inverse(mat3(world)))*normal); c=albedo;
gl_Position=view*vec4(p,1);
}"""
FRAG="""#version 330
in vec3 p,n,c,loc;
uniform vec3 eye;
uniform float mode,clock;
uniform mat4 invgun;
uniform int object;
out vec4 result;
float hash(vec2 p){vec3 q=fract(p.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float grain(vec2 p){vec2 f=fract(p);f=f*f*(3.-2.*f);vec2 i=floor(p);
return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);}
void main(){
vec3 N=normalize(n), V=normalize(eye-p);
float D=length(eye-p);
vec3 L=normalize(vec3(.55,.46,.83));
float key=dot(N,L),edge=pow(1.-abs(dot(N,V)),3.);
float g=grain((loc.xy+loc.z*.39)*14.)-.5;
if (object==0 && mode<.5) g+=1.4*(grain((loc.xy+loc.z*.52)*3.4)-.5);
if (object==1) g+=.63*(grain((loc.xz+loc.y*.39)*36.)-.5);
vec3 rgb=c*(.67+.49*smoothstep(-.18,.54,key)+.105*g);
if(mode<.5){
 rgb*=vec3(.57,.74,1.07);
 for(int i=0;i<3;i++){
 vec3 d=(i==0?vec3(2.56,-1.03,1.32):i==1?vec3(-1.8,3.4,1.32):vec3(1.99,7.8,1.32))-p;
 rgb+=vec3(1.,.52,.19)*c*(.55+max(0.,dot(N,normalize(d))))*(2.48+.12*sin(clock*9.))/(.64+dot(d,d));}
 if(c.r>.97 && c.b<.51)rgb=vec3(1.45,1.06,.53);
}
if(object==0 && mode!=1.){
 vec3 q=(invgun*vec4(p,1)).xyz;
 if(p.z<.12){
 float shade=exp(-pow(abs(q.x/1.22),2.)-pow(abs((q.y+.24)/2.1),2.));
 vec2 d=abs(q.xy)-vec2(.91,1.13);
 rgb*=1.-.52*shade-.36*exp(-16.*dot(d,d));
 rgb+=.034*(grain(p.xy*vec2(3.,1.7))-.5);
 }}
if(object==1)rgb+=vec3(.18,.19,.15)*pow(max(0.,dot(N,normalize(L+V))),25.);
rgb+=edge*vec3(.08,.13,.14)*max(0.,N.z+.24);
if(object==1 && abs(dot(N,V))<.135)rgb*=.47;
if(mode<.5)rgb=mix(rgb,vec3(.27,.45,.61),smoothstep(4.,27.,D)*.91);
result=vec4(rgb,1);
}"""

def gun_pose(f,crew=False):
    if f<925:return (0,3.65+.7*ease((f-330)/240)-.42*ease((f-575)/165)+.15*ease((f-740)/184),0)
    u=max(0,min(1,(f-925)/323))
    v=ease((f-1185)/63) if crew else ease((f-1100)/148)
    recoil=.07*math.sin((f-1248)*.39)*math.exp(-(f-1248)/8) if f>=1248 else 0
    return -.135*v,4.08*(1-u*u)+recoil,-.59*v+recoil*.56

class Table:
    def __init__(self,w,h,crew=False):
        self.crew=crew
        self.w=w;self.h=h
        self.ctx=ctx=gl.create_standalone_context(require=330)
        ctx.enable(gl.DEPTH_TEST)
        self.fbo=ctx.simple_framebuffer((w,h),components=3,samples=4)
        self.dest=ctx.simple_framebuffer((w,h),components=3)
        vert,frag=VERT,FRAG
        if crew:
            from .campaign import PAINT,UNIFORMS,uniforms,victory,victory_flag
            vert=vert.replace('void main(){','uniform int object; uniform float clock; void main(){').replace('gl_Position=view','if(object==5)p.y+=loc.x*(.118*sin(loc.x*5.-clock*7.)+.049*sin(loc.x*11.-clock*6.+loc.z*2.)); gl_Position=view')
            frag=frag.replace('void main(){',UNIFORMS+'void main(){').replace('result=vec4(rgb,1);',PAINT+'result=vec4(rgb,1);')
        self.prog=prog=ctx.program(vertex_shader=vert,fragment_shader=frag)
        self.objects={k:b.finish(ctx,prog) for k,b in [('gun',cannon()),('wheel',tire())]}
        for k,c,r in [('rope','dcb676',.033),('trace','ed5d38',.052),('twig','ebc77e',.016)]:
            b=Batch();b.rod((0,0,0),(0,0,1),r,c)
            self.objects[k]=b.finish(ctx,prog)
        if crew:
            for k,b in uniforms().items():self.objects['cast_'+k]=b.finish(ctx,prog)
            self.objects['summit']=victory().finish(ctx,prog)
            self.objects['banner']=victory_flag().finish(ctx,prog)
        self.eye=np.eye(4)
        self.dustrng=np.random.default_rng(1954).normal(size=(72,3))
    def draw(self,k,M):
        self.prog['world'].write(M.T.astype('f4').tobytes())
        self.objects[k].render()
    def line(self,k,a,b):
        v=np.subtract(b,a);r=np.linalg.norm(v)
        if r>.0001:self.draw(k,T(*a)@tm.geometry.align_vectors([0,0,1],v/r)@S(1,1,r))
    def frame(self,s,cam,f):
        import cv2
        if 'source_span' in s:
            start,end=s['source_span']
            f=start+(end-start)*(f-s['start'])/(s['frames']-1)
        kind=s['set'];mode=['pass','map','gallery'].index(kind)
        if kind not in self.objects:self.objects[kind]=landscape(kind).finish(self.ctx,self.prog)
        w,h=self.w,self.h
        self.fbo.use()
        self.fbo.clear(.29,.46,.61)
        x,y,a=gun_pose(f,self.crew) if mode==0 else (0,0,0)
        if s['id']=='hook':x,y,a=gun_pose(1130+f*.86,self.crew)
        gun=T(x,y,0)@R(a)
        eye=np.array(cam['pos'],float);target=np.array(cam['target'],float)
        if s.get('follow'):
            eye+=gun[:3,3];target+=gun[:3,3]
        if 1248<=f<1267:eye[2]+=.068*sin((f-1248)*1.54)*math.exp(-(f-1248)/6)
        z=1/math.tan(math.radians(cam['fov']/2))
        proj=np.array([[z*h/w,0,0,0],[0,z,0,0],[0,0,-1.001,-.08004],[0,0,-1,0]])
        view=look(eye,target)
        if mode==0:
            # Grade of the pass relative to the horizon.
            cam['roll']=math.degrees(.208*view[0,1])
            view=R(math.radians(cam['roll']))@view
        cam.update(pos=eye.tolist(),target=target.tolist())
        vp=proj@view
        p=self.prog
        p['view'].write(vp.T.astype('f4').tobytes())
        p['invgun'].write(np.linalg.inv(gun).T.astype('f4').tobytes())
        p['eye'].value=tuple(eye);p['mode'].value=mode;p['clock'].value=f/30
        p['object'].value=0
        win=self.crew and s['id']=='victory'
        if win:
            self.fbo.clear(.54,.76,.89)
            self.draw('summit',self.eye)
            p['object'].value=5
            self.draw('banner',T(-.93,-.58,0))
        else:self.draw(kind,self.eye)
        p['object'].value=1
        if win:pass
        elif kind=='map':
            points=[(-5.4+5.3*i/58,5-4.5*i/58+.36*sin(i*.28),1.3-.01*i) for i in range(59)]
            for j in range(int(58*ease((f-150)/151))):self.line('trace',points[j],points[j+1])
        else:
            self.draw('gun',gun)
            for d in (-1,1):
                for t in (-1,1):self.draw('wheel',gun@T(.91*d,1.13*t,.49)@R(-(y+d*.91*a)/.49,(1,0,0)))
            if kind=='pass':
                tip=(gun@[0,1.7,.52,1])[:3];win=np.array([0,10,.62])
                snap=ease((f-925)/17) if s['id']!='hook' else 1
                for sign in (-1,1):
                    begin=tip if sign<0 else win
                    end=(1-snap)*(.5*tip+.5*win)+snap*(begin+np.array([sign*.54,-sign*.86,-begin[2]+.065]))
                    last=begin
                    for i in range(1,11):
                        u=i*.1
                        pt=begin*(1-u)+end*u
                        pt[2]+=sin(pi*u)*(-.066+.84*sin(snap*pi))
                        self.line('rope',last,pt);last=pt
                    if snap>0:
                        for i in range(-2,3):self.line('twig',last,last+np.array([i*.041,-sign*.12,.04*cos(i)]))
                dt=(f-1248)/30
                if 0<=dt<1:
                    for v in self.dustrng:
                        pos=np.array([-2.4,-2.23,.42])+v*dt*1.82+[.8*dt,0,2.1*dt-4.6*dt*dt]
                        if pos[2]>0:self.line('twig',pos,pos+v*.045)
        if self.crew and kind=='pass':
            from .campaign import cast
            cast(self,s,eye,gun,f)
        self.ctx.copy_framebuffer(self.dest,self.fbo)
        im=np.frombuffer(self.dest.read(components=3,alignment=1),np.uint8).reshape(h,w,3)[::-1].copy()
        return im
