from motion import *
clips={
'01-C118':[(672,792),(840,912)],
'02-Cong-Dinh':[(1368,1488),(1488,1632)],
'03-La-Co':[(1632,1704),(1704,1776),(1776,1848),(1848,1920)],
'04-Giay-To':[(528,584),(1080,1128),(1920,1976)]}
for key in sys.argv[1:]:
 name=list(clips)[int(key)-1]
 path=d/(name+'.mp4')
 start=time.time()
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r','24','-i','-','-an','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
 for a,b in clips[name]:
  for f in range(a,b):
   im=cv2.resize(art(f),(960,540),interpolation=cv2.INTER_AREA)
   if f%12==0 or f==a:Image.fromarray(im).save(d/f'{f}.jpg',quality=94)
   proc.stdin.write(im.tobytes())
   if (f-a)%24==0:print(f,round(time.time()-start,1),flush=True)
 proc.stdin.close();assert proc.wait()==0
 print(name,'done',flush=True)
