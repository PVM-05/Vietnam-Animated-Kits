from pathlib import Path
import hashlib,zipfile,json,subprocess
from PIL import Image
import cv2,numpy as np
d=Path('Duyet-Chat-Lieu')
items=[
('01-Phong-lam-viec',132,'Phòng làm việc',[(0,'Toàn cảnh'),(3,'Cận mặt'),(5,'Phản ứng')]),
('02-C118',72,'C-118 ban đêm',[(0,'Cầu thang'),(1.42,'Khựng lại')]),
('03-Dai-sanh',72,'Đại sảnh',[(0,'Sàn gạch'),(2.2,'Lên thang')]),
('04-Duong-pho',48,'Đường phố',[(0,'Đội hình'),(1.5,'Xe đi qua')]),
('05-San-Dinh',72,'Sân Dinh',[(0,'Qua cổng'),(2.5,'Toàn sân')])]
html="""<!doctype html><html lang="vi"><meta charset=utf-8><meta name="viewport" content="width=device-width, initial-scale=1"><title>Chuyến bay cuối cùng · Ánh sáng, chất liệu và chuyển động</title>
<style>body{background:#10161c;color:#f0e9dc;font:16px system-ui;max-width:990px;margin:36px auto;padding:0 18px}video{width:100%;background:#06090b;display:block;border-radius:9px}h1{font-size:clamp(24px,4vw,36px);margin:6px 0 18px}small{color:#f8bd70;letter-spacing:2px}section{margin:16px 0}button{font:inherit;color:inherit;cursor:pointer;background:#202c36;border:1px solid #43505a;border-radius:8px;margin:4px;padding:10px}button:hover,button.on{background:#ffce83;color:#14202b}p{color:#b6c4d0}</style>
<small>CHUYẾN BAY CUỐI CÙNG & CÁNH CỔNG SỤP ĐỔ</small><h1>Ánh sáng, chất liệu và chuyển động</h1><section id="clips"></section><video controls playsinline loop preload="auto"></video><section id="marks"></section><button onclick="v.pause();v.currentTime=Math.max(0,v.currentTime-1/24)">−1 khung</button><button onclick="v.pause();v.currentTime+=1/24">+1 khung</button><button onclick="v.playbackRate=v.playbackRate===1?.5:1;this.textContent=v.playbackRate+'×'">1×</button><p>Đoạn 1 ghép hai trích đoạn, chuyển góc ở giây thứ 3.<br>5 đoạn thử · 960 × 540 · 24 hình/giây · Không âm thanh</p><script>
const v=document.querySelector('video'), clips=document.querySelector('#clips'),marks=document.querySelector('#marks'),data="""+json.dumps(items,ensure_ascii=False)+""";
function button(el,label,fn){const b=document.createElement('button');b.textContent=label;b.onclick=fn;el.append(b)}
let active=-1;
function openClip(i,play){const [file,n,title,cues]=data[i];const same=false,pos=same?v.currentTime:0,rate=v.playbackRate; if(same)play=!v.paused;active=i;v.src=file+'.mp4';v.onloadedmetadata=()=>{v.currentTime=pos;v.playbackRate=rate};marks.replaceChildren();[...clips.children].forEach((b,j)=>b.classList.toggle('on',i===j));cues.forEach(([s,l])=>button(marks,l,()=>{v.currentTime=s;v.play()}));if(play)v.play()}
data.forEach((c,i)=>button(clips,(i+1)+' · '+c[2],()=>openClip(i,true)));openClip(0,false)</script></html>"""
(d/'Review.html').write_text(html,'utf8')
board=Image.new('RGB',(1288,1464),'#14141a')
for i,(name,n,title,cues) in enumerate(items):
 p=d/(name+'.mp4')
 cap=cv2.VideoCapture(str(p));assert cap.get(5)==24 and cap.get(7)==n,(name,cap.get(7))
 picks=[[2,124],[33],[16,54],[18,36],[65]][i]
 count=0
 while True:
  ok,im=cap.read()
  if not ok:break
  assert im.shape==(540,960,3) and im.std()>5
  if count in picks:
   idx=[0,2,3,5,7][i]+picks.index(count)
   board.paste(Image.fromarray(im[:,:,::-1]).resize((640,360),Image.Resampling.LANCZOS),(648*(idx%2),368*(idx//2)))
  count+=1
 assert count==n
 print(name,count,flush=True)
 cap.release()
board.save(d/'Tong-quan.jpg',quality=94)
for x in json.loads(Path('Review-HD/originals.json').read_text('utf8')):
 assert hashlib.sha256(Path(x['Path']).read_bytes()).hexdigest().upper()==x['Hash']
with zipfile.ZipFile(d/'5-doan.zip','w') as z:
 for p in [d/'Review.html',d/'Tong-quan.jpg',*d.glob('*.mp4'), *d.glob('*.png')]:z.write(p,p.name)
with zipfile.ZipFile(d/'5-doan.zip') as z:assert z.testzip() is None
print('OK')
