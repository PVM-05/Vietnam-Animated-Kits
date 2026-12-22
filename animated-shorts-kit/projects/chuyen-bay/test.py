from film import *
import time
a=time.time()
rows=[]
for i,id in enumerate(ids):
 f=(breaks[i]+breaks[i+1])//2
 im=cv2.resize(draw(f),(320,180),interpolation=cv2.INTER_AREA)
 cv2.putText(im,id,(5,23),0,.64,(255,255,255),2)
 rows.append(im)
rows+=[rows[-1]]*2
cv2.imwrite('layout.jpg',np.array(rows).reshape(8,5,180,320,3).transpose(0,2,1,3,4).reshape(1440,1600,3)[:,:,::-1])
print(time.time()-a)
