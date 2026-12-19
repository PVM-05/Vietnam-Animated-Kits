"""Local comparison of image motion and tone. No reference pixels are exported."""
import argparse
import html
import json
from pathlib import Path
import cv2
import numpy as np


def measure(path, start, count):
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS)
    if not cap.isOpened() or fps < 12 or start < 0:
        raise ValueError(f"Unreadable input, invalid start or fps below 12: {path}")
    cap.set(cv2.CAP_PROP_POS_FRAMES, round(start*fps))
    prev = None
    read = -1
    values = []
    for n in range(count):
        while read < round(n*fps/12):
            ok, frame = cap.read()
            if not ok:
                raise ValueError(f"Insufficient frames in {path} at sample {n}")
            read += 1
        if abs(frame.shape[1]/frame.shape[0]-9/16) > .025:
            raise ValueError("Use vertical 9:16 inputs")
        frame = cv2.resize(frame,(180,320),interpolation=cv2.INTER_AREA)
        # Exclude caption band and lower third.
        frame = frame[:205]
        gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        sat = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)[:,:,1]
        if prev is not None:
            flow = cv2.calcOpticalFlowFarneback(prev,gray,None,.5,3,15,3,5,1.2,0)
            motion = np.linalg.norm(flow,axis=2)
            values.append([np.median(motion),np.percentile(motion,90),
                           gray.mean(),sat.mean(),100*np.mean(cv2.Canny(gray,70,140)>0)])
        prev = gray
    cap.release()
    data = np.array(values)
    return dict(file=path.name,start=start,mean=data.mean(axis=0).round(3).tolist(),
                series=data.round(3).tolist())


def main():
    p=argparse.ArgumentParser()
    p.add_argument("run",type=Path)
    p.add_argument("reference",type=Path)
    p.add_argument("--start",type=float,default=0)
    p.add_argument("--seconds",type=float,default=3.5)
    p.add_argument("--offset",type=float,default=0)
    args=p.parse_args()
    run=args.run
    count=int(args.seconds*12)
    if count<3:
        p.error("Use at least 0.25 seconds")
    clip=measure(run/"preview/preview.mp4",args.offset,count)
    ref=measure(args.reference,args.start,count)
    names=["Dịch chuyển trung vị · px","Dịch chuyển P90 · px","Độ sáng · 0–255","Bão hòa · 0–255","Tỷ lệ biên · %"]
    report=dict(metrics=names,rate=12,samples=count,preview=clip,reference=ref)
    (run/"comparison.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf8")
    plan=json.loads((run/"plan.json").read_text(encoding="utf8"))
    meta=json.loads((run/"preview/media.json").read_text(encoding="utf8"))
    esc=html.escape
    body=f"""<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(plan['title'])} · PVM</title>
<style>body{{max-width:1040px;margin:auto;padding:3vw;background:#10151d;color:#edf4f7;font:16px/1.5 system-ui}}h1,h2{{line-height:1.15}}small,a,b{{color:#ffcc65}}article{{display:grid;grid-template-columns:minmax(220px,32%) 1fr;gap:4%}}video,img{{width:100%;border-radius:12px}}button{{cursor:pointer;display:block;width:100%;padding:15px;background:#202d40;color:white;border:none;border-radius:9px;margin:10px 0;text-align:left;font:inherit}}button:hover{{background:#334563}}table{{border-collapse:collapse;width:100%}}td,th{{padding:9px 4px;border-bottom:1px solid #34435b;text-align:left}}strong{{color:#6be3d0}}svg{{max-width:100%}}@media(max-width:680px){{article{{display:block}}video{{max-height:55vh}}}}</style>
<small>PVM &nbsp; / &nbsp; {esc(run.name)}</small><h1>{esc(plan['title'])}</h1>
<article><video id="movie" controls playsinline src="preview/preview.mp4"></video><section>
<h2>Nhịp kể</h2><p>{meta['frames']} hình · {plan['fps']} fps · {esc(str(meta['lufs']))} LUFS · {'Thiếu lời' if meta['voice_missing'] else 'Có lời dẫn'}</p>"""
    for scene in plan["scenes"]:
        for b in scene["beats"]:
            t=(scene["start"]+b["first"])/plan["fps"]
            body+=f"""<button onclick="document.getElementById('movie').currentTime={t}"><b>{t:.2f}s</b> · {esc(scene['world'])} / {esc(b['shot'])}<br>{esc(b['line'])}</button>"""
    body+=f"""<a href="proof/report.json">Kiểm tra cảnh</a> &nbsp; <a href="preview/media.json">Kiểm tra tệp</a>
<p>Nhấn từng nhịp để tua. Kiểm tra hướng mắt, điểm chạm, độ lệch hàm và độ rõ của chữ khi máy chuyển.</p></section></article>
<h2>Chuyển động và màu</h2><p><strong>Preview từ {args.offset:g}s</strong> và <b>{esc(ref['file'])} từ {args.start:g}s</b> · {count/12:g}s mỗi đoạn</p>
<table><tr><th>Trung bình</th><th>Preview</th><th>Mẫu</th><th>Diễn biến</th></tr>"""
    for i,name in enumerate(names):
        top=max(.01,max(row[i] for src in [clip,ref] for row in src['series']))
        body+=f'<tr><td>{name}</td><td>{clip["mean"][i]}</td><td>{ref["mean"][i]}</td><td><svg width="215" height="46" viewBox="0 0 215 46">'
        for src,color in [(ref,"#ffcc65"),(clip,"#6be3d0")]:
            points=" ".join(f"{j*212/(count-2):.1f},{44-42*r[i]/top:.1f}" for j,r in enumerate(src['series']))
            body+=f'<polyline fill="none" stroke="{color}" stroke-width="2" points="{points}"/>'
        body+='</svg></td></tr>'
    body+='''</table><p>Đo 12 lần/giây trên 205 hàng trên cùng sau khi thu về 180 × 320. Chuyển động gồm máy, vật thể và hòa cảnh. Tỷ lệ biên phụ thuộc cả chi tiết nền. Đây là dữ liệu để chọn đoạn cần xem kỹ, không quy đổi thành phần trăm giống mẫu.</p>
<h2>Khung duyệt</h2><img src="proof/review.jpg" alt="Các khung mẫu"><p><a href="comparison.json">Dữ liệu từng bước</a></p></html>'''
    if not (run/"proof/review.jpg").exists():
        body=body.replace("proof/review.jpg","preview/review.jpg").replace("proof/report.json","preview/report.json")
    (run/"review.html").write_text(body,encoding="utf8")
    print(clip["mean"],ref["mean"])


if __name__=="__main__":
    main()
