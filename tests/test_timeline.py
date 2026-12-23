import sys,unittest,math,tempfile,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'engine'))
from timeline import load_plan,sample_camera,ease,two_link
from audio import make_ass,load_words
class TestWorkflow(unittest.TestCase):
 def test_camera(self):
  p=load_plan(ROOT/'examples/lever.json')
  for k in p['camera']:
   pos,target,focal=sample_camera(p['camera'],k['frame']);self.assertEqual(list(pos),k['position']);self.assertEqual(list(target),k['target']);self.assertEqual(focal,k['lens'])
  k=30;eps=.001
  def x(t):return sample_camera(p['camera'],t)[0][0]
  self.assertAlmostEqual((x(k)-x(k-eps))/eps,(x(k+eps)-x(k))/eps,places=3)
 def test_ik(self):
  elbow,end,err=two_link((0,0),(.6,.15),.5,.5);self.assertLess(err,1e-8)
  self.assertAlmostEqual(math.dist((0,0),elbow),.5)
  self.assertAlmostEqual(math.dist(elbow,end),.5)
  self.assertGreater(two_link((0,0),(3,0),.5,.5)[2],1)
 def test_bad_plan(self):
  p=load_plan(ROOT/'examples/lever.json');p['beats'][1]['start']=16
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'p.json';f.write_text(json.dumps(p))
   with self.assertRaises(ValueError):load_plan(f)
 def test_caption(self):
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'words.json';f.write_text(json.dumps([{'word':'Hello','start':0,'end':.5}]))
   out=Path(d)/'test.ass';make_ass(load_words(f,2),out)
   self.assertIn('0:00:00.50',out.read_text())
if __name__=='__main__':unittest.main()
