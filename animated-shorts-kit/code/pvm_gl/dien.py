"""Diễn xuất dùng lại được: bật cười và cầm nắm đồ vật.
Rút từ cách Ricks làm (The Ancient Jar giây 5 đến 7, Horse Race giây 0 đến 5), không chép hình.
Cười: giữ mặt nghiêm nửa giây, bật đúng chữ, cả thân gập hay ngả hẳn, mỗi người một kiểu và trễ nhau 3 đến 5 khung, người bị cười đứng nghiêm.
Cầm: bàn tay nằm trên mặt vật phía máy nhìn thấy, vật đi theo tay, có lấy đà, chạm trong 1 đến 2 khung, vật phản ứng lại."""
from phim_truong import *
from .canh import fixed_set
def bat_(x,vot=1.25):
 """0 tới 1 rồi vọt quá đích và lắng lại."""
 x=sat(x);return 1+(vot+1)*(x-1)**3+vot*(x-1)**2
def cuoi_ngat(f,bat,kieu='gap',v=0,nghiem='liec',manh=1.,chi=None):
 """Tham số cho human() của người cười từ khung `bat`. kieu: gap (ôm bụng gập người), ngua (ngửa ra sau, mũ bật), vo_dui (vỗ đùi), chi_tay (chỉ vào chi=điểm thế giới).
 Dùng: human(M(...),'civil',**cuoi_ngat(f,12,'gap',v=3),variant=..,mu=..,coat=..)"""
 g=f-bat
 if g<0:                                                  # mặt nghiêm, hai khung cuối nhún xuống lấy đà
  k=ease((g+4)/4)
  return dict(cx=nghiem,look=.55*(1 if v%2 else -1),phase=f*.06+v,nga=(.05*k,0),voc=(1+.05*k,1-.06*k),dau=(.05*k,0))
 a=bat_(g/8)*manh;nhip=2*pi*g/(5.6+.5*(v%3));tat=.55+.45*math.exp(-g/40.);hu=sin(nhip)*tat*ease(g/5);lac=sin(nhip/3.1+v)*tat
 ra=dict(cx='ngat',phase=nhip/2,voc=(1-.028*hu,1+.040*hu));b=-1 if v%2 else 1
 bung=lambda i:(i*.10,.19+.022*hu,.205)
 if kieu=='gap':ra.update(nga=((.34+.055*hu)*a,b*(.24+.04*lac)*a),dau=((-.30+.05*hu)*a,b*.10*a),tay1=mix(V([-.337,-.05,.12]),V(bung(-1)),ease(g/6)),tay2=mix(V([.337,-.05,.12]),V(bung(1)),ease(g/6)))
 elif kieu=='ngua':
  ra.update(nga=((-.30-.05*hu)*a,b*(.10+.05*lac)*a),dau=((-.20+.06*hu)*a,-b*.10*a),tay1=mix(V([-.337,-.05,.12]),V(bung(-1)),ease(g/6)),tay2=mix(V([.337,-.05,.12]),V([.44,.18+.05*hu,.10]),ease(g/6)))
  t=min(g,15)/24.;bay=2.5*t-4.*t*t                         # mũ bật khỏi đầu rồi rơi lại đúng chỗ
  if g<16:ra['mu_m']=M(.04*sin(pi*g/15),max(0,bay)*.95,0,rz=-b*1.1*sin(pi*g/15))
 elif kieu=='vo_dui':
  vo=abs(sin(nhip/2))**.7;ra.update(nga=((.30+.05*hu)*a,b*(.17+.05*lac)*a),dau=((-.26+.05*hu)*a,b*.12*a))
  dui,len_=V([b*.20,-.16,.23]),V([b*.42,.22,.30]);ra['tay2' if b>0 else 'tay1']=mix(V([b*.337,-.05,.12]),mix(dui,len_,vo*tat),ease(g/6));ra['tay1' if b>0 else 'tay2']=mix(V([-b*.337,-.05,.12]),V(bung(-b)),ease(g/6))
 elif kieu=='chi_tay':
  ra.update(nga=((-.13-.04*hu)*a,b*(.12+.05*lac)*a),dau=((-.10+.06*hu)*a,b*.12*a))
  ra['anchor2' if b>0 else 'anchor']=chi;ra['tay1' if b>0 else 'tay2']=mix(V([-b*.337,-.05,.12]),V(bung(-b)),ease(g/6))
 else:raise ValueError(f'kiểu cười {kieu} không có')
 return ra
def huong(p,x,y,z,nx=0,ny=0,nz=1,day=.036):
 """Điểm đặt bàn tay lên mặt vật: điểm (x,y,z) trong hệ của vật p, đẩy ra theo pháp tuyến để tay nằm trên mặt chứ không chìm vào."""
 n=norm(p[:3,:3]@V([nx,ny,nz]));return (p@V([x,y,z,1]))[:3]+n*day
def voi(f,a,b,tu,den,vong=.12,da=.10):
 """Bàn tay đi từ điểm `tu` tới `den` trong khung a tới b: rụt lại lấy đà, đi vòng cung, chạm dứt khoát. Sau b thì dính vào `den` (đưa điểm mới mỗi khung để tay đi theo vật)."""
 tu,den=V(tu),V(den);x=(f-a)/max(1,b-a)
 if x<=0:return tu
 if x>=1:return den
 if x<.28:return tu-(den-tu)*da*sin(pi*x/.28*.5)
 u=(x-.28)/.72;u=u*u*(3-2*u)*.35+u**1.6*.65
 return mix(tu-(den-tu)*da,den,u)+V([0,vong*sin(pi*u),vong*.5*sin(pi*u)])
def o_khoa(p,mo=0.,s=1.):
 """Ổ khóa đồng. mo=1 là mở: càng nhấc lên và xoay ra. Gốc ở giữa thân khóa, lỗ khóa ở (0,-.02,.07). Trả ma trận đã tính cỡ."""
 q=p@M(s=s);c=q@M(-.07,.10+.075*mo,0,ry=1.0*mo)
 rod(c,(0,-.05,0),(0,.06,0),.020,'9aa0ae',.6);rod(c,(.14,.0 if mo>.05 else -.05,0),(.14,.06,0),.020,'9aa0ae',.6)
 for k in range(9):a0,a1=pi*k/9,pi*(k+1)/9;rod(c,(.07-.07*cos(a0),.06+.085*sin(a0),0),(.07-.07*cos(a1),.06+.085*sin(a1),0),.020,'9aa0ae',.6)
 ink(q,0,-.005,0,.128,.108,.052,'d1ab54',.015,'b');box(q,0,.078,.054,.106,.010,.004,'ecd08a',0);box(q,0,-.092,.054,.106,.008,.004,'a57f35',0)
 cyl(q,0,-.005,.053,.036,.005,.036,'8a6a2c',0,rx=pi/2);cyl(q,0,.003,.057,.015,.005,.015,'2a1c14',-1,rx=pi/2);box(q,0,-.022,.057,.0075,.020,.005,'2a1c14',-1)
 return q
def chia_khoa(p,s=1.):
 """Chìa khóa, mũi ở gốc và chỉ về -z, đầu cầm ở z=.27."""
 q=p@M(s=s);rod(q,(0,0,0),(0,0,.17),.016,'c9ced8',.6)
 for z,h in ((.018,.045),(.050,.034)):ink(q,0,-h*.6,z,.009,h*.6,.012,'c9ced8',.006,'b')
 for k in range(12):a0,a1=2*pi*k/12,2*pi*(k+1)/12;rod(q,(.052*sin(a0),.0+.052*cos(a0),.215),(.052*sin(a1),.052*cos(a1),.215),.016,'c9ced8',.6)
 return q
def moc_sat(p,s=1.):
 """Que móc của kẻ trộm, mũi ở gốc và chỉ về -z, cán gỗ ở z=.24."""
 q=p@M(s=s);rod(q,(0,.022,-.006),(0,0,.012),.010,'aab0bd',.6);rod(q,(0,0,.010),(0,0,.17),.010,'aab0bd',.6);ink(q,0,0,.235,.026,.075,.026,'b5533c',.010,'c',rx=pi/2)
 return q
def giat_minh(f,a,manh=1.):
 """Giật mình ở khung a: nhún xuống 3 khung, bật lên cao, rơi lại, người ngả ra sau, tay dang."""
 g=f-a
 if g<0:return dict(y=0.,kw={})
 if g<3:return dict(y=0.,kw=dict(voc=(1.08,.90),cx='ngac'))
 u=(g-3)/9.;y=max(0,4*u*(1-u))*.34*manh if u<1 else 0.;k=bat_((g-3)/6)*(1-.45*ease((g-14)/12))
 return dict(y=y,kw=dict(cx='hoang',voc=(1-.06*k*(u<1),1+.09*k*(u<1)),nga=(-.20*k*manh,0),dau=(-.08*k,0),tay1=mix(V([-.337,-.05,.12]),V([-.62,.62+.03*sin(g*1.9),.20]),sat(k)),tay2=mix(V([.337,-.05,.12]),V([.62,.62+.03*sin(g*2.1),.20]),sat(k))))
def tho_dau(p,v=0,mu=0,cx='ngac',look=0.,phase=0.,tay=True):
 """Chỉ cái đầu và hai bàn tay ló ra ở bậu cửa sổ hay mép tường. Gốc ở mép, đầu cao hơn mép .30 m."""
 import cast as c
 c.SO_NGUOI[0]+=1;face(p@M(0,.30,0,rz=.05*sin(phase)),'civil',phase=phase,variant=v,look=look,mu=mu,cx=cx)
 if tay:
  for s in (-1,1):ball(p,s*.40,.02,.12,.050,.048,.048,black,-1)
def nga_ngua(f,a,T=9):
 """Ma trận ngã ngửa quanh gót chân từ khung a, đập đất ở a+T rồi nảy nhẹ. Dùng: human(M(x,0,z,ry=r)@nga_ngua(f,a),...)"""
 u=sat((f-a)/T);g=f-a-T;r=-(pi/2-.10)*u*u
 if g>0:r+=.16*math.exp(-g/4.)*abs(sin(g*.55))
 return M(0,.16*u,0,rx=r)
def tay_khoanh():
 """Khoanh tay trước ngực."""
 return dict(tay1=(.12,.30,.235),tay2=(-.12,.35,.215))
DANG=dict(                                             # tay trái, tay phải (tính theo thân), thân (gập, nghiêng), đầu (gập, nghiêng)
 thuong=((-.337,-.05,.12),(.337,-.05,.12),(0,0),(0,0)),
 khoanh_tay=((.12,.30,.235),(-.12,.35,.215),(-.05,0),(-.02,0)),
 chong_nanh=((-.215,.06,.13),(.215,.06,.13),(-.06,0),(-.03,0)),
 mot_tay_hong=((-.337,-.05,.12),(.215,.06,.13),(-.02,.07),(0,-.08)),
 nhun_vai=((-.46,.30,.22),(.46,.30,.22),(-.03,0),(0,.14)),
 suy_nghi=((.10,.20,.23),(.09,.52,.33),(.05,.03),(.04,.10)),
 chi=((-.337,-.05,.12),(.66,.42,.22),(-.04,-.06),(0,.05)),
 vay=((-.337,-.05,.12),(.52,.78,.14),(0,.04),(0,.08)),
 gio_tay=((-.46,.92,.10),(.46,.92,.10),(-.07,0),(-.08,0)),
 om_dau=((-.40,.80,.10),(.40,.80,.10),(.06,0),(.10,0)),
 che_mat=((-.12,.90,.40),(.12,.90,.40),(.08,0),(.12,0)),
 gu=((-.27,-.12,.20),(.27,-.12,.20),(.26,0),(.26,0)),
 dang_tay=((-.66,.40,.12),(.66,.40,.12),(-.10,0),(-.05,0)),
 rut_lai=((-.16,.40,.30),(.16,.40,.30),(-.20,0),(.06,0)),
 van_xin=((-.045,.40,.38),(.045,.40,.38),(.14,0),(-.10,.06)),
 lao_dao=((-.62,.46,.05),(.56,.16,.24),(-.06,.17),(0,-.20)))
def dang(ten,sang=None,k=1.):
 """Tư thế có tên cho human(): **dang('chong_nanh'). Có `sang` thì pha từ `ten` tới `sang` theo k. Xem ảnh ở references/anh/dang.jpg."""
 a=DANG[ten];b=DANG[sang or ten];return dict(zip(('tay1','tay2','nga','dau'),(mix(V(x),V(y),k) for x,y in zip(a,b))))
def phan_ung(f,a,den='hoang',tu='binh',phia=1,tay='rut_lai',tu_tay='thuong',quay=.55,cho=11,manh=1.):
 """Một người phát hiện điều gì từ khung a, từng phần cơ thể vào lệch nhau: mắt liếc (2 khung), đầu quay theo và quá đà (từ khung 2), lặng nửa giây,
 chớp mắt che lúc đổi mặt (khung `cho`), người bật nhẹ, sau cùng tay và thân vào tư thế `tay`. phia: +1 bên phải hình, -1 bên trái."""
 g=f-a;mat=ease(g/2)*(1-.55*ramp(g,cho+2,cho+7));d=bat_((g-2)/6,1.7) if g>2 else 0.;t=bat_((g-cho-4)/6,1.5) if g>cho+4 else 0.
 nay=max(0,g-cho-2);bat=manh*math.exp(-nay/3.6)*sin(min(pi,nay*.95)) if g>cho+2 else 0.
 kw=dang(tu_tay,tay,t);x,z=kw['dau'];kw['dau']=(float(x)+.05*d*(g<cho),float(z)-.07*phia*d)
 kw.update(cx=tu if g<cho+2 else den,look=.9*phia*mat,turn=quay*phia*d*(1-.35*sat(t)),voc=(1-.10*bat,1+.13*bat))
 if cho<=g<cho+3:kw['blink']=1. if g<cho+2 else .5
 return kw
def bi_hat(f,a,p0,huong=1,kieu='lon',xa=2.2,cao=1.1,T=13,ry=0.):
 """Bị hất văng ở khung a. Trả (ma trận, tham số human). Có lấy đà hai khung, bay một cung, chạm đất bẹp xuống rồi nảy.
 kieu: lon (lộn ngược một vòng, đứng lại lảo đảo), sao (tay chân dang, lăn nghiêng một vòng), do (bay ngang rồi nằm ngửa trượt đi), cot (bám vật ở p0, người bay ngang như lá cờ).
 huong: +1 văng sang phải hình, -1 sang trái. Dùng: m,k=bi_hat(...); human(m,'civil',**k,variant=..)"""
 x,y,z=p0;g=f-a
 if g<-3:return M(x,y,z,ry=ry),dict(cx='binh')
 if g<0:return M(x,y,z,ry=ry),dict(cx='ngac',nga=(-.12,-.10*huong),voc=(1.06,.93),**{k:v for k,v in dang('rut_lai').items() if k!='nga'})
 if kieu=='cot':
  u=bat_(g/6)*(1-ease((g-34)/8));phat=.10*sin(g*.9)*u;goc=huong*(pi/2-.12+phat)*u;h=1.05
  m=M(x,y+h,z,rz=goc)@M(0,-h*(1-.0*u)-.55*u,0,ry=ry);return m,dict(cx='thet' if u>.4 else 'choang',tay1=(-.16,1.02,.26),tay2=(.16,1.02,.26),phase=g*1.1,voc=(1-.05*u,1+.07*u))
 u=sat(g/T);d=1-(1-u)**1.5;px,py=x+huong*xa*d,y+4*cao*u*(1-u);s=g-T;bep=math.exp(-max(0,s)/3.)*cos(max(0,s)*.9) if s>=0 else 0.;c=1.0;q=M(px,py+c,z)
 if s>=0 and kieu!='do':
  lac=math.exp(-s/16)*sin(s*.42);m=M(px+huong*.10*ease(s/8),y,z,ry=ry,rz=.10*lac);return m,dict(cx='choang',voc=(1+.16*bep,1-.16*bep),phase=g*.3,**dang('lao_dao','thuong',ease((s-26)/10)))
 if kieu=='lon':return q@M(rz=-huong*2*pi*u)@M(0,-c,0,ry=ry+huong*.5),dict(cx='thet',tay1=(-.30,.55,.34),tay2=(.30,.55,.34),nga=(.35*sin(pi*u),0))
 if kieu=='sao':return q@M(rz=-huong*2*pi*ease(u))@M(0,-c,0,ry=ry),dict(cx='thet',**{k:v for k,v in dang('dang_tay').items()})
 if kieu=='do':
  goc=huong*pi/2*ease(u*1.25);tr=huong*.55*(1-math.exp(-max(0,s)/5));nay=.12*abs(sin(s*.5))*math.exp(-s/4) if s>0 else 0.;h=mix(c,.30,ease(u));m=M(px+tr,y+4*cao*u*(1-u)+h+nay,z)@M(rz=goc)@M(0,-c,0,ry=ry);return m,dict(cx='thet' if s<6 else 'choang',**dang('dang_tay','lao_dao',ease(s/8)))
 raise ValueError(f'kiểu văng {kieu} không có')
