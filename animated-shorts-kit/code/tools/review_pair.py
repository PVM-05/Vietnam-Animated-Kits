"""Create a standalone local A/B review page from two measured runs."""
import argparse
import html
import json
import os
from pathlib import Path
from urllib.parse import quote


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def build(runs, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    cards=[]
    metrics=[]
    for i, run in enumerate(runs):
        def link(s):
            path=run/s
            if not path.is_file():
                raise FileNotFoundError(path)
            return quote(Path(os.path.relpath(path,out.parent)).as_posix(),safe="/.")
        report=load(run/"comparison.json")
        meta=load(run/"preview/media.json")
        plan=load(run/"plan.json")
        if not load(run/"preview/report.json")["ok"] or meta["status"]!="PASS":
            raise ValueError("Preview checks failed")
        clock=(meta["frames"],plan["fps"])
        key=(report["reference"],report["preview"]["start"],report["samples"],clock,report["metrics"])
        if i and key!=baseline:
            raise ValueError("Use matching clocks and reference windows")
        baseline=key
        metrics.append(report["preview"]["mean"])
        lights=" → ".join(s["light"] for s in plan["scenes"])
        cards.append(f"""<section><h2>{'AB'[i]} · {html.escape(plan['title'])}</h2>
        <video preload="auto" playsinline {'muted' if not i else ''} src="{link('preview/preview.mp4')}"></video>
        <p>{html.escape(lights)}<br>{html.escape(str(meta['lufs']))} LUFS · <a href="{link('review.html')}">Phân tích riêng</a></p></section>""")
    rows=""
    for j,name in enumerate(report["metrics"]):
        a,b=metrics[0][j],metrics[1][j]
        ref=report["reference"]["mean"][j]
        rows+=f"<tr><td>{html.escape(name)}</td><td>{a:.2f}</td><td>{b:.2f}</td><td>{ref:.2f}</td></tr>"
    out.write_text(f"""<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>PVM · So hai phiên bản</title>
<style>body{{margin:15px auto;background:#131923;color:#e7efff;max-width:840px;padding:0 3%;font:16px/1.45 system-ui}}h1,h2{{margin:10px 0}}h2{{font-size:17px}}a,small{{color:#ffcb67}}main{{display:grid;grid-template-columns:1fr 1fr;gap:14px;text-align:center}}video{{width:100%;max-height:49vh;border-radius:14px;background:#090c12}}button{{background:#73e5c6;border:0;padding:9px 14px;font:bold 15px system-ui;border-radius:8px;cursor:pointer;margin:3px}}input,table{{width:100%}}input{{accent-color:#73e5c6}}td,th{{text-align:left;border-bottom:1px solid #374452;padding:7px}}p{{font-size:14px;color:#b7c9df}}@media(max-width:600px){{body{{font-size:13px}}h2,p{{font-size:12px}}}}</style>
<small>PVM WORKFLOW V14</small><h1>So hai phiên bản</h1><main>{''.join(cards)}</main>
<input aria-label="Tua theo khung" id="seek" type="range" min="0" max="{clock[0]-1}" value="0" step="1">
<button id="toggle">Phát cả hai</button><button id="back">−1 hình</button><button id="next">+1 hình</button><button id="sound">Tiếng B</button> <output id="frame"></output>
<h2>So với cùng đoạn mẫu</h2><p>{html.escape(report['reference']['file'])} · từ {report['reference']['start']}s · {report['samples']/report['rate']:g}s</p>
<table><tr><th>Chỉ số</th><th>A</th><th>B</th><th>Mẫu</th></tr>{rows}</table>
<p>Đo ở 12 mẫu/giây trên phần trên của ảnh. Chuyển động gồm cả máy, nhân vật và chuyển cảnh. Màu sắc phụ thuộc bối cảnh. Bảng này dùng để tìm điểm cần kiểm tra bằng mắt.</p>""" + """
<script>
const [a,b]=document.querySelectorAll('video'), get=id=>document.getElementById(id);
const fps="""+str(clock[1])+""", bar=get('seek');
function display(n){bar.value=n;get('frame').textContent='Khung '+bar.value+' / '+bar.max}
function stop(){a.pause();b.pause();get('toggle').textContent='Phát cả hai'}
function seek(n){stop();display(n);a.currentTime=b.currentTime=(Number(bar.value)+.05)/fps}
function tick(){if(a.paused)return;display(Math.floor(a.currentTime*fps));if(Math.abs(a.currentTime-b.currentTime)>.065)b.currentTime=a.currentTime;requestAnimationFrame(tick)}
get('toggle').onclick=async()=>{if(!a.paused)return stop();if(a.ended||+bar.value===+bar.max)seek(0);
try{await Promise.all([a.play(),b.play()]);get('toggle').textContent='Dừng';tick()}catch(e){stop();get('frame').textContent=e.message}};
bar.oninput=()=>seek(+bar.value);get('back').onclick=()=>seek(+bar.value-1);get('next').onclick=()=>seek(+bar.value+1);
get('sound').onclick=()=>{a.muted=!a.muted;b.muted=!a.muted;get('sound').textContent=a.muted?'Tiếng B':'Tiếng A'};
a.onended=()=>{stop();display(+bar.max)};display(0);
</script></html>""",encoding="utf8")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("runs",type=Path,nargs=2)
    parser.add_argument("out",type=Path)
    args=parser.parse_args()
    build(args.runs,args.out)
