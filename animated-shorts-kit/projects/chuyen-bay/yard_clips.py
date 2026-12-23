from yard_motion import *
clips={'01-Toan-canh':[(1560,1632)],'02-Xe-390':[(2560,2632)],'03-Len-them':[(3632,3704)],'04-Sau-khi-keo-co':[(1920,1980)]}
for key in sys.argv[1:]:
 name=list(clips)[int(key)-1]
 path=d/(name+'.mp4')
 start=time.time()
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r','24','-i','-','-an','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
 for a,b in clips[name]:
  for f in range(a,b):
   im=cv2.resize(shot_art(f),(960,540),interpolation=cv2.INTER_AREA)
   if f%12==0 or f==a:Image.fromarray(im).save(d/f'{f}.jpg',quality=94)
   proc.stdin.write(im.tobytes())
   if (f-a)%24==0:print(f,round(time.time()-start,1),flush=True)
 proc.stdin.close();assert proc.wait()==0
 print(name,'done',flush=True)
