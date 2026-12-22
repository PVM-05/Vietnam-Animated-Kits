"""Regression checks for the full-length Blender study and numerical grade."""
from pathlib import Path
import json,sys,unittest
import numpy as np
from study_match import descriptor,learn,correct,compare
from pvm_engine.direction import compile_episode
from pvm_engine.flow_qa import verify_timeline
from pvm_engine.antigravity import stabilize_lens
from v6_full_movie.v10_plan import BY_NAME

def episode():
    return json.loads((Path(__file__).resolve().parents[1]/'pvm_engine/examples/tree19.json').read_text())

class Study(unittest.TestCase):
    def test_full(self):
        plan=compile_episode(episode())
        self.assertFalse(verify_timeline(plan))
        self.assertEqual([f for s in plan['scenes'] for f in range(s['in_frame'],s['out_frame']+1)],list(range(2000)))
        self.assertEqual({s['study_width'] for s in plan['scenes']},{540})
        self.assertEqual(plan['fps'],30)
    def test_resolution(self):
        doc=episode()
        doc['study_width']=4321
        with self.assertRaises(ValueError):compile_episode(doc)
    def test_focus(self):
        class Lens:
            def keyframe_insert(self,channel,frame):
                if channel=='lens':values.append(self.lens)
        class Scene:
            camera=type('Cam',(),{'data':Lens()})
            def frame_set(self,f):
                self.camera.data.lens=35 if f!=226 else 41
                self.camera.data.shift_y=0.
        values=[]
        stabilize_lens(Scene(),BY_NAME['1b'])
        i=226-176
        self.assertLess(abs(values[i]-values[i-1]),1)
        self.assertEqual(len(values),124)
    def test_no_crossfade_between_targets(self):
        info=dict(frames=4,scenes=[dict(id='a',start=0,frames=2),dict(id='b',start=2,frames=2)])
        def sample(gray):
            return descriptor(np.full((320,180,3),gray,np.uint8),None)[0]
        targets=[sample(150)]*2+[sample(100)]*2
        im=np.full((320,180,3),125,np.uint8)
        src=[sample(125)]*4
        params=learn(targets,src,info)
        self.assertTrue(np.all(params[1,:,:3]>0))
        self.assertTrue(np.all(params[2,:,:3]<0))
        output=[descriptor(correct(im,p),None)[0] for p in params]
        for rec in compare(targets,output,info):
            self.assertLess(rec['rgb_mae'],25)
            self.assertIsNone(rec['motion_mae'])
        json.dumps(targets)
    def test_caption_exclusion(self):
        a=np.zeros((320,180,3),np.uint8)
        b=a.copy()
        b[209:229]=255
        self.assertEqual(descriptor(a,None)[0],descriptor(b,None)[0])


    def test_review_keeps_missing_measurements(self):
        from review_study import reconcile
        event=dict(first=3,last=3,scene='a',kind='zoom_spike',value=.05)
        motion=dict(background=[None]*10,review=[])
        self.assertEqual(reconcile([event],motion,motion)[0]['state'],'unknown')
        motion['background'][3]=dict(zoom=0)
        self.assertEqual(reconcile([event],motion,motion)[0]['state'],'absent')
        motion['review']=[dict(event,first=5,last=5,value=-.03)]
        rec=reconcile([event],motion,motion)[0]
        self.assertEqual(rec['state'],'nearby')
        self.assertFalse(rec['reference_near'])
        motion['review']=[event]
        self.assertEqual(reconcile([event],motion,motion)[0]['state'],'persists')

    def test_pose_lag_preserves_targets(self):
        import types
        from unittest.mock import patch
        from pvm_engine.study_polish import acting
        captured=[]
        def capture(actor,f,**kwargs):captured.append(kwargs)
        rig=types.SimpleNamespace(set_v9_pose=capture)
        actor={'root':types.SimpleNamespace(name='hero')}
        with patch.dict(sys.modules,{'v9_anim_rig':rig}):
            with acting():
                for i in range(2):rig.set_v9_pose(actor,i,hip_rot=(.3*i,0,0),hand_r_world=(1,2,3),foot_l_local=(4,5,6))
            self.assertIs(rig.set_v9_pose,capture)
        self.assertLess(captured[1]['hip_rot'][0],.3)
        self.assertEqual(captured[1]['hand_r_world'],(1,2,3))
        self.assertEqual(captured[1]['foot_l_local'],(4,5,6))

    def test_polish_opt_in(self):
        doc=episode()
        self.assertFalse(compile_episode(doc)['scenes'][0]['study_polish'])
        doc['study_polish']=True
        self.assertTrue(all(s['study_polish'] for s in compile_episode(doc)['scenes']))
        doc['study_polish']='false'
        with self.assertRaises(ValueError):compile_episode(doc)


    def test_lens_trim(self):
        from study_lens import solve,trim
        idle=[dict(zoom=0.)]*35
        self.assertTrue(np.allclose(solve(idle,idle,.1),0))
        self.assertTrue(np.allclose(solve([None]*35,idle,.1),0))
        push=idle[:13]+[dict(zoom=.024)]*10+idle[23:]
        k=np.exp(solve(push,idle,.105))
        self.assertTrue(np.all((1<=k)&(k<=1.105001)))
        self.assertEqual(k[0],1)
        self.assertEqual(k[-1],1)
        self.assertLess(k[22],k[12])
        image=np.full((320,180,3),127,np.uint8)
        self.assertTrue(np.allclose(trim(image,k[12]),image,atol=1))

if __name__=='__main__':unittest.main()


