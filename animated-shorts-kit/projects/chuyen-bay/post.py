from film import *
@lru_cache(None)
def font(n,bold=True):return ImageFont.truetype('C:/Windows/Fonts/'+('arialbd' if bold else 'timesbi')+'.ttf',n)
def title(im,txt,y,size=56,fill='#fff4d4',stroke=4,x=None,maxw=None,roman=False):
 w,h=im.shape[1],im.shape[0]
 if x is None:x=w//2
 maxw=maxw or w*.91
 while font(size,not roman).getlength(txt)>maxw:size-=1
 v=font(size,not roman);l=int(v.getlength(txt))+stroke*4+12
 z=Image.new('RGBA',(l,size*2))
 ImageDraw.Draw(z).text((l//2,size),txt,font=v,anchor='mm',stroke_width=stroke,stroke_fill='#191527',fill=fill)
 overlay(im,np.asarray(z),int(x-l//2),int(y-size))
def overlay(im,s,x,y):
 x0,y0=max(0,x),max(0,y);x1,y1=min(im.shape[1],x+s.shape[1]),min(im.shape[0],y+s.shape[0])
 if x1<=x0 or y1<=y0:return
 a=s[y0-y:y1-y,x0-x:x1-x]
 mask=a[:,:,3:4].astype(np.uint16)
 im[y0:y1,x0:x1]=(a[:,:,:3]*mask+im[y0:y1,x0:x1]*(255-mask))//255
world=json.load(open('vn.json'))
def mapshape(im,x,y,h,split,redness):
 for item in world['coordinates']:
  pts=np.float32(item[0])
  path=np.int32((pts-[106.15,15.91])*[h/16,-h/16]+[x,y])
  seam=round(y-h*.071)
  for i in [-1,1]:
   p=path.copy();p[:,0]+=int(i*split)
   mask=np.zeros((im.shape[0],im.shape[1]),np.uint8)
   cv2.fillPoly(mask,[p],255)
   if i<0:mask[seam:]=0
   else:mask[:seam]=0
   im[mask>0]=(250,193,67) if redness<0 else (86,118,83)
   if redness>=0:
    mask[int(y-.49*h+redness*h):]=0;im[mask>0]=(188,49,41)
@lru_cache(None)
def bird(n):
 cam((0,.11,3.12),(0,.11,0),37)
 pigeon(M(rz=.073*sin(n*.37)),.82*abs(sin(n*.25)))
 a=cv2.resize(render('12fe27'),(488,275),interpolation=cv2.INTER_AREA)
 mask=np.uint8((a[:,:,1]<245)|(a[:,:,0]>50))*255
 return np.dstack((a,mask))
rng=np.random.default_rng(23)
grain=rng.normal(0,1.13,(H,W)).astype('int16')
yy,xx=np.ogrid[-1:1:1080j,-1:1:1920j]
vig=np.uint8(255*(1-.133*(xx**2+yy**2)/2))
paper=cv2.merge([np.uint8(np.clip(vig+grain,0,255))]*3)
# Place or time changes dissolve over four frames, both layers still moving.
# Gags and the gate impact keep their hard cuts.
DISSOLVE=(1248,1632,1704,1776,1920,2016)
def art(f):
 im=layer(f)
 for b in DISSOLVE:
  if b<=f<b+4:
   a=(f-b+1)/5
   old=layer(f,moment(b-1)[0])
   im=cv2.addWeighted(im,a,old,1-a,0)
 return im
def layer(f,shot=None):
 id,k,u=moment(f,shot);t=f/24
 im=draw(f,shot)
 if id in ('15','16'):
  x,y=project((0,2.38,-2.579));_,b=project((0,1.122,-2.579))
  tmp=im.copy()
  mapshape(tmp,x,y,abs(y-b)*2,0,ease(u*1.21) if id=='15' else 0)
  # Keep the wall artwork behind the actor, even during the dolly.
  if id!='15':
   w,h=finish.z.size
   d=np.frombuffer(finish.z.read(),np.float32).reshape(h,w)[::-1]
   near=cv2.resize(d,(W,H),interpolation=cv2.INTER_NEAREST)<1.0001-.020002/(finish.eye[2]+1.55)
   tmp[near]=im[near]
  im=tmp
  if id=='15' and k<8:im=cv2.blur(im,(int(89*(1-k/8)),1))
 if id in ('11','14','21','22','23','24','25','26','61','62'):
  # Soft shafts through the blinds, motes visible only in light.
  mask=np.zeros((270,480),np.float32)
  for j in range(4):
   x=j*103-72
   cv2.fillConvexPoly(mask,np.int32([(x,0),(x+21,0),(x+219,270),(x+151,270)]),.085)
  mask=cv2.GaussianBlur(mask,(0,0),8)
  for j in range(78):
   x=int((j*661+t*22)%W);y=int((j*197-12*t+12*sin(t+j))%H)
   if mask[y//4,x//4]>.047:cv2.circle(mask,(x//4,y//4),1,.24,-1)
  a=cv2.resize(mask,(W,H))[:,:,None]
  im=np.uint8(im*(1-a)+np.float32([255,218,147])*a)
 if id=='26' and k>20:
  for j in [-1,1]:
   cx,cy=project((-.358+j*.218*(.82+1.15*ease(u*1.6)),1.92*(.82+1.15*ease(u*1.6)),-1.221))
   cv2.ellipse(im,(cx,cy),(30,10),-j*22,0,360,(250,176,84),-1)
 if id=='26' and k>=70:im[:]=0
 if id in ('15','22') and k<6:im=cv2.blur(im,(max(1,81-14*k),1))
 if id=='35' and u>.56:
  iris=np.zeros((H,W),np.uint8);cv2.circle(iris,(960,540),int(1160*(1-ease((u-.56)/.435))),255,-1);im=cv2.bitwise_and(im,im,mask=iris)
 if id=='51':
  r=int(165+1190*ease(u));cv2.circle(im,(960,540),r+1200,(24,29,32),2400);cv2.circle(im,(960,540),r,(71,80,68),17)
 if id[0]=='3':
  # Local halation on light sources. All lights are projected in world space.
  l=cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA).astype(np.float32)
  bright=l*np.clip((l.max(2,keepdims=True)-151)/88,0,1)**2
  halo=.21*cv2.GaussianBlur(bright,(0,0),2)+.46*cv2.GaussianBlur(bright,(0,0),9)
  im=cv2.add(im,cv2.resize(halo,(W,H)),dtype=cv2.CV_8U)
 if id=='54' and 1416<=f<1433:
  a=f-1416
  amp=exp(-.22*a)
  tr=cv2.getRotationMatrix2D((960,540),.16*amp*sin(1.4*a),1+.016*amp)
  tr[:,2]+=amp*np.array([3*sin(a*1.7),7*cos(a*1.36)])
  im=cv2.warpAffine(im,tr,(W,H),borderMode=cv2.BORDER_REFLECT_101)
 if id[0] in '13456' or id=='71':
  # Soft highlight diffusion, retaining dark ink and midtone detail.
  small=cv2.resize(im,(480,270),interpolation=cv2.INTER_AREA).astype(np.float32)
  glow=small*np.clip((small.mean(2,keepdims=True)-166)/83,0,1)**2
  veil=cv2.GaussianBlur(glow,(0,0),3)*.066+cv2.GaussianBlur(glow,(0,0),17)*.078
  im=cv2.add(im,cv2.resize(veil,(W,H))*np.float32([1,.88,.68]),dtype=cv2.CV_8U)
 if id in ('72','73'):
  im[:]=(30,69,87)
  for r in range(120,1160,122):cv2.circle(im,(960,540),r,(42,86,103),2)
  for i in range(0,1920,115):cv2.line(im,(i,0),(i,H),(36,78,95),1)
  mapshape(im,960,540,915 if id=='72' else int(915-150*u),314*(1-ease(u*1.42)) if id=='72' else 0,-1)
  if id=='72' and .62<u<.95:
   l=im.copy();cv2.circle(l,(966,475),int((u-.62)*1402),(255,246,154),21)
   im=cv2.addWeighted(im,1,cv2.GaussianBlur(l,(15,15),4),.31*pulse((u-.62)*3),0)
 im=cv2.multiply(im,paper,scale=1/255)
 return im

def typography(im,f,vert):
 # Uncaptioned master. Text belongs in the selectable subtitle track.
 if f>=2159:im[:]=0
 return im
def portrait(im,f):
 id,k,u=moment(f)
 if id in ('12','15','41','531','532','533','73','74') or (id=='72' and u>.68):
  return cv2.resize(im[:,656:1264],(1080,1920))
 # Protect the two-shot and keep the tank numbers on screen.
 small=cv2.GaussianBlur(cv2.resize(im,(72,41)),(17,17),5)
 out=cv2.resize(cv2.convertScaleAbs(small[:,24:48],alpha=.53),(1080,1920))
 width={'13':1110,'42':1920,'64':921,'21':1810,'22':1380,'24':1240,'25':1320,'26':1370,'11':1550,'31':1640,'34':1560,'52':970,'61':1030,'62':1180,'63':1290,'43':1676,'45':1720,'54':1850,'55':1880,'56':1890}.get(id,1550)
 if id=='72':width=round(1710-1102*ease(u/.68))
 height=round(1080*1080/width)
 x=(W-width)//2;y=(1920-height)//2
 out[y:y+height]=cv2.resize(im[:,x:x+width],(1080,height),interpolation=cv2.INTER_AREA)

 return out
def pipe(name,size):
 return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',size,'-r','24','-i','-','-an','-c:v','libx264','-threads','3','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',name],stdin=subprocess.PIPE)
if __name__=='__main__':
 import time
 start=time.time()
 a=pipe('wide.mp4','1920x1080');b=pipe('tall.mp4','1080x1920')
 Path('posters').mkdir(exist_ok=True)
 sheet=Image.new('RGB',(2880,9*190),'#161d29');pen=ImageDraw.Draw(sheet)
 posters={152:'1-face',648:'2-shadow',889:'3-takeoff',1432:'5-impact',2080:'7-map'}
 for f in range(2160):
  im=art(f)
  vertical=typography(portrait(im,f),f,True);typography(im,f,False)
  if f%24==12:
   s=f//24;x=s%10*288;y=s//10*190
   sheet.paste(Image.fromarray(cv2.resize(im,(286,161),interpolation=cv2.INTER_AREA)),(x,y))
   pen.text((x+6,y+162),f'{s//60}:{s%60:02}   /   {f:04}',fill='#ffe8bc',font=font(18))
  if f in posters:cv2.imwrite('posters/'+posters[f]+'.png',im[:,:,::-1])
  a.stdin.write(im.tobytes());b.stdin.write(vertical.tobytes())
  if f%120==0:print(f,round(time.time()-start,2),flush=True)
 for p in [a,b]:
  p.stdin.close();assert p.wait()==0
 sheet.save('Contact.jpg',quality=94)

