from pathlib import Path
import hashlib,zipfile,json,subprocess
from PIL import Image
import cv2,numpy as np
d=Path('Duyet-Doan-2')
items=[
('01-Xuong-xe',96,'Xuống xe 843',[(0,'Tháp pháo'),(1.2,'Lấy đà'),(41/24,'Chạm đất'),(2.45,'Chạy qua cổng')]),
('02-Cau-thang',144,'Cầu thang Dinh',[(0,'Bậc thềm'),(3,'Đại sảnh'),(4.65,'Nhánh phải')]),
('03-Sai-Gon',144,'Đường phố và sân Dinh',[(0,'Người đi đường'),(2,'Xe 390 trong sân'),(80/24,'Sau khi cờ lên')]),
('04-Hai-xe',120,'Hai mẫu xe',[(0,'843 · T-54'),(2.5,'390 · T-59')]),
('05-Cua-sau',72,'Cầu thang C-118',[(0,'Lên thang'),(1.32,'Vẫy tay'),(1.81,'Vali kéo ngược')])]
html="""<!doctype html><html lang="vi"><meta charset=utf-8><meta name="viewport" content="width=device-width, initial-scale=1"><title>Chuyến bay cuối cùng · Duyệt chuyển động</title>
<style>body{background:#10161c;color:#f0e9dc;font:16px system-ui;max-width:990px;margin:36px auto;padding:0 18px}video{width:100%;background:#06090b;display:block;border-radius:9px}h1{font-size:clamp(24px,4vw,36px);margin:6px 0 18px}small{color:#f8bd70;letter-spacing:2px}section{margin:16px 0}button{font:inherit;color:inherit;cursor:pointer;background:#202c36;border:1px solid #43505a;border-radius:8px;margin:4px;padding:10px}button:hover,button.on{background:#ffce83;color:#14202b}p{color:#b6c4d0}</style>
<small>CHUYẾN BAY CUỐI CÙNG & CÁNH CỔNG SỤP ĐỔ</small><h1>Duyệt chuyển động</h1><section id="clips"></section><video controls playsinline loop preload="auto"></video><section id="marks"></section><button onclick="v.pause();v.currentTime=Math.max(0,v.currentTime-1/24)">−1 khung</button><button onclick="v.pause();v.currentTime+=1/24">+1 khung</button><button onclick="v.playbackRate=v.playbackRate===1?.5:1;this.textContent=v.playbackRate+'×'">1×</button><p>5 đoạn thử · 960 × 540 · 24 hình/giây · Không âm thanh</p><script>
const v=document.querySelector('video'), clips=document.querySelector('#clips'),marks=document.querySelector('#marks'),data="""+json.dumps(items,ensure_ascii=False)+""";
function button(el,label,fn){const b=document.createElement('button');b.textContent=label;b.onclick=fn;el.append(b)}
function openClip(i,play){const [file,n,title,cues]=data[i];v.src=file+'.mp4';marks.replaceChildren();[...clips.children].forEach((b,j)=>b.classList.toggle('on',i===j));cues.forEach(([s,l])=>button(marks,l,()=>{v.currentTime=s;v.play()}));if(play)v.play()}
data.forEach((c,i)=>button(clips,(i+1)+' · '+c[2],()=>openClip(i,true)));openClip(0,false)</script></html>"""
(d/'Review.html').write_text(html,'utf8')
board=Image.new('RGB',(1288,1464),'#14141a')
for i,(name,n,title,cues) in enumerate(items):
 p=d/(name+'.mp4')
 cap=cv2.VideoCapture(str(p));assert cap.get(5)==24 and cap.get(7)==n,(name,cap.get(7))
 picks=[[43],[76],[16,63,116],[40,100],[32]][i]
 count=0
 while True:
  ok,im=cap.read()
  if not ok:break
  assert im.shape==(540,960,3) and im.std()>5
  if count in picks:
   idx=[0,1,2,5,7][i]+picks.index(count)
   board.paste(Image.fromarray(im[:,:,::-1]).resize((640,360),Image.Resampling.LANCZOS),(648*(idx%2),368*(idx//2)))
  count+=1
 assert count==n
 print(name,count,flush=True)
 cap.release()
board.save(d/'Tong-quan.jpg',quality=94)
for x in json.loads(Path('Review-HD/originals.json').read_text('utf8')):
 assert hashlib.sha256(Path(x['Path']).read_bytes()).hexdigest().upper()==x['Hash']
with zipfile.ZipFile(d/'5-doan.zip','w') as z:
 for p in [d/'Review.html',d/'Tong-quan.jpg',*d.glob('*.mp4')]:z.write(p,p.name)
with zipfile.ZipFile(d/'5-doan.zip') as z:assert z.testzip() is None
print('OK')
