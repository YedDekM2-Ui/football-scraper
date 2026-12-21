import ast,unittest
from pathlib import Path
# Load pure filters only. No networking or live configuration.
tree=ast.parse(Path(__file__).with_name('fb_watch.py').read_text('utf-8-sig'))
tree.body=[f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name in ('_i','_f','check_rules')]
FAV_TH,GG_TH,OVER_TH=70,65,65
exec(compile(tree,'fb_watch.py','exec'))
class Watch(unittest.TestCase):
    def test_scores(self):
        base=dict(Host_SC_HT=0,Guest_SC_HT=0,Host_SC=0,Guest_SC=0,Pred_1=72,Pred_2=15)
        self.assertTrue(check_rules(base))
        for key in ('Host_SC','Guest_SC','Host_SC_HT','Guest_SC_HT'):
            with self.subTest(key=key):
                self.assertFalse(check_rules(dict(base,**{key:None})))
        self.assertFalse(check_rules(dict(base,Host_SC=1)))
if __name__=='__main__':unittest.main()
