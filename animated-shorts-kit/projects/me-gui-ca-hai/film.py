"""Silent vertical short. Blender picture, original motion graphics, handwritten insert."""
import json, math, subprocess, sys
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D=Path(__file__).resolve().parent
run=D/json.loads((D/'current.json').read_text())['path']
W,H=1080,1920
ink='#183136'
ivory='#fff2d2'
red='#aa432e'
@lru_cache(None)
def font(name,size):
    return ImageFont.truetype(str(D/'PlaywriteVN.ttf') if name=='pen' else 'C:/Windows/Fonts/'+name+'.ttf',size)
def label(d,x,y,msg,size,fill=ink,name='bahnschrift',anchor='mm',maxw=950):
    f=font(name,size)
    while f.getlength(msg)>maxw:
        size-=1
        f=font(name,size)
    d.text((x,y),msg,font=f,fill=fill,anchor=anchor)
def ease(t):
    x=max(0,min(1,t))
    return x*x*(3-2*x)
def star(d,x,y,r,c):
    d.polygon([(x+math.sin(i*math.pi/5)*r*(.43 if i%2 else 1),y-math.cos(i*math.pi/5)*r*(.43 if i%2 else 1)) for i in range(10)],fill=c)
def noise(w,h,s):
    return np.random.default_rng(11).normal(0,s,(h,w)).astype('int16')
grain=noise(W,H,4)
def landscape(t):
    a=np.linspace(0,1,H)[:,None,None]
    base=np.uint8(np.clip(np.array([245,193,127])*a+np.array([119,152,149])*(1-a)+grain[:,:,None],0,255))
    im=Image.fromarray(base)
    d=ImageDraw.Draw(im)
    d.ellipse((665,850,910,1095),fill='#ffe1a0')
    for j,col in enumerate(['#a7a78a','#7d8b76','#526f63','#305450','#1a3a38','#102b2b']):
        ridge=[]
        for x in range(-12,W+13,4):
            u=x+t*(j+1)*8
            h=1100+j*119+85*math.sin(u/244+j*1.79)+37*math.cos(u/78+j*3.4)+15*math.sin(u/32+j)+5*math.cos(u/7)
            ridge.append((x,h))
            if j>=2 and x%12==0:
                r=(math.sin(x*18+j)*.36+.65)*j*10
                d.polygon([(x-9,h+13),(x,h-r),(x+11,h+13)],fill=col)
        d.polygon(ridge+[(W,H),(0,H)],fill=col)
    for dx,dy,r in [(0,0,1),(-142,52,.74),(-118,-58,.68)]:
        x=-150+530*t+dx
        y=358-t*46+dy
        d.polygon([(x+r*i,y+r*(j-i*.085)) for i,j in [(70,0),(50,-7),(18,-7),(-13,-47),(-26,-47),(-8,-6),(-44,-4),(-57,-16),(-65,-16),(-57,0),(-64,13),(-57,13),(-42,4),(-8,6),(-26,47),(-13,47),(18,7),(50,7)]],fill=ink)
    title_y=586-26*ease(t/3)
    label(d,540,title_y-133,'T R Ư Ờ N G   S Ơ N     /     1 9 7 2',37)
    d.line((260,title_y-75,495,title_y-75),fill=red,width=3)
    star(d,540,title_y-75,22,red)
    d.line((585,title_y-75,820,title_y-75),fill=red,width=3)
    label(d,540,title_y+52,'Mẹ gửi cả hai',151,ink,'timesbi')
    label(d,540,1702,'MỘT CÂU CHUYỆN HƯ CẤU',34,ivory)
    return im
def paper():
    x=np.linspace(-1,1,W)[None,:]
    y=np.linspace(-1,1,H)[:,None]
    n=grain-8*x*x-13*y*y+9*np.sin(x*3)
    for yy in [630,1300]:
        q=np.arange(H)[:,None]-yy
        n+=np.sign(q)*17*np.exp(-abs(q)/14)
    im=Image.fromarray(np.uint8(np.clip(n[:,:,None]+np.array([244,225,185]),0,255)))
    d=ImageDraw.Draw(im)
    for h in range(202,1820,111):d.line((22,h,1055,h),fill='#c9c6ac',width=2)
    d.line((97,0,97,H),fill='#d39779',width=2)
    return im
leaf=paper()
def stamp(d,x,y):
    for r in (86,78):d.ellipse((x-r,y-r,x+r,y+r),outline=red,width=3)
    star(d,x,y-39,22,red)
    label(d,x,y+4,'QUÂN BƯU',22,red)
    label(d,x,y+39,'1972',27,red)
    for j in range(3):
        d.line([(i,y+27+j*13+7*math.sin(i/26)) for i in range(x+48,W)],fill=red,width=2)
lines=[(0,149,405,'Nam à,',66),(.55,148,623,'Con kể Bình mất mẹ,',55),(1.45,148,734,'chẳng biết viết thư về đâu.',55),(3.12,148,956,'Cho mẹ nhắn Bình nhé.',54),(4.48,147,1178,'Bình ơi, từ nay',61),(5.26,147,1289,'con cứ viết về nhà mình.',57),(6.69,700,1511,'Mẹ',82)]
def handwriting(t,end=False):
    im=leaf.copy()
    d=ImageDraw.Draw(im)
    if end:
        label(d,540,490,'ĐÊM ẤY, BÌNH VIẾT DÒNG ĐẦU TIÊN.',36,ink)
        words=[(.53,204,962,'Mẹ ơi,',108),(1.52,204,1184,'con là Bình đây.',67)]
    else:
        stamp(d,853,224)
        words=lines
    for start,x,y,txt,sz in words:
        if t<start:continue
        layer=Image.new('RGBA',(W,320))
        di=ImageDraw.Draw(layer)
        label(di,x,166,txt,sz,'#183956','pen','ls',948-x)
        w=int(x+(W-x)*ease((t-start)/(.93 if len(txt)>12 else .65)))
        im.paste(layer.crop((0,0,w,320)),(0,y-166),layer.crop((0,0,w,320)))
    s=1.018+.038*ease(t/(4 if end else 9))
    return im.resize((round(W*s),round(H*s)),Image.Resampling.BILINEAR).crop((int(W*(s-1)/2),int(H*(s-1)/2),int(W*(s-1)/2)+W,int(H*(s-1)/2)+H))

def encode(path,frames):
    temp=path.with_suffix('.part.mp4')
    with subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-r','30','-i','pipe:0','-an','-c:v','libx264','-threads','4','-pix_fmt','yuv420p','-crf','15','-preset','veryfast','-movflags','+faststart',str(temp)],stdin=subprocess.PIPE) as p:
        for frame in frames:
            p.stdin.write(frame.tobytes())
        p.stdin.close()
        if p.wait():raise RuntimeError(path)
    temp.replace(path)
def chapter(name,n,make):
    print(name,flush=True)
    encode(D/(name+'.mp4'),(make(i/30) for i in range(n)))
def cards():
    chapter('title',90,landscape)
    chapter('letter',297,handwriting)
    chapter('reply',138,lambda t: Image.blend(handwriting(t,True),Image.new('RGB',(W,H),ink),ease((t-4)/.58)))
def lower(frame,lines,t):
    a=ease(t/.24)
    overlay=Image.new('RGBA',(W,H))
    d=ImageDraw.Draw(overlay)
    for y in range(1190,H):
        d.line((0,y,W,y),fill=(7,23,24,round(211*ease((y-1190)/446)*a)))
    h=1496+int(25*(1-a))
    d.line((482,h-71,598,h-71),fill=(240,171,80,int(255*a)),width=5)
    for i,line in enumerate(lines):
        label(d,540,h+i*82,line,68,(255,248,225,round(255*a)),'timesbd')
    return Image.alpha_composite(frame.convert('RGBA'),overlay).convert('RGB')
def animation():
    import cv2
    cap=cv2.VideoCapture(str(run/'visual'/'visual.mp4'))
    assert int(cap.get(3))==W and int(cap.get(4))==H
    for i in range(198):
        ok,bgr=cap.read()
        if not ok:raise RuntimeError(i)
        frame=Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB))
        if i<51:frame=lower(frame,['Sau trận bom, trạm giao liên','chỉ nhận được một lá thư.'],i/15)
        elif i<99:frame=lower(frame,['Thư của Nam. Còn Bình','đã ba tháng chẳng có thư.'],(i-51)/15)
        elif i<135:frame=lower(frame,['“Bình này, mẹ tớ','có lời nhắn cậu.”'],(i-99)/15)
        yield frame
        yield frame
    cap.release()
def finish():
    encode(D/'story.mp4',animation())
    # Read the letter at the bottom of the push-in, before the reverse move.
    graph=('[1:v]split=2[b][c];[b]trim=end_frame=300,setpts=PTS-STARTPTS[a1];'
           '[c]trim=start_frame=300,setpts=PTS-STARTPTS[a2];'
           '[0:v][a1][2:v][a2][3:v]concat=n=5:v=1:a=0[out]')
    args=['ffmpeg','-y','-v','error']
    for item in ('title','story','letter','reply'):args+=['-i',str(D/(item+'.mp4'))]
    subprocess.run(args+['-filter_complex',graph,'-map','[out]','-an','-r','30','-c:v','libx264','-threads','6','-preset','fast','-crf','16','-pix_fmt','yuv420p','-metadata','title=Mẹ gửi cả hai','-movflags','+faststart',str(D/'Me-gui-ca-hai.mp4')],check=True)
if __name__=='__main__':
    if 'finish' not in sys.argv:cards()
    if 'cards' not in sys.argv:finish()
