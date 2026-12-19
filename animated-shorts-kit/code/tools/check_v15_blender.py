"""Load the legacy dependencies and bind real call signatures without building scenes."""
import sys, inspect, importlib
from pathlib import Path

CODE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(CODE))
from pvm_engine.antigravity import ROOT, BY_NAME, DRESS
sys.path.insert(0,str(ROOT))
import v10_blender as adapter

def check(module,attr,*args,**kw):
    fn=getattr(module,attr)
    inspect.signature(fn).bind(*args,**kw)
    print('AVAILABLE',module.__name__,attr)

for key in BY_NAME:
    if key=='1b':
        import v99_beats as special
        check(special.study,'build',hold_reaction=True)
        for name in ['enhance','atmosphere','compose']:check(special,name,None)
    else:
        module=importlib.import_module('act'+key[0]+'_v9_full')
        names=sorted(n for n in vars(module) if n.startswith('build_act'+key[0]))
        check(module,names[ord(key[1])-97 if len(key)>1 else 0],w=1080,h=1920,samples=32,motion_blur=True)

for module,fn in DRESS.values():
    check(importlib.import_module(module),fn,name='test',loc=(0,0,0))
print('V15_BLENDER_READY',len(BY_NAME),'takes',len(DRESS),'assets')

