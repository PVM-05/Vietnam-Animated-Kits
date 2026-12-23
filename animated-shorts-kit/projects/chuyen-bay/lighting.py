"""Cel daylight and material passes. All texture coordinates are anchored in 3D."""
import numpy as np, moderngl as gl
from math import sin
VERT="""#version 330
uniform mat4 vp,lightVP; uniform float filmTime;
uniform int passID;
uniform vec2 size;
in vec3 pos,n;
in mat4 model;
in vec4 dye;
in float material;
out vec3 normal,world,local,extent;
flat out vec4 color;
flat out int mat;
void main(){
 vec3 base=pos,nn=n;
 if(material==9.){
  float t=-1.-dye.a;
  float a=6.*pos.x-5.*t+.76*pos.y,b=12.*pos.x-7.*t-1.22*pos.y;
  base.z=pos.x*(.091*sin(a)+.035*sin(b));
  base.y+=pos.x*(.035*sin(a)-.017*cos(b));
  nn=n.z*vec3(-.091*sin(a)-.035*sin(b)-pos.x*(.546*cos(a)+.42*cos(b)),0.,1.);
 }
 vec4 q=model*vec4(base,1);
 if(material==5. && q.y>1.){
  float w=smoothstep(1.,6.,q.y);
  q.x+=w*(.054*sin(filmTime*1.77+.56*q.z)+.016*sin(q.x*2.6+filmTime*3.8));
  q.z+=.031*w*sin(q.y*1.69+filmTime*2.13);
 }
 if(material==11.){
  // World-space endpoints and joint. Blend the two strokes around the joint.
  vec3 a=model[0].xyz,b=model[1].xyz,c=model[2].xyz;
  float t=pos.x, u=clamp((t-.332)/.336,0.,1.);
  vec3 ab=mix(a,b,.664),bc=mix(b,c,.336);
  vec3 center=t<.332?mix(a,b,2.*t):t>.668?mix(b,c,2.*t-1.):mix(mix(ab,b,u),mix(b,bc,u),u);
  vec3 axis=normalize(mix(b-a,c-b,u)+vec3(.000001));
  vec3 basis=normalize(cross(axis,abs(axis.z)>.94?vec3(1,0,0):vec3(0,0,1)));
  normal=pos.y*basis+pos.z*cross(axis,basis);
  q=vec4(center+model[3].w*(1.05-.12*t)*normal,1.);
 }else normal=normalize(transpose(inverse(mat3(model)))*nn);
 local=pos;world=q.xyz;
 extent=vec3(length(model[0].xyz),length(model[1].xyz),length(model[2].xyz));
 color=dye;mat=int(material);
 if(passID==0){gl_Position=lightVP*q;return;}
 vec4 p=vp*q;
 if(passID==1){
  if(dye.a<=0.){gl_Position=vec4(3,0,0,1);return;}
  float px=dye.a;
  if(dye.a>=5.){
   // Character ink scales with the figure. A little heavier under the chin.
   p=vp*vec4(q.xyz+normal*(dye.a-5.)*(1.+.42*max(0.,-normal.y)),1.);px=.55;
  }
  vec2 delta=(vp*vec4(normal,0)).xy;
  p.xy+=normalize(delta+vec2(.00001))*px*2.*p.w/size;
  p.z+=0.00020*p.w;
 }
 gl_Position=p;
}"""
NOISE="""
uniform sampler2D noiseMap;
float noise2(vec2 p) {
 vec2 a=floor(p),b=fract(p);
 return texture(noiseMap,(a+b*b*(3.-2.*b)+.5)/512.).r;
}
float fbm(vec2 p){
 return .50*noise2(p)+.27*noise2(p*2.18+11.4)+.15*noise2(p*4.67)+.08*noise2(p*10.7);
}
"""
FRAG="""#version 330
uniform int passID,scene;
uniform float filmTime;
uniform vec3 sun,eye;
uniform mat4 lightVP;
uniform sampler2DShadow shadows;
uniform float span;
in vec3 normal,world,local,extent;
flat in vec4 color;
flat in int mat;
out vec4 frag;
"""+NOISE+"""
float sunlight(vec3 N){
 vec3 p=(lightVP*vec4(world+N*.00035*span,1)).xyz*.5+.5;
 if(any(greaterThan(abs(p.xy-.5),vec2(.498))))return 1.;
 float s=0.;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
 s+=texture(shadows,p+vec3(vec2(i,j)*1.3/4096.,-.000049));
 }
 return s/9.;
}
void main(){
 if(passID==0){frag=vec4(0);return;}
 vec3 N=normalize(normal),V=normalize(eye-world);
 float dist=length(eye-world);
 vec3 c=color.rgb;
 float haze=1.-exp(-max(dist-5.,0.)*(scene==4?.018:scene==7?.018:scene==5?.007:.012));
 if(scene==4)haze+=.16*exp(-max(world.y,0.)*.75)*smoothstep(5.,22.,dist);
 haze=clamp(haze,0.,.84);
 vec3 air=scene==3?vec3(.063,.113,.219):scene==2?vec3(.51,.34,.50):vec3(.81,.864,.91);
 if(mat==13 && passID==2){
  vec2 a=local.xy*.5+.5;
  float fog=fbm(a*vec2(8,4)+.16*noise2(a*65.));
  float peak=.42+.104*exp(-95.*pow(abs(a.x-.766),2.))+.075*noise2(a*vec2(22.,.7))+.066*noise2(a*6.);
  vec3 paint=mix(vec3(.92,.833,.65),vec3(.378,.717,.82),smoothstep(.46,1.,a.y));
  paint=mix(paint,vec3(.987,.923,.792),smoothstep(.468,.627,fog));
  if(a.y<peak)paint=mix(vec3(.15,.45,.43),vec3(.48,.664,.638),fog);
  if(a.y<.435){
   float water=fbm(a*vec2(31,181));
   paint=mix(vec3(.251,.645,.727),vec3(.69,.872,.862),water);
   float coast=.205+1.47*pow(abs(a.y-.219),2.)+.021*fog;
   if(a.x<coast+.067)paint=vec3(.919,.866,.692);
   if(abs(a.x-coast)<.023)paint=vec3(.26,.404,.298);
   if(a.x>.59&&a.y>.383+.036*noise2(a*45.))paint=vec3(.185,.377,.324);
  }
  frag=vec4(paint*(.93+.13*noise2(a*294.)),1);return;
 }
 if(mat==9 && passID==2){
  vec2 q=local.xy-vec2(.675,0.);
  float angle=abs(mod(atan(q.x,q.y)+.62831853,1.25663706)-.62831853);
  float edge=.27*.30901699/cos(angle-1.25663706);
  c=length(q)<edge?vec3(1.,.873,.163):local.y>0.?vec3(214.,40.,40.)/255.:vec3(38.,116.,177.)/255.;
  float folds=dot(N,sun);
  float detail=.97+.057*noise2(local.xy*377.);
  frag=vec4(mix(c*detail*(.842+.228*folds+.081*step(.2,folds))+.086*pow(1.-max(dot(N,V),0.),3.),air,haze),.0);return;
 }
 if(passID==1||color.a<0.){
  if(passID==1)c=vec3(.128,.077,.106);
  if(scene==3 && c.g>.87 && c.b>.77)c*=vec3(.854,.84,.88);
  frag=vec4(mix(c,air,haze*.79),0.);return;
 }
 if(mat==17){
  // Ivory head from every side, one soft crescent away from the key.
  float turn=dot(N,normalize(sun+vec3(0.,.25,0.)));
  float edge=1.-clamp(dot(N,V),0.,1.);
  float shade=smoothstep(.12,-.62,turn)*smoothstep(.12,.62,edge);
  vec3 cool=scene==3?vec3(.66,.72,.9):scene==2?vec3(.86,.75,.86):vec3(.85,.85,.925);
  vec3 lit=scene==3?vec3(.87,.88,.95):vec3(1.);
  frag=vec4(mix(c*mix(lit,cool,shade),air,haze*.79),0.);return;
 }
 vec3 pos=local*extent;
 vec2 uv=mat==1?world.xz:vec2(pos.x+.71*pos.z,pos.y+.51*pos.z);
 vec3 weight=pow(abs(local),vec3(5.));weight/=max(.0001,weight.x+weight.y+weight.z);
 float pat=fbm(uv*4.1),grain=noise2(uv*142.);
 float facing=clamp(dot(N,V),0.,1.);
 if(mat==10){
  float plume=fbm(pos.xy*7.+pos.z);
  float f=smoothstep(.13,.96,facing+.64*(plume-.47));
  frag=vec4(mix(c*vec3(.72,.72,.78),c*1.21,smoothstep(-.25,.39,dot(N,sun)+plume-.51)),color.a*f);
  return;
 }
 float rough=.21;
 float wet=0.;
 float metal=0.;
 float albedo=1.+.12*(pat-.5)+.048*(grain-.5);
 if(mat==1){
  vec2 a=world.xz;
  float bed=fbm(a*.74+.21*fbm(a*2.));
  float d=fbm(a*vec2(1.6,4.2));
  float tracks=abs(abs(a.x)-1.22);
  float tire=(1.-smoothstep(.26,.44,tracks))*(.48+.52*step(.36,fract(a.y*4.1)));
  float chip=smoothstep(.68,.79,noise2(a*45.));
  c=mix(c*.67,vec3(.66,.498,.36),.45*bed+.31*d);
  c*=.70+.47*d+.14*grain+.15*chip-.12*tire*(scene==5?0.:1.);
  wet=smoothstep(.583,.612,bed+.108*(d-.5)+.049*(grain-.5))*(scene==4?.84:.27);
  rough=.6;
 }else if(mat==2){
  float wave=sin(95.*uv.y+fbm(uv*vec2(1.,10.))*14.);
  albedo*=.81+.29*fbm(uv*vec2(3.,62.))+.06*wave+.105*pat;
  c+=vec3(.067,.024,.0)*pat;
 }else if(mat==3){
  metal=1.;
  vec3 grit=vec3(fbm(pos.zy*28.),fbm(pos.xz*28.),fbm(pos.xy*28.));
  float fleck=dot(grit,weight);
  vec3 tarnish=vec3(fbm(pos.zy*6.13),fbm(pos.xz*6.13),fbm(pos.xy*6.13));
  float oxidation=smoothstep(.637,.779,dot(tarnish,weight)+.43*(fleck-.5));
  vec3 scuff=vec3(noise2(pos.zy*vec2(16.,143.)),noise2(pos.xz*vec2(145.,28.)),noise2(pos.xy*vec2(27.,154.)));
  float scratch=smoothstep(.765,.93,dot(scuff,weight))*smoothstep(.447,.69,fleck);
  c=mix(c,vec3(.456,.227,.112),.525*oxidation);
  c+=.113*scratch+.112*(fleck-.5);
  albedo=.965+.086*dot(tarnish,weight)+.034*(grain-.5);
  c=mix(c,vec3(.34,.235,.161),.5*(1.-smoothstep(.12,.72,world.y+.23*pat)));
  rough=.605;
 }else if(mat==14){
  vec2 wool=world.xz+world.y*.62;
  float fiber=noise2(wool*vec2(239,119));
  albedo=.84+.18*fbm(wool*8.)+.12*fiber;
  c*=vec3(1.,.88,.84);rough=.13;
 }else if(mat==15){
  vec2 stone=world.xz;
  float veins=fbm(stone*1.84+.65*fbm(stone*3.7));
  albedo=.928+.103*veins-.071*smoothstep(.605,.645,veins);
  rough=.42;
 }else if(mat==16){
  vec2 a=local.xz;
  float ripple=sin(length(a)*56.-filmTime*6.+1.66*noise2(a*23.));
  c=mix(vec3(.108,.393,.482),vec3(.675,.838,.859),.27+.17*ripple+.229*(1.-facing));
  rough=.71;
 }else if(mat==12){
  vec2 g=world.xz;
  float spots=fbm(g*.68+fbm(g*1.7));
  float blades=noise2(g*vec2(77.,29.)+spots);
  c=mix(vec3(.246,.343,.166),vec3(.68,.711,.306),smoothstep(.205,.833,spots));
  c*=.81+.31*blades+.075*noise2(g*6.5);
  float stripe=smoothstep(.53,.68,fbm(g*vec2(2.4,.43)));
  c=mix(c,c*vec3(1.16,.874,.74),stripe*.46);
  rough=.09;
 }else if(mat==4){
  albedo*=.83+.30*fbm(uv*2.)+.135*(noise2(uv*57.)-.35);
  c*=mix(vec3(.68,.60,.49),vec3(1.),smoothstep(0.,.67,world.y+.17*pat));
 }else if(mat==5){
  float leaf=fbm(world.xz*13.+world.yy*vec2(4.8,10.3));
  albedo*=.68+.33*pat+.31*leaf+.14*smoothstep(.5,.61,leaf);
  c+=vec3(.109,.098,.027)*smoothstep(.57,.69,leaf)*max(0.,N.y);
  c*=.89+.13*N.y;
  c+=vec3(.068,.054,.0)*smoothstep(.37,.72,pat);
 }else if(mat==6){
  c=mix(vec3(.07,.17,.23),vec3(.49,.66,.665),.25+.36*(1.-facing)+.35*pat);
  rough=1.12;
 }else if(mat==7){
  c*=.93+.13*grain+.04*sin(pos.y*180.);
 }else if(mat==8){
  float lines=abs(fract(uv.y*1.22)-.5);
  albedo*=1.-.205*step(.493,lines);
  rough=.81;
 }
 float NL=dot(N,sun);
 float vis=NL>-.13?sunlight(N):0.;
 float key=.22*smoothstep(-.14,.06,NL)+.58*smoothstep(.055,.17,NL)+.20*smoothstep(.60,.68,NL);
 float rim=pow(1.-facing,3.);
 vec3 light=scene==3?vec3(.53,.68,.96):scene==2?vec3(1.52,1.10,.71):scene==5?vec3(1.315,1.148,.913):vec3(1.354,1.155,.841);
 vec3 ambient=scene==2?vec3(.48,.428,.68):scene==3?vec3(.179,.245,.417):vec3(.545,.606,.731);
 ambient+=.091*max(N.y,0.);
 vec3 diffuse=mix(ambient,light,key*vis);
 float spec=max(0.,dot(normalize(V+sun),N));
 vec3 outc=c*albedo*diffuse;
 outc+=vec3(1,.72,.33)*vis*(.25*rim+.50*rough*pow(spec,27.)+.24*metal*smoothstep(.988,.997,spec));
 if(mat==3){
  float edge=pow(1.-facing,3.)*smoothstep(.08,.52,NL)*vis;
  outc+=vec3(.054,.041,.012)*smoothstep(.16,.42,NL)+vec3(.296,.216,.109)*edge;
  outc+=vec3(.047,.064,.093)*smoothstep(.22,.86,N.y)*(1.-vis);
 }
 if(mat==15){
  vec3 refl=reflect(-V,N);
  vec3 win=world+refl*((-9.18-world.z)/min(-.001,refl.z));
  float pane=smoothstep(.02,.12,abs(fract(win.x/.85)-.5))*smoothstep(.01,.11,abs(fract(win.y/1.8+.5)-.5));
  float mask=(1.-smoothstep(8.2,9.,abs(win.x)))*(1.-smoothstep(6.2,7.,win.y))*step(.1,win.y);
  outc=mix(outc,vec3(.82,.925,.989),(.126+.35*rim)*pane*mask);
 }
 if(mat==14)outc+=vec3(.194,.032,.023)*rim;
 if(mat==16)outc+=vec3(.72,.84,.92)*pow(max(0.,sin(length(local.xz)*65.-filmTime*5.+pat*3.)),17.)*.31;
 if(scene==5 && mat==4)outc+=vec3(.038,.028,.014)*max(0.,N.y)*vis;
 outc+=vec3(.074,.045,.021)*max(-N.y,0.);
 if(mat==5)outc+=vec3(.165,.11,.01)*vis*max(0.,N.y);
 if(mat==1){
  vec3 reflected=mix(vec3(.245,.33,.461),vec3(.67,.799,.92),rim);
  float sparkle=pow(spec,14.)*vis;
  outc=mix(outc,reflected*(.45+.52*vis)+vec3(.87,.581,.234)*sparkle,wet*.88);
  outc+=vec3(1.,.59,.23)*vis*pow(spec,12.)*(.09+.24*grain);
 }
 if(scene==3){
  vec3 L=vec3(5.,5.7,4.9)-world;
  float pool=exp(-.076*dot(L.xz,L.xz))*max(.13,dot(N,normalize(L)));
  float door=exp(-length(world-vec3(4.02,3.37,1.85))*1.61);
  float edge=length(vec2(mod(world.x+1.19,2.38)-1.19,abs(world.z)-4.23));
  float bulb=exp(-4.1*edge)*exp(-3.*abs(world.y));
  outc*=vec3(.68,.77,.94);
  outc+=c*vec3(1.34,.83,.39)*(pool+door);
  outc+=vec3(.17,.32,.55)*rim*vis*.61;
  outc+=vec3(1.,.61,.19)*bulb;
  if(mat==1){
   vec2 delta=vec2(mod(world.x+1.19,2.38)-1.19,abs(world.z)-4.23);
   outc+=vec3(.77,.37,.08)*exp(-length(delta*vec2(12.,1.15)))*(.2+grain);
  }
 }
 if(scene==1){
  float lamp=exp(-length(world-vec3(-2.68,1.34,.28))*1.6);
  outc+=vec3(.57,.28,.094)*lamp;
  outc=outc/(1.+.25*max(outc-.61,vec3(0)));
 }
 if(scene==2){
  float lamp=exp(-length(vec3(abs(world.x)-2.92,world.y-2.27,mod(world.z+.126,3.512)-1.756))*1.18);
  outc+=vec3(1.26,.62,.157)*lamp;
 }
 frag=vec4(mix(outc,air,haze),1.);
}"""
FULL="""#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2.*uv-1.,0.,1.);}"""
SKY="""#version 330
in vec2 uv;
uniform vec3 sun,eye;
uniform mat4 inv;
uniform int scene;
out vec4 frag;
"""+NOISE+"""
void main(){
 if(scene==-1){frag=vec4(.071,.996,.153,1);return;}
 vec4 v=inv*vec4(uv*2.-1.,.5,1.);
 vec3 ray=normalize(v.xyz/v.w-eye);
 float el=max(0.,ray.y);
 vec3 top=vec3(.135,.367,.733), horizon=vec3(.963,.871,.774);
 if(scene==3||scene==7){top=vec3(.43,.296,.58);horizon=vec3(1.,.677,.354);}
 vec3 sky=mix(horizon,top,smoothstep(-.16,.48,el));
 float lum=max(0.,dot(sun,ray));
 if(scene==3)sky*=.845;
 vec2 st=ray.xz*1.87/(el+.13);
 float cloud=fbm(st+fbm(st*.71)*.87)+.104*(fbm(st*6.)-.5);
 float thick=smoothstep(.479,.518,cloud)*smoothstep(.0,.15,el);
 vec3 tint=mix(vec3(.575,.64,.775),vec3(1.,.966,.866),smoothstep(.486,.664,cloud+.065*noise2(st*3.)));
 if(scene==3||scene==7)tint=mix(tint,vec3(1.,.644,.42),.47);
 sky=mix(sky,tint,thick*.93);
 sky+=vec3(1.,.766,.42)*(.51*pow(lum,16.)+.85*pow(lum,320.)+.85*smoothstep(.999,.9995,lum));
 if(scene==3){
  sky=mix(vec3(.076,.142,.278),vec3(.009,.018,.071),smoothstep(-.05,.42,el));
  sky+=thick*vec3(.041,.048,.073);
  sky+=vec3(.47,.56,.72)*pow(lum,66.);
  sky+=vec3(.37,.46,.56)*smoothstep(.992,.999,noise2(floor(ray.xy*620.)))*smoothstep(.05,.2,el);
 }
 frag=vec4(sky,1);
}"""
RESOLVE="""#version 330
uniform sampler2D imageTex,zTex;
in vec2 uv;
out vec4 frag;
float depth(vec2 p){return .020002/(1.0001-texture(zTex,p).r);}
void main(){
 vec4 front=texture(imageTex,uv); vec3 c=front.rgb;
 float z=depth(uv);
 float ao=0.;
 if(z<58. && front.a>.7){
  vec2 px=1./vec2(textureSize(zTex,0));
  vec2 delta=vec2(.98,.21);
  for(int i=0;i<18;i++){
   float r=float(i+1)/18.;
   delta=mat2(-.737,-.675,.675,-.737)*delta;
   vec2 shift=delta*px*(3.+r*clamp(322./z,10.,91.));
   float a=depth(uv+shift),b=depth(uv-shift);
   float d=z-min(a,b);
   float concavity=2.*z-a-b;
   ao+=smoothstep(.004,.065,concavity)*smoothstep(.001,.03,d)*(1.-smoothstep(.04,.56,d));
  }
 }
 frag=vec4(c*(1.-.52*ao/18.),1.);
}"""

class Finish:
 def __init__(self,ctx,w,h):
  self.ctx=ctx
  self.w,self.h=w,h
  self.prog=ctx.program(vertex_shader=VERT,fragment_shader=FRAG)
  self.sky=ctx.program(vertex_shader=FULL,fragment_shader=SKY)
  self.skyvao=ctx.vertex_array(self.sky,[])
  self.resolve=ctx.program(vertex_shader=FULL,fragment_shader=RESOLVE)
  self.rvao=ctx.vertex_array(self.resolve,[])
  self.noise=ctx.texture((512,512),1,np.random.default_rng(2026).integers(0,256,(512,512),dtype=np.uint8).tobytes())
  self.noise.build_mipmaps()
  self.depth=ctx.depth_texture((4096,4096))
  self.depth.repeat_x=self.depth.repeat_y=False
  self.depth.compare_func='<='
  self.sunfb=ctx.framebuffer(depth_attachment=self.depth)
  self.col=ctx.texture((2*w,2*h),4)
  self.z=ctx.depth_texture((2*w,2*h));self.z.compare_func=''
  self.z.filter=(gl.NEAREST,gl.NEAREST)
  self.z.repeat_x=self.z.repeat_y=False
  self.high=ctx.framebuffer([self.col],self.z)
  self.final=ctx.simple_framebuffer((w,h),components=3)
  self.scene=0;self.shot='';self.target=np.zeros(3);self.eye=np.array([0,1,4])
 def render(self,VP,batches,meshes):
  ctx=self.ctx;pr=self.prog;scene=self.scene
  for k,arr in batches.items():
   if arr:
    vao,b=meshes[k];data=np.float32(arr).tobytes()
    if len(data)>b.size:b.orphan(len(data))
    b.write(data)
  def draw(mode):
   pr['passID'].value=mode
   for k,arr in batches.items():
    if arr and k!='puff':meshes[k][0].render(instances=len(arr))
  def unit(v):return v/np.linalg.norm(v)
  sun=unit(np.array({1:[-.9,.62,.51],2:[.83,.46,.47],3:[-.46,.71,-.48],4:[-.64,.72,.55],5:[-.57,.97,.44],6:[-.74,.51,.5],7:[.76,.42,-.64]}.get(scene,[-.75,.76,.35])))
  if self.shot in ('45','56'):sun=unit(np.array([.69,1.,-1.]))
  span={1:7,2:9,3:23,4:14,5:16,6:13,7:22}.get(scene,7)
  if self.shot in ('45','56','71'):span=35
  y0=unit(np.cross(sun,[0,1,0]));y1=np.cross(y0,sun)
  view=np.eye(4);view[:3,:3]=np.array([y0/span,y1/span,-sun/128])
  view[:3,3]=-view[:3,:3]@self.target
  view[:2,3]=np.round(view[:2,3]*2048.)/2048.
  pr["filmTime"].value=getattr(self,"time",0.)
  pr['vp'].write(np.float32(VP.T).tobytes())
  pr['lightVP'].write(np.float32(view.T).tobytes())
  pr['size'].value=self.w,self.h;pr['shadows'].value=1;pr['span'].value=span
  self.noise.use(0)
  for p in (pr,self.sky):
   p['sun'].value=tuple(sun);p['eye'].value=tuple(self.eye);p['scene'].value=-1 if getattr(self,'chroma',False) else scene;p['noiseMap'].value=0
  self.sky['inv'].write(np.float32(np.linalg.inv(VP).T).tobytes())
  ctx.enable_only(gl.DEPTH_TEST);ctx.depth_func='<='
  self.sunfb.use();self.sunfb.clear(depth=1.)
  draw(0)
  self.high.use();self.high.clear(depth=1.);self.depth.use(1)
  ctx.enable_only(0);self.skyvao.render(vertices=3)
  ctx.enable_only(gl.DEPTH_TEST|gl.CULL_FACE)
  ctx.cull_face='front';draw(1);ctx.cull_face='back';draw(2)
  if batches['puff']:
   ctx.enable(gl.BLEND);ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
   self.high.depth_mask=False
   meshes['puff'][0].render(instances=len(batches['puff']))
   self.high.depth_mask=True
  for arr in batches.values():arr.clear()
  self.final.use();ctx.enable_only(0)
  self.resolve['imageTex'].value=2;self.col.use(2)
  self.resolve['zTex'].value=3;self.z.use(3)
  self.rvao.render(vertices=3)
  return np.frombuffer(self.final.read(components=3,alignment=1),np.uint8).reshape(self.h,self.w,3)[::-1].copy()


