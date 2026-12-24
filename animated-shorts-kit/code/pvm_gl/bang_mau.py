"""Vẽ lại bảng nét mặt và tư thế vào references/anh/. Chạy: python -m pvm_gl.bang_mau"""
import os
os.environ.setdefault('CB_DRAFT','1')
from . import *
from .canh import khung
from .dien import DANG
from cast import CX
RA=Path(__file__).resolve().parents[2]/'references'/'anh'
def ve_bang(ten,ds,ham,mat,nhin,fov,o=(270,330),cot=8):
 N=6;c=Canh('b',max(12,N*len(ds)),lambda f:(ham(ds[max(0,min(int(f)//N,len(ds)-1))],f),cam(mat,nhin,fov)),'trong_nha');k=khung(c);O=[]
 for i,x in enumerate(ds):
  im=k(i*N+3);h,w=im.shape[:2];e=int(w*o[1]/o[0]);y=(h-e)//2;im=cv2.resize(im[y:y+e],o,interpolation=cv2.INTER_AREA);im[-34:]=(26,22,34);O.append(cv2.putText(im,x,(8,o[1]-10),0,.62,(255,236,180),1,cv2.LINE_AA))
 while len(O)%cot:O.append(O[0]*0)
 RA.mkdir(exist_ok=True);Image.fromarray(np.vstack([np.hstack(O[i:i+cot]) for i in range(0,len(O),cot)])).save(RA/f'{ten}.jpg',quality=90);print(RA/f'{ten}.jpg')
def nen():box(I,0,2,-1.6,6,4,.05,'b9c7d6',0);box(I,0,-.05,0,6,.05,3,'cdbb98',0)
def mat_(x,f):nen();human(M(0,0,0),'civil',variant=2,mu=12,coat='6f9a8c',cx=x,phase=f*.3)
def dang_(x,f):nen();human(M(0,0,0),'civil',variant=2,mu=12,coat='c96f5e',cx='binh',**dang(x))
if __name__=='__main__':
 ve_bang('net-mat',sorted(CX),mat_,(.12,1.75,2.1),(0,1.72,0),34);ve_bang('dang',list(DANG),dang_,(.35,1.35,5.6),(0,1.12,0),38)
