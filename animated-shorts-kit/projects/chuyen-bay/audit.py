import cv2, numpy as np, json, zipfile, re
from pathlib import Path
from delivery import out,pack
def inspect(src):
 cap=cv2.VideoCapture(str(src)); rows=[]
 assert cap.isOpened()
 for n in [0,1,70,71,72,114,152,309,629,746,815,886,1041,1223,1386,1415,1416,1417,1418,1419,1428,1502,1668,1894,2043,2098,2134,2159]:
  cap.set(cv2.CAP_PROP_POS_FRAMES,n)
  ok,im=cap.read(); assert ok
  rows.append((n,im.mean(),im.std()))
 cap.release()
 l={f:val for f,val,std in rows}
 assert min(l[1416],l[1417],l[1418])>max(l[1415],l[1419])+40
 assert l[2159]<4
 return dict(last_black=True,flash=[1416,1417,1418],tested_frames=len(rows))
if __name__=='__main__':
 qa=json.loads((out/'QA.json').read_text())
 for k,aspect in [('wide','16x9'),('tall','9x16')]:
  qa[k]['picture_tests']=inspect(out/('Chuyen-bay-'+aspect+'.mp4'))
 assert len(list((out/'Posters').glob('*.png')))==5
 qa['srt_cues']=len(re.findall('-->',(out/'VietNam.srt').read_text('utf-8-sig')))
 assert qa['srt_cues']==21
 (out/'QA.json').write_text(json.dumps(qa,indent=2),'utf8')
 pack()
 with zipfile.ZipFile(out/'Ho-so.zip') as z:
  assert z.testzip()==None
 print('Verified two videos and archive')
