"""Chấm kịch bản theo cách kể của Ricks. Tệp kich-ban.txt: dòng '# khóa: giá trị' rồi mỗi dòng 'nhịp: lời đọc'."""
import re
NHIP=dict(la='hành động lạ mà khôn, thấy ngay ở khung đầu',vi_sao='vì sao chuyện này đáng quan tâm',nghi_ngo='người nghi ngờ hoặc cười nhạo',doi_thu='cách làm trông khôn hơn',leo_thang='mọi thứ căng dần, hai ba hình',tai_hoa='hậu quả xảy ra ngay trên hình',giai_thich='cơ chế thật, ví với đồ vật quen',nhac_lai='câu cuối nhắc lại câu mở')
DEM=set('và là của một những các cái con đã đang sẽ có không được bị ở trên trong ngoài này đó ấy kia thì mà rồi nhưng cho với vào ra lên xuống để vì nên khi người ông bà anh chị họ nó ta mình cũng chỉ còn lại thế như từ tới đến'.split())
def tieng(s):return re.findall(r'[^\W\d_]+',s.lower())
def cham(txt):
 meta={};B=[];loi=[];y=[]
 for l in txt.splitlines():
  l=l.strip()
  if not l:continue
  if l[0]=='#':
   if ':' in l:k,v=l[1:].split(':',1);meta[k.strip()]=v.strip()
   continue
  if ':' not in l:loi.append(f'Dòng thiếu tên nhịp: {l[:50]}');continue
  k,v=l.split(':',1);k=k.strip()
  if k not in NHIP:loi.append(f'Nhịp lạ "{k}", dùng một trong: {", ".join(NHIP)}');continue
  B.append((k,v.strip()))
 if not B:return dict(loi=loi+['Chưa có lời nào'],xem_lai=y,tieng=0,giay=0)
 loi_=' '.join(v for _,v in B);n=len(tieng(loi_));giay=n/4.2;C=[c.strip() for c in re.split(r'(?<=[.!?…])\s+',loi_) if c.strip()]
 that=meta.get('co-that','khong')!='khong'
 # Lỗi chặn
 if re.search(r'\d',loi_):loi.append('Còn chữ số trong lời, phải viết thành chữ: '+', '.join(re.findall(r'\S*\d\S*',loi_)[:5]))
 if re.search(r'đăng ký kênh|like và|nhấn theo dõi|chào các bạn|xin chào|kênh của mình|video (này|hôm nay)',loi_.lower()):loi.append('Có lời chào hoặc kêu gọi, Ricks không bao giờ dùng')
 if that and not meta.get('nguon'):loi.append('Chuyện có thật thì cần dòng "# nguon: sources.md"')
 if len(tieng(C[0]))>24:loi.append(f'Câu mở dài {len(tieng(C[0]))} tiếng, giữ dưới 24')
 if re.match(r'(ngày xưa|vào năm|năm |hôm nay|bạn có biết)',C[0].lower()):loi.append('Câu mở bắt đầu bằng thời gian hay câu hỏi sáo, hãy mở bằng hành động lạ')
 a,b=(set(tieng(C[0]))-DEM,set(tieng(C[-1]))-DEM)
 if not a&b:y.append('Câu cuối chưa nhắc lại từ nào của câu mở')
 if not 200<=n<=330:(y if 150<=n<=400 else loi).append(f'{n} tiếng, khoảng {giay:.0f} giây. Short nên 220 đến 290 tiếng')
 # Xem lại
 co=[k for k,_ in B];thieu=[k for k in NHIP if k not in co]
 if thieu:y.append('Thiếu nhịp: '+'; '.join(f'{k} ({NHIP[k]})' for k in thieu))
 tt=[list(NHIP).index(k) for k in co]
 if tt!=sorted(tt):y.append('Thứ tự nhịp khác khung mẫu, đọc lại xem mạch có rõ không')
 q=[len(tieng(c)) for c in C];ph=len(C)/giay*60
 if not 10<=ph<=24:y.append(f'{ph:.0f} câu mỗi phút, Ricks 12 đến 21')
 if not any(x<=5 for x in q):y.append('Chưa có câu ngắn 2 đến 5 tiếng để tạo điểm nhấn')
 if max(q)>34:y.append(f'Câu dài nhất {max(q)} tiếng, khó đọc một hơi')
 noi=sum(bool(re.match(r'(nhưng|rồi|thế là|và|vậy|còn|bạn thấy|hóa ra|bỗng|cho nên|thế rồi)\b',c.lower())) for c in C)/len(C)
 if noi<.2:y.append(f'Chỉ {noi:.0%} số câu mở bằng từ nối (Nhưng, Rồi, Thế là), Ricks 29 đến 50%')
 if '?' not in ' '.join(C[:max(2,len(C)//2)]):y.append('Nửa đầu chưa có câu hỏi nêu thắc mắc')
 i=0
 for k,v in B:
  s=len(tieng(v))/4.2
  if k=='giai_thich' and i/giay<.45:y.append('Giải thích quá sớm, Ricks giữ lời giải tới quá nửa phim')
  i+=s
 if not re.search(r'\b(như|giống|tựa|cỡ|bằng)\b',' '.join(v for k,v in B if k=='giai_thich').lower()) and 'giai_thich' in co:y.append('Phần giải thích chưa ví với đồ vật quen thuộc')
 return dict(loi=loi,xem_lai=y,tieng=n,giay=round(giay,1),cau=len(C))
def cham_tep(p):
 r=cham(p.read_text('utf-8-sig'));print(f"{r['tieng']} tiếng, khoảng {r['giay']} giây, {r.get('cau',0)} câu")
 for x in r['loi']:print('LỖI',x)
 for x in r['xem_lai']:print('XEM LẠI',x)
 print('CHƯA ĐẠT' if r['loi'] else 'ĐẠT các luật đếm được. Chuyện có hay không vẫn cần người đọc quyết.');return int(bool(r['loi']))
