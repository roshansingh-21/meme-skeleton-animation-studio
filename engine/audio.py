"""Original deterministic timed-caption and audio assembly utility.
Provide already aligned word timings (JSON array with word/start/end in seconds)."""
import argparse,json,subprocess,pathlib,math
def call(args,**kw):return subprocess.run([str(x) for x in args],check=True,**kw)
def ass_time(t):
    n=round(t*100);h,n=divmod(n,360000);m,n=divmod(n,6000);s,c=divmod(n,100)
    return f'{h}:{m:02d}:{s:02d}.{c:02d}'
def load_words(path,duration):
    words=json.loads(pathlib.Path(path).read_text());last=0
    for w in words:
        a,b=w['start'],w['end']
        if not math.isfinite(a) or not math.isfinite(b) or a<last-.001 or b<=a or b>duration+.05 or not w['word'].strip():raise ValueError('Invalid/overlapping word timing: '+str(w))
        last=b
    return words
def make_ass(words,destination):
    lines=['[Script Info]','ScriptType: v4.00+','PlayResX: 1080','PlayResY: 1920','WrapStyle: 2','[V4+ Styles]',
    'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
    'Style: Default,DejaVu Sans,68,&H00FFFFFF,&H0000DDFF,&H000D0D16,&H60000000,-1,0,0,0,100,100,0,0,1,5,2,2,100,100,320,1',
    '[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    for w in words:
        word=w['word'].replace('\\','').replace('{','').replace('}','').replace('\n',' ')
        lines.append(f'Dialogue: 0,{ass_time(w["start"])},{ass_time(w["end"])},Default,,0,0,0,,{word}')
    pathlib.Path(destination).write_text('\n'.join(lines)+'\n')
def duration(p):
    return float(call(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',p],capture_output=True,text=True).stdout)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--video',required=True);p.add_argument('--voice',required=True);p.add_argument('--words',required=True);p.add_argument('--out',required=True);p.add_argument('--music');p.add_argument('--fx');x=p.parse_args()
    dest=pathlib.Path(x.out).resolve()
    if dest.exists():raise SystemExit('Use a fresh output path')
    t=duration(x.video)
    if abs(duration(x.voice)-t)>.10:raise SystemExit('Voice and video lengths differ: adjust shot plan, not narration speed.')
    dest.parent.mkdir(parents=True,exist_ok=True)
    ass=dest.with_suffix('.ass');make_ass(load_words(x.words,t),ass)
    # Restrict filter file path to simple characters and run in output directory.
    if any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-' for c in ass.name):raise SystemExit('Use simple output filename')
    cmd=['ffmpeg','-v','error','-i',pathlib.Path(x.video).resolve(),'-i',pathlib.Path(x.voice).resolve()]
    labels=['[voice]']; parts=['[1:a]aresample=48000,volume=1[voice]'];j=2
    for file,level,name in [(x.music,.12,'music'),(x.fx,.45,'effect')]:
        if file:cmd+=['-i',pathlib.Path(file).resolve()];parts.append(f'[{j}:a]aresample=48000,volume={level},apad[{name}]');labels.append(f'[{name}]');j+=1
    parts.append(''.join(labels)+f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[a]')
    cmd+=['-filter_complex',';'.join(parts),'-map','0:v:0','-map','[a]','-vf',f'ass={ass.name}','-t',str(t),'-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',dest]
    call(cmd,cwd=dest.parent)
    print(dest,'created; verify word timing and listen to mix before final approval.')
if __name__=='__main__':main()
