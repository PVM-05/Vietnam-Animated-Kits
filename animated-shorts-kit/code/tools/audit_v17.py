"""Regression fixtures for Blender-independent contact, motion and gate logic."""
import sys, json, unittest, tempfile
from pathlib import Path
import numpy as np
import cv2 as cv
CODE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(CODE))
from pvm_engine.contact_scan import gap,plant_result,Scan
from pvm_engine.screen_review import background,audit,inspect
from pvm_engine.direction import compile_episode
from pvm_engine.quality import ROWS,ledger
from pvm_engine.schema import load_json,save_json

class Inspection(unittest.TestCase):
    def setUp(self):
        self.src=load_json(CODE/'pvm_engine/examples/inspection17.json')
        self.plan=compile_episode(self.src)
        self.n=self.plan['frames']
        self.still=dict(dx=0,dy=0,zoom=0,roll=0)
        self.rng=np.random.default_rng(224)
        self.pic=self.rng.integers(0,256,(320,180),np.uint8)

    def test_blank(self):
        flat=np.zeros_like(self.pic)
        self.assertIsNone(background(flat,flat))
        flags=audit(self.plan,[0]*self.n,[None]*self.n)['review']
        self.assertEqual({x['kind'] for x in flags},{'still','quiet_hook','camera_uncertain'})

    def test_pan(self):
        new=cv.warpAffine(self.pic,np.float32([[1,0,3],[0,1,-2]]),(180,320))
        v=background(self.pic,new)
        self.assertAlmostEqual(v['dx'],3/180,places=3)
        self.assertAlmostEqual(v['dy'],-2/320,places=3)

    def test_foreground_only(self):
        new=self.pic.copy()
        new[112:202,63:118]=0
        v=background(self.pic,new)
        self.assertAlmostEqual(v['dx'],0,places=4)
        self.assertAlmostEqual(v['zoom'],0,places=4)

    def test_shake(self):
        flow=[self.still]*self.n
        flow[5]=dict(self.still,dx=.03)
        flow[6]=dict(self.still,dx=-.03,zoom=.05)
        data=audit(self.plan,[3]*self.n,flow)
        self.assertTrue({'reversal','zoom_spike','camera_hold'}<={x['kind'] for x in data['review']})
        self.assertEqual({x['seconds'] for x in data['windows']},{.5,1})

    def test_peaks(self):
        for values,count in [([.002+.00004*(-1)**i for i in range(self.n)],1),
                             ([.0002+.009*np.exp(-((i-10)/4)**2)+.008*np.exp(-((i-30)/4)**2) for i in range(self.n)],2)]:
            data=audit(self.plan,[3]*self.n,[dict(self.still,dx=x) for x in values])
            self.assertEqual(len(data['beats'][0]['peaks']),count)

    def test_cuts(self):
        doc=load_json(CODE/'pvm_engine/examples/studio16.json')
        doc['scenes'][0]['transition']='cut'
        plan=compile_episode(doc)
        flow=[dict(self.still,dx=.001)]*plan['frames']
        for s in plan['scenes']:flow[s['start']]=dict(self.still,zoom=.5)
        self.assertFalse(audit(plan,[4]*len(flow),flow)['review'])

    def test_empty(self):
        with self.assertRaises(ValueError):plant_result([],0,1)
        with self.assertRaises(ValueError):Scan(self.plan['scenes'][0],[]).finish()
        for spec in ([],[dict(actor='b',side='l',first=8,last=7)]):
            self.src['scenes'][0]['plant']=spec
            with self.assertRaises(ValueError):compile_episode(self.src)

    def test_foot(self):
        self.assertFalse(plant_result([.029]*5,0,1)['ok'])
        self.assertTrue(plant_result([0,.05,0],0,.6)['ok'])
        self.assertFalse(plant_result([0,-.05,0],0,.6)['ok'])

    def test_clearance(self):
        self.assertLess(gap([0,0,1.6],.3,[-1,-1,1.82],[1,1,2.0]),0)
        self.assertGreater(gap([0,0,1.6],.3,[-1,-1,1.95],[1,1,2.0]),0)

    def test_ledger(self):
        self.assertEqual(len({x.split('|')[0] for x in ROWS}),31)
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)
            report=dict(revision='test',ok=True,scenes=[dict(status={'G1_GROUND':'PASS'},contact_frames=self.n)])
            with self.assertRaises(ValueError):ledger(folder,self.plan,report)
            save_json(folder/'harbor/contacts.json',dict(frames=self.n,issues=[],plants=[],ok=True))
            with self.assertRaises(ValueError):ledger(folder,self.plan,report)
            save_json(folder/'harbor/contacts.json',dict(frames=self.n,issues=[],plants=[{'ok':True}]*2,ok=True))
            ledger(folder,self.plan,report)
            rows={x['id']:x for x in load_json(folder/'quality.json')['scenes'][0]['rows']}
            self.assertEqual(rows['13']['state'],'PENDING_VIDEO')
            self.assertEqual(rows['24']['state'],'NOT_APPLICABLE')

    def test_decode(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)
            path=folder/'test.avi'
            out=cv.VideoWriter(str(path),cv.VideoWriter_fourcc(*'MJPG'),24,(180,320))
            for i in range(self.n):out.write(cv.cvtColor(self.pic,cv.COLOR_GRAY2BGR))
            out.release()
            data=inspect(path,self.plan,folder)
            self.assertEqual(len(data['background']),self.n)
            self.assertTrue((folder/data['strips'][0]).is_file())
            with self.assertRaises(ValueError):inspect(path,dict(self.plan,frames=800),folder)

if __name__=='__main__':unittest.main(verbosity=2)
