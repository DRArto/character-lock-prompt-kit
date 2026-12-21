import unittest,sys,pathlib,json
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from prompt_kit import build_prompt,check_prompt,lock_block
C=json.load(open(pathlib.Path(__file__).parents[1]/"examples/character.json"))
class T(unittest.TestCase):
    def test_lock_in_every_prompt(self):
        for s in ["desert","ice cave"]: self.assertIn("lantern",build_prompt(C,s).lower())
    def test_check_finds_drift(self): self.assertTrue(check_prompt(C,"a warrior in a temple"))
    def test_check_passes_full(self): self.assertEqual(check_prompt(C,lock_block(C)),[])
if __name__=="__main__": unittest.main()
