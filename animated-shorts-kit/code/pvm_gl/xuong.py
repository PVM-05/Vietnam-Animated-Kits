"""Lệnh sản xuất: ảnh tĩnh, dựng, ghép, bảng ảnh, kiểm tra, so với Ricks."""
import ast,hashlib,importlib.util,inspect,subprocess,json,sys,os,shutil
from . import *
from . import am,phu_de
def nap(d):
 t=d/'phim.py'
 if not t.exists():sys.exit(f'Không thấy {t}')
 sp=importlib.util.spec_from_file_location('phim',t);m=importlib.util.module_from_spec(sp);sys.modules['phim']=m;sp.loader.exec_module(m);(d/'ra').mkdir(exist_ok=True);return m.phim,m
KHO=('dien.py','do_vat.py','boi_canh.py')
def _dau(c,m,dd):
 """Mã băm của cảnh: hàm vẽ, mọi hàm và hằng trong phim.py mà nó gọi tới, và thư viện."""
 s=Path(m.__file__).read_text('utf8');T={}
 def them(nguon,de):
  R={}
  for n in ast.parse(nguon).body:
   for k in ([n.name] if hasattr(n,'name') else [x.id for q in getattr(n,'targets',[]) for x in ast.walk(q) if isinstance(x,ast.Name)]):R.setdefault(k,[]).append(n)
  for k in R:
   if de or k not in T:T[k]=R[k]
 for f in KHO:them((GOC/f).read_text('utf8'),False)      # kho dùng chung: chỉ tính món mà cảnh có gọi
 them(s,True)
 ten=c.ve.__name__;xem=set();cho=[ten]
 if not hasattr(m,ten):cho=[k for k in T if k!='phim']      # lambda hay hàm tạo động: tính cả tệp
 while cho:
  k=cho.pop()
  if k in xem or k=='phim':continue
  xem.add(k);cho+=[x.id for n in T.get(k,[]) for x in ast.walk(n) if isinstance(x,ast.Name) and x.id in T]
 h=hashlib.sha1(repr((dd,c.dai,c.noi,c.sang,c.nhanh,c.chop)).encode())
 for k in sorted(xem):
  for n in T[k]:h.update(ast.unparse(n).encode())
 for f in sorted((GOC/'thu_vien').glob('*.py'))+[GOC/'canh.py']:h.update(f.read_bytes())
 w=Path(m.__file__).parent/'loi.wav'
 if w.exists() and 'mieng' in s:h.update(w.read_bytes())
 return h.hexdigest()
def _tam(d,dd):p=d/'ra'/('day-du' if dd else 'nhap');p.mkdir(parents=True,exist_ok=True);return p
def _ghi(ham,out,n):
 w,h=(W,H) if not preview else (W//2,H//2)
 pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','24','-i','-','-an','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',str(out)],stdin=subprocess.PIPE)
 for f in range(n):pr.stdin.write(cv2.resize(ham(f),(w,h),interpolation=cv2.INTER_AREA).tobytes())
 pr.stdin.close();assert pr.wait()==0
def _bang(o,out,n=6):
 while len(o)%n:o.append(o[-1]*0)
 Image.fromarray(np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)])).save(out,quality=91);print(out)
def anh_tinh(d,a,dd):
 p,_=nap(d);c=p.lay(a[0]);k=khung(c);fs=list(map(int,a[1:])) or [0,c.dai//2,c.dai-1]
 if dd:
  for f in fs:Image.fromarray(k(f)).save(d/'ra'/f'{c.ten}-{f:04d}.png');print(d/'ra'/f'{c.ten}-{f:04d}.png')
 _bang([cv2.putText(cv2.resize(k(f),(360,640),interpolation=cv2.INTER_AREA),f'{c.ten} {f}',(8,26),0,.8,(255,60,60),2) for f in fs],d/'ra'/f'anh-{c.ten}.jpg',min(6,len(fs)))
def dung_phim(d,a,dd):
 p,m=nap(d);t=_tam(d,dd)
 for x in a:p.lay(x)
 for c in p.canh:
  if a and c.ten not in a:continue
  o,h=t/f'{c.ten}.mp4',t/f'{c.ten}.txt';b=_dau(c,m,dd)
  if o.exists() and h.exists() and h.read_text()==b:print(c.ten,'giữ nguyên');continue
  h.unlink(missing_ok=True);_ghi(khung(c),o,c.dai+c.noi);h.write_text(b);print(c.ten,'xong',flush=True)
def _loi_cho(d,p):
 w,j=d/'loi.wav',d/'loi.json'
 if not p.loi or not w.exists():return None
 if p._L:L=p._L.J[:len(p.loi)]
 else:L=json.loads(j.read_text('utf8'))
 sai=[i for i,((_,c),m) in enumerate(zip(p.loi,L)) if phu_de.tron(c).split()!=phu_de.tron(m['text']).split()]
 if len(L)!=len(p.loi) or sai:sys.exit(f'Lời trong phim.py khác lời đã đọc ở câu {sai or "(số câu lệch)"}. Đọc lại bằng doc_loi.py.')
 for i,((f,_),m) in enumerate(zip(p.loi,L)):
  k=p.loi[i+1][0] if i+1<len(p.loi) else p.tong
  if f+(m['end']-m['start'])*24>k+1:sys.exit(f'Câu {i} dài hơn chỗ dành cho nó {f+(m["end"]-m["start"])*24-k:.0f} khung')
 return L
def ghep(d,a,dd):
 p,m=nap(d);t=_tam(d,dd);thieu=[c.ten for c in p.canh if not (t/f'{c.ten}.txt').exists() or (t/f'{c.ten}.txt').read_text()!=_dau(c,m,dd)]
 if thieu:sys.exit('Chưa dựng hoặc đã đổi: '+', '.join(thieu)+'. Chạy lệnh dung trước.')
 L=_loi_cho(d,p);b=am.BanPhoi(p.tong)
 if L:b.loi(d/'loi.wav',L,[f for f,_ in p.loi])
 if p.nhac:b.put(0,am.music(p.nhac[0],p.nhac[1],p.tong/24),p.nhac[2],bus='mu')
 if p.tieng:p.tieng(b)
 co=bool(L or p.nhac or p.tieng);kq=b.xuat(t/'tieng.wav') if co else None
 inp=[];fc='';n=len(p.canh)
 for i,c in enumerate(p.canh):
  inp+=['-i',str(t/f'{c.ten}.mp4')];hoa=c.noi and i<n-1
  fc+=f'[{i}:v]'+(f'split[a{i}][b{i}];[b{i}]trim=start_frame={c.dai},setpts=PTS-STARTPTS+{p.dau[c.ten]+c.dai}/24/TB,format=yuva420p,fade=t=out:start_time={(p.dau[c.ten]+c.dai)/24}:duration={c.noi/24}:alpha=1[d{i}];[a{i}]' if hoa else '')+f'trim=end_frame={c.dai},setpts=PTS-STARTPTS[v{i}];'
 fc+=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[x];';x='x'
 for i,c in enumerate(p.canh[:-1]):
  if c.noi:fc+=f'[{x}][d{i}]overlay=eof_action=pass:format=auto[x{i}];';x=f'x{i}'
 loc='unsharp=5:5:.6:3:3:0' if dd else 'null'
 if p.phu_de and L:
  tu=(p._L.T or None) if p._L else json.loads((d/'loi-tu.json').read_text('utf8')) if (d/'loi-tu.json').exists() else None
  if tu is None:print('Chưa có loi-tu.json: phụ đề chia đều theo số tiếng, xem lại độ khớp.')
  phu_de.viet(t/'phu-de.ass',phu_de.lich(p.loi,L,tu));shutil.copytree(KIT/'code/public/fonts',t/'chu',dirs_exist_ok=True);loc+=',ass=phu-de.ass:fontsdir=chu'
 fc+=f'[{x}]{loc}[v]';o=(d/'ra'/f'{p.ten}{"" if dd else "-nhap"}.mp4').resolve()
 inp=[str(Path(q).resolve()) if q!='-i' else q for q in inp]
 subprocess.run(['ffmpeg','-v','error','-y',*inp,*(['-i',str((t/'tieng.wav').resolve())] if co else []),'-filter_complex',fc,'-map','[v]',*(['-map',f'{n}:a','-c:a','aac','-b:a','256k'] if co else []),'-r','24','-frames:v',str(p.tong),'-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(o)],check=True,cwd=t)
 print(o,p.tong,'khung',kq or 'không tiếng')
def _phim(d,p,dd):
 o=d/'ra'/f'{p.ten}{"" if dd else "-nhap"}.mp4'
 if not o.exists():sys.exit(f'Chưa có {o}, chạy lệnh ghep trước')
 return o
def _chu(im,s):
 """Dán lời kể dưới ô ảnh, dấu tiếng Việt đủ."""
 w=im.shape[1];z=Image.new('RGB',(w,66),(20,18,26));v=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',17);dr=ImageDraw.Draw(z);d=[''] 
 for x in s.split():
  if v.getlength((d[-1]+' '+x).strip())>w-10:d.append('')
  d[-1]=(d[-1]+' '+x).strip()
 for i,l in enumerate(d[:3]):dr.text((5,3+20*i),l,font=v,fill=(255,236,180))
 return np.vstack([im,np.asarray(z)])
def tri(ims,noi):
 """Chỗ hình đứng lại trong khi lời vẫn kể: từ hai giây liền trở lên gần như cùng một khung hình."""
 g=[cv2.GaussianBlur(cv2.resize(cv2.cvtColor(x,cv2.COLOR_RGB2GRAY),(54,96),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),1.5) for x in ims]
 k=[1-float(np.corrcoef(a.ravel(),b.ravel())[0,1]) for a,b in zip(g,g[1:])];r=[];i=0
 while i<len(k):
  j=i
  while j<len(k) and k[j]<NGUONG_TRI and noi[j+1]:j+=1
  if j-i>=2:r.append((i,j))
  i=max(j,i+1)
 return r,k
NGUONG_TRI=.035
def bang(d,a,dd):
 p,_=nap(d);c=cv2.VideoCapture(str(_phim(d,p,dd)));o=[];f=0;L=p._L;tho=[];noi=[]
 while True:
  ok,im=c.read()
  if not ok:break
  if f%24==12:
   q=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA)[...,::-1].copy();tho.append(q);s=L.doan(f-12,f+12) if L else '';noi.append(bool(s));q=cv2.putText(q.copy(),f'{f//24}s',(8,26),0,.8,(255,60,60),2);o.append(_chu(q,s) if L else q)
  f+=1
 _bang(o,d/'ra'/'bang.jpg',10 if len(o)>12 else 6)
 if L:
  for i,j in tri(tho,noi)[0]:print(f'XEM LẠI giây {i} đến {j}: hình gần như không đổi trong khi lời kể "{L.doan(i*24,(j+1)*24)}"')
 print('Đọc từng ô cùng dòng lời: chỗ nào hình không còn theo kịp chuyện?')
def kiem(d,a,dd):
 from .do import cham
 p,_=nap(d);R,loi,y=cham(p)
 for r in R:print(f"{r['canh']:12} chân {r['truot_px']:.2f}px/{r['mau_chan']} mẫu  máy giữa {r['toc_giua']:.3f} nhanh nhất {r['toc_max']:.2f} giật {r['giat']:.2f} cuối {r['cuoi']:.3f}  thấy mặt {r['thay_mat']:.0%} đầu to {r['dau_to']:.0%} rộng/cao {r['dau_meo']:.2f}")
 o=d/'ra'/f'{p.ten}{"" if dd else "-nhap"}.mp4';t=None
 if o.exists():
  n=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',str(o)],capture_output=True,text=True).stdout.strip().strip(','))
  if n!=p.tong:loi.append(f'Phim có {n} khung, cần {p.tong}')
  else:
   v=cv2.VideoCapture(str(o))
   for r in R:
    s=[]
    for f,x,q in r['_diem']:
     v.set(cv2.CAP_PROP_POS_FRAMES,p.dau[r['canh']]+f);ok,im=v.read()
     if not ok:continue
     h,w=im.shape[:2];X,Y=int((x/540+1)*w/2),int((1-q/960)*h/2);k=max(2,w//180);m=im[max(0,Y-k):Y+k,max(0,X-k):X+k]
     if m.size:s.append(float(np.median(m.astype(float)@[.114,.587,.299])))
    if s:
     r['sang_mat']=round(float(np.median(s)));print(f"{r['canh']:12} mặt sáng {r['sang_mat']}/255")
     if r['sang_mat']<150:y.append(f"{r['canh']}: mặt tối {r['sang_mat']}/255, đầu phải còn trắng. Thêm đèn hoặc đổi hướng nắng")
  if subprocess.run(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=index','-of','csv=p=0',str(o)],capture_output=True,text=True).stdout.strip():
   t=am.do_tieng(o);print('tiếng',t)
   if not -15.6<=t['lufs']<=-13.4:loi.append(f"Âm lượng {t['lufs']} LUFS, cần khoảng -14")
   if t['dinh']>-1:loi.append(f"Đỉnh {t['dinh']} dBTP, cần dưới -1")
   if p.tong>=20*24 and not 1.6<=t['lra']<=3.5:y.append(f"Âm lượng dao động {t['lra']} LU, Ricks 1,6 đến 3,5")
 (d/'ra'/'kiem.json').write_text(json.dumps(dict(canh=[{k:v for k,v in r.items() if k[0]!='_'} for r in R],loi=loi,xem_lai=y,tieng=t),ensure_ascii=False,indent=1),'utf8')
 for x in loi:print('LỖI',x)
 for x in y:print('XEM LẠI',x)
 print('ĐẠT phép đo, vẫn phải xem hình bằng mắt' if not loi else 'CHƯA ĐẠT');return int(bool(loi))
def so(d,a,dd):
 p,_=nap(d);s=KIT/'code/tools/ricks-clips-checker/scripts';o=d/'ra'/'do-ricks'
 e=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1');q=','.join(f'{v/24:.3f}' for v in p.dau.values())
 subprocess.run([sys.executable,str(s/'measure.py'),str(_phim(d,p,True)),'--out',str(o),'--jobs','2','--shots',q],check=True,env=e,stdout=subprocess.DEVNULL)
 subprocess.run([sys.executable,str(s/'compare.py'),str(o)],check=True,env=e,stdout=subprocess.DEVNULL);print(o/'report.md');print((o/'report.md').read_text('utf8').split('\n')[2])
def may_tinh(d,a,dd):
 """Kiểm tra máy trước khi làm: thư viện, GPU, FFmpeg, OmniVoice, font."""
 from .doc_loi import OV
 ok=True
 for t,x in [('GPU',lambda:finish.ctx.info['GL_RENDERER']),('FFmpeg',lambda:shutil.which('ffmpeg') or 1/0),('FFmpeg có libass',lambda:'có' if ' ass ' in subprocess.run(['ffmpeg','-hide_banner','-filters'],capture_output=True,text=True).stdout else 1/0),
  ('OmniVoice',lambda:str((OV/'.venv/Scripts/python.exe').resolve(strict=True))),('Font phụ đề',lambda:next(iter((KIT/'code/public/fonts').glob('BeVietnam*'))).name),('Đĩa trống',lambda:f'{shutil.disk_usage(KIT).free/1e9:.0f} GB')]:
  try:print(f'{t:18} ĐẠT  {x()}')
  except Exception as e:ok=False;print(f'{t:18} THIẾU {type(e).__name__}')
 return int(not ok)
