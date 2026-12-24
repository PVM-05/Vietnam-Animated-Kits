"""Đọc kich-ban.txt bằng OmniVoice và đo mốc từng từ trong cùng một lượt.
Gọi qua: python -m pvm_gl doc THU_MUC [câu ...]. Tự chạy bằng Python của OmniVoice.
Ra loi.wav, loi.json (start, end, text, sai lệch từng câu), loi-tu.json (giây bắt đầu của mỗi từ trong câu)."""
import os,sys,json,re,difflib,unicodedata
os.environ['HF_HUB_OFFLINE']='1'
from pathlib import Path
OV=Path(os.environ.get('PVM_OMNIVOICE','E:/Ommivoice'));G=Path(__file__).resolve().parent/'giong'
CAU_MAU='Chuyện này có thật. Có một người từng hứa rất to trước cả nước, và rồi, chỉ vài ngày sau, chẳng ai thấy ông ấy ở đâu nữa.'
SR=24000
def tron(c):return re.sub(r'[\[\]{}<>|]','',c)
def cau(txt):
 """Tách lời thành câu, câu quá ngắn ghép vào câu sau để giọng đọc tự nhiên. Giữ dấu tô màu phụ đề."""
 r=[]
 for l in txt.splitlines():
  l=l.strip()
  if not l or l[0]=='#' or ':' not in l:continue
  du=''
  for c in re.split(r'(?<=[.!?…])\s+',l.split(':',1)[1].strip()):
   du=(du+' '+c).strip()
   if len(du.split())>=5:r.append(du);du=''
  if du:
   if r and len(du.split())<3:r[-1]+=' '+du
   else:r.append(du)
 return r
def chuan(w):return re.sub(r'[^\w]','',unicodedata.normalize('NFC',w).lower())
def khop(chu,nghe,dai):
 """Ghép từ trong kịch bản với từ máy nghe được [(từ, giây)]. Từ không khớp thì nội suy."""
 a=[chuan(w) for w in chu];b=[chuan(w) for w,_ in nghe];t=[None]*len(a)
 for i,j,k in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
  for q in range(k):t[i+q]=nghe[j+q][1]
 trung=sum(x is not None for x in t)/max(1,len(t));t[0]=0. if t[0] is None else t[0]
 p=[(i,x) for i,x in enumerate(t) if x is not None]+[(len(t),dai)]
 for (i,x),(j,y) in zip(p,p[1:]):
  for q in range(i+1,j):t[q]=x+(y-x)*(q-i)/(j-i)
 for i in range(1,len(t)):t[i]=max(t[i],t[i-1])
 return [round(float(min(x,dai)),3) for x in t],round(trung,2)
def main(d,chon,giong):
 import gc,numpy as np,soundfile as sf,torch,librosa
 from transformers import pipeline
 sys.path.insert(0,str(OV));from omnivoice import OmniVoice
 L=cau((d/'kich-ban.txt').read_text('utf-8-sig'));cu=None
 if chon:
  cu=json.loads((d/'loi.json').read_text('utf8'));z0,_=sf.read(d/'loi.wav',dtype='float32')
  if len(cu)!=len(L):sys.exit('Số câu đã đổi, phải đọc lại cả bài')
  khac=[i for i,(a,b) in enumerate(zip(cu,L)) if tron(a['text']).split()!=tron(b).split() and i not in chon]
  if khac:sys.exit(f'Câu {khac} cũng đã đổi, thêm vào lệnh') 
 T=json.loads((d/'loi-tu.json').read_text('utf8')) if cu else {};can=[i for i in range(len(L)) if not cu or i in chon];kq={}
 # Đọc hết trước, nhả bộ nhớ GPU rồi mới nghe lại. Hai mô hình cùng lúc làm tràn GPU 6 GB và chậm gấp nhiều lần.
 for vong in range(3):
  lam=[i for i in can if i not in kq or kq[i][0]<.9]
  if not lam:break
  m=OmniVoice.from_pretrained('k2-fsa/OmniVoice',device_map='cuda:0',dtype=torch.float16)
  pr=m.create_voice_clone_prompt(ref_audio=str(G/f'{giong}.wav'),ref_text=CAU_MAU);torch.manual_seed(7+10*vong+len(chon));X={}
  for i in lam:
   x=np.asarray(m.generate(text=re.sub(r'\s*[:;]\s*',', ',tron(L[i])),voice_clone_prompt=pr,language='Vietnamese',speed=1.06)[0],np.float32).squeeze()
   k=librosa.effects.trim(x,top_db=42)[1];x=x[max(0,k[0]-600):k[1]+1400];X[i]=x/np.abs(x).max()*.85
  print('đọc xong',len(X),'câu, lượt',vong+1,flush=True)
  del m,pr;gc.collect();torch.cuda.empty_cache()
  a=pipeline('automatic-speech-recognition',model='openai/whisper-large-v3-turbo',dtype=torch.float16,device='cuda:0')
  for i,x in X.items():
   o=a({'array':x.copy(),'sampling_rate':SR},return_timestamps='word',generate_kwargs=dict(language='vi',task='transcribe'))
   tu,tr=khop(tron(L[i]).split(),[(w['text'],float(w['timestamp'][0] or 0)) for w in o['chunks']],len(x)/SR)
   if i not in kq or tr>kq[i][0]:kq[i]=(tr,x,tu,o['text'].strip())
  del a;gc.collect();torch.cuda.empty_cache()
 rows=[];mix=[];t=0.
 for i,c in enumerate(L):
  if i in kq:
   tr,x,T[str(i)],nghe=kq[i];sai=round(1-tr,2);print(i,f'khớp {tr:.0%} {len(x)/SR:.2f}s',nghe,'' if tr>=.8 else '  <- NGHE LẠI CÂU NÀY',flush=True)
  else:x=z0[int(cu[i]['start']*SR):int(cu[i]['end']*SR)];sai=cu[i]['sai']
  dai=len(x)/SR;rows.append(dict(i=i,text=c,start=round(t,3),end=round(t+dai,3),sai=sai));mix+=[x,np.zeros(int(.2*SR),np.float32)];t+=dai+.2
 sf.write(d/'loi.wav',np.concatenate(mix),SR);(d/'loi.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1),'utf8');(d/'loi-tu.json').write_text(json.dumps(T,ensure_ascii=False),'utf8')
 n=sum(len(tron(c).split()) for c in L);print(f'{len(L)} câu, {t:.1f} giây, {n/t:.1f} tiếng mỗi giây')
if __name__=='__main__':
 sys.stdout.reconfigure(encoding='utf8');a=sys.argv[1:];main(Path(a[0]),[int(x) for x in a[2:]],a[1])
