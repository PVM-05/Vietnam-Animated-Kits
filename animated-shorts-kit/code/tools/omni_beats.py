"""Offline PVM host synthesis. Run with the OmniVoice project's Python."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import wave
import tempfile

os.environ.update(HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",HF_HUB_DISABLE_TELEMETRY="1")
os.environ.setdefault("OMP_NUM_THREADS","1")
from pvm_voice import sanitize_tts_text

def generate(plan_path, root, dest):
    plan=json.loads(plan_path.read_text(encoding="utf-8-sig"))
    folder=Path(os.getenv("PVM_VOICES_DIR",root/"voices"))
    ref=folder/"pvm_host.wav"
    transcript=(folder/"pvm_host.txt").read_text(encoding="utf-8-sig").strip()
    if not transcript or not ref.is_file():raise ValueError("Missing pvm_host.wav or reference transcript")
    profile=hashlib.sha256(ref.read_bytes()+transcript.encode()).hexdigest()
    cache=dest.parent/"omni"
    cache.mkdir(parents=True,exist_ok=True)
    model=None
    info=[]
    fps=plan["fps"]
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        tmp=Path(tmp)
        with wave.open(str(tmp/"host.wav"),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","not compressed"))
            for scene in plan["scenes"]:
                for b in scene["beats"]:
                    first=scene["start"]+b["first"]
                    count=round((first+b["frames"])*48000/fps)-round(first*48000/fps)
                    text=sanitize_tts_text(b.get("line",""))
                    if not text:
                        out.writeframes(bytes(count*2))
                        continue
                    seconds=count/48000
                    duration=min(seconds-.07,max(.65,len(text.split())*.226+.16))
                    key=hashlib.sha256(json.dumps([profile,text,duration,24,"v1"]).encode()).hexdigest()
                    raw=cache/(key+".wav")
                    if not raw.exists():
                        if model is None:
                            sys.path.insert(0,str(root))
                            import torch
                            import soundfile as sf
                            from omnivoice import OmniVoice, OmniVoiceGenerationConfig
                            device=os.getenv("PVM_OMNI_DEVICE") or ("hybrid" if torch.cuda.is_available() else "cpu")
                            hybrid=device=="hybrid"
                            if hybrid:device="cpu"
                            if device=="cpu":torch.set_num_threads(1)
                            print("Offline OmniVoice","hybrid" if hybrid else device,flush=True)
                            model=OmniVoice.from_pretrained("k2-fsa/OmniVoice",device_map=device,
                                dtype=torch.float16 if device.startswith("cuda") else torch.float32,load_asr=False)
                            model.eval()
                            if hybrid:model.audio_tokenizer.to("cuda:0")
                            print("Encoding PVM profile",flush=True)
                            prompt=model.create_voice_clone_prompt(ref_audio=str(ref),ref_text=transcript)
                            cfg=OmniVoiceGenerationConfig(num_step=24,guidance_scale=2.0,denoise=True)
                        print("Beat",first,flush=True)
                        torch.manual_seed(int(key[:8],16))
                        with torch.inference_mode():
                            samples=model.generate(text=text,language="vi",voice_clone_prompt=prompt,
                                                   duration=duration,generation_config=cfg)[0]
                        sf.write(tmp/"part.wav",samples,model.sampling_rate,subtype="PCM_16")
                        (tmp/"part.wav").replace(raw)
                    with wave.open(str(raw)) as a:
                        length=a.getnframes()/a.getframerate()
                    speed=max(1,length/(seconds-.03))
                    if speed>1.22 or length<.12:raise ValueError(f"Review speech length at frame {first}")
                    pcm=subprocess.check_output(["ffmpeg","-v","error","-i",str(raw),"-af",
                        f"atempo={speed:.7f},aresample=48000,apad,atrim=end_sample={count}",
                        "-ac","1","-f","s16le","-"])
                    if len(pcm)!=count*2 or max(abs(n) for n in memoryview(pcm).cast("h"))<160:
                        raise ValueError(f"Missing audio at frame {first}")
                    out.writeframes(pcm)
                    info.append(dict(frame=first,file=raw.name,seconds=length,speed=speed))
        if not info:raise ValueError("No narration lines")
        (tmp/"host.wav").replace(dest)
    (cache/"manifest.json").write_text(json.dumps(dict(profile=profile,beats=info),indent=2),encoding="utf8")

if __name__=="__main__":
    generate(*(Path(s).resolve() for s in sys.argv[1:]))
