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
def caption_geometry(width,height):
    """Consistent fixed anchor and scale in native picture coordinates."""
    if width<=0 or height<=0:raise ValueError('Invalid caption dimensions')
    portrait=height>width
    scale=height/(1920 if portrait else 1080)
    return (max(1,round((68 if portrait else 46)*scale)),
            max(1,round((5 if portrait else 3)*scale)),
            max(1,round(2*scale)),round(width*(100/1080 if portrait else .08)),
            round(height*(320/1920 if portrait else .10)))
def make_srt(words,destination):
    def stamp(t):
        ms=round(t*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000)
        return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
    blocks=[f'{i}\n{stamp(w["start"])} --> {stamp(w["end"])}\n{w["word"].strip()}' for i,w in enumerate(words,1)]
    pathlib.Path(destination).write_text('\n\n'.join(blocks)+'\n',encoding='utf-8')
def make_ass(words,destination,width=1080,height=1920):
    fs,outline,shadow,side,bottom=caption_geometry(width,height)
    lines=['[Script Info]','ScriptType: v4.00+',f'PlayResX: {width}',f'PlayResY: {height}','WrapStyle: 2','[V4+ Styles]',
    'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
    f'Style: Default,DejaVu Sans,{fs},&H00FFFFFF,&H0000DDFF,&H000D0D16,&H60000000,-1,0,0,0,100,100,0,0,1,{outline},{shadow},2,{side},{side},{bottom},1',
    '[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    for w in words:
        word=w['word'].replace('\\','').replace('{','').replace('}','').replace('\n',' ')
        lines.append(f'Dialogue: 0,{ass_time(w["start"])},{ass_time(w["end"])},Default,,0,0,0,,{word}')
    pathlib.Path(destination).write_text('\n'.join(lines)+'\n')
def duration(p):
    return float(call(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',p],capture_output=True,text=True).stdout)
def video_dimensions(path):
    data=json.loads(call(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','json',path],capture_output=True,text=True).stdout)
    return data['streams'][0]['width'],data['streams'][0]['height']
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--video',required=True);p.add_argument('--voice',required=True);p.add_argument('--words');p.add_argument('--out',required=True);p.add_argument('--music');p.add_argument('--fx');p.add_argument('--caption-mode',choices=['burn','sidecar','none'],default='burn');p.add_argument('--music-gain',type=float,default=.12);p.add_argument('--fx-gain',type=float,default=.45);x=p.parse_args()
    if x.caption_mode!='none' and not x.words:p.error('--words is required for burned or sidecar captions')
    if any(not math.isfinite(g) or g<0 for g in (x.music_gain,x.fx_gain)):p.error('Audio gains must be finite and nonnegative')
    dest=pathlib.Path(x.out).resolve()
    if dest.exists():raise SystemExit('Use a fresh output path')
    t=duration(x.video)
    if abs(duration(x.voice)-t)>.10:raise SystemExit('Voice and video lengths differ: adjust shot plan, not narration speed.')
    dest.parent.mkdir(parents=True,exist_ok=True)
    ass=dest.with_suffix('.ass')
    if x.caption_mode=='burn':
        # Restrict filter file path to simple characters; run in output directory.
        if any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-' for c in ass.name):raise SystemExit('Use simple output filename')
        make_ass(load_words(x.words,t),ass,*video_dimensions(x.video))
    elif x.caption_mode=='sidecar':make_srt(load_words(x.words,t),dest.with_suffix('.srt'))
    cmd=['ffmpeg','-v','error','-i',pathlib.Path(x.video).resolve(),'-i',pathlib.Path(x.voice).resolve()]
    labels=['[voice]']; parts=['[1:a]aresample=48000,volume=1[voice]'];j=2
    for file,level,name in [(x.music,x.music_gain,'music'),(x.fx,x.fx_gain,'effect')]:
        if file:cmd+=['-i',pathlib.Path(file).resolve()];parts.append(f'[{j}:a]aresample=48000,volume={level},apad[{name}]');labels.append(f'[{name}]');j+=1
    parts.append(''.join(labels)+f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[a]')
    cmd+=['-filter_complex',';'.join(parts),'-map','0:v:0','-map','[a]','-t',str(t)]
    if x.caption_mode=='burn':cmd+=['-vf',f'ass={ass.name}','-c:v','libx264','-crf','17','-pix_fmt','yuv420p']
    else:cmd+=['-c:v','copy']
    cmd+=['-c:a','aac','-b:a','192k','-movflags','+faststart',dest]
    call(cmd,cwd=dest.parent)
    print(dest,'created; verify word timing and listen to mix before final approval.')
if __name__=='__main__':main()
