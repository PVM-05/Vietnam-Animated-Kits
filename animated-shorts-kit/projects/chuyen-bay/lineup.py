from post import *
dest=Path("Phim")
dest.mkdir(exist_ok=True)
board=np.full((1080,1920,3),(246,231,201),np.uint8)
for i,(role,head,foot,col) in enumerate([('chief','Tổng thống','Kính đen   /   Vali da','ebbf6b'),('guard','Tùy tùng','Bộ vest   /   Ô đen','b69abd'),('army','Quân nhân','Mũ cối   /   Túi đạn','a0c1ae')]):
 cam((0,1.47,5.24),(0,1.303,0),34)
 human(M(0,0,0,ry=[.029,.01,-.033][i]),role,bag=i==0,phase=.71,panic=.324 if i==0 else .33 if i==2 else 0,reach=.17 if i!=1 else 0)
 box(I,0,-.127,0,20,.126,14,['ae7142','726084','657d65'][i])
 frame=render(col)
 panel=cv2.resize(frame[:,540:1380],(616,792),interpolation=cv2.INTER_AREA)
 x=i*632+20
 board[24:816,x:x+616]=panel
 title(board,head,908,64,'#281f2c',0,x+308)
 title(board,foot,986,37,'#674135',0,x+308)
cv2.imwrite(str(dest/'Ba-nhom.png'),board[:,:,::-1])
cv2.imwrite('cast-review.jpg',cv2.resize(board,(864,486),interpolation=cv2.INTER_AREA)[:,:,::-1])
