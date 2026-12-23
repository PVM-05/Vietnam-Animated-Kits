import unittest
import numpy as np
from pvm_engine.study_daylight import optics
from pvm_engine.antigravity import prepare_archives


class Daylight(unittest.TestCase):
    def test_default_and_flag(self):
        doc=dict(scenes=[dict(antigravity='1a')],resolution=[540,960],fps=30)
        prepare_archives(doc)
        self.assertFalse(doc['scenes'][0]['study_daylight'])
        doc.update(study_daylight='true',scenes=[dict(antigravity='1a')])
        with self.assertRaises(ValueError):
            prepare_archives(doc)

    def test_projection_and_dark_occlusion(self):
        sky=np.full((320,180,3),201,np.uint8)
        self.assertIs(optics(sky,None),sky)
        self.assertIs(optics(sky,(4,3)),sky)
        lit=optics(sky,(.25,.25))
        self.assertGreater(int(lit[80,45,2]),int(lit[80,135,2]))
        black=np.zeros_like(sky)
        np.testing.assert_array_equal(optics(black,(.25,.25)),black)

    def test_golden_requires_daylight(self):
        doc=dict(scenes=[dict(antigravity='1a')],resolution=[720,1280],fps=30,
                 study_width=720,study_golden=True)
        with self.assertRaises(ValueError):
            prepare_archives(doc)
        doc.update(study_daylight=True)
        prepare_archives(doc)
        self.assertTrue(doc['scenes'][0]['study_golden'])
        self.assertEqual(doc['scenes'][0]['frames'],176)

    def test_grade_sun(self):
        from pvm_engine.study_golden import grade_sun
        pixels=np.array([[[0,0,0],[38,54,99],[236,233,232],[70,49,36]]],dtype=np.uint8)
        out=grade_sun(pixels)
        self.assertEqual(out.dtype,pixels.dtype)
        np.testing.assert_array_equal(out[0,0],pixels[0,0])
        self.assertGreater(out[0,1,2],pixels[0,1,2])
        self.assertLess(out[0,2,2],pixels[0,2,2])
        self.assertGreater(out[0,3,0],pixels[0,3,0])

    def test_crane_eases_at_turn_and_settles(self):
        from pvm_engine.study_golden import crane_offsets
        offsets=np.array([crane_offsets(i) for i in range(98,176)])
        np.testing.assert_allclose(offsets[:8],0)
        self.assertTrue(np.all(np.diff(offsets[:,1])<=0))
        self.assertEqual(int(np.argmax(offsets[:,0]))+98,117)
        self.assertLess(abs(crane_offsets(106)[0]),.008)
        self.assertLess(abs(crane_offsets(145)[0]-crane_offsets(146)[0]),.004)
        np.testing.assert_allclose(np.diff(offsets[50:],axis=0),0,atol=1e-10)

    def test_weight_and_contacts(self):
        from pvm_engine.study_weight import pose
        samples=[]
        for f in range(176):
            kw=dict(foot_l_local=(-.2,0,.015),foot_r_local=(.22,0,.015),
                    hip_scale=(1.,1.,1.),hand_l_world=(.8,.4,1.1),hand_r_world=(.9,.4,1.1))
            pose(f,kw)
            self.assertEqual(kw['hand_l_world'],(.8,.4,1.1))
            self.assertEqual(kw['hand_r_world'],(.9,.4,1.1))
            self.assertEqual(kw['foot_l_local'],(-.2,0,.015))
            self.assertAlmostEqual(np.prod(kw['hip_scale']),1.)
            samples.append(kw['foot_r_local'])
        a=np.asarray(samples)
        self.assertGreater(a[88,2],.165)
        self.assertAlmostEqual(a[93,2],.015)
        np.testing.assert_allclose(np.diff(a[93:],axis=0),0,atol=1e-10)
        self.assertGreater(a[93,0]-a[84,0],.14)

    def test_helmet_reacts_to_landing(self):
        from pvm_engine.accessory_motion import touchdown,arcs
        self.assertIsNone(touchdown([(1,0.),(2,.1),(3,.2)],0.,30))
        self.assertEqual(touchdown([(66,1.),(67,.3),(68,0.),(69,.03)],0.,30),(68,9.))
        self.assertFalse(arcs(.1,1,30))
        a,b=arcs(9,1.6,30)
        self.assertLess(b[1],a[1])
        self.assertLess(arcs(9,12,30)[0][1],a[1])
        self.assertAlmostEqual(a[0]/30,arcs(9,1.6,60)[0][0]/60,delta=1/30)

    def test_helmet_binding(self):
        from pvm_engine.accessory_motion import TREE_HIT
        for event in (dict(TREE_HIT),dict(TREE_HIT,ground=float('nan')),dict(TREE_HIT,start=81),{}):
            doc=dict(fps=30,resolution=[540,960],scenes=[dict(antigravity='1a',helmet_impact=event)])
            if event==TREE_HIT:
                prepare_archives(doc)
                self.assertEqual(doc['scenes'][0]['helmet_impact'],event)
            else:
                with self.assertRaises(ValueError):
                    prepare_archives(doc)
