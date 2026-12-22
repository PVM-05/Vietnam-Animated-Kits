from pathlib import Path
import os,sys,time
os.environ['CB_DRAFT']='1'
from post import *
d=Path('Duyet-Chuyen-Dong');d.mkdir(exist_ok=True)
def proof(f):
 im=cv2.resize(art(f),(960,540),interpolation=cv2.INTER_AREA)
 Image.fromarray(im).save(d/f'{f}.jpg',quality=94)
if __name__=='__main__':
 for f in sys.argv[1:]:proof(int(f))
