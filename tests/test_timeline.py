import sys,unittest,math,tempfile,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'engine'))
from timeline import load_plan,sample_camera,ease,two_link,action_time
from audio import make_ass,load_words,make_srt,caption_geometry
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
 def test_native_formats(self):
  sys.path.insert(0,str(ROOT))
  from studio import validate_dimensions
  self.assertEqual(validate_dimensions(1080,1920),'9:16')
  self.assertEqual(validate_dimensions(1920,1080),'16:9')
  self.assertEqual(validate_dimensions(480,270),'16:9')
  for bad in [(1080,1080),(1080,1919),(160,90),(1919,1080)]:
   with self.assertRaises(ValueError):validate_dimensions(*bad)
 def test_caption_format_and_sidecar(self):
  words=[{'word':'Hello','start':0,'end':.5},{'word':'World','start':.5,'end':1}]
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'test.ass';make_ass(words,p,1920,1080)
   s=p.read_text();self.assertIn('PlayResX: 1920',s);self.assertIn('PlayResY: 1080',s)
   self.assertEqual(s.count('Style: Default'),1)
   self.assertEqual(caption_geometry(1920,1080)[-1],108)
   self.assertEqual(caption_geometry(1080,1920)[-1],320)
   srt=Path(d)/'test.srt';make_srt(words,srt)
   self.assertIn('00:00:00,000 --> 00:00:00,500',srt.read_text())
 def test_action_time(self):
  keys=[(0,0),(30,30),(60,30),(90,0),(120,60)]
  self.assertEqual(action_time(keys,45,60),30)
  self.assertEqual(action_time(keys,75,60),15)
  self.assertEqual(action_time(keys,120,60),60)
  self.assertEqual(action_time(keys,60,60),30)
  self.assertAlmostEqual(action_time(keys,60-.001,60),action_time(keys,60+.001,60),places=2)
  for bad,frame,bounds in [([(0,0),(0,1)],0,4),(keys,121,60),(keys,1,29),(keys,float('nan'),60)]:
   with self.assertRaises(ValueError):action_time(bad,frame,bounds)
 def test_demo_plan(self):
  p=load_plan(ROOT/'examples/coffee.json')
  self.assertEqual(p['duration']*p['fps'],180)
 def test_workspace_probe(self):
  sys.path.insert(0,str(ROOT))
  from studio import probe_path
  with tempfile.TemporaryDirectory() as d:
   self.assertGreater(probe_path(d,min_free_mb=0)['free_mb'],0)
   self.assertEqual(list(Path(d).iterdir()),[])
 def test_pinned_assets(self):
  from assets import PACKS,digest
  for name,want in PACKS.items():
   p=ROOT/'resources/assets-pack'/name
   if p.exists():self.assertEqual(digest(p),want)
   self.assertEqual(len(want),64)
if __name__=='__main__':unittest.main()
