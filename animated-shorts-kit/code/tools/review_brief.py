"""Read the current PVM revision without dumping full frame logs into context."""
import argparse
from collections import defaultdict
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pvm_engine.workflow import prepare
from pvm_engine.schema import load_json, PROJECTS_DIR


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('slug')
    cli.add_argument('--projects-root',type=Path,default=PROJECTS_DIR)
    cli.add_argument('--stage',choices=['proof','visual','preview','final'])
    args=cli.parse_args()
    run,plan=prepare(args.slug,projects_root=args.projects_root,materialize=False,with_audio=False)
    stage=args.stage or next((s for s in ('final','visual','preview','proof') if (run/s).is_dir()),'proof')
    folder=run/stage
    print(folder)
    report=load_json(folder/'report.json',{})
    quality=load_json(folder/'quality.json',{})
    media=load_json(folder/'media.json',{})
    state='NOT_RUN' if not report else 'PASS' if report.get('ok') else 'FAIL'
    print(f"{plan['frames']} frames | QA {state} | media {media.get('status','-')}")
    issues=defaultdict(list)
    for scene in plan['scenes']:
        key=scene['id']
        rec=load_json(folder/key/'gates.json',{})
        for gate,status in rec.get('status',{}).items():
            if status=='FAIL':issues[(key,gate)].extend(rec['gates'][gate][:1] or ['FAIL'])
        for cue in load_json(folder/key/'accessories.json',[]):
            if 'skip' in cue:issues[(key,'hat')].append(cue['skip'])
    for item in quality.get('findings',[]):
        issues[(item.get('scene','-'),item.get('kind','review'))].append(str(item.get('worst',item.get('first','?'))))
    for (scene,kind),items in list(issues.items())[:10]:
        print(f"{scene} {kind} ({len(items)}) "+', '.join(map(str,items[:5]))[:150])
    if len(issues)>10:print(f'+{len(issues)-10} groups, see quality.json and gates.json')
    if not report:print('No completed report for this revision. Check blender.log.')
    return int(state!='PASS' or media.get('status')=='FAIL')


if __name__=='__main__':
    raise SystemExit(main())
