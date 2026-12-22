from post import *
frames=list(map(int,sys.argv[1:]))
out=[]
for f in frames:
 a=art(f)
 im=cv2.resize(a,(480,270),interpolation=3)
 cv2.putText(im,str(f),(9,22),0,.57,(255,255,255),2)
 out.append(im)
cv2.imwrite("Review-HD/check.jpg",np.array(out).reshape(-1,2,270,480,3).transpose(0,2,1,3,4).reshape(-1,960,3)[:,:,::-1],[1,94])
