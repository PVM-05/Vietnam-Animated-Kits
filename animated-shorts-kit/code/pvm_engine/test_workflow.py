"""Run from code/: python -B -m unittest pvm_engine.test_workflow"""
from copy import deepcopy
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

from .audio_engine import generate_ricks_hardswap_ass
from .direction import compile_episode
from .flow_qa import GATES, edit_graph, gate_result, verify_timeline


def example(name):
    return json.loads((Path(__file__).parent / "examples" / (name + ".json")).read_text(encoding="utf8"))


class EpisodeTests(unittest.TestCase):
    def test_forest_walk(self):
        doc=example("forest_walk")
        plan=compile_episode(doc)
        self.assertEqual(plan["frames"],90)
        beat=plan["scenes"][0]["beats"][0]
        self.assertTrue(beat["follow"])
        self.assertEqual(beat["shot"],"track")
        doc["scenes"][0]["beats"][0]["actions"]["linh"]["glance"]["degrees"]=50
        with self.assertRaises(ValueError):compile_episode(doc)

    def test_visual_direction(self):
        from .audio_engine import grade_filters
        for recipe in ["story_short","visual_outdoors"]:
            a=compile_episode(example(recipe))
            self.assertEqual(a["audio"]["grade"],"illustrated")
            self.assertTrue(grade_filters(a["audio"]["grade"]))
            for s in a["scenes"]:
                for b in s["beats"]:
                    self.assertNotEqual(b["lens"]["pos"],b["lens"]["drift_pos"])
        self.assertFalse(grade_filters("off"))
        with self.assertRaises(ValueError):grade_filters("unknown")

    def test_director(self):
        doc=example("story")
        plan=compile_episode(doc)
        a,b=plan["scenes"]
        self.assertEqual([x["focus"] for x in a["beats"]],["den","tho"])
        self.assertEqual([x["shot"] for x in a["beats"]],["insert","reaction"])
        self.assertEqual([x["actions"]["khach"]["pose"] for x in b["beats"]],["walk","jump"])
        hit=a["beats"][1]
        self.assertEqual(next(c["frame"] for c in plan["cues"] if c["sfx"]=="synth:crack"),
                         hit["first"]+round((hit["frames"]-1)*hit["hit"]))
        self.assertTrue(plan["cues"])
        self.assertNotIn("beats",doc["scenes"][1])

    def test_manual_camera_and_chain(self):
        doc=example("story")
        s=doc["scenes"][0]
        s["cast"]["bs"]={"role":"doctor","at":[2,0,0]}
        s["beats"][0]["camera"]={"pos":[1,-4,2]}
        plan=compile_episode(doc)
        a,b=plan["scenes"][0]["beats"]
        self.assertEqual(a["lens"]["pos"],[1,-4,2])
        self.assertGreater(b["actions"]["bs"]["delay"],0)
        doc["scenes"][0]["beats"][1]["object"]="missing"
        with self.assertRaises(ValueError):compile_episode(doc)

    def test_speech_window(self):
        from .workflow import fit_captions
        plan=compile_episode(example("ball"))
        caps=fit_captions(plan,[900]*30+[0]*24+[0]*51)
        self.assertLess(caps[2]["end"],1.3)
        self.assertEqual(caps[3:],plan["caps"][3:])
        self.assertEqual(verify_timeline(dict(plan,caps=caps)),[])

    def test_cut_selection(self):
        for count in (2,6,11,12,21,26):
            doc=example("ball")
            doc["scenes"]=[dict(deepcopy(doc["scenes"][0]),id=f"a{i}") for i in range(count)]
            doc["scenes"][1 if count>2 else 0]["beats"][0]["impact"]=True
            if count==2:doc["scenes"][0]["transition"]="cut"
            plan=compile_episode(doc)
            self.assertEqual(verify_timeline(plan),[])
            self.assertEqual(sum(s["transition"]=="cut" for s in plan["scenes"]),1 if count<=11 else 2)

    def test_invalid_input_and_revision(self):
        from .workflow import prepare
        with TemporaryDirectory() as folder:
            src=Path(folder)/"demo.json"
            doc=example("ball")
            src.write_text(json.dumps(doc))
            run,_=prepare("demo",src,folder)
            recipe=Path(folder)/"demo"/"episode.json"
            for key in ["emotion","sound","camera","hold"]:
                bad=deepcopy(doc)
                b=bad["scenes"][0]["beats"][0]
                if key=="emotion":b["actions"]["ban"]["emotion"]="typo"
                if key=="sound":b["sounds"][0]["sfx"]="synth:missing"
                if key=="camera":b["camera"]={"span":-1}
                if key=="hold":b["actions"]["ban"]["hold"]="bong"
                recipe.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):prepare("demo",None,folder)
            doc["scenes"][0]["beats"][0]["seconds"]=2
            recipe.write_text(json.dumps(doc))
            self.assertNotEqual(run,prepare("demo",None,folder)[0])
            self.assertTrue((run/"plan.json").exists())

    def test_two_recipes_share_one_contract(self):
        for name, frames, starts in (("lamp", 96, [0]), ("ball", 105, [0, 54])):
            with self.subTest(name=name):
                plan = compile_episode(example(name))
                self.assertEqual(plan["frames"], frames)
                self.assertEqual([s["start"] for s in plan["scenes"]], starts)
                self.assertEqual(verify_timeline(plan), [])
        self.assertEqual(compile_episode(example("ball"))["scenes"][0]["pad"], 7)

    def test_gates_distinguish_not_run_fail_and_not_applicable(self):
        checks = dict.fromkeys(GATES, [])
        checks.pop("G5_CAMERA_CLEAR")
        checks["G7_CRISP_SHADOW"] = "NOT_APPLICABLE"
        summary = gate_result("fixture", checks)
        self.assertEqual(summary["status"]["G5_CAMERA_CLEAR"], "NOT_RUN")
        self.assertEqual(summary["status"]["G7_CRISP_SHADOW"], "NOT_APPLICABLE")
        self.assertFalse(summary["ok"])
        checks["G5_CAMERA_CLEAR"] = ["lantern@12: behind wall"]
        self.assertEqual(gate_result("fixture", checks)["status"]["G5_CAMERA_CLEAR"], "FAIL")
        checks["G5_CAMERA_CLEAR"] = []
        self.assertTrue(gate_result("fixture", checks)["ok"])

    def test_edit_policy_on_enough_joins_and_invalid_durations(self):
        plan = dict(fps=30, frames=240, caps=[], scenes=[
            dict(id=str(i), frames=30,start=i*30, transition=("end" if i == 7 else "cut" if i == 0 else "dissolve"),
                 pad=0 if i in (0,7) else 7)
            for i in range(8)])
        self.assertEqual(verify_timeline(plan), [])
        for pad in (5, 9):
            broken=deepcopy(plan)
            broken["scenes"][1]["pad"]=pad
            self.assertTrue(any("dissolve outside" in i for i in verify_timeline(broken)))
        wrong=deepcopy(plan)
        wrong["scenes"][0].update(transition="dissolve",pad=7)
        self.assertEqual(verify_timeline(wrong), [])   # all dissolves is a measured Ricks pattern
        for s in wrong["scenes"][:-1]: s.update(transition="cut",pad=0)
        self.assertTrue(any("Dissolves:" in i for i in verify_timeline(wrong)))

    def test_vietnamese_caption_in_order_and_on_frame_clock(self):
        doc=example("lamp")
        doc["scenes"][0]["beats"][0]["caption"]="Ai|để [[đèn]]|ở đây?"
        plan=compile_episode(doc)
        self.assertEqual(verify_timeline(plan), [])
        with TemporaryDirectory() as scratch:
            d=Path(scratch)
            src=d/"words.json"
            src.write_text(json.dumps(dict(caps=plan["caps"]),ensure_ascii=False),encoding="utf8")
            out=generate_ricks_hardswap_ass(src,d/"captions.ass")
            ass=out.read_text(encoding="utf8")
            self.assertIn("đèn",ass)
            self.assertNotIn("[[",ass)
            self.assertEqual(ass.count("Dialogue:"),len(plan["caps"]))
        doc["scenes"][0]["beats"][0]["caption"]="Đèn|biến mất"
        with self.assertRaisesRegex(ValueError,"must preserve"):
            compile_episode(doc)

    @unittest.skipUnless(shutil.which("ffmpeg"),"FFmpeg unavailable")
    def test_real_ffmpeg_dissolve_and_hard_cut(self):
        for transition,pad in (("dissolve",7),("cut",0)):
            with self.subTest(transition=transition):
                scenes = [dict(start=0,frames=12,pad=pad,transition=transition),
                          dict(start=12,frames=12,pad=0,transition="end")]
                graph, label = edit_graph(scenes,30)
                raw = subprocess.check_output([
                    "ffmpeg","-hide_banner","-v","error","-filter_complex_threads","1",
                    "-f","lavfi","-i","color=red:s=16x16:r=30:d=2",
                    "-f","lavfi","-i","color=blue:s=16x16:r=30:d=2",
                    "-filter_complex",graph,"-map",label,"-pix_fmt","rgb24","-threads","1",
                    "-f","rawvideo","pipe:1",
                ])
                frame_bytes=16*16*3
                self.assertEqual(len(raw),24*frame_bytes)
                def pixel(frame):
                    j=frame*frame_bytes
                    return tuple(raw[j:j+3])
                self.assertGreater(pixel(11)[0],200)
                if pad:
                    self.assertGreater(pixel(15)[0],45)
                    self.assertGreater(pixel(15)[2],45)
                    self.assertGreater(pixel(19)[2],200)
                else:
                    self.assertGreater(pixel(12)[2],200)


if __name__ == "__main__":
    unittest.main()
