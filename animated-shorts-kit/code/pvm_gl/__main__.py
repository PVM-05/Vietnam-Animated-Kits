"""python -m pvm_gl LENH THU_MUC_PHIM ...   (chạy trong animated-shorts-kit/code)
 moi TEN            tạo phim mới trong projects/ từ mẫu
 kich-ban DIR       chấm kịch bản
 doc DIR [CÂU..]    đọc lời bằng OmniVoice và đo mốc từng từ, có số câu thì chỉ đọc lại câu đó
 may .              kiểm tra máy: GPU, FFmpeg, OmniVoice, font
 anh DIR CANH f..   ảnh tĩnh các khung của một cảnh
 dung DIR [CANH..]  dựng cảnh còn thiếu hoặc đã đổi, thêm --day-du để ra 1080x1920
 ghep DIR           ghép phim, tiếng, phụ đề, thêm --day-du
 bang DIR           bảng ảnh, một khung mỗi giây
 kiem DIR           đo chân trụ, máy quay, khung cuối, âm lượng
 so DIR             đo so với mười Short của Ricks, chỉ dùng bản đầy đủ"""
import sys,os
A=[a for a in sys.argv[1:] if a!='--day-du'];DD='--day-du' in sys.argv or bool(A and A[0]=='so')
os.environ['CB_DRAFT']='0' if DD else '1'
sys.stdout.reconfigure(encoding='utf8')
if len(A)<2:sys.exit(__doc__)
from pathlib import Path
lenh,ten=A[:2];ma=0
if lenh=='moi':
 import shutil,re
 if not re.fullmatch('[a-z0-9-]{2,40}',ten):sys.exit('Tên chỉ gồm chữ thường không dấu, số và gạch nối')
 G=Path(__file__).parent;D=G.parents[1]/'projects'/ten
 if D.exists():sys.exit(f'{D} đã có, không ghi đè')
 shutil.copytree(G/'mau',D,ignore=shutil.ignore_patterns('ra','__pycache__'));print('Đã tạo',D)
elif lenh=='doc':
 import subprocess
 from .doc_loi import OV
 ma=subprocess.run([str(OV/'.venv/Scripts/python.exe'),str(Path(__file__).with_name('doc_loi.py')),ten,'A',*A[2:]]).returncode
elif lenh=='kich-ban':
 from .kich_ban import cham_tep;ma=cham_tep(Path(ten)/'kich-ban.txt')
else:
 from . import xuong;ma=getattr(xuong,{'anh':'anh_tinh','dung':'dung_phim','ghep':'ghep','bang':'bang','kiem':'kiem','so':'so','may':'may_tinh'}.get(lenh) or sys.exit(__doc__))(Path(ten),A[2:],DD)
sys.exit(ma or 0)
