"""PVM GL: engine ModernGL dùng chung cho Short dọc kiểu Ricks. Mỗi phim chỉ cần một tệp phim.py.
Cách tổ chức một tệp cảnh, bộ lệnh, phép đo chân trụ và đo máy quay phỏng theo NoCodeHack Animation Engine
(Apache 2.0, github.com/nocodehack/animation-engine). Mã ở đây tự viết, xem GHI-CONG.md."""
import os,sys
from pathlib import Path
os.environ.setdefault('CB_TALL','1');os.environ.setdefault('CB_DRAFT','1')
GOC=Path(__file__).resolve().parent;KIT=GOC.parents[1]
if str(GOC/'thu_vien') not in sys.path:sys.path.insert(0,str(GOC/'thu_vien'))
from phim_truong import *
from cast import DAU_CHAN,DI_TRUOT,SO_NGUOI
from .canh import *
from .boi_canh import *
from .dien import *
from .do_vat import *
