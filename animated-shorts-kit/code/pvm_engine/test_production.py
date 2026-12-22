import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
from . import production,workflow
from .direction import compile_episode
from .schema import load_json,save_json

SOURCE=Path(__file__).parent/'examples'/'impact25.json'


class Production(unittest.TestCase):
    def test_new_defaults_and_legacy(self):
        with TemporaryDirectory() as root:
            run,plan=workflow.prepare('demo',SOURCE,root,with_audio=False)
            self.assertEqual(run,workflow.prepare('demo',SOURCE,root,with_audio=False)[0])
            scene=plan['scenes'][0]
            self.assertTrue(scene['director'] and scene['warm_day'])
            cue,=scene['accessory_cues']
            self.assertEqual(cue['frame'],15)
            self.assertIn(20,scene['checks'])
            save_json(Path(root)/'demo'/'episode.json',dict(load_json(SOURCE),director=True))
            old=workflow.prepare('demo',None,root,with_audio=False)[1]
            self.assertNotIn('studio_profile',old)

    def test_night_and_opt_out(self):
        doc=dict(load_json(SOURCE),studio_profile='v25')
        scene=doc['scenes'][0]
        scene['light']='night_moon_clean'
        scene['cast']['ban']['hat_bounce']=False
        s=compile_episode(doc)['scenes'][0]
        self.assertFalse(s['warm_day'] or s['accessory_cues'])
        self.assertFalse(production.detachable(dict(role='worker',hat='hair_spiky')))

    def test_proof_first(self):
        with TemporaryDirectory() as root,patch.object(workflow,'render') as render,patch.object(workflow,'assemble') as assemble:
            args=SimpleNamespace(stage='visual',slug='demo',source=SOURCE,projects_root=root,voice=None,tts=False,omnivoice=False)
            render.side_effect=ValueError('failed proof')
            with self.assertRaisesRegex(ValueError,'failed proof'):workflow.command(args)
            self.assertEqual(render.call_args.args[-1],'proof')
            assemble.assert_not_called()

    def test_lens(self):
        z=production.soft_zoom([1]*6+[1.3]+[1]*6,30)
        self.assertEqual(z,z[::-1])
        self.assertEqual(z[0],1)
        self.assertLess(max(z),1.1)

