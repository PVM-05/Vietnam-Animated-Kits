"""V25 production defaults on the V18 project workflow. Runs are isolated by input revision, with no writes into legacy output."""
from pathlib import Path
import hashlib, json, math, os, shutil, subprocess, sys, re
from .schema import (ENGINE_DIR, PROJECTS_DIR, load_json, save_json,
                     validate_cameras_schema, three_to_blender_vec)
from .direction import compile_episode, ident, need
from .flow_qa import edit_graph, verify_timeline
from . import audio_engine as audio
from .gates_check import compose_contact_sheet

def ff(*args):
    subprocess.run(['ffmpeg','-nostdin','-y','-v','error',*map(str,args)],check=True)

def blender():
    root=Path(os.getenv('ProgramFiles','C:/Program Files'))/'Blender Foundation'
    candidates=[os.getenv("PVM_BLENDER"),shutil.which("blender"),*sorted(root.glob('Blender 5.3*/blender.exe'))]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():return str(candidate)
    raise ValueError('Set PVM_BLENDER to Blender 5.3 executable')

def digest(doc):
    h=hashlib.sha256(json.dumps(doc,sort_keys=True,ensure_ascii=False).encode())
    for file in sorted(ENGINE_DIR.glob('*.py')):
        h.update(file.read_bytes())
    from .antigravity import ROOT,GRADE
    deps=[ROOT/'v10_plan.py']
    if any('antigravity' in s or s.get('dressing') for s in doc['scenes']):
        deps=sorted(ROOT.glob('*.py'))+[GRADE]
    for file in deps:h.update(file.read_bytes())
    return h.hexdigest()[:16]

def check_sound(plan):
    from .reference_sound import DURATIONS
    cfg=plan.get("audio",{})
    music=cfg.get("bgm_track")
    if music:
        need(Path(music).is_file() or (audio.BGM_LIBRARY_DIR/music).is_file(),f"Missing music {music}")
    keys=[cfg["ambience"]] if cfg.get("ambience") else []
    for cue in cfg.get("cues",[])+plan["cues"]:
        keys.append(cue["sfx"])
        frame=cue["t"]*plan["fps"] if "t" in cue else cue.get("frame",0)
        need(0<=frame<plan["frames"],"Cue outside episode")
    for key in set(keys):
        ok=key[6:] in DURATIONS if key.startswith("synth:") else audio.resolve_sfx_path(key)
        need(ok,f"Missing sound {key}")

def prepare(slug,source=None,projects_root=PROJECTS_DIR,materialize=True,with_audio=True):
    base=Path(projects_root)/ident(slug)
    recipe=base/'episode.json'
    if source:
        raw=load_json(source)
        need(raw is not None,'Recipe not found')
        if raw.get('renderer')!='tabletop' and (not recipe.exists() or load_json(recipe).get('studio_profile')=='v25'):
            raw.setdefault('studio_profile','v25')
        candidate=compile_episode(raw)
        if with_audio:check_sound(candidate)
        need(not verify_timeline(candidate), '; '.join(verify_timeline(candidate)))
        need(not base.exists() or recipe.exists(),'Use a new slug to avoid a legacy project')
        if recipe.exists():
            need(raw==load_json(recipe),f'Edit {recipe} or use a new slug')
        elif materialize:save_json(recipe,raw)
    need(recipe.is_file(),'Provide --source path/to/episode.json on first run')
    plan=compile_episode(load_json(recipe))
    if with_audio:check_sound(plan)
    errors=verify_timeline(plan)
    need(not errors, '; '.join(errors))
    overrides=load_json(base/'camera_override.json',{})
    if overrides:
        errors=validate_cameras_schema(overrides)
        need(not errors,str(errors))
        need(overrides['shots'].keys()<={s['id'] for s in plan['scenes']},'Unknown override ID')
        for scene in plan['scenes']:
            if scene['id'] in overrides['shots']:
                need('antigravity' not in scene,'Archive camera is locked')
                scene['override']=overrides['shots'][scene['id']]['keys']
                if overrides.get('coord_space')=='three_y_up':
                    for k in scene['override']:
                        for field in ('pos','target'):k[field]=three_to_blender_vec(k[field])
    rev=digest(plan)
    run=base/'runs'/rev
    if not materialize:
        return run,plan
    run.mkdir(parents=True,exist_ok=True)
    save_json(run/'plan.json',plan)
    from .studio import rundown
    save_json(run/'events.json',rundown(plan))
    save_json(run/'direction.json',[dict(scene=s["id"],frame=s["start"]+b["first"],line=b["line"],
        decision=b.get("direction"),backdrop=b.get("environment"),profile=b.get("camera_profile"),contacts=b.get("contacts",[]),actions=b["actions"],camera=b["lens"],effects=b.get("fx",[]),
        sounds=[c for c in plan["cues"] if s["start"]+b["first"]<=c["frame"]<=s["start"]+b["last"]])
        for s in plan["scenes"] for b in s["beats"]])
    save_json(run/'timeline.json',dict(caps=plan['caps'],fps=plan['fps'],frames=plan['frames']))
    cfg=dict(plan.get('audio',{}))
    cfg.setdefault('grade','reference')
    cfg['cues']=cfg.get('cues',[])+plan['cues']
    save_json(run/'audio.json',cfg)
    save_json(run/'shots.json',{'shots':[dict(id=s['id'],f_start=s['start'],f_end=s['start']+s['frames']-1,
               transition_out=s['transition'],transition_frames=s['pad'],check_frames=s['checks']) for s in plan['scenes']]})
    joins=plan['scenes'][:-1]
    save_json(run/'editorial.json',dict(
        timeline="PASS", total_joins=len(joins), dissolves=sum(s['transition']=='dissolve' for s in joins),
        ratio_status=("INSUFFICIENT_SAMPLE" if len(joins)<5 else "CUT_BUDGET_LIMIT" if len(joins)>10*plan["max_cuts"] else "PASS"),
        caption_timing="planned beat timing; compare with recorded narration",
        total_frames=plan['frames']))
    audio.generate_ricks_hardswap_ass(run/'timeline.json',run/'captions.ass')
    save_json(base/'current.json',dict(revision=rev,path='runs/'+rev))
    return run,plan

def report(run,plan,mode):
    reports=[]
    tiles=[]
    for s in plan['scenes']:
        d=run/mode/s['id']
        rec=load_json(d/'gates.json')
        need(rec is not None and rec.get('status'),f"Missing current scene checks: {s['id']}")
        need(rec.get('camera_frames') == s['frames'] + s['pad'], f"Incomplete camera scan: {s['id']}")
        reports.append(rec)
        for f in s['checks']:
            file=d/f'{f:06}.png'
            need(file.is_file(),f"Missing frame {file}")
            tiles.append((file,f"{s['id']}  /  {f+s['start']:04d}"))
    result=dict(revision=run.name,mode=mode,ok=all(r['ok'] for r in reports),
                editorial=load_json(run/'editorial.json'),scenes=reports)
    from .quality import ledger
    ledger(run/mode,plan,result)
    compose_contact_sheet(tiles,run/mode/'review.jpg',cols=min(5,len(tiles)),tile_w=216,tile_h=round(216*plan['resolution'][1]/plan['resolution'][0]))
    return result

def render(run,plan,mode):
    dest=run/mode
    dest.mkdir(exist_ok=True)
    log=dest/'blender.log'
    with log.open('w',encoding='utf8') as stream:
        # Isolate builder globals, frame handlers and material caches across archive takes.
        jobs=[run/'plan.json']
        if len(plan['scenes'])>1 and any('antigravity' in s or s.get('dressing') for s in plan['scenes']):
            jobs=[]
            for scene in plan['scenes']:
                jobs.append(run/('job_'+scene['id']+'.json'))
                save_json(jobs[-1],dict(plan,scenes=[scene]))
        for job in jobs:
            proc=subprocess.run([blender(),'-b','--factory-startup','--python-exit-code','1','-P',
                      str(ENGINE_DIR/'flow_blender.py'),'--',str(job),mode],stdout=stream,stderr=subprocess.STDOUT)
            need(proc.returncode==0,f"Blender failed. See {log}")
    from .antigravity import grade_take
    for scene in plan['scenes']:
        if 'antigravity' in scene:grade_take(scene,dest/scene['id'],mode)
    res=report(run,plan,mode)
    for s in res['scenes']:
        print(s['label'],s['passed'],'/',s['total'])
        for name,state in s['status'].items():
            if state != 'PASS': print(name,state,s['gates'][name][:8])
    print(dest/'review.jpg')
    need(res['ok'],'Scene QA failed. Inspect report.json and revise episode.json.')

def omni_voice(run,root=None):
    root=Path(root or os.environ.get("PVM_OMNIVOICE_DIR",r"E:\Ommivoice")).resolve()
    python=root/".venv"/"Scripts"/"python.exe"
    need(python.is_file(),f"OmniVoice Python missing at {python}")
    dest=run/"voice.wav"
    subprocess.run([str(python),"-B","-X","utf8",str(ENGINE_DIR.parent/"tools"/"omni_beats.py"),
                    str((run/"plan.json").resolve()),str(root),str(dest.resolve())],check=True)
    return dest

def narration(run,plan,voice=None,tts=False):
    dest=run/'voice.wav'
    duration=plan['frames']/plan['fps']
    if voice:
        need(abs(audio.probe_duration(voice)-duration)<=.1,'Narration duration differs from plan by >100 ms')
        ff('-i',voice,'-af',f'apad,atrim=end={duration}','-ar',48000,dest)
    elif tts:
        parts=[]
        for scene in plan['scenes']:
            for b in scene['beats']:
                path=run/f"word_{scene['start']+b['first']:06}"
                length=b['frames']/plan['fps']
                if b['line']:
                    src=path.with_suffix('.mp3')
                    if not src.exists() or src.stat().st_size==0:
                        temp=src.with_suffix('.tmp.mp3')
                        subprocess.run([sys.executable,'-m','edge_tts','--voice',plan.get('voice','vi-VN-NamMinhNeural'),
                           '--text',re.sub(r'\[\[|\]\]','',b['line']),'--write-media',str(temp)],check=True)
                        temp.replace(src)
                    dry=path.with_suffix('.dry.wav')
                    ff('-i',src,'-af','silenceremove=start_periods=1:start_threshold=-48dB,areverse,silenceremove=start_periods=1:start_threshold=-48dB,areverse',dry)
                    rate=audio.probe_duration(dry)/(length-.045)
                    need(0<rate<=1.25,f"Voice too fast at {path.name}, lengthen beat")
                    ff('-i',dry,'-af',f'atempo={max(.90,rate)},apad,atrim=end={length}', '-ar',48000,'-ac',1,path.with_suffix('.wav'))
                else:
                    ff('-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',length,path.with_suffix('.wav'))
                parts.append("file '"+path.name+".wav'")
        (run/'voice.txt').write_text('\n'.join(parts),encoding='utf8')
        ff('-f','concat','-i',run/'voice.txt',dest)
    return dest

def integrated_loudness(movie):
    measured=subprocess.run(
        ['ffmpeg','-hide_banner','-i',str(movie),'-af','ebur128=peak=true','-f','null','-'],
        capture_output=True,text=True,errors='replace',check=True).stderr
    values=re.findall(r'I:\s+([-0-9.inf]+) LUFS',measured)
    need(bool(values),'FFmpeg did not report integrated loudness')
    return float(values[-1])


def fit_captions(plan, levels):
    """Adjust the cue group as a whole, preserving order and integer frames."""
    from copy import deepcopy
    caps=deepcopy(plan["caps"])
    fps=plan["fps"]
    for scene in plan["scenes"]:
        for beat in scene["beats"]:
            first=scene["start"]+beat["first"]
            end=first+beat["frames"]
            group=[c for c in caps if first<=round(c["start"]*fps)<end]
            if not group:continue
            threshold=max(160,max(levels[first:end],default=0)*.05)
            active=[i for i in range(first,min(end,len(levels))) if levels[i]>=threshold]
            if not active:continue
            a=max(first,active[0]-1)
            z=min(end,active[-1]+2)
            if z-a<len(group)*max(2,round(.12*fps)):continue
            edge=a
            for j,c in enumerate(group):
                u=(round(c["end"]*fps)-first)/(end-first)
                c["start"]=edge/fps
                edge=max(edge+1,min(z-len(group)+j+1,a+round((z-a)*u)))
                c["end"]=edge/fps
            group[-1]["end"]=min(end,z+round(.12*fps))/fps
    return caps

def align_voice(run,plan,voice):
    from array import array
    samples=array("h",subprocess.check_output(["ffmpeg","-v","error","-i",str(voice),
        "-ac","1","-ar",str(plan["fps"]*400),"-f","s16le","-"]))
    levels=[max(map(abs,samples[i:i+400])) for i in range(0,len(samples),400)]
    caps=fit_captions(plan,levels)
    save_json(run/"spoken.json",dict(caps=caps,fps=plan["fps"],frames=plan["frames"],
                                    timing="speech envelope per beat, estimated within beat"))
    audio.generate_ricks_hardswap_ass(run/"spoken.json",run/"spoken.ass")

def motion_review(movie,plan):
    from .screen_review import inspect
    from .quality import ledger
    folder=movie.parent
    data=inspect(movie,plan,folder)
    from .performance import face_light
    face_light(movie,plan,folder)
    report=load_json(folder/'report.json')
    findings=ledger(folder,plan,report,data)
    print(len(findings),'items for visual review:',folder/'quality.json')
    return data['review']

def assemble(run,plan,mode,voice):
    fps=plan['fps']
    d=run/mode
    clips=[]
    for s in plan['scenes']:
        folder=d/s['id']
        clip=folder/'shot.mp4'
        ff('-framerate',fps,'-i',folder/'%06d.png','-frames:v',s['frames']+s['pad'],
          '-pix_fmt','yuv420p','-c:v','libx264','-crf',16,clip)
        clips.append(dict(path=clip,transition_out=s['transition'],transition_frames=s['pad']))
    draft=d/'draft.mp4'
    graph,label=edit_graph(plan['scenes'],fps)
    ff(*[value for c in clips for value in ('-i',c['path'])],
       '-filter_complex_threads',1,'-filter_complex',graph,'-map',label,
       '-frames:v',plan['frames'],'-r',fps,'-c:v','libx264','-crf',16,draft)
    if mode=="visual":
        movie=d/"visual.mp4"
        grade=plan.get("audio",{}).get("grade")
        filters=audio.grade_filters(grade)
        if filters:
            ff("-i",draft,"-vf",",".join(filters),"-an","-pix_fmt","yuv420p","-c:v","libx264","-crf",15,"-movflags","+faststart",movie)
        else:
            shutil.copyfile(draft,movie)
        stream=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-of","json",str(movie)]))["streams"]
        need(len(stream)==1 and stream[0]["codec_type"]=="video" and int(stream[0]["nb_read_frames"])==plan["frames"],"Visual preview mismatch")
        save_json(d/"media.json",dict(status="PASS",frames=plan["frames"],grade=grade,audio=False,review=motion_review(movie,plan)))
        print(movie)
        return
    finish_audio(run,plan,mode,voice,draft)

def finish_audio(run,plan,mode,voice,draft):
    fps=plan["fps"]
    d=run/mode
    d.mkdir(parents=True,exist_ok=True)
    duration=plan['frames']/fps
    missing=not voice.is_file()
    if missing:
        need(mode!='final','Provide narration before final')
        voice=d/'silence.wav'
        ff('-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',duration,voice)
    cfg=load_json(run/'audio.json')
    if not missing:align_voice(run,plan,voice)
    subtitles=run/('captions.ass' if missing else 'spoken.ass')
    mix=audio.mix_audio_master(voice,cfg,d/'mix.wav',duration,fps)
    movie=audio.mux_final_mp4(draft,mix,d/'candidate.mp4',subtitles,cfg.get('grade'))
    lufs=integrated_loudness(movie)
    # Short dialogue / strong transients can move the integrated reading after AAC.
    # Verify the actual delivered stream, not the target of the mix filter.
    if not missing and math.isfinite(lufs) and -60<lufs and abs(lufs+14)>.5:
        gain=max(-8,min(8,-14-lufs))
        corrected=d/'mix_verified.wav'
        ff('-i',mix,'-af',f'volume={gain:.4f}dB,alimiter=limit=0.84:level=0:latency=1',
           '-ar',48000,'-c:a','pcm_s16le',corrected)
        movie=audio.mux_final_mp4(draft,corrected,movie,subtitles,cfg.get('grade'))
        lufs=integrated_loudness(movie)
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(movie)]))
    video=next(x for x in probe['streams'] if x['codec_type']=='video')
    sound=next(x for x in probe['streams'] if x['codec_type']=='audio')
    need(int(video['nb_read_frames'])==plan['frames'] and abs(float(sound['duration'])-duration)<.06,'A/V timeline drift detected')
    need(mode!='final' or [video['width'],video['height']]==plan['resolution'],'Resolution mismatch')
    need(mode!='final' or abs(lufs+14)<=1,f'Check mix loudness before delivery: {lufs:.1f} LUFS')
    result=d/(mode+'.mp4')
    movie.replace(result)
    save_json(d/'media.json',dict(status='PASS', frames=plan['frames'],seconds=duration,
              voice_missing=missing,lufs=str(lufs),width=video['width'],height=video['height']))
    print(result)

def command(args):
    mode=args.stage
    run,plan=prepare(args.slug,args.source,args.projects_root,materialize=mode!='status',with_audio=mode not in ('plan','proof','visual','status'))
    print('V25' if plan.get('studio_profile')=='v25' else 'V18',run,plan['frames'],'frames',flush=True)
    for warning in plan['warnings']:print('WARN',warning)
    if mode=='plan':return
    if any('antigravity' in s for s in plan['scenes']):
        need(mode in ('proof','visual','status'),'Archive scenes are visual studies only')
    if mode=='status':
        for key in ('proof','visual','preview','dub','final'):
            gates=load_json(run/key/'report.json',{})
            media=load_json(run/key/'media.json',{})
            if media.get('status')=='PASS' and not (run/key/(key+'.mp4')).is_file():
                media={'status':'MISSING_OUTPUT'}
            if gates.get('quality'):print(key,'review:',gates['quality'])
            print(key,'gates:',('PASS' if gates['ok'] else 'FAIL') if 'ok' in gates else 'NOT_RUN',
                  'media:',media or 'NOT_RUN')
        return
    if plan.get('renderer')=='tabletop':
        from .exhibit import render_set
        need(not (args.voice or args.tts or args.omnivoice),'Silent exhibit')
        return render_set(run,plan,mode)
    if mode in ('visual','preview') and plan.get('studio_profile')=='v25':
        proof=load_json(run/'proof'/'report.json',{})
        if not proof.get('ok') or proof.get('revision')!=run.name or not all(
                (run/'proof'/s['id']/f'{f:06}.png').is_file() for s in plan['scenes'] for f in s['checks']):
            render(run,plan,'proof')
        for s in plan['scenes']:
            if 'antigravity' in s or (mode=='visual' and plan.get('native_visual')):continue
            folder=run/mode/s['id']
            folder.mkdir(parents=True,exist_ok=True)
            for f in s['checks']:
                image=folder/f'{f:06}.png'
                if not image.exists():shutil.copy2(run/'proof'/s['id']/image.name,image)
    if mode=="visual":
        need(not (args.voice or args.tts or args.omnivoice),"Visual stage has no narration")
        render(run,plan,mode)
        assemble(run,plan,mode,None)
        return
    if mode=='final':
        need(args.approved==run.name,'Review proof/review.jpg, then use --approved REVISION')
        need(report(run,plan,'proof')['ok'],'Proof failed')
        need(not (run/'final'/'final.mp4').exists(),'Final already exists for this revision')
    if mode=="dub":
        need(args.reuse and re.fullmatch("[0-9a-f]{16}",args.reuse),"Use --reuse with a preview revision")
        source=run.parent/args.reuse
        need(load_json(source/"plan.json")==plan,"Cannot reuse a preview from a different plan")
        draft=source/"preview"/"draft.mp4"
        need(draft.is_file() and load_json(source/"preview"/"report.json",{}).get("ok"),"Missing checked preview")
    if mode=='proof':
        render(run,plan,mode)
        return
    voice=omni_voice(run) if args.omnivoice else narration(run,plan,args.voice,args.tts)
    if mode=="dub":
        need(voice.is_file(),"Provide narration for dubbing")
        finish_audio(run,plan,mode,voice,draft)
        save_json(run/"dub"/"source.json",dict(revision=args.reuse))
        return
    if mode=='voice':
        need(voice.is_file(),'Use --voice, --omnivoice or --tts')
        print(voice)
        return
    if mode=='final':need(voice.is_file(),'Missing narration')
    render(run,plan,mode)
    try:
        assemble(run,plan,mode,voice)
    except (ValueError, OSError, KeyError, IndexError, subprocess.CalledProcessError) as exc:
        save_json(run/mode/'media.json',dict(status='FAIL',reason=str(exc)))
        raise

def register(sub):
    parser=sub.add_parser('flow',help='Multi-scene production (default profile v25)')
    parser.add_argument('slug')
    parser.add_argument('--source',type=Path)
    parser.add_argument('--projects-root',type=Path,default=PROJECTS_DIR,
                        help='Separate project/output root (use a scratch folder for tests).')
    parser.add_argument('--stage',choices=['plan','voice','dub','visual','proof','preview','final','status'],default='plan')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--voice',type=Path)
    group.add_argument('--tts',action='store_true')
    group.add_argument('--omnivoice',action='store_true',help='Use the offline pvm_host profile')
    parser.add_argument('--reuse',help='Source preview revision for --stage dub')
    parser.add_argument('--approved')
    parser.set_defaults(fn=command)
