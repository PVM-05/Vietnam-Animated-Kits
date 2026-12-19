"""Small offline integration fixture. No project assets or final exports are overwritten."""
from pathlib import Path
import subprocess
import sys
import json
import wave
import tempfile

code=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(code))
from pvm_engine import audio_engine as audio, reference_sound as sound

out=code/'out'/'reference_cast'
out.mkdir(parents=True,exist_ok=True)
def ff(*args):
    subprocess.run(['ffmpeg','-y','-v','error',*args],check=True)

with tempfile.TemporaryDirectory() as td:
    tmp=Path(td)
    for key in sound.DURATIONS:
        with wave.open(str(sound.synth(key,tmp/'synth'))) as wav:
            assert wav.getframerate()==48000 and any(wav.readframes(2048))
    ff('-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t','4',tmp/'silence.wav')
    ff('-f','lavfi','-i','testsrc2=s=360x640:r=30','-t','4',tmp/'src.mp4')
    cfg={'ambience':'synth:rain','ambience_db':-23,'cues':[
        {'frame':f,'sfx':'synth:'+key,'volume_db':-12} for f,key in
        [(3,'thunder'),(31,'whoosh'),(46,'pour'),(65,'splash'),(95,'step'),(105,'step')]]}
    master=audio.mix_audio_master(tmp/'silence.wav',cfg,out/'foley.wav')
    (tmp/'timeline.json').write_text(json.dumps({'caps':[dict(text='Cơn mưa',start=.1,end=2)]}),encoding='utf8')
    ass=audio.generate_ricks_hardswap_ass(tmp/'timeline.json',tmp/'captions.ass')
    for mode in ('reference',None):
        result=audio.mux_final_mp4(tmp/'src.mp4',master,tmp/'test.mp4',ass,grade=mode)
        assert abs(audio.probe_duration(result)-4)<.04
        ff('-i',result,'-map','0:v','-map','0:a','-f','null','-')
    print('PASS',len(sound.DURATIONS),'effects, 4s mix, captions, grade on/off')
