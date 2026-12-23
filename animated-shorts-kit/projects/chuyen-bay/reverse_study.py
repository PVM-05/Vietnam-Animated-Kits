from acting_motion import *
import film
from film import cam
def facing(f):
 u=(f-1952)/63
 original=film.cam
 def over(*args):
  cam((-.71,1.47+.17*ease(u),1.47-2.51*u),(-3.42,1.23,.53-2.51*u),48)
 try:
  film.cam=over
  return art(f)
 finally:film.cam=original
if __name__=='__main__':
 for f in (1953,1970,1984,2006):
  Image.fromarray(cv2.resize(facing(f),(960,540))).save(d/f'{f+2000}.jpg')
