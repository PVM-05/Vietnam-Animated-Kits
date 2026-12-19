"""Finish the 120-frame pier preview. Run with normal Python, after pier_walk.py -- full."""
from pathlib import Path
import sys
import subprocess
import json
code=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(code))
from pvm_engine import audio_engine as audio
out=code/'out'/'pier_walk'
steps=code.parent/'library'/'audio'/'audio'/'kenney-impact'
def ff(*args):
    subprocess.run(['ffmpeg','-y','-v','error',*args],check=True)
ff('-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t','4',out/'quiet.wav')
cfg={'ambience':'synth:surf','ambience_db':-21,'cues':[],'grade':'reference'}
for i in range(10):
    for offset in (0,5):
        frame=13*i+offset
        if frame>=120: continue
        sound=steps/f'footstep_wood_{(i*3+offset//5)%5:03}.ogg'
        assert sound.is_file()
        cfg['cues'].append({'frame':frame,'sfx':str(sound),'volume_db':-10-2*(offset>0)-i%2})
(out/'audio.json').write_text(json.dumps(cfg,indent=2),encoding='utf8')
master=audio.mix_audio_master(out/'quiet.wav',cfg,out/'steps.wav',fps=30)
ff('-i',master,'-af','volume=4dB,alimiter=limit=0.78:attack=3:release=45:level=false:latency=1,afade=t=out:st=3.85:d=0.15',out/'mix.wav')
if '--audio' in sys.argv: sys.exit()
frames=[out/f'p{i:03}.png' for i in range(120)]
assert all(f.is_file() and f.stat().st_size>1024 for f in frames)
# Selected test frames can be left on disk. Require a completed full render in order.
assert all(a.stat().st_mtime <= b.stat().st_mtime for a,b in zip(frames,frames[1:]))
ff('-framerate','30','-i',out/'p%03d.png','-frames:v','120','-c:v','libx264rgb','-crf','0','-preset','ultrafast',out/'draft.mkv')
video=audio.mux_final_mp4(out/'draft.mkv',out/'mix.wav',out/'Pier-Walk.mp4',grade=cfg['grade'])
assert abs(audio.probe_duration(video)-4)<.04
ff('-i',video,'-vf','select=not(mod(n\\,10)),scale=180:320,tile=4x3','-frames:v','1',out/'review.jpg')
print(video)
