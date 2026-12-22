"""V18 regression checks, independent of GPU context."""
import unittest,math,sys,json
from pathlib import Path
CODE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(CODE))
from pvm_engine.performance import travel,foot_path,camera_metrics
from pvm_engine.direction import compile_episode
from pvm_engine.flow_qa import verify_timeline
from pvm_engine.exhibit import camera
from pvm_engine.schema import load_json
def doc(name):return load_json(CODE/'pvm_engine/examples'/(name+'.json'))

class V18(unittest.TestCase):
    def test_lock(self):
        for sign,start in [(-1,.5),(1,1.)]:
            samples=[]
            for j in range(11):
                phase=start+.049*j
                (x,y,z),twist=foot_path(phase,sign,.21,.15,.15,.87,3)
                a,b,yaw=travel(.15,.87,.84*3,phase/3)
                samples.append((a+x*math.cos(yaw)-y*math.sin(yaw),b+x*math.sin(yaw)+y*math.cos(yaw),z,yaw+twist))
            self.assertLess(max(math.dist(samples[0],p) for p in samples),1e-6)
    def test_heel(self):
        self.assertAlmostEqual(foot_path(.25,-1,.2,.125,0,0,2)[0][2],.14)
    def test_turn(self):
        d=doc('portrait18')
        d['scenes'][0]['beats'][0]['actions']['linh']['turn_deg']=175
        with self.assertRaises(ValueError):compile_episode(d)
    def test_bank(self):
        samples=[dict(pos=[0,i,0],target=[0,i+1,0],roll=8 if i>=3 else 0) for i in range(8)]
        info=camera_metrics(samples,30)
        self.assertAlmostEqual(max(info['degrees']),8)
        self.assertFalse(max(info['jerk']))
        self.assertEqual(info['review'][0]['frame'],3)
    def test_swap(self):
        d=doc('portrait18')
        a=compile_episode(d)
        b=compile_episode(dict(d,cast_swap={'linh':'doctor'}))
        self.assertEqual(b['scenes'][0]['cast']['linh']['role'],'doctor')
        self.assertEqual(a['frames'],b['frames'])
        self.assertEqual(a['scenes'][0]['beats'][0]['actions'],b['scenes'][0]['beats'][0]['actions'])
        with self.assertRaises(ValueError):compile_episode(dict(d,cast_swap={'none':'boss'}))
    def test_clock(self):
        plan=compile_episode(doc('doc_chuoi18'))
        old=load_json(CODE.parent/'projects/to_vinh_dien_510681/timeline.json')
        self.assertEqual(list(old['shot_starts'].values()),[s['start'] for s in plan['scenes']])
        self.assertEqual(old['total_frames'],plan['frames'])
        self.assertFalse(verify_timeline(plan))
        for s in plan['scenes']:
            for f,*values in s['path']:
                p=camera(s,f)
                self.assertLess(math.dist(p['pos']+p['target']+[p['fov']],values),1e-10)
    def test_short(self):
        d=doc('dien18')
        plan=compile_episode(d)
        self.assertFalse(verify_timeline(plan))
        self.assertEqual((plan['fps'],plan['frames'],plan['resolution']),(30,1770,[1080,1920]))
        self.assertEqual([s['start'] for s in plan['scenes']],[0,142,330,527,661,813,1035,1278,1466,1597])
        self.assertEqual(d['foley']['snap'],[813])
        self.assertEqual(d['foley']['hit'][-1],1136)
        self.assertEqual(d['foley']['chime'][0],1363)
        self.assertEqual(len(d['scenes']),10)
        for s in d['scenes']:
            self.assertEqual(s['cards'][0][0],s['start'])
            self.assertEqual(s['cards'][-1][1],s['start']+s['frames'])
        for line in ['Thà hy sinh, quyết bảo vệ pháo!','Pháo có việc gì không?','ĐÊM 1/2/1954 · DỐC CHUỐI','11/1953']:
            self.assertIn(line,str(d).replace('|',' '))

    def test_copy(self):
        d=doc('doc_chuoi18')
        words=json.dumps(d,ensure_ascii=False)
        for token in ('510681','Thà hy sinh,|quyết bảo vệ pháo!','Pháo có việc gì không?','11/1953','ĐÊM 1/2/1954 · DỐC CHUỐI','394','367','351','827'):
            self.assertIn(token,words)
        for bad in ('31/1','tiểu đội trưởng','105 ly','Hãy để tôi','dùng thân mình bẻ lái'):self.assertNotIn(bad,words)
        d['scenes'][0]['cards'][0][0]=1
        with self.assertRaises(ValueError):compile_episode(d)
if __name__=='__main__':unittest.main(verbosity=2)
