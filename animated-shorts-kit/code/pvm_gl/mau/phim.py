"""Phim mẫu: cái cổng không có hàng rào. Ba cảnh, bốn câu, để thử hình, máy quay, chuyển động và lời kể.
Mỗi cảnh là một hàm vẽ theo khung f, tính thẳng từ f nên tua tới đâu cũng đúng. Đơn vị mét, người cao khoảng 2."""
from pvm_gl import *
from pvm_gl import am
D=Path(__file__).parent
L=Loi(D,chi=[0,3,4,14],them={14:8})                  # lời kể là đồng hồ. Bỏ chi= khi dựng cả phim
KHOA,CUOI=0,L.cau(3)[0]-2;TROM=L.cau(14)[0]-4;HET=L.dai+8   # khung đầu của từng cảnh
BAM,QUAY=L.tu('khóa cổng'),L.tu('chẳng có hàng rào')         # bập khóa, quay lại cười
CAY=L.tu('cạy ổ khóa')-TROM                                   # bắt đầu cạy, tính từ đầu cảnh
CUOI1=max(9,L.tu('cười phá lên')-CUOI);CHUOT=L.tu('giống con chuột')-TROM   # bật cười đúng chữ, máy lùi đúng chữ
BAC=dict(role='civil',variant=1,mu=3,voc=(1.10,.96),coat='8a5a3c')      # bác Tư
KE_TROM=dict(role='civil',variant=2,mu=8,voc=(.90,1.04),coat='5d6f9c')     # tên trộm
@fixed_set
def lang():
 """Sân nhà bác Tư: nền đất, cổng đứng một mình, nhà và cây phía sau."""
 box(I,0,-.12,-4,30,.12,30,'b19d7c',0)
 r=random.Random(4)
 for k in range(240):
  x,z=r.uniform(-9,9),r.uniform(-14,4)
  if abs(x)<1.2 or -10.5<z<-6 and abs(x)<4:continue
  shape('tuft',I,x,0,z,.22,r.uniform(.14,.34),.22,r.choice(['58844c','6a8a45','7d9a4c']),0,ry=k)
 q=M(0,0,-8.6)                                                        # nhà ba gian
 ink(q,0,.14,0,3.5,.14,1.9,'a08a6a',.02,'b');ink(q,0,1.35,-.3,3.1,1.1,1.3,'e6d6b4',.025,'b')
 for s in (-1,1):
  for j in range(9):ink(q,0,3.42-.155*j,s*(.10+.215*j)-.2,3.65,.050,.135,'a4492f' if j%2 else 'b5563a',.012,'b',rx=s*.62)
 for x in (-2.7,-.95,.95,2.7):ink(q,x,1.28,1.45,.085,1.02,.085,'7a4a2c',.012,'c')
 ink(q,0,1.10,1.02,.62,.86,.05,'6b3a26',.014,'b');box(q,0,1.10,1.08,.012,.84,.01,'3a1d1a',0)
 for x in (-1.85,1.85):ink(q,x,1.35,1.02,.46,.42,.05,'5f7a5a',.012,'b');[box(q,x-.33+.165*k,1.35,1.08,.018,.38,.012,'3f553d',0) for k in range(5)]
 for x,z,k in [(-6.2,-9.5,3),(6.0,-10.5,5),(-8.5,-5.2,7),(8.2,-6.3,9),(3.9,-13,11),(-3.6,-13.5,13)]:tree(M(x,0,z,s=.95),k)
 for s in (-1,1):                                                    # hai trụ cổng, không có rào
  ink(I,s*1.12,1.05,0,.16,1.05,.16,'c9b48e',.018,'b');ink(I,s*1.12,2.16,0,.21,.06,.21,'e6d6b4',.014,'b');ink(I,s*1.12,2.30,0,.10,.10,.10,'c96f5e',.012)
OK=(.02,1.02,.115)                                            # chỗ treo khóa trên cổng
def cong(rung=0):
 for s in (-1,1):
  p=M(s*.95,0,0,ry=rung*s*.05)
  for k in range(5):ink(p,-s*(.09+.19*k),1.0,0,.072,.82+.05*(k%2),.028,('8a5a3c','9a6a42')[k%2],.012,'b')
  for y in (.45,1.52):ink(p,-s*.47,y,.045,.46,.055,.022,'6b3a26',.010,'b')
def khoa_cong(f):
 """Đưa chìa vào ổ, vặn, khóa sập, giật thử hai cái, rút chìa giơ lên."""
 lang();sap=ramp(f,BAM+1,BAM+3);giat=hop(f,BAM+12,BAM+17)+hop(f,BAM+19,BAM+24);nay=math.exp(-max(0,f-BAM-2)/4)*sin(max(0,f-BAM-2)*1.9)*(f>BAM+2)
 cong(rung=1.0*giat+.7*nay)
 k=M(OK[0],OK[1]-.02*giat,OK[2]+.075*giat,rz=.10*nay+.10*sin(f*.9)*giat,rx=-.12*giat);q=o_khoa(k,1-sap,1.35)
 vao=voi(f,3,14,(.24,1.30,.55),(q@V([0,-.005,.30,1]))[:3],.06)       # mũi chìa đi từ tay tới lỗ khóa
 dut=ease((f-14)/4);van=pi/2*bat_((f-BAM+4)/6);lo=(q@V([0,-.005,.062,1]))[:3]
 RUT=QUAY-14;ra=(f-RUT)/11
 if f<14:m=M(*vao,rz=0)
 elif f<RUT:m=M(*mix(vao,lo,dut),rz=van)
 else:m=M(*(voi(f,RUT,RUT+11,lo+V([0,0,.12]),(.98,1.30+.02*sin(f*.5),1.12),.10)+V([0,0,.24*sin(pi*sat(ra))])),rz=van*(1-sat(ra)),rx=1.35*ease(ra),ry=(.35+.25*sin(f*.45))*ease(ra))
 c=chia_khoa(m,1.15);tay=huong(c,0,0,.245,0,0,1,.020)
 xong=ramp(f,QUAY-7,QUAY+5);giu=huong(q,-.02,-.108,.03,0,-1,.5) if f<RUT else None
 human(M(.66,0,.66,ry=mix(-pi*.38,-.10,xong)),**BAC,anchor=giu,anchor2=tay,phase=f*.12,cx='quyet' if f<BAM+26 else 'binh' if f<QUAY else 'cuoi',look=-.6*(1-xong),turn=-.20*(1-xong),nga=(.13*(1-xong)-.10*giat,.05*xong),dau=(.10*(1-xong),.07*xong))
 den_duong(-3.6,.9,1.5)
 suong(finish.time,0,-2.5,8,.10)
 may(f,[(0,(-2.6,1.70,6.4),(.10,1.25,.0),54),(BAM,(-1.35,1.40,3.7),(.26,1.18,.3),50),(QUAY-8,(-1.10,1.42,3.55),(.34,1.25,.35),50),(CUOI,(-.25,1.47,4.05),(.60,1.36,.5),50)])
HX=[(-1.0,2.30,.42,'ngua',4,2,'6f9a8c',0),(1.16,1.75,-.45,'chi_tay',6,13,'c96f5e',4),(.33,-.62,-.12,'gap',11,0,'7f97a6',7)]  # x, z, hướng, kiểu cười, người, tóc, áo, trễ
def cuoi(f):
 """Bác Tư đứng nghiêm ở giữa, ba người chung quanh mỗi người cười một kiểu, bật ra trễ nhau."""
 lang();cong(rung=.35*sin(f*1.1)*ramp(f,CUOI1+8,CUOI1+14));o_khoa(M(*OK),0,1.35)
 lia=ramp(f,CUOI1+16,CUOI1+22)-ramp(f,CUOI1+40,CUOI1+46)
 mt=M(-.38,0,.66,ry=.06);g=chia_khoa(M(.04,.98+.012*sin(f*.3),1.02,rx=-1.45,ry=.4),1.1)
 human(mt,**BAC,anchor2=huong(g,0,0,.245,0,0,1,.02),phase=f*.12,cx='binh' if f<CUOI1+30 else 'met',look=.9*lia-.75*ramp(f,CUOI1+44,CUOI1+50),turn=.16*lia-.14*ramp(f,CUOI1+44,CUOI1+50))
 for x,z,ry,kieu,v,mu,c,tre in HX:human(M(x,.09 if z<0 else 0,z,ry=ry),'civil',**cuoi_ngat(f,CUOI1+tre,kieu,v=v,chi=(.46,1.40,1.45)),variant=v,mu=mu,coat=c)
 may(f,[(0,(-.10,1.60,7.0),(.02,1.22,.8),52),(CUOI1+14,(.15,1.62,8.1),(.04,1.10,.8),52),(TROM-CUOI,(.75,1.66,8.7),(.06,1.08,.8),52)])
def cay_khoa(f):
 """Trộm rón rén tới, ghì ổ khóa mà cạy. Máy lùi ra cho thấy hai bên cổng trống trơn, rồi nhà sau lưng sáng đèn."""
 lang();cay=ramp(f,CAY,CAY+4);rit=sin(f*1.35)*cay;keo=hop(f,CAY+22,CAY+30)+hop(f,CAY+44,CAY+52)+hop(f,CAY+66,CAY+74);cong(rung=.22*rit+1.0*keo)
 k=M(OK[0]+.012*rit,OK[1]-.01*keo,OK[2]+.07*keo,rz=.12*rit,rx=-.10*keo);q=o_khoa(k,0,1.35)
 den_duong(-3.6,.9,1.25);DEN=HET-TROM-24
 if f>=DEN:
  for x in (-1.85,1.85):box(M(0,0,-8.6),x,1.35,1.10,.40,.36,.02,'ffd98a',-1)
 lo=(q@V([0,-.005,.062,1]))[:3]
 tu=tay_di(_m,CAY-10)+V([-.10,.0,-.26]);mc=M(*voi(f,CAY-10,CAY,tu,lo,.05),rz=.9*rit,rx=.10*sin(f*.9)*cay,ry=.16+.10*rit)
 if f<CAY-10:
  m,kw=di(1.98,1.24,-1.98,f,0,CAY-10,buoc_giay=2.9,sai=.50);human(m,**KE_TROM,**kw,sneak=.8,cx='lo',look=.8*sin(f*.3),anchor2=tay_di(m,f))
  moc_sat(M(*tay_di(m,f),rx=-1.1,ry=-1.6)@M(0,0,-.27),1.15)
 else:
  c=moc_sat(mc,1.15);tay=huong(c,0,0,.235,0,0,1,.02);v=ease((f-CAY+10)/8);x0,z0=DEN_NOI;human(M(mix(x0,.70,v),0,mix(z0,.70,v),ry=mix(-1.98,-1.22,v)),**KE_TROM,anchor=huong(q,.128,-.02,.02,1,0,.35) if v>.6 else None,anchor2=tay,phase=f*.35,cx='gat' if f<DEN+5 else 'ngac',look=-.6 if f<DEN+5 else .7,nga=(.22*v-.20*keo-.03*ramp(f,DEN+5,DEN+8),0),dau=(.12*v+.03*rit,.05*rit),turn=-.12+.75*ramp(f,DEN+5,DEN+8))
 suong(finish.time,0,-1.5,9,.12)
 may(f,[(0,(-1.7,1.30,6.2),(1.0,1.15,.6),54),(CAY+4,(-1.15,1.28,3.5),(.38,1.18,.4),50),(CHUOT,(-1.05,1.32,3.6),(.36,1.20,.4),50),(HET-TROM,(-2.35,1.80,7.6),(-.62,1.22,-.4),55)])
def tay_di(m,f):return (m@V([.34,1.02+.03*sin(f*.6),.36,1]))[:3]
_m,_=di(1.98,1.24,-1.98,CAY-10,0,CAY-10,buoc_giay=2.9,sai=.50);DEN_NOI=(_m[0,3],_m[2,3])
def tieng(b):
 """Mỗi hành động nhìn thấy có một tiếng."""
 a,c=phim.dau['cuoi'],phim.dau['trom']
 b.tiep(0,a,'night_wind.wav',.10);b.tiep(c,phim.tong,'night_wind.wav',.12)
 b.put(14,am.clang(2300,.12,.03),.16,.1);b.put(BAM-1,am.load(am.A/'rubberduck-general-100-2/sfx100v2_lock_open_01.ogg'),.34);b.put(BAM+2,am.clang(1450,.4,.08),.26)
 for g in (14,21):b.put(BAM+g,am.boom(.22,170,80,.05),.22);b.put(BAM+g+1,am.clang(1900,.2,.04),.12)
 b.put(QUAY-12,am.whoosh(.3),.10);b.put(QUAY-2,am.clang(3100,.3,.09),.08,.2)
 cu=am.load(am.A/'supergeek-laughter/ogalaughter_2.ogg');dai=int((TROM-CUOI-CUOI1)/24*am.R)
 for tre,cao,muc,ben in ((0,.92,.12,-.5),(4,1.16,.09,.5),(7,1.0,.07,.1)):
  x=am.pitch(cu,cao)[:dai].copy();x[-4800:]*=np.linspace(1,0,min(4800,len(x)));b.put(a+CUOI1+tre,am.unit(x),muc,ben)
 for k in range(6):b.put(c+3+k*5,am.boom(.2,120,60,.05),.10,.4-.06*k)
 for k in range(int((HET-TROM-24-CAY)/4.65)):b.put(c+CAY+k*4.65,am.clang(2100+130*(k%3),.2,.04),.10*(1 if c+CAY+k*4.65<c+CHUOT else .6),.1)
 for g in (22,44,66):b.put(c+CAY+g+3,am.boom(.25,150,70,.06),.20)
 b.put(phim.tong-24,am.clang(900,.10,.03),.22)
 b.put(a-4,am.whoosh(.4),.12);b.put(c-4,am.whoosh(.4),.12)
phim=Phim('cong-khong-rao',[
 Canh('khoa',CUOI,khoa_cong,'dem',noi=6,nhanh=((BAM-2,BAM+10),)),
 Canh('cuoi',TROM-CUOI,cuoi,'ngay',noi=6),
 Canh('trom',HET-TROM,cay_khoa,'dem',noi=0)],loi=L,tieng=tieng)      # phu_de=True chỉ khi Minh yêu cầu
