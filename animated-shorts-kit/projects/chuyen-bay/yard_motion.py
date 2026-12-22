from pathlib import Path
import os,sys,time
os.environ['CB_DRAFT']='1'
from post import *
d=Path('Duyet-San-Dinh');d.mkdir(exist_ok=True)
import film
def reverse(f):
 # Camera inside the grounds, looking diagonally across the drive.
 base=film.cam
 def shot(*args):
  a=(f-1560)/71
  base((-9.78+.87*a,2.43+.49*a,1.62-.07*a),(-.47-3.39*a,1.85,8.11+2.18*a),41+4*ease(a))
 try:
  film.cam=shot
  return art(f)
 finally:film.cam=base
def shot_art(f):
 if f>=3500:return art(f-2000)
 if f>=2500:return reverse(f-1000)
 return art(f)
def proof(f):
 im=cv2.resize(shot_art(f),(960,540),interpolation=cv2.INTER_AREA)
 Image.fromarray(im).save(d/f'{f}.jpg',quality=94)
if __name__=='__main__':
 for f in sys.argv[1:]:proof(int(f))
