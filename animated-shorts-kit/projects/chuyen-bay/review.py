"""Small, reproducible frame review. Never starts a movie export."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
from post import art,typography,font,Image,ImageDraw,np,cv2,json
import zipfile
ROOT=Path('Review-HD')
frames=[
(1020,'Nắng sớm trên đại lộ','Vệt xích, mặt đường ẩm, nắng lọt qua tán cây.'),
(1067,'Cận cảnh dải xích','Chốt nối, gờ thép, vành bánh, bùn bám và bóng tiếp xúc.'),
(1143,'Tháp pháo','Vỏ thép sơn mờ, bu-lông, cửa nóc và giá đỡ.'),
(1100,'Hai bên phố','Mái hiên, cửa chớp, ban công, đường dây điện và quầy ven đường.'),
(1231,'Lối vào Dinh','Cổng sắt, lối đi và hàng cây bên tường rào.'),
(1458,'Sau va chạm','Mắt xích, bụi nhiều lớp, hoa văn cổng và mảng vỡ.'),
(1527,'Xe 390 qua cổng','Ánh sáng xiên trên thân xe, bánh và bụi ngược sáng.'),
(1620,'Toàn cảnh Dinh','Mặt đứng, lam chắn nắng, sân vườn và các lớp cây xa.'),
(701,'Sân bay lúc chiều tà','Tháp điều hành, cửa nhà chứa, độ nhám và đèn đường băng.'),
(891,'Cất cánh','Đinh tán, viền cửa sổ, bánh máy bay, mây và ánh nắng.'),
(115,'Phòng làm việc','Giữ mảng mặt trắng, bóng rèm và chất liệu áo vest.'),
(319,'Hành lang','Đèn tường, vân gỗ, phào cửa và hoa văn thảm.'),
(1754,'Đại sảnh','Vải rèm, nền đá, chân cột và bóng cửa sổ.'),
(1884,'Trên mái Dinh','Lá cờ dạng lưới, nếp uốn và hai mảng màu liền nhau.'),
(1982,'Phố nhìn từ trên cao','Tán cây, mặt tiền, ban công, bóng nắng và lớp nhà phía xa.')]
def board(items,w,name):
 margin=32;gap=14;h=w*9//16
 canvas=Image.new('RGB',(2*w+2*margin+gap,122+len(items)*(h+67)),(19,24,32))
 d=ImageDraw.Draw(canvas)
 for i,txt in enumerate(['TRƯỚC  /  PHIM ĐÃ XUẤT','SAU  /  BẢN DỰNG MỚI']):
  d.text((margin+i*(w+gap),34),txt,font=font(24),fill=('#abb6c3','#ffce79')[i])
 for j,(f,title,note) in enumerate(items):
  top=84+j*(h+67)
  for i,key in enumerate(['before','after']):
   a=Image.open(ROOT/key/f'{f:04}.png').resize((w,h),Image.Resampling.LANCZOS)
   canvas.paste(a,(margin+i*(w+gap),top))
  d.text((margin,top+h+10),f'F{f:04}    /    {title}',font=font(21),fill='#fff2d7')
 canvas.save(ROOT/name,quality=94,subsampling=0)
def build():
 for name in ['after','before','thumb']:(ROOT/name).mkdir(parents=True,exist_ok=True)
 cap=cv2.VideoCapture('Phim/Chuyen-bay-16x9.mp4')
 assert cap.get(cv2.CAP_PROP_FRAME_COUNT)==2160 and cap.get(cv2.CAP_PROP_FPS)==24
 for f,_,_ in frames:
  cap.set(cv2.CAP_PROP_POS_FRAMES,f)
  ok,old=cap.read()
  assert ok and int(cap.get(cv2.CAP_PROP_POS_FRAMES))==f+1
  new=typography(art(f),f,False)[:,:,::-1]
  assert old.shape==new.shape==(1080,1920,3) and new.std()>22
  for key,image in [('before',old),('after',new)]:
   assert cv2.imwrite(str(ROOT/key/f'{f:04}.png'),image)
  assert cv2.imwrite(str(ROOT/'thumb'/f'{f:04}.jpg'),cv2.resize(new,(320,180),interpolation=cv2.INTER_AREA))
  print(f,flush=True)
 cap.release()
 board([frames[i] for i in [0,8,7]],650,'So-sanh.jpg')
 for i in range(3):board(frames[i*5:i*5+5],864,f'Bang-{i+1}.jpg')
def package():
 html=Path('review-template.html').read_text('utf8').replace('__FRAMES__',json.dumps(frames,ensure_ascii=False))
 (ROOT/'Review.html').write_text(html,'utf8')
 with zipfile.ZipFile('Review-HD.zip','w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
  for n,_,_ in frames:
   for key,suffix in [('after','png'),('before','png'),('thumb','jpg')]:
    p=ROOT/key/f'{n:04}.{suffix}'
    z.write(p,str(p.relative_to(ROOT)))
  for p in [ROOT/'Review.html',ROOT/'So-sanh.jpg',*sorted(ROOT.glob('Bang-*.jpg'))]:z.write(p,p.name)
if __name__=='__main__':
 build()
 if Path('review-template.html').exists():package()
