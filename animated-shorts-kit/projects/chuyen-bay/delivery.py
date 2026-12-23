from pathlib import Path
import subprocess,json,re,csv,shutil,zipfile,sys
import cv2,numpy as np
out=Path('Phim');out.mkdir(exist_ok=True)
source=Path('brief.txt').read_text('utf8')
shots=re.findall(r'^Shot (\d\.\d) \(.*?f(\d+)-(\d+)\) ([^.]+)\.',source,re.M)
def clock(f):return f'00:{f//1440:02}:{f//24%60:02}:{f%24:02}'
names='Phòng làm việc|Quay lại|Cặp kính|Điện thoại|Bản đồ|Vali tự nhảy|Hành lang|Bức chân dung|Chạy|Vấp thảm|Hành lý bung ra|Bóng trên tường|Sân bay|Cầu thang|Cú đẩy|Cất cánh|Khép tròn|Đại lộ|Dải xích|Người dân|Vòng quanh tháp pháo|Nhìn về Dinh|Qua nòng pháo|Tập hồ sơ|Ba cận cảnh|Cổng đổ|Qua bụi|Toàn cảnh Dinh|Cầu thang lớn|Đại sảnh|Sân thượng|Cờ bay|Trên phố|Hai nửa bản đồ|Ngày thống nhất|Chiếc giày'.split('|')
def shotlist():
 assert len(shots)==len(names)==36,len(shots)
 with (out/'Canh-quay.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['Cảnh','Hình ảnh','Vào HH:MM:SS:FF','Ra (không gồm)','Khung đầu','Khung cuối','Số khung','Ghi chú'])
  last=0
  for (sid,a,b,title),name in zip(shots,names):
   assert int(a)==last
   last=int(b)
   if sid=='5.3':
    for i,shot in enumerate(['Lái xe','Dải xích','Khóa cổng']):
     x=int(a)+16*i;w.writerow([sid+'abc'[i],shot,clock(x),clock(x+16),x,x+15,16,''])
   else:
    note={'1.1':'Cảnh báo 72 khung','1.2':'Từ chức 21/4','2.1':'Rời Sài Gòn 25/4','5.4':'843 cổng phụ. 390 cổng chính. Va chạm f1416.','7.4':'Kết đen ở f2159'}.get(sid,'')
    w.writerow(['S'+sid,name,clock(int(a)),clock(int(b)),a,last-1,last-int(a),note])
  assert last==2160
def render():
 assert Path('mix.wav').exists()
 shutil.copy2('VietNam.srt',out/'VietNam.srt')
 shutil.copy2('Contact.jpg',out/'Contact.jpg')
 shutil.copytree('posters',out/'Posters',dirs_exist_ok=True)
 qa={}
 for src,w,h in [('wide',1920,1080),('tall',1080,1920)]:
  dest=out/('Chuyen-bay-'+('16x9' if w>h else '9x16')+'.mp4')
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src+'.mp4','-i','mix.wav','-i','VietNam.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=vie','-disposition:s:0','0','-metadata','title=Chuyến Bay Cuối Cùng & Cánh Cổng Sụp Đổ','-movflags','+faststart',str(dest)],check=True)
  streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(dest)]))['streams']
  v,a,s=streams
  assert (v['width'],v['height'],v['nb_frames'],v['avg_frame_rate'])==(w,h,'2160','24/1')
  assert abs(float(a['duration'])-90)<.02 and s['codec_name']=='mov_text'
  check=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-xerror','-i',str(dest),'-af','ebur128=peak=true','-f','null','-'],stderr=subprocess.PIPE,check=True)
  stats=check.stderr.decode(errors='replace').split('Summary:')[-1]
  print(src,stats[-450:],flush=True)
  qa[src]=dict(size=[w,h],frames=v['nb_frames'],rate=v['avg_frame_rate'],duration=v['duration'],streams=[x['codec_name'] for x in streams],audio=stats[-450:])
 (out/'QA.json').write_text(json.dumps(qa,indent=2,ensure_ascii=False),'utf8')
def pack():
 with zipfile.ZipFile(out/'Ho-so.zip','w',zipfile.ZIP_DEFLATED) as z:
  for item in ['Contact.jpg','VietNam.srt','Canh-quay.csv','Ghi-chu.md','QA.json','Ba-nhom.png']:
   z.write(out/item,item)
  for f in (out/'Posters').glob('*.png'):z.write(f,'Posters/'+f.name)
  for f in ['studio.py','lighting.py','environment.py','equipment.py','cast.py','sets.py','film.py','cues.py','post.py','mix.py','delivery.py','lineup.py','vn.json','voice.json']:
   z.write(f,'source/'+f)
if __name__=='__main__':
 shotlist()
 if 'all' in sys.argv:render();pack()
