"""Render only selected samples, one isolated Blender process per scene."""
import argparse,subprocess,shutil
from pathlib import Path
from PIL import Image
from v10_plan import STUDIES

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'out'/'v10'
RAW=OUT/'raw'
BLENDER=shutil.which('blender') or r'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'

def valid(path):
    try:
        with Image.open(path) as im:
            if im.size!=(1080,1920): return False
            im.verify()
        return True
    except Exception:
        return False

def run(keys,force=False):
    RAW.mkdir(parents=True,exist_ok=True)
    failures=[]
    for k in keys:
        frames=STUDIES[k]
        if k=='1b':
            for f in frames:
                src=OUT.parent/'v99'/'beats'/'beats'/f'f{f:04}.png'
                if not force and not valid(RAW/src.name) and valid(src): shutil.copyfile(src,RAW/src.name)
        pending=[f for f in frames if force or not valid(RAW/f'f{f:04}.png')]
        if not pending: continue
        print('START',k,pending,flush=True)
        with (OUT/f'{k}.log').open('w',encoding='utf8') as log:
            result=subprocess.run([BLENDER,'-b','--factory-startup','--python-exit-code','1',
                '--python',str(HERE/'v10_blender.py'),'--',k,*map(str,pending)],cwd=HERE,
                stdout=log,stderr=subprocess.STDOUT)
        ok=result.returncode==0 and all(valid(RAW/f'f{f:04}.png') for f in frames)
        if not ok: failures.append(k)
        print('DONE' if ok else 'FAILED',k,flush=True)
    if failures: raise RuntimeError(failures)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('keys',nargs='*')
    ap.add_argument('--force',action='store_true')
    opts=ap.parse_args()
    run(opts.keys or list(STUDIES),opts.force)
