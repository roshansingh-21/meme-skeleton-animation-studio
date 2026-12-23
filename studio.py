#!/usr/bin/env python3
"""A reproducible render/verify command for original Blender scene modules."""
import argparse, json, shutil, subprocess, sys, pathlib, hashlib, math, os
ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'engine'))
from timeline import load_plan

def run(args,**kwargs):
    return subprocess.run([str(x) for x in args],check=True,**kwargs)

def doctor():
    needed=['blender','ffmpeg','ffprobe']
    missing=[n for n in needed if not shutil.which(n)]
    print('Python:',sys.version.split()[0]);print('Free disk:',round(shutil.disk_usage(ROOT).free/2**30,2),'GiB')
    for n in needed:
        if n in missing:print(n,': MISSING')
        else:print(run([n,'--version' if n=='blender' else '-version'],capture_output=True,text=True).stdout.splitlines()[0])
    if missing:raise SystemExit('Install missing free tools on rendering host before proceeding: '+', '.join(missing))

def hash_file(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest() if hasattr(hashlib,'file_digest') else _hash_legacy(f)

def _hash_legacy(f):
    h=hashlib.sha256()
    for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()

def inspect(path):
    path=pathlib.Path(path).resolve()
    j=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',path],capture_output=True,text=True).stdout)
    v=next(s for s in j['streams'] if s['codec_type']=='video')
    audio=next((s for s in j['streams'] if s['codec_type']=='audio'),None)
    run(['ffmpeg','-v','error','-xerror','-i',path,'-f','null','-'])
    # Independent decoded pixel diagnostics; flag only, never certify visual quality.
    raw=run(['ffmpeg','-v','error','-i',path,'-vf','fps=15,scale=96:170:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    size=96*170;n=len(raw)//size
    diffs=[];dark=[]
    for i in range(n):
        b=raw[i*size:(i+1)*size]
        if sum(b)/size<8:dark.append(i/15)
        if i:
            a=raw[(i-1)*size:i*size]
            diffs.append(sum(abs(x-y) for x,y in zip(a,b))/size)
    low=[round(i/15,2) for i in range(0,len(diffs)-14,15) if sum(diffs[i:i+15])/15<1.]
    info={'name':path.name,'sha256':hash_file(path),'duration':j['format']['duration'],'width':v['width'],'height':v['height'],'fps':v['r_frame_rate'],'frames':v.get('nb_frames'),'audio':audio['codec_name'] if audio else None,'decode_pass':True,'dark_frame_timestamps_sample':dark[:20],'low_motion_windows_seconds':low,'visual_QA':'manual review required: compare matching reference frames and real motion'}
    print(json.dumps(info,indent=2));return info

def validate_contacts(state):
    faults=[]
    for record in state:
        checks=record.get('checks')
        if {'grip_error_m','crate_bottom','beam_at_crate'}<=record.keys():
            checks=dict(checks or {}, grip=abs(record['grip_error_m'])<=.006,
                        crate=abs(record['crate_bottom']-record['beam_at_crate'])<=.005)
        if not isinstance(checks,dict) or not checks or any(type(v) is not bool or not v for v in checks.values()):
            faults.append(record)
    return faults

def render(plan,scene,out,width,height,samples,step,voice=None,resume=False):
    plan=pathlib.Path(plan).resolve();scene=pathlib.Path(scene).resolve();out=pathlib.Path(out).resolve()
    if out.exists() and any(out.iterdir()) and not resume:raise SystemExit('Output directory already contains files. Use a new version directory or --resume matching unchanged settings.')
    out.mkdir(parents=True,exist_ok=True);p=load_plan(plan)
    manifest={'plan_sha':hash_file(plan),'scene_sha':hash_file(scene),'engine_sha':{f.name:hash_file(f) for f in sorted((ROOT/'engine').glob('*.py'))},'width':width,'height':height,'samples':samples,'step':step,'voice_sha':hash_file(voice) if voice else None}
    checkpoint=out/'render-manifest.json'
    if resume:
        if not checkpoint.exists() or json.loads(checkpoint.read_text())!=manifest:raise SystemExit('Checkpoint settings/source changed. Select a fresh output folder.')
        if (out/'preview.mp4').exists():raise SystemExit('Completed preview already exists; inspect it instead of overwriting.')
    else: checkpoint.write_text(json.dumps(manifest,indent=2))
    count=round(p['fps']*p['duration'])
    if width*16!=height*9 or width<180:raise SystemExit('Use vertical 9:16 dimensions')
    if step<1 or samples<1:raise SystemExit('Invalid sample or step count')
    run(['blender','-b','--factory-startup','-t','6','-P',scene,'--',plan,out,width,height,step,samples],env=dict(os.environ,MS_RESUME='1' if resume else '0'))
    state=json.loads((out/'state.json').read_text())
    if len(state)!=count or [i['frame'] for i in state]!=list(range(count)):raise RuntimeError('State frames incomplete')
    faults=validate_contacts(state)
    (out/'state-check.json').write_text(json.dumps({'frames':count,'contact_faults':faults,'scope':'explicit per-frame contact predicates; visual QA still required'},indent=2))
    if faults: raise RuntimeError('Detected invalid contacts. Fix the rig first. See state-check.json.')
    expected=len(range(0,count,step))
    files=sorted(out.glob('frame_*.png'))
    if len(files)!=expected:raise RuntimeError(f'Expected {expected} images, found {len(files)}')
    if step!=1:print('Sparse images ready; not a continuous motion proof.');return
    mp4=out/'preview.mp4'
    cmd=['ffmpeg','-v','error','-framerate',30,'-i',out/'frame_%04d.png']
    if voice:
        voice=pathlib.Path(voice).resolve();cmd+=['-i',voice,'-map','0:v:0','-map','1:a:0','-af','apad','-t',str(p['duration']),'-c:a','aac','-b:a','192k']
    cmd+=['-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',mp4]
    run(cmd);meta=inspect(mp4)
    if int(meta['frames'])!=count or meta['fps']!='30/1':raise RuntimeError('Incorrect output frame count or FPS')
    (out/'qa.json').write_text(json.dumps(meta,indent=2))
    print('Playable proof:',mp4)

def main():
    a=argparse.ArgumentParser(description=__doc__); sub=a.add_subparsers(dest='cmd',required=True)
    sub.add_parser('doctor')
    i=sub.add_parser('inspect');i.add_argument('video')
    for name in ['demo','render']:
        r=sub.add_parser(name)
        if name=='render':r.add_argument('--plan',required=True);r.add_argument('--scene',required=True)
        r.add_argument('--out',default='out/demo' if name=='demo' else 'out/render')
        r.add_argument('--size',default='270x480' if name=='demo' else '540x960')
        r.add_argument('--samples',type=int,default=6);r.add_argument('--step',type=int,default=1);r.add_argument('--voice');r.add_argument('--resume',action='store_true')
    x=a.parse_args()
    if x.cmd=='doctor':doctor()
    elif x.cmd=='inspect':inspect(x.video)
    else:
        doctor(); w,h=map(int,x.size.split('x'))
        render(ROOT/'examples/lever.json' if x.cmd=='demo' else x.plan, ROOT/'engine/lever_demo.py' if x.cmd=='demo' else x.scene,x.out,w,h,x.samples,x.step,x.voice,x.resume)
if __name__=='__main__':main()
