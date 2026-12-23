import math,os,random,sys,subprocess,json,re
import numpy as np, cv2, moderngl as gl
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
from math import sin,cos,pi,sqrt,exp
from pathlib import Path
cv2.setNumThreads(3)
V=np.array
def norm(v):return v/max(.00001,np.linalg.norm(v))
def sat(x):return min(1,max(0,x))
def ease(x):x=sat(x);return x*x*(3-2*x)
def pulse(x):return sin(pi*sat(x))
def mix(a,b,t):return a+(b-a)*t
def M(x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1):
 a,b,c,d,e,f=cos(rx),sin(rx),cos(ry),sin(ry),cos(rz),sin(rz)
 m=V([[c*e,c*-f,d,x],[a*f+b*d*e,a*e-b*d*f,-b*c,y],[b*f-a*d*e,b*e+a*d*f,a*c,z],[0,0,0,1.]])
 if not isinstance(s,(int,float)) or s!=1:m[:3,:3]*=s
 return m
I=M()
@lru_cache(None)
def rgb(h):return [int(h[i:i+2],16)/255 for i in (0,2,4)]
ctx=gl.create_standalone_context()
W,H=1920,1080
from lighting import Finish
preview=os.environ.get("CB_DRAFT")=="1"
finish=Finish(ctx,W//2,H//2) if preview else Finish(ctx,W,H)
prog=finish.prog
def begin_scene(shot):
 finish.shot=shot;finish.scene=int(shot[0])
meshes={}; batches={}
def mesh(kind,verts):
 b=ctx.buffer(np.float32(verts).tobytes());buf=ctx.buffer(reserve=800000)
 vao=ctx.vertex_array(prog,[(b,'3f 3f','pos','n'),(buf,'16f 4f 1f /i','model','dye','material')])
 meshes[kind]=(vao,buf);batches[kind]=[]
def build():
 v=[]
 def tri(a,b,c,ns=None):
  a,b,c=map(V,[a,b,c]);n=norm(np.cross(b-a,c-a))
  if ns is None:ns=[n]*3
  for x,y in zip([a,b,c],ns):v.append([*x,*y])
 for axis in range(3):
  for sign in [1,-1]:
   q=[np.roll([sign,a,b],axis) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
   if sign<0:q.reverse()
   tri(*q[:3]);tri(q[0],q[2],q[3])
 mesh('b',v)
 for k,N,L in [('e',40,26),('l',9,6)]:
  v=[]
  def pt(i,j):
   t=i*2*pi/N;p=j*pi/L-pi/2
   return [cos(t)*cos(p),sin(p),sin(t)*cos(p)]
  for i in range(N):
   for j in range(L):
    a,b,c,d=pt(i,j),pt(i,j+1),pt(i+1,j+1),pt(i+1,j)
    tri(a,b,c,[a,b,c]);tri(a,c,d,[a,c,d])
  mesh(k,v)
  if k=='l':mesh('puff',v)
 for k,N,r in [('c',32,1),('cone',20,.015),('star',10,1)]:
  v=[]
  def pt(i,y):
   a=i*2*pi/N+(pi/2 if k=='star' else 0)
   w=(r if y==1 else 1)*(.41 if k=='star' and i%2 else 1)
   return [w*cos(a),y,w*sin(a)]
  for i in range(N):
   a,b,c,d=pt(i,-1),pt(i,1),pt(i+1,1),pt(i+1,-1)
   tri(a,b,c);tri(a,c,d);tri([0,1,0],c,b);tri([0,-1,0],a,d)
  mesh(k,v)
build()
def fabric_mesh():
 verts=[]
 for i in range(48):
  for j in range(8):
   for side in (-1,1):
    for dx,dy in [(0,0),(1,0),(1,1),(0,0),(1,1),(0,1)][::side]:
     verts.append((1.35*(i+dx)/48,.9*((j+dy)/8-.5),0,0,0,side))
 mesh('fabric',verts)
fabric_mesh()
def fabric(matrix,t):
 batches['fabric'].append([*matrix.T.flat,1.,1.,1.,-1.-t,9.])
black='221d2b';white='fff4d9';red='d62828';gold='ffc339';olive='647443';skin='efaa70';blue='2674b1';iron='394050';grass='48745a'
# Named palettes keep existing character inks and unlit symbols intact.
surface={}
for code,palette in enumerate(["8f8b83 968779 735969 ae9674 b19d7c 997f6d","935233 87513a 623333 472637 7b4743 582836 67342e 53392a 785447 604229 804126 ad6036","647443 394050 434646 5d6843 29332a 81905a 727949 414d35 56623e 465736 b9b7be e7cfaf 795669 28312e 807c67 455339 45463a 6a714a 8b995a b99f66 455044","cfb796 f8e4b9 ffeac5 ffedcd e1c391 c5ac87 cfb08a 9c9689 d3a370 daa081","58844c 87a949 456940 b3ba4f 66843d 789347 528141 547642 315a42 85a43c 457433 354f38 78a447 516e39 97af4b c3c858","43585c 36505a 35445c 3c435b 344e62","90939d 393649 947734 68764a 5a6572 942542","d4bba2"],1):
 for col in palette.split():surface[col]=code
surface.update({'6a8745':12,'697441':3,'454f35':3,'414d35':3,'a1aa74':3,'466444':12})
surface.update({'a91d32':14,'ab1831':14,'dad6bd':15,'b1bcb4':15,'546674':15,'65969c':16,'946237':2,'70422c':2,'e3c599':2,'b1844e':2,'547878':3,'78815e':7,'dfd3b9':7,'618b9d':13})
def put(k,m,c,o=1):
 batches[k].append([*m.T.flat,*rgb(c),o,10 if k=="puff" else surface.get(c,0)])
def shape(k,p,x,y,z,a,b,c,col,o=1,**kw):put(k,p@M(x,y,z,s=(a,b,c),**kw),col,o)
def box(*a,**k):shape('b',*a,**k)
def ball(*a,**k):shape('e',*a,**k)
def low(*a,**k):shape('l',*a,**k)
def cyl(*a,**k):shape('c',*a,**k)
def cone(*a,**k):shape('cone',*a,**k)
def rod(p,a,b,r,col,o=1):
 a,b=V(a),V(b);z=(b-a)*.5
 u=norm(np.cross(z,[1,0,0] if abs(z[0])<.001 or abs(z[1])+abs(z[2])>.01 else [0,1,0]))
 m=M(*((a+b)*.5));m[:3,:3]=np.stack([r*u,z,r*norm(np.cross(u,z))],1)
 put('c',p@m,col,o)
studio_fov=[37,0]
def cam(eye,at,fov=37,roll=0):
 global VP
 studio_fov[:]=[fov,roll]
 finish.eye=V(eye);finish.target=V(at)
 z=norm(V(eye)-V(at));x=norm(np.cross([0,1,0],z));y=np.cross(z,x)
 v=I.copy();v[:3,:3]=V([x*cos(roll)+y*sin(roll),y*cos(roll)-x*sin(roll),z]);v[:3,3]=-v[:3,:3]@V(eye)
 s=1/math.tan(fov*pi/360)
 VP=V([[s*9/16,0,0,0],[0,s,0,0],[0,0,-1.0002,-.040004],[0,0,-1,0]])@v
def project(q):
 v=VP@V([*q,1]);return (round((v[0]/v[3]+1)*W/2),round((1-v[1]/v[3])*H/2))
def render(sky):
 finish.chroma=sky=='12fe27'
 if batches['puff']:
  batches['puff'].sort(key=lambda row:-sum((x-y)**2 for x,y in zip(row[12:15],finish.eye)))
 im=finish.render(VP,batches,meshes)
 return cv2.resize(im,(W,H)) if preview else im

# Replay only immutable geometry. Animated transforms and cloth stay in draw().
def fixed_set(fn):
 cache={}
 def call(*args):
  if args not in cache:
   start={k:len(v) for k,v in batches.items()}
   fn(*args)
   cache[args]={k:v[start.get(k,0):] for k,v in batches.items() if len(v)>start.get(k,0)}
  else:
   for k,v in cache[args].items():batches[k].extend(v)
 return call
