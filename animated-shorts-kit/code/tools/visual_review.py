"""Compare two local cuts at the same fps, with a Blender camera plot."""
import argparse
import json
import subprocess
from pathlib import Path
from html import escape

def load(p):
    return json.loads(p.read_text(encoding="utf-8-sig"))

def build(run,old):
    plan=load(run/"plan.json")
    prior=load(old/"plan.json")
    if (plan["fps"],plan["frames"])!=(prior["fps"],prior["frames"]):
        raise ValueError("Choose versions with identical time bases and lengths")
    from pvm_engine.audio_engine import grade_filters
    vf=grade_filters(prior.get("audio",{}).get("grade"))
    source=old/"preview/draft.mp4"
    if (old/"visual/visual.mp4").is_file():
        source=old/"visual/visual.mp4"
        vf=[]
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(source),"-an",
        *(["-vf",",".join(vf)] if vf else []),"-crf","15","-pix_fmt","yuv420p",str(run/"before.mp4")],check=True)
    data=[]
    track=run/"visual"
    for scene in plan["scenes"]:
        points=load(track/scene["id"]/"camera.json")[:scene["frames"]]
        if len(points)!=scene["frames"]:raise ValueError("Missing camera data")
        prev=old/("visual" if (old/"visual/visual.mp4").is_file() else "preview")/scene["id"]/"camera.json"
        earlier=load(prev)[:scene["frames"]] if prev.is_file() else []
        if len(earlier)!=len(points) or not all("pos" in r for r in earlier):earlier=[]
        data.append(dict(previous=[r["pos"] for r in earlier],first=scene["start"],name=scene["id"],points=points,
                         beats=[dict(f=b["first"],focus=b["focus"],shot=b["shot"],whip=b["whip"]) for b in scene["beats"]]))
    title=escape(plan["title"])
    template="""<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>PVM · Đường máy</title><style>
*{box-sizing:border-box}body{max-width:1180px;margin:0 auto;background:#10141d;color:#faf6ea;font:16px/1.45 system-ui;padding:3vw}
h1{font-size:clamp(22px,3vw,38px);margin:.2em 0 .55em}small,b{color:#f7c668}strong,a{color:#80dfcf}
main{display:grid;grid-template-columns:1fr 1fr 1.18fr;gap:16px}section,aside{min-width:0}video{display:block;max-height:59vh;width:100%;border-radius:10px;background:#080a11;margin-top:8px}
aside{background:#1b2331;border-radius:14px;padding:20px}canvas{width:100%;background:#121927;border-radius:10px}p{color:#bbc5d2;font-size:14px}
input{width:100%;accent-color:#80dfcf;margin:20px 0}button{border:none;font:bold 15px system-ui;padding:10px 15px;border-radius:8px;color:#f9fafb;background:#344154;cursor:pointer;margin:0 6px 8px 0}button:hover{background:#46546f}#play{background:#80dfcf;color:#10141d}
@media(max-width:780px){main{grid-template-columns:1fr 1fr;gap:10px}aside{grid-column:1/3;display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:12px}aside p{margin:4px 0}small{font-size:11px}}
</style><small>PVM STUDIO &nbsp; / &nbsp; V15 &nbsp; / &nbsp; 3D</small><h1>__TITLE__</h1>
<main><section><small>A &nbsp; TRƯỚC</small><video muted playsinline preload="auto" src="before.mp4"></video></section>
<section><strong>B &nbsp; SAU</strong><video muted playsinline preload="auto" src="visual/visual.mp4"></video></section>
<aside><canvas width="640" height="560"></canvas><div><p>Đường máy nhìn từ trên xuống</p><strong>● Máy quay</strong> &nbsp; <b>● Điểm ngắm</b><p id="shot"></p><p id="speed"></p>
<a href="visual/report.json">Xem kiểm định</a></div></aside></main>
<input id="bar" aria-label="Khung hình" type="range" min="0" max="__LAST__" value="0" step="1"><br>
<button id="play">Phát cả hai</button><button id="prev">−1</button><button id="next">+1</button><button id="slow">1×</button><output></output><p id="jumps"></p>
<script>
const fps=__FPS__, scenes=__DATA__, [a,b]=document.querySelectorAll('video'), el=id=>document.getElementById(id), bar=el('bar'), ctx=document.querySelector('canvas').getContext('2d')
function show(f){
 bar.value=f;f=+bar.value
 let s=scenes.filter(x=>x.first<=f).at(-1),i=f-s.first,p=s.points[i],q=s.points[Math.max(0,i-1)],beat=s.beats.filter(x=>x.f<=i).at(-1)
 document.querySelector('output').textContent='Khung '+f+' / '+bar.max+' · '+(f/fps).toFixed(2)+' s'
 el('shot').textContent=s.name+' · '+beat.shot+' → '+beat.focus+(s.beats.some(x=>x.f>i&&x.f-x.whip<=i)?' · đang lia':'')
 el('speed').textContent='Cao '+p.pos[2].toFixed(2)+' m · '+(fps*Math.hypot(...q.pos.map((v,j)=>v-p.pos[j]))).toFixed(2)+' m/s'
 let cloud=s.points.flatMap(t=>[t.pos,t.target]).concat(s.previous), xs=cloud.map(t=>t[0]),ys=cloud.map(t=>t[1])
 let x=Math.min(...xs),y=Math.min(...ys),w=Math.max(...xs)-x,h=Math.max(...ys)-y,k=Math.min(550/(w||1),480/(h||1))
 let at=t=>[320+(t[0]-x-w/2)*k,280-(t[1]-y-h/2)*k]
 ctx.clearRect(0,0,640,560)
 function line(lst,c,width){ctx.beginPath();lst.forEach(t=>ctx.lineTo(...t));ctx.strokeStyle=c;ctx.lineWidth=width;ctx.stroke()}
 for(let j=0;j<640;j+=40){line([[j,0],[j,560]],'#263342',1);line([[0,j],[640,j]],'#263342',1)}
 if(s.previous.length){
   ctx.setLineDash([10,9]);line(s.previous.map(at),'#c79df9',5);ctx.setLineDash([])
   ctx.fillStyle='#c79df9';ctx.beginPath();ctx.arc(...at(s.previous[i]),10,0,Math.PI*2);ctx.fill()
   el('speed').textContent+=' · Đường tím là máy trước khi chỉnh'
 }
 line(s.points.map(t=>at(t.pos)),'#4d7380',6);line(s.points.slice(0,i+1).map(t=>at(t.pos)),'#80dfcf',7)
 line([at(p.pos),at(p.target)],'#f7c668',3)
 for(let [v,c] of [[p.pos,'#80dfcf'],[p.target,'#f7c668']]){ctx.fillStyle=c;ctx.beginPath();ctx.arc(...at(v),13,0,Math.PI*2);ctx.fill()}
}
function stop(){a.pause();b.pause();el('play').textContent='Phát cả hai'}
function jump(n){stop();show(n);a.currentTime=b.currentTime=(+bar.value+.05)/fps}
function tick(){if(b.paused)return;show(Math.floor(b.currentTime*fps));if(Math.abs(a.currentTime-b.currentTime)>.06)a.currentTime=b.currentTime;requestAnimationFrame(tick)}
el('play').onclick=async()=>{if(!b.paused)return stop();if(b.ended||bar.value===bar.max)jump(0);await Promise.all([a.play(),b.play()]);el('play').textContent='Dừng';tick()}
el('prev').onclick=()=>jump(+bar.value-1);el('next').onclick=()=>jump(+bar.value+1);bar.oninput=()=>jump(+bar.value)
el('slow').onclick=()=>{a.playbackRate=b.playbackRate=b.playbackRate===1?.25:1;el('slow').textContent=b.playbackRate+'×'}
for(let s of scenes)for(let beat of s.beats){let btn=document.createElement('button');btn.textContent=beat.shot+' · '+beat.focus;btn.onclick=()=>jump(s.first+beat.f);el('jumps').append(btn)}
b.onended=()=>{stop();show(+bar.max)};show(0)
</script></html>"""
    data_json=json.dumps(data).replace("<",r"\u003c")
    (run/"visual_review.html").write_text(template.replace("__LAST__",str(plan["frames"]-1))
      .replace("__FPS__",str(plan["fps"])).replace("__DATA__",data_json).replace("__TITLE__",title),encoding="utf8")

if __name__=="__main__":
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
    p=argparse.ArgumentParser()
    p.add_argument("run",type=Path)
    p.add_argument("old",type=Path)
    args=p.parse_args()
    build(args.run,args.old)

