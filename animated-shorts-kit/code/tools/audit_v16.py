"""Compile all recipes without writing projects or launching Blender."""
import copy
import json
import sys
import unittest
from pathlib import Path

CODE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(CODE))
from pvm_engine.direction import compile_episode
from pvm_engine.flow_qa import verify_timeline
from pvm_engine.studio import rundown

EXAMPLES=CODE/'pvm_engine/examples'

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

class Studio(unittest.TestCase):
    def setUp(self):
        self.doc=read(EXAMPLES/'studio16.json')

    def test_library(self):
        original=copy.deepcopy(self.doc)
        scenes=compile_episode(self.doc)['scenes']
        self.assertEqual(original,self.doc)
        self.assertEqual([s['cast']['b']['role'] for s in scenes],['traveler','boss','doctor'])
        self.assertEqual(len({id(s['props']['ball']['at']) for s in scenes}),3)

    def test_recipes(self):
        for path in sorted(EXAMPLES.glob('*.json')):
            with self.subTest(example=path.name):
                plan=compile_episode(read(path))
                self.assertFalse(verify_timeline(plan))
                events=rundown(plan)
                self.assertTrue(all(0<=e['frame']<plan['frames'] for e in events))
                self.assertEqual(events,sorted(events,key=lambda e:e['frame']))

    def test_timing(self):
        for fps in (24,30,60):
            self.doc['fps']=fps
            plan=compile_episode(self.doc)
            events=rundown(plan)
            self.assertEqual(sum(e['kind']=='catch' for e in events),4)
            for s in plan['scenes']:
                for b in s['beats']:
                    if 'event' not in b:continue
                    e=b['event']
                    path=b['move']['ball']['samples']
                    self.assertEqual(len(path),b['frames'])
                    self.assertFalse(b['follow'])
                    self.assertEqual(set(b['group_lens']),{'a','b','ball'})
                    for f in range(e['release']+1,e['catch']):
                        self.assertAlmostEqual((path[f+1][2]+path[f-1][2]-2*path[f][2])*fps**2,-9.81)
                    for edge in ('release','catch'):
                        self.assertIn(b['first']+e[edge],s['checks'])
            held=plan['scenes'][2]['beats'][1]
            self.assertEqual(held['actions']['b']['hold'],'ball')
            self.assertEqual(held['direction']['actor'],'b')
            self.assertFalse(held['direction']['review'])

    def test_reject(self):
        for invalid in [dict(flight=2),dict(release=.95),{'from':'b','to':'b'},dict(prop='missing')]:
            doc=copy.deepcopy(self.doc)
            doc['scenes'][0]['beats'][0]['transfer'].update(invalid)
            with self.assertRaises(ValueError):compile_episode(doc)
        self.doc['scenes'][1]['beats'][1]['transfer'].update({'from':'a','to':'b'})
        with self.assertRaisesRegex(ValueError,'current holder'):compile_episode(self.doc)

    def test_invalid_templates(self):
        doc=copy.deepcopy(self.doc)
        doc['scenes'][0]['cast']['a']['use']='unknown'
        with self.assertRaisesRegex(ValueError,'Unknown cast template'):compile_episode(doc)
        self.doc['library']['sets']['forest']['beats']=[]
        with self.assertRaisesRegex(ValueError,'Invalid set defaults'):compile_episode(self.doc)

    def test_release_on_explicit_move(self):
        beat=self.doc['scenes'][2]['beats'][1]
        beat.update(move={'ball':{'to':[0,0,.12],'arc':3}})
        plan=compile_episode(self.doc)
        last=plan['scenes'][2]['beats'][-1]
        self.assertNotIn('hold',last['actions']['b'])
        self.assertGreater(last['lens']['target'][2],1.5)

    def test_explicit_subject_after_catch(self):
        self.doc['scenes'][2]['beats'][1]['subject']='a'
        last=compile_episode(self.doc)['scenes'][2]['beats'][-1]
        self.assertEqual(last['direction']['actor'],'a')
        self.assertEqual(last['actions']['b']['hold'],'ball')

    def test_conflicting_prop(self):
        self.doc['scenes'][0]['beats'][0]['move']={'ball':{'to':[1,1,1]}}
        with self.assertRaisesRegex(ValueError,'conflicts'):compile_episode(self.doc)

    def test_color(self):
        self.doc['color']='typo'
        with self.assertRaises(ValueError):compile_episode(self.doc)

    def test_camera(self):
        self.doc['scenes'][0]['beats'][0]['camera']={'target':[0,0,1]}
        self.assertNotIn('group_lens',compile_episode(self.doc)['scenes'][0]['beats'][0])

if __name__=='__main__':
    unittest.main(verbosity=2)
