"""Extract matched-time full images and a contact grid from a local lawful video."""
import argparse, json, pathlib, subprocess
def checked(cmd,**kwargs):return subprocess.run([str(x) for x in cmd],check=True,**kwargs)
def main():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('video');a.add_argument('output');a.add_argument('--count',type=int,default=12);a.add_argument('--times',help='comma-separated seconds for targeted review');x=a.parse_args()
 v=pathlib.Path(x.video).resolve();dest=pathlib.Path(x.output).resolve()
 if dest.exists() and any(dest.iterdir()):raise SystemExit('Use a new review folder')
 dest.mkdir(parents=True,exist_ok=True)
 duration=float(checked(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',v],capture_output=True,text=True).stdout)
 if x.times:times=[float(i) for i in x.times.split(',')]
 else:
  if not 2<=x.count<=60:raise SystemExit('count: 2–60')
  times=[i*(duration-1/30)/(x.count-1) for i in range(x.count)]
 if not times or min(times)<0 or max(times)>=duration:raise SystemExit('Timestamps must fall inside video')
 manifest=[]
 for i,t in enumerate(times):
  f=dest/f'{i:03d}.png'
  checked(['ffmpeg','-v','error','-ss',str(t),'-i',v,'-frames:v',1,f])
  if not f.exists():raise RuntimeError('Missing frame '+str(t))
  manifest.append({'time_s':t,'file':f.name})
 cols=min(6,len(times));rows=(len(times)+cols-1)//cols
 checked(['ffmpeg','-v','error','-framerate',1,'-i',dest/'%03d.png','-vf',f'scale=180:-1,tile={cols}x{rows}','-frames:v',1,dest/'grid.jpg'])
 (dest/'frames.json').write_text(json.dumps(manifest,indent=2))
 print(dest/'grid.jpg','— inspect visually alongside matching reference frames.')
if __name__=='__main__':main()
