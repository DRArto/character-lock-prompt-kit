import unittest,sys,pathlib,json
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from prompt_kit import build_prompt,check_prompt,lock_block,main,validate_sheet
C=json.load(open(pathlib.Path(__file__).parents[1]/"examples/character.json"))
class T(unittest.TestCase):
    def test_lock_in_every_prompt(self):
        for s in ["desert","ice cave"]: self.assertIn("lantern",build_prompt(C,s).lower())
    def test_check_finds_drift(self): self.assertTrue(check_prompt(C,"a warrior in a temple"))
    def test_check_passes_full(self): self.assertEqual(check_prompt(C,lock_block(C)),[])
    def test_validate_sheet(self):
        self.assertEqual(validate_sheet(C),[])
        self.assertTrue(validate_sheet({"name":"  "}))
        self.assertTrue(validate_sheet({**C,"colours":"teal"}))
    def test_validate_sheet_rejects_bad_types(self):
        self.assertTrue(validate_sheet({**C,"name":123}))
        self.assertTrue(validate_sheet({**C,"colours":[123]}))
        self.assertTrue(validate_sheet({**C,"signature_items":[""]}))
        self.assertTrue(validate_sheet({**C,"never_change":["  "]}))
        self.assertTrue(validate_sheet({**C,"style":None}))
        self.assertTrue(validate_sheet({**C,"aspect_ratio":169}))
        self.assertTrue(validate_sheet({**C,"style":""}))
        self.assertTrue(validate_sheet({**C,"style":"  "}))
        self.assertTrue(validate_sheet({**C,"aspect_ratio":""}))
        self.assertTrue(validate_sheet({**C,"aspect_ratio":"  "}))
    def test_camera_reaches_prompt(self): self.assertIn("close-up, static",build_prompt(C,"desert",camera="close-up, static"))
    def test_json_scene_output(self):
        import contextlib,io
        sheet=str(pathlib.Path(__file__).parents[1]/"examples/character.json")
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf): rc=main([sheet,"--scene","desert temple","--json"])
        self.assertEqual(rc,0); data=json.loads(buf.getvalue())
        self.assertIn("lantern",data["prompt"].lower()); self.assertEqual(data["negative"].split(",")[0],"no face change")
if __name__=="__main__": unittest.main()
