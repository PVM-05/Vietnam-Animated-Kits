"""Mix the original pier vignette. Requires the three Vietnamese narration clips in out/crab_ride."""
from pathlib import Path
import sys, subprocess, json
code=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(code))
from pvm_engine import audio_engine as audio
d=code/'out'/'crab_ride'
def ff(*args):
    subprocess.run(['ffmpeg','-y','-v','error',*args],cwd=d,check=True)
ff('-i','n0.mp3','-i','n1.mp3','-i','n2.mp3','-filter_complex',
   '[0:a]atempo=0.93,apad=whole_dur=6[a];[1:a]adelay=2410:all=1[b];[2:a]adelay=4070:all=1[c];[a][b][c]amix=inputs=3:normalize=0:duration=first,aresample=48000','narration.wav')
caps=[(.18,'Con [[cua]]'),(.57,'này'),(.82,'không hề'),(1.16,'muốn'),(1.44,'[[kẹp chân]]'),
      (1.91,'ông ấy.'),(2.43,''),(2.65,'Nó'),(2.95,'chỉ'),(3.18,'muốn…'),(3.76,''),
      (4.28,'[[Đi nhờ]]'),(4.82,'một đoạn!'),(5.59,'')]
timeline={'caps':[dict(start=t,end=caps[i+1][0],text=s) for i,(t,s) in enumerate(caps[:-1]) if s]}
(d/'timeline.json').write_text(json.dumps(timeline,ensure_ascii=False),encoding='utf8')
ass=audio.generate_ricks_hardswap_ass(d/'timeline.json',d/'captions.ass',fontsize=100)
# Move the punchline below the chin for the tight reaction shot.
text=ass.read_text(encoding='utf8')
text=text.replace('0:00:04.28,0:00:04.82,Ricks,,0,0,0,,','0:00:04.28,0:00:04.82,Ricks,,0,0,338,,')
ass.write_text(text,encoding='utf8')
cues=[]
def cue(frame,name,db):
    cues.append(dict(frame=frame,sfx=name,volume_db=db))
for f in [3,9,14,20,26,31,53,61,70,95,100]:
    cue(f,'synth:clack',-26 if f<90 else -19)
for i,f in enumerate([13,18,26,31,39,44,52,57,65,70,79,151,157,165,170]):
    cue(f,f'kenney-impact/footstep_wood_{i%5:03}.ogg',-18 if f<31 else -12)
for f in [25,74,143]:
    cue(f,'synth:swish',-19)
cue(107,'synth:boing',-14)
cue(111,'synth:whoosh',-17)
cue(128,'synth:thud',-8)
cue(134,'synth:ding',-21)
cfg=dict(ambience='synth:surf',ambience_db=-27,cues=cues,grade='reference')
(d/'audio.json').write_text(json.dumps(cfg,indent=2),encoding='utf8')
audio.mix_audio_master(d/'narration.wav',cfg,d/'master.wav',fps=30)
ff('-i','master.wav','-af','afade=t=out:st=5.75:d=0.25','mix.wav')
if '--audio' in sys.argv:sys.exit()
assert all((d/f'p{i:03}.png').is_file() for i in range(180))
ff('-framerate','30','-i','p%03d.png','-frames:v','180','-c:v','libx264rgb','-crf','0','-preset','ultrafast','draft.mkv')
audio.mux_final_mp4(d/'draft.mkv',d/'mix.wav',d/'Cua-di-nho.mp4',ass,grade='reference')
ff('-i','Cua-di-nho.mp4','-vf','fps=3,scale=156:278,tile=6x3','-frames:v','1','review.jpg')
