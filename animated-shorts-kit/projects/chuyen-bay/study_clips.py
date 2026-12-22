from study_motion import *
from film import skyline,begin_scene,tank,cam,render,box,I,M,tree,fixed_set
@fixed_set
def grove():
 box(I,0,-.11,0,79,.109,74,'968779')
 skyline(M(0,-.48,-31))
 skyline(M(28,-.48,0,ry=-pi/2))
 for i in range(-5,6):tree(M(i*3.71,0,-10+.82*(i%3)),i+52,True)
 for i in range(-4,5):tree(M(10,0,i*4),i+33,True)
def vehicle(f):
 begin_scene("51")
 u=(f%60)/59
 a=.29+1.17*ease(u)
 grove()
 tank(I,f/24,843 if f<3060 else 390)
 cam((-8.91*sin(a),2.39+.51*sin(u*pi),8.91*cos(a)),(0,1.84,.63),35)
 return render("62b3df")

clips={
'01-Xuong-xe':[(1512,1608)],
'02-Cau-thang':[(1632,1776)],
'03-Sai-Gon':[(1080,1128),(1920,2016)],
'04-Hai-xe':[(3000,3120)],'05-Cua-sau':[(720,792)]}
for key in sys.argv[1:]:
 name=list(clips)[int(key)-1]
 path=d/(name+'.mp4')
 start=time.time()
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r','24','-i','-','-an','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
 for a,b in clips[name]:
  for f in range(a,b):
   im=cv2.resize(vehicle(f) if f>=3000 else art(f),(960,540),interpolation=cv2.INTER_AREA)
   if f%12==0 or f==a:Image.fromarray(im).save(d/f'{f}.jpg',quality=94)
   proc.stdin.write(im.tobytes())
   if (f-a)%24==0:print(f,round(time.time()-start,1),flush=True)
 proc.stdin.close();assert proc.wait()==0
 print(name,'done',flush=True)
