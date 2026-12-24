"""python -m unittest pvm_gl.kiem_thu   Thử cả trường hợp đúng và trường hợp cố ý làm sai."""
import unittest,tempfile
from pathlib import Path
from pvm_gl import *
from pvm_gl import am,phu_de,kich_ban
from pvm_gl.do import do_canh,do_xuyen
def nguoi(truot):
 def ve(f):
  box(I,0,-.1,0,9,.1,9,'b19d7c',0);m,k=di(-1,0,1.2,f,0,30);human(M(truot*f,0,0)@m,'civil',variant=1,mu=3,cx='binh',**k);may(f,[(0,(0,1.4,6),(0,1,0)),(40,(0,1.4,5),(0,1,0))])
 return ve
class T(unittest.TestCase):
 def test_chan(self):
  r=do_canh(Canh('tot',42,nguoi(0),noi=0));self.assertGreater(r['mau_chan'],10);self.assertLess(r['truot_px'],2)
  self.assertGreater(do_canh(Canh('truot',42,nguoi(.01),noi=0))['truot_px'],2)
 def test_di_khong_buoc(self):
  def ve(f):human(M(.02*f,0,0),'civil',variant=1,walk=.8,phase=f*.4);may(f,[(0,(0,1.4,6),(0,1,0)),(20,(0,1.4,5),(0,1,0))])
  self.assertTrue(do_canh(Canh('x',20,ve,noi=0))['di_khong_buoc'])
 def test_may_giat(self):
  def ve(g):return lambda f:cam((g*(f==12)+.02*f,1.4,6),(g*(f==12)+.02*f,1,0),50)
  self.assertLess(do_canh(Canh('em',24,ve(0),noi=0))['giat'],.1);self.assertGreater(do_canh(Canh('giat',24,ve(.4),noi=0))['giat'],.5)
 def test_kich_ban(self):
  p=Path(__file__).parent/'mau/kich-ban.txt';self.assertEqual(kich_ban.cham(p.read_text('utf8'))['loi'],[])
  r=kich_ban.cham('# co-that: co\nla: Xin chào các bạn, năm 1975 có chuyện lạ.\nnhac_lai: Nhớ đăng ký kênh.');self.assertGreaterEqual(len(r['loi']),4)
 def test_phu_de(self):
  L=phu_de.lich([(2,'Bác [Tư]|khóa cổng.'),(60,'Trộm tới!')],[dict(start=0,end=1),dict(start=1.2,end=2)])
  self.assertEqual([x[2] for x in L],['Bác [Tư]','khóa cổng.','Trộm tới!']);self.assertTrue(all(a[1]<=b[0] for a,b in zip(L,L[1:])))
 def test_tieng(self):
  b=am.BanPhoi(24*6);b.mu+=.05*rng.standard_normal((b.n,1))*(np.arange(b.n)[:,None]/b.n)
  for f in range(0,140,20):b.put(f,am.boom(.5),.4)
  with tempfile.TemporaryDirectory() as d:
   r=b.xuat(Path(d)/'a.wav');self.assertAlmostEqual(r['lufs'],-14,delta=.6);self.assertLess(r['dinh'],-1)
 def test_mat(self):
  def ve(ry,x=0.):
   def g(f):human(M(x,0,0,ry=ry),'civil',variant=1,mu=3,cx='binh');may(f,[(0,(0,1.4,4),(0,1.2,0),70),(20,(0,1.4,3),(0,1.2,0),70)])
   return g
  self.assertEqual(do_canh(Canh('a',20,ve(0),noi=0))['thay_mat'],1);self.assertEqual(do_canh(Canh('b',20,ve(pi),noi=0))['thay_mat'],0)
 def test_xuyen(self):
  @fixed_set
  def tuong():box(I,0,-.1,0,9,.1,9,'b19d7c',0);box(I,1,1,0,.3,1,.3,'aa3311',0)
  def ve(x,x2):
   def g(f):tuong();human(M(x,0,0),'civil',variant=1,mu=3,cx='binh');human(M(x2,0,0),'civil',variant=2,mu=8,cx='binh');cam((0,1.4,5),(0,1.2,0),60)
   return g
  self.assertEqual(do_xuyen(Canh('a',12,ve(-.5,-2),noi=0)),[]);r=do_xuyen(Canh('b',12,ve(.95,-2),noi=0));self.assertTrue(any(q[5]=='aa3311' for q in r))
  self.assertTrue(any('người' in q[4] for q in do_xuyen(Canh('c',12,ve(-1.2,-1.0),noi=0))))
 def test_dau_cat(self):
  def ve(x):return lambda f:(human(M(x,0,0),'civil',variant=1,mu=3,cx='binh'),cam((0,1.6,3),(0,1.6,0),60))
  self.assertEqual(do_canh(Canh('a',24,ve(0),noi=0))['dau_cat'],0);self.assertGreater(do_canh(Canh('b',24,ve(.9),noi=0))['dau_cat'],.9)
 def test_cuoi_cam(self):
  from pvm_gl.dien import cuoi_ngat,voi,huong
  for k in ('gap','ngua','vo_dui','chi_tay'):
   a,b=cuoi_ngat(4,10,k,chi=(0,1,1)),cuoi_ngat(30,10,k,chi=(0,1,1));self.assertEqual((a['cx'],b['cx']),('liec','ngat'));self.assertGreater(abs(b['nga'][0])+abs(b['nga'][1]),.12)
  self.assertTrue(np.allclose(voi(20,0,10,(0,0,0),(1,1,1)),1));self.assertAlmostEqual(huong(M(1,0,0),0,0,.1)[2],.136,3)
  def ve(z):return lambda f:(human(M(0,0,0),'civil',variant=1,mu=3,cx='binh',anchor=(-.2,1.3,z)),cam((0,1.4,5),(0,1.2,0),60))
  self.assertLess(do_canh(Canh('a',12,ve(.5),noi=0))['tay_voi'][0],.95);self.assertGreater(do_canh(Canh('b',12,ve(1.6),noi=0))['tay_voi'][0],.95)
 def test_dau_meo(self):
  def ve(x,fv):return lambda f:(human(M(x,0,0),'civil',variant=1,mu=3,cx='binh'),cam((0,1.6,1.5+.01*f),(0,1.6,0),fv))
  self.assertLess(do_canh(Canh('a',8,ve(0,60),noi=0))['dau_meo'],1.1);self.assertGreater(do_canh(Canh('b',8,ve(1.05,115),noi=0))['dau_meo'],1.15)
 def test_loi(self):
  from pvm_gl import doc_loi
  t,tr=doc_loi.khop('bác Tư khóa cổng'.split(),[('Bác',0),('tư',.3),('khoá',.6),('cổng',.9)],1.2);self.assertEqual(t[1],.3);self.assertGreaterEqual(tr,.75);self.assertAlmostEqual(t[2],.6)
  with tempfile.TemporaryDirectory() as d:
   (Path(d)/'kich-ban.txt').write_text('la: Bác Tư khóa cổng rất kỹ.\nvi_sao: Rồi bác Tư khóa thêm lần nữa.','utf8');L=Loi(d)
   self.assertGreater(L.tu('khóa',2),L.tu('khóa'));self.assertGreaterEqual(L.tu('khóa',2),L.cau(1)[0]);self.assertRaises(SystemExit,L.tu,'không có')
 def test_bo_dem(self):
  """Sửa một món trong kho dùng chung thì chỉ cảnh có gọi món đó phải dựng lại."""
  import tempfile
  from . import xuong
  with tempfile.TemporaryDirectory() as t:
   t=Path(t);(t/'phim.py').write_text("from pvm_gl import *\ndef canh_mot(f):bao_tai(I)\ndef canh_hai(f):con_ga(I,f/24)\nphim=Phim('x',[Canh('a',24,canh_mot),Canh('b',24,canh_hai)])\n",'utf8')
   p,m=xuong.nap(t);k=t/'kho.py';goc=xuong.KHO;q=Path(xuong.GOC)/'do_vat.py';s=q.read_text('utf8')
   try:
    xuong.KHO=(k,);k.write_text(s,'utf8');x=[xuong._dau(c,m,False) for c in p.canh]
    k.write_text(s.replace("mau='b98f5a'","mau='b98f5b'"),'utf8');y=[xuong._dau(c,m,False) for c in p.canh]
   finally:xuong.KHO=goc
   self.assertNotEqual(x[0],y[0]);self.assertEqual(x[1],y[1])
 def test_nay_va_ngua(self):
  """Vật rơi nằm yên trên đất, người ngã nằm sát đất, không chìm."""
  self.assertEqual(roi_nay(0,3,7),3);self.assertEqual(roi_nay(60,3,7),0);self.assertTrue(all(roi_nay(g,3,7)>=0 for g in range(60)))
  m=nga_ngua(60,0);self.assertGreater((m@np.array([0,1,0,1]))[1],.1);self.assertLess((m@np.array([0,1,0,1]))[1],.45)
 def test_phan_ung(self):
  """Mắt vào trước, rồi đầu, rồi nét mặt, sau cùng tới tay. Nét mặt đổi lúc mắt nhắm."""
  k=[phan_ung(f,10) for f in range(50)];d=lambda ten,nguong:next(f for f in range(50) if np.abs(np.array(k[f][ten],float)-np.array(k[0][ten],float)).max()>nguong)
  mat,dau,tay=d('look',.1),d('turn',.05),d('tay1',.02);mat_moi=next(f for f in range(50) if k[f]['cx']!=k[0]['cx'])
  self.assertTrue(mat<dau<mat_moi<tay,(mat,dau,mat_moi,tay));self.assertEqual(k[mat_moi-1].get('blink'),1.)
  from .dien import DANG
  self.assertTrue(all(np.allclose(dang(a,b,1.)['tay1'],DANG[b][0]) for a in DANG for b in DANG))
 def test_kho_tieng(self):
  """Loại tiếng nào cũng có tệp, gọi liên tiếp không lặp cùng bản ghi, lớp nền không im bặt."""
  from . import tieng,am
  self.assertEqual([k for k,v in tieng.LOAI.items() if not tieng._tim(v[0])],[])
  b=am.BanPhoi(96);T=tieng.Tieng(b)
  for k in range(30):T('gach',10,.1)
  d=T.dem['gach'];self.assertTrue(all(x!=y for x,y in zip(d,d[1:])));self.assertGreater(len(set(d)),5)
  T.nen('dem_que',0,96,.2);n=am.R//5;e=np.sqrt((b.fx[n:-n,0][:len(b.fx)//n*n-2*n].reshape(-1,n)**2).mean(1));self.assertGreater(e.min(),1e-4)
 def test_bi_hat(self):
  """Người bị hất văng đáp xuống đất, xa đúng quãng đã đặt, không chìm."""
  for k in ('lon','sao','do','cot'):
   for h in (-1,1):
    m,q=bi_hat(60,5,(0,0,0),h,k,xa=2.);self.assertIn('cx',q)
    if k in('lon','sao'):self.assertAlmostEqual(m[1,3],0,2);self.assertGreater(h*m[0,3],1.9)
    c=[(bi_hat(f,5,(0,0,0),h,k)[0]@np.array([0,1,0,1]))[1] for f in range(60)];self.assertGreater(min(c),.1)
 def test_tri(self):
  from pvm_gl.xuong import tri
  a=[cv2.GaussianBlur(np.uint8(rng.integers(0,255,(96,54,3))),(0,0),4) for _ in range(6)]
  self.assertEqual(tri(a,[1]*6)[0],[]);self.assertEqual(tri(a[:2]+[a[2]]*3+a[3:],[1]*8)[0],[(2,4)]);self.assertEqual(tri([a[0]]*4,[0]*4)[0],[])
if __name__=='__main__':unittest.main()
