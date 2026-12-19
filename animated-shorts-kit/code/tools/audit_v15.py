"""Read-only integration tests for the V15 entry point. Run from code/."""
import ast
import json
import subprocess
import sys
import unittest
from pathlib import Path

CODE=Path(__file__).resolve().parents[1]
KIT=CODE.parent
sys.path.insert(0,str(CODE))
from pvm_engine import __version__
from pvm_engine.antigravity import BY_NAME, DRESS, ROOT, GRADE
from pvm_engine.direction import compile_episode
from pvm_engine.staging import flight
from pvm_engine.flow_qa import verify_timeline
from pvm_engine.workflow import prepare

def recipe(name):
    return json.loads((CODE/'pvm_engine/examples'/('v15_'+name+'.json')).read_text(encoding='utf-8-sig'))

def functions(module):
    tree=ast.parse((ROOT/(module+'.py')).read_text(encoding='utf-8-sig'))
    return {n.name for n in tree.body if isinstance(n,ast.FunctionDef)}

class V15(unittest.TestCase):
    def test_catalog(self):
        doc=compile_episode(recipe('library'))
        self.assertEqual((doc['version'],doc['frames'],len(doc['scenes'])),(15,2000,17))
        self.assertFalse(verify_timeline(doc))
        grades=json.loads(GRADE.read_text())
        self.assertEqual(set(grades),set(BY_NAME))
        for s in doc['scenes']:
            key=s['antigravity']
            self.assertEqual(s['start'],s['in_frame'])
            self.assertTrue(grades[key][0]['profile'])
            if key=='1b':
                self.assertIn('build',functions('v99_study'))
                self.assertTrue({'compose','atmosphere'}<=functions('v99_beats'))
                self.assertIn('enhance',functions('v98_quality'))
                self.assertIn('from v98_quality import quality, enhance', (ROOT/'v99_beats.py').read_text())
            else:
                names=sorted(n for n in functions(f'act{key[0]}_v9_full') if n.startswith('build_act'+key[0]))
                self.assertTrue(names[ord(key[1])-97 if len(key)>1 else 0])

    def test_grade(self):
        import numpy as np
        sys.path.insert(0,str(ROOT))
        from v10_grade import grade,profile_at
        table=json.loads(GRADE.read_text())
        for key,p in BY_NAME.items():
            for f in range(p.start,p.end+1):
                profile=profile_at(table[key],f)
                self.assertTrue(all(np.isfinite(v) for v in profile.values()))
            image=np.full((48,27,3),127,dtype=np.uint8)
            self.assertEqual(grade(image,profile).shape,image.shape)

    def test_assets(self):
        for module,fn in DRESS.values():
            self.assertIn(fn,functions(module))
        self.assertIn('animate_cannon_shot',functions('v8_smart_director'))

    def test_mixed(self):
        d=recipe('contact')
        d['scenes'].extend(recipe('take')['scenes'])
        p=compile_episode(d)
        self.assertFalse(verify_timeline(p))
        self.assertEqual(p['frames'],62)
        self.assertEqual(p['scenes'][1]['checks'],[0,1])

    def test_bad_takes(self):
        for extra in [dict(in_frame=499),dict(antigravity='unknown'),dict(beats=[]),dict(out_frame=534)]:
            d=recipe('take')
            d['scenes'][0].update(extra)
            with self.assertRaises(ValueError):compile_episode(d)

    def test_contact(self):
        b=compile_episode(recipe('contact'))['scenes'][0]['beats'][0]
        self.assertEqual([h['frame'] for h in b['contacts']],[15,30])
        self.assertEqual(b['actions']['ban']['delay'],17)
        self.assertEqual(b['camera_profile'],'5b')
        self.assertEqual(b['accent'],15)
        self.assertEqual(b['zoom'][0],b['zoom'][-1])
        self.assertGreater(b['zoom'][15],1.05)
        self.assertEqual(b['fx'][0]['contact'][2],0)

    def test_floor(self):
        for fps in (12,24,30,60):
            path,hits=flight([0,0,1.27],.16,dict(velocity=[1,0,0]),fps*3,fps)
            self.assertGreaterEqual(min(z for x,y,z in path),.16)
            self.assertEqual(path[-1][2],.16)
            self.assertAlmostEqual(hits[0]['at'][0],.4757,places=3)
            self.assertLess(hits[1]['speed'],hits[0]['speed'])

    def test_conflicts(self):
        for extra in [dict(arc=1),dict(bounce=-1),dict(floor=2),dict(to=[0,0,0])]:
            d=recipe('contact')
            d['scenes'][0]['beats'][0]['move']['bong'].update(extra)
            with self.assertRaises(ValueError):compile_episode(d)

    def test_silent(self):
        import tempfile
        d=recipe('contact')
        d['audio']={'bgm_track':'missing-file-for-test.mp3'}
        with tempfile.TemporaryDirectory() as root:
            source=Path(root)/'input.json'
            source.write_text(json.dumps(d))
            run,p=prepare('silent',source,root,with_audio=False)
            self.assertTrue((run/'direction.json').exists())
            with self.assertRaisesRegex(ValueError,'Missing music'):prepare('silent',None,root)

    def test_glance_timing(self):
        import math
        src=json.loads((CODE/"pvm_engine/examples/walk151.json").read_text(encoding="utf-8-sig"))
        def arc(seconds):
            src["scenes"][0]["beats"][0]["seconds"]=seconds
            lens=compile_episode(src)["scenes"][0]["beats"][0]["lens"]
            def angle(prefix):
                x,y,_=[a-b for a,b in zip(lens[prefix+"pos"],lens[prefix+"target"])]
                return math.atan2(x,-y)
            return abs(math.degrees(angle("drift_")-angle("")))
        self.assertAlmostEqual(arc(3.2),25.92,places=3)
        self.assertAlmostEqual(arc(6),32,places=3)
        self.assertAlmostEqual(arc(1),12,places=3)
        src["scenes"][0]["beats"][0]["camera"]={"azimuth":-6,"push":.04}
        self.assertAlmostEqual(arc(3.2),0,places=3)

    def background_recipe(self):
        return json.loads((CODE/"pvm_engine/examples/railway153.json").read_text(encoding="utf-8-sig"))

    def test_environment_timing(self):
        d=self.background_recipe()
        s=compile_episode(d)["scenes"][0]
        b=s["beats"][0]
        cues=b["environment"]
        self.assertEqual([cues[k] for k in ("warning","passing","glance","clear")],[8,52,55,85])
        self.assertTrue({8,52,55,85}<=set(s["checks"]))
        self.assertEqual(round(b["actions"]["linh"]["glance"]["at"]*(b["frames"]-1)),55)
        self.assertNotIn("timing",d["scenes"][0]["backdrop"])

    def test_environment_second_beat(self):
        from copy import deepcopy
        d=self.background_recipe()
        d["fps"]=24
        s=d["scenes"][0]
        s["beats"].append(deepcopy(s["beats"][0]))
        s["backdrop"]["beat"]=1
        p=compile_episode(d)["scenes"][0]
        self.assertNotIn("environment",p["beats"][0])
        second=p["beats"][1]
        self.assertEqual(second["environment"]["passing"],second["first"]+round(.55*(second["frames"]-1)))

    def test_environment_invalid(self):
        for extra in [{"beat":7},{"speed":0},{"actor":"another"},{"kind":"missing"},{"at":1}]:
            d=self.background_recipe()
            d["scenes"][0]["backdrop"].update(extra)
            with self.assertRaises(ValueError):compile_episode(d)

    def test_environment_manual_glance(self):
        d=self.background_recipe()
        a=d["scenes"][0]["beats"][0]["actions"]["linh"]
        a["glance"]={"at":.45,"degrees":-20}
        b=compile_episode(d)["scenes"][0]["beats"][0]
        self.assertEqual(b["environment"]["glance"],43)
        self.assertEqual(b["actions"]["linh"]["glance"],a["glance"])

    def test_village(self):
        d=self.background_recipe()
        d["scenes"][0]["backdrop"]={"kind":"village"}
        p=compile_episode(d)["scenes"][0]
        self.assertEqual(p["beats"][0]["environment"]["kind"],"village")
        self.assertNotIn("glance",p["beats"][0]["actions"]["linh"])

    def market(self):
        return json.loads((CODE/"pvm_engine/examples/market154.json").read_text(encoding='utf-8-sig'))

    def test_house_variation(self):
        from pvm_engine.village import lots
        row=list(lots(41))
        self.assertEqual(row,list(lots(41)))
        self.assertNotEqual(row,list(lots(42)))
        self.assertGreaterEqual(len({item[0] for item in row}),6)
        for a,b in zip(row,row[1:]):
            self.assertNotEqual(a[0],b[0])
            self.assertGreater(b[1]-a[1],a[-1]+b[-1])

    def test_market(self):
        scene=compile_episode(self.market())["scenes"][0]
        b=scene["beats"][0]
        self.assertEqual(set(b["environment"]["residents"]),{"mai","ba"})
        self.assertEqual(b["focus"],"linh")
        self.assertEqual(b["actions"]["mai"]["look"],"mai")
        self.assertTrue({13,28,42}<=set(scene["checks"]))

    def test_bad_chore(self):
        for cfg in [dict(background=False),dict(chore="unknown"),dict(start_at=-1)]:
            d=self.market()
            d["scenes"][0]["cast"]["ba"].update(cfg)
            with self.assertRaises(ValueError):compile_episode(d)

    def test_work_motion(self):
        from pvm_engine.village import broom,sorting
        for i in range(30):
            fruit,hand=sorting(.42+.98*i/30)
            self.assertEqual(fruit,hand)
        self.assertLess(sorting(1.41)[0][0],0)
        self.assertGreater(sorting(1.95)[1][0],0)
        self.assertAlmostEqual(broom(.4)[2],0)
        self.assertGreater(broom(1.1)[2],.05)

    def toss(self):
        return json.loads((CODE/"pvm_engine/examples/market155.json").read_text(encoding="utf-8-sig"))

    def test_release_and_catch(self):
        from pvm_engine.social import fruit_world,world,throw_hand,catch_hand
        for rate in [24,30,60]:
            doc=self.toss()
            doc['fps']=rate
            s=compile_episode(doc)['scenes'][0]
            source,receiver=[s['cast'][k] for k in s['pass_fruit']]
            d=source['exchange']
            r,h=d['release'],d['catch']
            self.assertEqual(list(fruit_world(source,r)),world(source,throw_hand(1.29)))
            self.assertEqual(list(fruit_world(source,h)),world(receiver,catch_hand(0)))
            apex=fruit_world(source,(r+h)/2)
            self.assertAlmostEqual(apex[2],(d['from_point'][2]+d['to_point'][2])/2+9.81*(h-r)**2/8)
            self.assertIn(round(h*rate),s['checks'])

    def test_reject_bad_exchange(self):
        for pair in [['mai','ba'],['mai'],['ba','unknown']]:
            d=self.toss()
            d['scenes'][0]['pass_fruit']=pair
            with self.assertRaises(ValueError):compile_episode(d)

    def test_trench_exchange(self):
        doc=json.loads((CODE/"pvm_engine/examples/tree155.json").read_text(encoding="utf-8-sig"))
        self.assertEqual(compile_episode(doc)['frames'],80)
        doc["scenes"][0].update(antigravity='3',in_frame=540,out_frame=560)
        with self.assertRaises(ValueError):compile_episode(doc)

    def test_richer_grades(self):
        from pvm_engine.audio_engine import grade_filters
        self.assertIn('saturation=.925',grade_filters("sunlit")[0])
        self.assertIn('saturation=1.14',grade_filters("archive_rich")[0])

    def test_sources(self):
        self.assertEqual(__version__,'15.0.0')
        subprocess.run([sys.executable,'-X','utf8',str(CODE/'tools/sync_skill.py'),'--check'],check=True)
        for path in [KIT/'SKILL.md',KIT/'references/01_WORKFLOW.md',*(KIT.parent/'.agents/rules').glob('pvm-*.md')]:
            self.assertNotRegex(path.read_text(encoding='utf-8-sig'),r'V13\.1|V14\.3|gTTS')
        for name in 'characters CONTEXT depth grade lighting motion outlines textures'.split():
            self.assertTrue((KIT/'reference/mromidev-repo/references/reports'/(name+'.md')).is_file())
            self.assertFalse((KIT/'reference/kit-reports'/(name+'.md')).exists())

if __name__=='__main__':
    from pvm_engine import test_workflow
    suite=unittest.defaultTestLoader.loadTestsFromModule(test_workflow)
    suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(V15))
    sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())

