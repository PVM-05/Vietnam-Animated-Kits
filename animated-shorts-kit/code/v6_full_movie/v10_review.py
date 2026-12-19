"""Create a local review page. Original study frames are linked in place, never bundled."""
from pathlib import Path
import json, csv, subprocess, sys
import numpy as np
import cv2 as cv
from v10_grade import ROOT,GRADE,MOV,groups,profile_at,encode
from v10_plan import SCENES,STUDIES,lens_factor
from v10_measure import REF,ensure_reference

COPY={
'1a':('Gốc cây','Từ cú mở đầu đến lúc máy lùi xa. Quan sát vân vỏ và khoảng trống quanh nhân vật.'),
'1b':('Hai người lính','Giữ biểu cảm trong bốn khung, rồi chuyển điểm nhìn từ nhân vật sang cây.'),
'2a':('Hình nộm','Đọc sự thay đổi nét mặt dưới ánh sáng ngược.'),
'2b':('Trời chuyển tối','Đối chiếu ánh trăng trên nền ướt và độ rõ của người ở tiền cảnh.'),
'3':('Đêm thay cây','Quan sát nhịp bàn tay và vệt sáng ấm trên nền xanh.'),
'4a':('Bình minh','Giữ rõ ba gương mặt trong vùng bóng râm.'),
'4b':('Hình phản chiếu','Đối chiếu chiều sâu giữa mặt phản chiếu và khung cảnh xa.'),
'4c':('Dưới mặt đất','Từ lớp đất đến bàn họp. Quan sát đường máy khi tiến gần sa bàn.'),
'5a':('Báo hiệu','Kiểm tra khoảng trống phía trên đầu khi nhân vật nghiêng người.'),
'5b':('Cú đập bàn','So thời điểm bàn tay chạm mặt bàn và phản ứng của người đứng cạnh.'),
'5c':('Trên cánh đồng','Theo dõi độ rõ của nhân vật so với dải đất và bầu trời.'),
'5d':('Cận mắt','Giữ ánh phản chiếu trong vùng sáng và đường nét quanh mắt.'),
'5e':('Khoảnh khắc chậm','Đối chiếu độ nhòe chuyển động và tương phản trên nền hoàng hôn.'),
'5f':('Vỏ cây','So hai thời điểm thay đổi hình dạng của thân cây.'),
'6a':('Lớp vỏ tách ra','Theo dõi khoảng cách giữa các lớp khi lộ phần bên trong.'),
'6b':('Bên trong','Tách sắc mặt ấm khỏi vùng bóng lạnh của không gian hẹp.'),
'6c':('Cú máy kết','Đối chiếu chuyển động quay với biểu cảm ở nhịp cuối.'),
}

def create():
    ensure_reference([f for frames in STUDIES.values() for f in frames])
    thumbs=ROOT/'thumbs'
    thumbs.mkdir(exist_ok=True)
    shots=[]
    plots=[]
    stats=[]
    timeline=[]
    reel=[]
    for s in SCENES:
        blocks=groups(STUDIES[s.name])
        for f in STUDIES[s.name]:
            if not (REF/f'f_{f:04}.jpg').is_file():raise FileNotFoundError(f)
            if not (GRADE/f'f{f:04}.png').is_file():raise FileNotFoundError(f)
        for block in blocks:
            reel.extend(block*5 if len(block)==1 else block)
            if len(block)>1 and not (MOV/f'{s.name}_{block[0]:04d}.mp4').exists():
                raise FileNotFoundError(block)
        name,note=COPY[s.name]
        shots.append(dict(id=s.name,blocks=blocks,name=name,note=note))
        frame=min(STUDIES[s.name],key=lambda f:abs(f-s.hero))
        bgr=cv.imread(str(GRADE/f'f{frame:04}.png'))
        thumb=cv.resize(bgr,(216,384),interpolation=cv.INTER_AREA)
        cv.imwrite(str(thumbs/f'{s.name}.jpg'),thumb)
        plots.append(thumb)
        records=json.loads((ROOT/f'{s.name}.json').read_text())
        assert [r['frames'] for r in records]==blocks
        for f in range(s.start,s.end+1):
            timeline.append(dict(frame=f,scene=s.name,sampled=int(f in STUDIES[s.name]),
                                lens_factor=lens_factor(s,f),exposure_offset=s.exposure,
                                shift_y_offset=s.aim_y,**profile_at(records,f)))
        for group in records:
            stats.append([s.name,group['frames'][0],group['frames'][-1],
                          *[round(group[step][0]*255,1) for step in ['target','before','after']]])
    html=Path(__file__).with_name('v10_review.html').read_text('utf-8-sig')
    html=html.replace('file:///E:/remotion-tmp/study_tree/all_frames',REF.as_uri())
    (ROOT/'index.html').write_text(html.replace('__SHOTS__',json.dumps(shots,ensure_ascii=False)),encoding='utf8')
    with (ROOT/'luma.csv').open('w',newline='') as fd:
        writer=csv.writer(fd)
        writer.writerow(['scene','first','last','reference','raw','graded'])
        writer.writerows(stats)
    print('Luma MAE across groups:',[round(float(np.mean([abs(row[i]-row[3]) for row in stats])),2) for i in [4,5]])
    # One representative still per act. Intermediate and full timelines are not interpolated.
    board=np.vstack([np.hstack([plots[i] for i in row]) for row in [[1,2,4],[7,9,14]]])
    cv.imwrite(str(ROOT/'overview.jpg'),board,[cv.IMWRITE_JPEG_QUALITY,93])
    print('All studies',len(shots),sum(len(s) for s in STUDIES.values()))
    assert [r['frame'] for r in timeline]==list(range(2000))
    with (ROOT/'timeline.csv').open('w',newline='') as fd:
        writer=csv.DictWriter(fd,fieldnames=list(timeline[0]))
        writer.writeheader()
        writer.writerows(timeline)
    if '--reel' in sys.argv:
        encode('review',reel,ROOT/'review-17-scenes.mp4',repeat=4)

if __name__=='__main__':
    create()
