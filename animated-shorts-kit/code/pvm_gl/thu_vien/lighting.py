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
 if(material==23.){float w=pos.y*pos.y*.030;q.x+=w*sin(filmTime*2.3+q.x*1.3+q.z*.8);q.z+=w*.6*sin(filmTime*1.7+q.z*1.1);}
 if(material==27.){q.x+=.018*sin(filmTime*2.+q.y*3.+q.z);q.y+=.012*sin(filmTime*2.6+q.x*4.);}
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
   vec3 push=normal*(1.+.42*max(0.,-normal.y));
   // Boxes and cylinders grow from their corners, so the outline stays closed.
   if(material!=11.&&dot(pos,pos)>1.5)push=normalize(model[0].xyz)*pos.x+normalize(model[1].xyz)*pos.y+normalize(model[2].xyz)*pos.z;
   p=vp*vec4(q.xyz+push*(dye.a-5.),1.);px=.55;
  }
  vec2 delta=(vp*vec4(dye.a>=5.&&dot(pos,pos)>1.5?mat3(model)*pos:normal,0)).xy;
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
uniform vec3 sun,eye,moon;
uniform vec4 den[3];
uniform mat4 lightVP;
uniform sampler2DShadow shadows;
uniform float span;
in vec3 normal,world,local,extent;
flat in vec4 color;
flat in int mat;
out vec4 frag;
"""+NOISE+"""
vec2 rnd(vec2 c){return vec2(texelFetch(noiseMap,ivec2(mod(c,512.)),0).r,texelFetch(noiseMap,ivec2(mod(c.yx+vec2(37.,91.),512.)),0).r);}
// Cells: x nearest distance, y distance to the border, z random tone per cell.
vec3 cells(vec2 p){
 vec2 g=floor(p),f=p-g;float a=9.,b=9.,id=0.;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
  vec2 o=vec2(i,j),r=rnd(g+o);float d=length(o+r*.86+.07-f);
  if(d<a){b=a;a=d;id=r.x*.6+r.y*.4;}else b=min(b,d);
 }
 return vec3(a,b-a,id);
}
vec3 bump(vec3 N,float h){
 // Surface relief from screen derivatives of a height given in metres.
 vec3 px=dFdx(world),py=dFdy(world);
 vec3 r1=cross(py,N),r2=cross(N,px);float det=dot(px,r1);
 vec3 g=sign(det)*(dFdx(h)*r1+dFdy(h)*r2);
 g*=min(1.,1.3*abs(det)/max(1e-9,length(g)));
 return normalize(abs(det)*N-g);
}
float line(float d,float w){float a=fwidth(d)+.0002;return (1.-smoothstep(w,w+a,abs(d)))*smoothstep(.030,.006,a);}
float boxd(vec2 p,vec2 b){vec2 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,q.y),0.);}
float sunlight(vec3 N){
 vec3 p=(lightVP*vec4(world+N*.00035*span,1)).xyz*.5+.5;
 if(any(greaterThan(abs(p.xy-.5),vec2(.498))))return 1.;
 float s=0.;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
 s+=texture(shadows,p+vec3(vec2(i,j)*1.3/4096.,-.000049));
 }
 return s/9.;
}
// Warm street and lantern light. w holds the reach in metres.
vec3 warm(vec3 n,float wrap){
 vec3 s=vec3(0.);
 for(int i=0;i<3;i++)if(den[i].w>0.){
  vec3 L=den[i].xyz-world;float d=length(L);
  s+=vec3(1.30,.80,.36)*exp(-1.6*d*d/(den[i].w*den[i].w))*max(0.,mix(1.,dot(n,L/d),wrap));
 }
 return s;
}
void main(){
 if(passID==0){frag=vec4(0);return;}
 vec3 N=normalize(normal);vec3 V=normalize(eye-world);
 float dist=length(eye-world);
 vec3 c=color.rgb;
 float haze=1.-exp(-max(dist-5.,0.)*(scene==4?.018:scene==7?.018:scene==5?.007:.012));
 if(scene==4)haze+=.16*exp(-max(world.y,0.)*.75)*smoothstep(5.,22.,dist);
 if(scene==3){haze=1.-exp(-max(dist-6.,0.)*.021);haze+=(.10+.26*fbm(world.xz*.16+vec2(filmTime*.05,0.)))*exp(-max(world.y,0.)*1.15)*smoothstep(5.,17.,dist);}
 haze=clamp(haze,0.,.84);
 vec3 air=scene==3?mix(vec3(.115,.170,.300),vec3(.30,.38,.55),pow(max(0.,dot(normalize(world-eye),moon)),5.)*.75):scene==2?vec3(.51,.34,.50):vec3(.81,.864,.91);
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
  float shade=scene==3?smoothstep(.62,-.35,turn)*smoothstep(.0,.42,edge):smoothstep(.30,-.60,turn)*smoothstep(.02,.55,edge);
  vec3 cool=scene==3?vec3(.36,.43,.68):scene==2?vec3(.86,.75,.86):scene==5?vec3(.66,.68,.82):vec3(.775,.775,.875);
  vec3 lit=scene==3?vec3(.62,.70,.90):vec3(1.);
  vec3 mau=mix(lit,cool,shade);
  if(scene==3)mau=min(mau+warm(N,.75)*vec3(.42,.34,.16),vec3(1.06,.98,.86));
  frag=vec4(mix(c*mau,air,haze*.79),0.);return;
 }
 vec3 pos=local*extent;
 vec2 uv=mat==1?world.xz:vec2(pos.x+.71*pos.z,pos.y+.51*pos.z);
 if(mat==1||mat==12)uv=mat2(.83,.56,-.56,.83)*world.xz;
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
  float chip=smoothstep(.62,.80,noise2(uv*45.)*.6+.4*fbm(uv*19.));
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
  c=mix(vec3(.236,.325,.178),vec3(.565,.612,.318),smoothstep(.205,.833,spots));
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
 float form=1.,relief=0.,near=1.-smoothstep(9.,24.,dist);
 vec3 al=abs(local);
 // Worn, slightly rounded edges on every hard-edged block.
 bool block=max(al.x,max(al.y,al.z))>.9998&&dot(local,local)>1.02;
 float rimd=9.;
 if(block){
  vec3 e=(1.-al)*extent;
  if(al.x>.9998)rimd=min(e.y,e.z);else if(al.y>.9998)rimd=min(e.x,e.z);else rimd=min(e.x,e.y);
  if(mat!=1&&mat!=12&&mat!=14){
   float w=clamp(.22*min(extent.x,min(extent.y,extent.z)),.0015,.013);
   float t=1.-smoothstep(0.,w,rimd);
   relief-=w*.75*t*t;
   float wear=t*smoothstep(.30,.62,noise2(uv*31.)+.25*pat);
   c=mix(c,mat==3?vec3(.60,.585,.54):mat==24?c*1.55+.05:c*1.32+.035,wear*(mat==3?.55:.42)*near);
  }
 }
 if(mat==1){
  // Packed earth: grit, bedded pebbles and hairline cracks.
  vec3 q=cells(world.xz*13.),k=cells(world.xz*3.1+.4*fbm(world.xz*3.));
  float rad=.10+.30*fract(q.z*17.);
  float stone=scene==3?0.:step(.70,q.z)*smoothstep(rad,rad*.72,q.x+.10*(noise2(uv*60.)-.5));
  c=mix(c,mix(vec3(.47,.41,.36),vec3(.80,.72,.61),q.z*1.4-.6),stone*.75*near);
  relief+=.006*stone*(1.-q.x)+.004*fbm(world.xz*24.);
  float crack=smoothstep(.030,.0,k.y)*smoothstep(.50,.62,fbm(world.xz*.8+4.));
  c*=1.-.42*crack*near;relief-=.004*crack;
 }else if(mat==2){
  float pore=noise2(uv*vec2(9.,210.)),ring=sin(60.*uv.y+16.*fbm(uv*vec2(1.3,7.)));
  albedo*=.93+.11*pore+.035*ring;relief+=.0011*pore+.0006*ring;
  rough=.55;
 }else if(mat==3){
  relief+=.0022*fbm(uv*46.)+.0009*noise2(uv*170.);
 }else if(mat==4){
  float drip=fbm(vec2(uv.x*7.,uv.y*.55))*smoothstep(.45,.75,fbm(uv*vec2(1.6,.35)+3.));
  c*=scene==5?vec3(.90,.885,.86):vec3(1.);
  c*=1.-.30*drip*(scene==5?1.:near)*vec3(.9,1.,1.1);relief+=.0032*fbm(uv*38.);
 }else if(mat==5){
  vec3 q=cells(vec2(world.x+world.z*.6,world.y*1.2+world.z*.5)*13.);
  c*=.80+.40*q.z;c*=mix(.80,1.,smoothstep(.0,.22,q.y));relief+=.012*(1.-q.x)*near;
 }else if(mat==14){
  // Woven carpet: pile, a lattice of small motifs and a gold border.
  vec2 a=world.xz;float pile=noise2(a*vec2(190.,90.)),tuft=noise2(a*61.);
  c*=.86+.20*pile+.12*tuft;relief+=.004*pile;
  if(scene==1){
   vec2 g=abs(fract(a*1.55)-.5);float lat=abs(g.x+g.y-.5);
   vec2 o=abs(fract(a*1.55+.5)-.5);float dia=o.x+o.y;
   float m=line(lat,.010)*.55+(1.-smoothstep(.085,.10,dia))*.75+line(dia-.15,.010)*.6;
   vec2 b=vec2(3.05,3.02)-abs(a-vec2(-.2,.9));float bd=min(b.x,b.y);
   float edge=line(bd-.05,.018)+line(bd-.36,.018)+line(bd-.205,.07)*step(.5,fract((b.x<b.y?a.y:a.x)*3.2))*.8;
   m=bd<.42?edge:m;
   if(bd<-.02)m=0.;
   c=mix(c,vec3(.80,.52,.20)*(.75+.35*pile),clamp(m,0.,1.)*.50);
   if(bd>.05&&bd<.36)c=mix(c,vec3(.30,.05,.09),.55*(1.-clamp(edge,0.,1.)));
  }
 }else if(mat==12){
  c*=vec3(.74,.80,.70);relief+=.006*fbm(uv*31.);
 }else if(mat==6){
  // Panes: sky and tree line in the glass, glazing bars.
  vec3 R=reflect(-V,N);
  c=mix(c,mix(vec3(.17,.25,.24),vec3(.62,.79,.93),smoothstep(-.05,.35,R.y+.22*(fbm(world.xy*1.7)-.5))),.55);
  c+=.16*smoothstep(.55,.60,fract((world.x+world.y)*.9+.3*pat))*near;rough=.9;
 }else if(mat==24){
  // Saddle leather with grain, stains and a stitched seam.
  vec3 q=cells(uv*135.);
  albedo=.86+.20*fbm(uv*7.)+.10*q.z;relief+=.0009*smoothstep(.0,.22,q.y);
  c*=mix(.89,1.,smoothstep(.02,.18,q.y));
  c=mix(c,c*vec3(.62,.55,.52),.6*smoothstep(.52,.70,fbm(uv*3.1+7.)));
  if(rimd<.5){
   float seam=rimd-.030,run=fract((uv.x+uv.y)*26.);
   c=mix(c,c*.52,(1.-smoothstep(.004,.009,abs(seam)))*.8);
   c=mix(c,vec3(.93,.80,.55),(1.-smoothstep(.0028,.0042,abs(seam)))*step(run,.62)*near);
   relief-=.0025*(1.-smoothstep(.0,.010,abs(seam)));
  }
  rough=.8;
 }else if(mat==25){
  // Aircraft skin: lapped panels, rivet rows, oil streaks from the engines.
  bool body=abs(extent.x-extent.y)<.02&&extent.x<1.3;
  vec2 a=body?vec2(local.x,atan(local.y,local.z)*1.15):pos.xy;
  vec2 size=body?vec2(.86,.60):vec2(.70,.62);
  vec2 g=a/size;g.x+=.5*mod(floor(g.y),2.);
  vec2 f=fract(g),d2=min(f,1.-f)*size;float tone=rnd(floor(g)+7.).x;
  c*=.93+.10*tone;albedo=1.+.05*(pat-.5);
  float seam=min(d2.x,d2.y);
  c*=1.-.45*(1.-smoothstep(.0025,.007,seam));relief-=.004*(1.-smoothstep(.0,.012,seam));
  vec2 r=vec2(d2.x<d2.y?d2.x-.034:d2.y-.034,(fract((d2.x<d2.y?a.y:a.x)*15.)-.5)/15.);
  float rv=1.-smoothstep(.006,.011,length(r));
  c*=1.-.30*rv*near;relief+=.004*rv;
  c*=1.-.16*smoothstep(.50,.75,fbm(vec2(a.x*.55,a.y*7.)));
  rough=.9;metal=.4;
 }else if(mat==26){
  // Wallpaper: soft stripe with a small woven motif.
  vec2 g=vec2(world.x*2.6,world.y*2.6);float st=smoothstep(.47,.5,abs(fract(g.x)-.5));
  vec2 m=vec2(fract(g.x+.5)-.5,fract(g.y+.5*mod(floor(g.x+.5),2.))-.5);
  float fl=abs(length(m*vec2(1.5,1.))-.17-.055*cos(4.*atan(m.x,m.y)));
  c=mix(c,vec3(.80,.66,.47),.36*(1.-smoothstep(.012,.022,fl)));
  c=mix(c,vec3(.78,.64,.47),.30*(1.-smoothstep(.05,.02,length(m)))+.0*st);
  c*=.965+.05*step(.5,fract(g.x*.5));albedo=.97+.05*noise2(world.xy*160.);relief+=.0012*noise2(world.xy*120.);
 }else if(mat==23){
  // Grass blade: dark root, sunlit tip.
  c*=mix(.42,1.28,smoothstep(0.,1.,local.y));albedo=.94+.12*noise2(world.xz*9.);rough=.25;
 }else if(mat==27){
  float vein=1.-smoothstep(.0,.05,abs(local.z*0.+fract(local.x*3.)-.5));
  c*=.80+.40*noise2(world.xz*7.+world.y*5.);rough=.4;
 }
 if(mat>=18&&mat<=22&&mat!=19){
  // Cloth figure: painted seams, a fold or two, darker towards the hem.
  vec2 q=local.xy;float side=abs(q.x);bool front=local.z>0.;
  float weave=.965+.05*noise2(uv*230.)+.05*(fbm(q*9.)-.5);
  float ln=0.;
  form=mix(.70,1.07,smoothstep(-.02,.50,q.y));
  form*=mix(.80,1.,smoothstep(.10,.55,facing));
  float fold=line(q.y-.052-.05*side-.018*sin(side*31.),.0025)*step(.05,side)*step(side,.17);
  if(mat==18){
   if(front){
    ln=max(line(q.x,.0032),line(side-.034,.0016)*.6);
    vec2 a=vec2(side-.118,q.y-.40);
    ln=max(ln,line(boxd(a,vec2(.050,.052)),.0030));
    ln=max(ln,line(q.y-.424+.10*abs(a.x),.0026)*step(abs(a.x),.05));
    ln=max(ln,smoothstep(.0085,.006,length(vec2(a.x,q.y-.412)))*.9);
    float b=mod(q.y-.02,.093)-.0465;
    if(q.y>.17&&q.y<.56)ln=max(ln,smoothstep(.010,.0075,length(vec2(q.x-.014,b)))*.85);
   }else ln=max(line(q.y-.47-.10*side,.0026),line(q.x,.0018)*step(q.y,.47)*.7);
   ln=max(ln,fold*.8);
  }else if(mat==20){
   if(front){
    float v=.115+.0*q.y;float edge=(q.y-.27)*.345;
    if(q.y>.27&&side<edge){c=vec3(1.,.955,.87);form=mix(.86,1.,smoothstep(.27,.55,q.y));}
    float lap=side-edge;
    float width=.062*smoothstep(.27,.46,q.y)*(1.-.35*smoothstep(.52,.60,q.y));
    if(q.y>.27&&lap>0.&&lap<width)c*=1.13;
    ln=max(line(lap,.0034),line(lap-width,.0030))*step(.27,q.y);
    ln=max(ln,line(q.y-.485+.55*(side-.15),.0026)*step(0.,lap)*step(lap,width));
    ln=max(ln,line(q.x+.006,.0030)*step(q.y,.27));
    vec2 a=vec2(side-.135,q.y-.155);
    ln=max(ln,line(boxd(a,vec2(.048,.014)),.0026));
    ln=max(ln,line(q.y-.437,.0026)*step(abs(q.x-.128),.034));
   }else ln=line(q.x,.0022)*step(q.y,.5);
   ln=max(ln,fold*.6);
  }else if(mat==21){
   if(front){
    ln=line(q.x,.0036);ln=max(ln,line(side-.018,.0014)*.6);
    ln=max(ln,line((side-.135)*.8+(q.y-.25)*.6,.0032)*step(abs(q.y-.25),.05));
    ln=max(ln,line(q.y-.455-.05*side,.0024)*step(.02,side));
   }else ln=line(q.y-.455,.0024);
   ln=max(ln,fold);
  }else ln=line(q.y-.43,.0035);
  c=mix(c,c*vec3(.20,.17,.24),ln);
  albedo=weave;rough=.12;
 }
 if(mat==19){
  // Fibre helmet: soft sheen band on the crown, darker under the brim.
  form=mix(.60,1.08,smoothstep(-.10,.16,local.y))*mix(1.,.62,step(N.y,-.2));
  float arc=smoothstep(.03,.0,abs(local.y-.165-.03*N.x))*smoothstep(.1,.6,dot(N,normalize(sun+vec3(0,.2,0))));
  c+=vec3(.21,.20,.13)*arc;
  c=mix(c,c*.55,line(local.y+.004,.004));
  albedo=.95+.10*(fbm(local.xz*16.+local.y*9.)-.5)+.05*(grain-.5);rough=.5;
 }
 if(mat==0)relief+=.0012*noise2(uv*90.);
 N=bump(N,relief*near);
 if((mat==23||mat==27)&&dot(N,V)<0.)N=-N;
 float NL=dot(N,sun);
 if(mat==23||mat==27)NL=mix(abs(NL),NL,.35);
 float vis=NL>-.13?sunlight(N):0.;
 float key=.22*smoothstep(-.14,.06,NL)+.58*smoothstep(.055,.17,NL)+.20*smoothstep(.60,.68,NL);
 float rim=pow(1.-facing,3.);
 vec3 light=scene==3?vec3(.53,.68,.96):scene==2?vec3(1.52,1.10,.71):scene==5?vec3(1.315,1.148,.913):vec3(1.354,1.155,.841);
 vec3 ambient=scene==2?vec3(.48,.428,.68):scene==3?vec3(.179,.245,.417):vec3(.545,.606,.731);
 ambient+=.091*max(N.y,0.);
 // Grass in tree shade keeps a warm green bounce.
 if(mat==12||mat==23)ambient=ambient*1.22+vec3(.10,.09,.0);
 vec3 diffuse=mix(ambient,light,key*vis);
 float spec=max(0.,dot(normalize(V+sun),N));
 vec3 outc=c*albedo*diffuse*form;
 if(mat==23||mat==27)outc+=c*light*vis*vec3(.55,.62,.12)*pow(max(0.,dot(-V,sun)*.5+.5),2.)*.8;
 if(mat>=18&&mat<23)outc+=c*light*vis*.42*pow(1.-facing,2.4)*smoothstep(-.1,.5,NL);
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
  outc*=vec3(.68,.77,.94);
  outc+=vec3(.17,.32,.55)*rim*vis*.61;
  outc+=c*warm(N,.8)*.95;
  if(N.y>.9&&world.y<.13){
   // Damp ground: broken mirror of moon and lamps.
   float vung=smoothstep(.47,.60,fbm(world.xz*.55+3.1));
   vec3 R=reflect(-V,normalize(vec3((noise2(world.xz*7.)-.5)*.10,1.,(noise2(world.xz*7.+31.)-.5)*.10)));
   outc=mix(outc,mix(vec3(.10,.15,.27),vec3(.20,.27,.42),R.y),.42*vung);
   outc+=vec3(.62,.72,.90)*(.10+.90*vung)*pow(max(0.,dot(R,moon)),90.)*.45;
   for(int i=0;i<3;i++)if(den[i].w>0.)outc+=vec3(1.,.60,.22)*(.15+.85*vung)*pow(max(0.,dot(R,normalize(den[i].xyz-world))),60.)*.5;
  }
 }
 if(scene==1){
  outc=outc/(1.+.25*max(outc-.61,vec3(0)));
 }
 if(scene==2){
 }
 frag=vec4(mix(outc,air,haze),1.);
}"""
FULL="""#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2.*uv-1.,0.,1.);}"""
SKY="""#version 330
in vec2 uv;
uniform vec3 sun,eye,moon;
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
 float thick=smoothstep(.465,.540,cloud)*smoothstep(.0,.15,el);
 vec3 tint=mix(vec3(.575,.64,.775),vec3(1.,.966,.866),smoothstep(.486,.664,cloud+.065*noise2(st*3.)));
 if(scene==5){
  // Lit from the sun side: sample the cloud once more towards the sun.
  float ahead=fbm(st+sun.xz*.22+fbm((st+sun.xz*.22)*.71)*.87);
  float lit=smoothstep(-.10,.09,cloud-ahead+.25*(cloud-.52));
  float belly=smoothstep(.55,.72,cloud);
  tint=mix(vec3(.60,.62,.80),vec3(1.,.965,.87),lit);
  tint=mix(tint,vec3(.735,.725,.86),.60*belly*(1.-lit));
  tint=mix(tint,vec3(1.,.90,.72),.35*pow(lum,3.));
  float wisp=smoothstep(.50,.78,fbm(st*vec2(.55,1.9)+7.))*(1.-thick)*smoothstep(.02,.22,el);
  sky=mix(sky,vec3(.93,.92,.95),.42*wisp);
 }
 if(scene==3||scene==7)tint=mix(tint,vec3(1.,.644,.42),.47);
 sky=mix(sky,tint,thick*.93);
 sky+=vec3(1.,.766,.42)*(.51*pow(lum,16.)+.85*pow(lum,320.)+.85*smoothstep(.999,.9995,lum));
 if(scene==3){
  float m=max(0.,dot(moon,ray));
  sky=mix(vec3(.170,.245,.405),vec3(.028,.050,.135),smoothstep(-.05,.50,el));
  float may=smoothstep(.40,.60,cloud)*smoothstep(-.02,.12,el);
  float vien=smoothstep(.40,.50,cloud)*(1.-smoothstep(.50,.64,cloud));
  float sao=smoothstep(.992,.999,noise2(floor(ray.xy*620.)))*smoothstep(.05,.2,el);
  sky+=vec3(.37,.46,.56)*sao*(1.-may);
  sky+=vec3(.26,.33,.47)*pow(m,14.)*.36;
  float dia=smoothstep(.9976,.9982,m);
  sky=mix(sky,vec3(.93,.94,.88)-.16*noise2(ray.xy*46.),dia);
  vec3 bong=mix(vec3(.115,.150,.255),vec3(.36,.43,.58),pow(m,5.)*.62+.10);
  sky=mix(sky,bong+vec3(.40,.47,.58)*vien*(.18+.6*pow(m,7.)),may*.80*(1.-.75*dia));
  sky+=vec3(.55,.63,.75)*pow(m,130.)*.26;
 }
 frag=vec4(sky,1);
}"""
RESOLVE="""#version 330
uniform sampler2D imageTex,zTex;
uniform float grade;
in vec2 uv;
out vec4 frag;
float depth(vec2 p){return .020002/(1.0001-texture(zTex,p).r);}
void main(){
 vec4 front=texture(imageTex,uv); vec3 c=textureLod(imageTex,uv,0.).rgb;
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
 c*=1.-.66*ao/18.*vec3(1.,.96,.86);
 vec3 glow=vec3(0.);
 for(int k=3;k<7;k++){
  vec2 o=exp2(float(k))*.5/vec2(textureSize(imageTex,0));
  vec3 g=textureLod(imageTex,uv+o,float(k)).rgb+textureLod(imageTex,uv-o,float(k)).rgb+textureLod(imageTex,uv+vec2(o.x,-o.y),float(k)).rgb+textureLod(imageTex,uv+vec2(-o.x,o.y),float(k)).rgb;
  glow+=max(g*.25-.80,vec3(0.))*.34;
 }
 float l=dot(c,vec3(.3,.59,.11));
 c=mix(vec3(l),c,1.03);
 c=mix(c,c*c*(3.-2.*c),grade);
 c=mix(c*vec3(.98,.97,1.05),c*vec3(1.018,1.,.975),smoothstep(.08,.55,l));
 c+=glow*vec3(1.,.86,.62)*(1.-c);
 // Lens: slight colour fringe and soft corner falloff.
 vec2 o=uv-.5;float r2=dot(o*vec2(.80,1.),o*vec2(.80,1.));
 c.r+=.55*(textureLod(imageTex,uv-o*r2*.010,0.).r-front.r);c.b+=.55*(textureLod(imageTex,uv+o*r2*.010,0.).b-front.b);
 c*=1.-.28*smoothstep(.12,.55,r2)*vec3(1.,.97,.90);
 frag=vec4(c,1.);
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
  self.col.build_mipmaps();self.col.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR);self.col.repeat_x=self.col.repeat_y=False
  self.sundir=None;self.spanset=None;self.grade=.32;self.moon=(-.30,.40,-.86);self.den=[]
  self.z=ctx.depth_texture((2*w,2*h));self.z.compare_func=''
  self.z.filter=(gl.NEAREST,gl.NEAREST)
  self.z.repeat_x=self.z.repeat_y=False
  self.high=ctx.framebuffer([self.col],self.z)
  self.final=ctx.simple_framebuffer((w,h),components=3)
  self.scene=0;self.shot='';self.target=np.zeros(3);self.eye=np.array([0,1,4])
 def render(self,VP,batches,meshes):
  ctx=self.ctx;pr=self.prog;scene=self.scene
  static=getattr(self,'static',{});count={}
  for k,arr in batches.items():
   parts=static.get(k,[])+([np.float32(arr)] if arr else [])
   count[k]=sum(map(len,parts))
   if parts:
    vao,b=meshes[k];data=(parts[0] if len(parts)==1 else np.concatenate(parts)).tobytes()
    if len(data)>b.size:b.orphan(len(data))
    b.write(data)
  def draw(mode):
   pr['passID'].value=mode
   for k,arr in batches.items():
    if count[k] and k!='puff' and not (mode and k in ('tuft','spray')):meshes[k][0].render(instances=count[k])
  def unit(v):return v/np.linalg.norm(v)
  sun=unit(np.array({1:[-.9,.62,.51],2:[.83,.46,.47],3:[-.46,.71,-.48],4:[-.64,.72,.55],5:[-.57,.97,.44],6:[-.74,.51,.5],7:[.76,.42,-.64]}.get(scene,[-.75,.76,.35])))
  if self.shot in ('45','56'):sun=unit(np.array([.69,1.,-1.]))
  if self.sundir is not None:sun=unit(np.array(self.sundir,float))
  span={1:7,2:9,3:23,4:14,5:16,6:13,7:22}.get(scene,7)
  if self.shot in ('45','56','71'):span=35
  if self.spanset:span=self.spanset
  y0=unit(np.cross(sun,[0,1,0]));y1=np.cross(y0,sun)
  view=np.eye(4);view[:3,:3]=np.array([y0/span,y1/span,-sun/128])
  view[:3,3]=-view[:3,:3]@self.target
  view[:2,3]=np.round(view[:2,3]*2048.)/2048.
  pr["filmTime"].value=getattr(self,"time",0.)
  pr['vp'].write(np.float32(VP.T).tobytes())
  pr['lightVP'].write(np.float32(view.T).tobytes())
  pr['size'].value=self.w,self.h;pr['shadows'].value=1;pr['span'].value=span
  self.noise.use(0)
  mo=unit(np.array(self.moon,float));pr['den'].value=[tuple(map(float,d)) for d in (list(self.den)+[(0,0,0,0)]*3)[:3]]
  for p in (pr,self.sky):
   p['moon'].value=tuple(mo)
   p['sun'].value=tuple(sun);p['eye'].value=tuple(self.eye);p['scene'].value=-1 if getattr(self,'chroma',False) else scene;p['noiseMap'].value=0
  self.sky['inv'].write(np.float32(np.linalg.inv(VP).T).tobytes())
  ctx.enable_only(gl.DEPTH_TEST);ctx.depth_func='<='
  self.sunfb.use();self.sunfb.clear(depth=1.)
  draw(0)
  self.high.use();self.high.clear(depth=1.);self.depth.use(1)
  ctx.enable_only(0);self.skyvao.render(vertices=3)
  ctx.enable_only(gl.DEPTH_TEST|gl.CULL_FACE)
  ctx.cull_face='front';draw(1);ctx.cull_face='back';draw(2)
  # Blades and leaves are single sheets, lit from both sides.
  ctx.disable(gl.CULL_FACE);pr['passID'].value=2
  for k in ('tuft','spray'):
   if count.get(k):meshes[k][0].render(instances=count[k])
  if batches['puff']:
   ctx.enable(gl.BLEND);ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
   self.high.depth_mask=False
   meshes['puff'][0].render(instances=len(batches['puff']))
   self.high.depth_mask=True
  for arr in batches.values():arr.clear()
  static.clear()
  self.col.build_mipmaps()
  self.final.use();ctx.enable_only(0)
  self.resolve['grade'].value=self.grade
  self.resolve['imageTex'].value=2;self.col.use(2)
  self.resolve['zTex'].value=3;self.z.use(3)
  self.rvao.render(vertices=3)
  return np.frombuffer(self.final.read(components=3,alignment=1),np.uint8).reshape(self.h,self.w,3)[::-1].copy()


