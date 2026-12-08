from pathlib import Path
import sys, subprocess, tempfile, json
site=Path(sys.argv[1]).resolve()
p=site/'index.html'; s=p.read_text(); media=site/'media'
original=media/'6f95781b3108587fccd4.mp4'; approved=media/'price-paradox-v16.mp4'; out=media/'price-paradox-v17.mp4'
# Exact timings and wording transcribed from the original burned-in subtitle frames.
cues=[
(.30,1.00,"All right, mate."),
(1,1.95,"We're gonna be rich."),
(1.95,2.40,"How?"),
(2.40,2.95,"All right, listen."),
(2.95,4.40,"We use two-dollar soap."),
(4.40,5.40,"Turn it into liquid."),
(5.40,6.90,"Put it in a glass bottle."),
(6.90,8.05,"Sell it for a hundred dollars."),
(8.40,9.50,"Who's gonna pay for that, huh?"),
(9.90,11.80,"We target specific individuals."),
(11.95,12.35,"Like who?"),
(12.35,14.35,"People who like matcha and are doing HYROX."),
(14.35,16.50,"Who don't like Chanel because they think it's a cliché."),
(16.90,18.30,"They want something special now."),
(18.40,19.35,"Keep going."),
(19.40,20.90,"We send it to some white girls and the most"),
(20.90,23.25,"iconic gay influencer on the internet."),
(23.25,24.95,"Let them post on social media."),
(25.35,28.40,"Hashtag natural, essential, organic."),
(29.35,30.05,"Organic works."),
(30.90,32.30,"Hashtag niche brand."),
(32.35,33.30,"Love yourself."),
(33.85,35.25,"Love yourself works."),
(35.40,36.45,"What are we gonna call it?"),
(36.90,38.80,"We're gonna call it a soap."),
(38.90,40.35,"No, put an E in it."),
(40.35,42.25,"In case they find out."),
(42.35,43.55,"AESOP.")
]
def ts(t):
 n=round(t*100); h,n=divmod(n,360000);m,n=divmod(n,6000);sec,cs=divmod(n,100)
 return f'{h}:{m:02}:{sec:02}.{cs:02}'
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Dialogue,DejaVu Sans,55,&H00F5F4EE,&H00FFFFFF,&H00171713,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,65,65,0,1
Style: Notice,DejaVu Sans,27,&H00D4CDC1,&H00FFFFFF,&H00171713,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,65,65,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for start,end,line in cues:
 ass+=f'Dialogue: 0,{ts(start)},{ts(end)},Dialogue,,0,0,0,,'+r'{\an5\pos(960,951)}'+line+'\n'
ass+=f'Dialogue: 0,{ts(0)},{ts(43.55)},Notice,,0,0,0,,'+r'{\an5\pos(960,1038)}'+'Illustrative satire, not actual brand history, pricing or customer data.\n'
with tempfile.TemporaryDirectory() as tmp:
 sub=Path(tmp)/'captions.ass';sub.write_text(ass,encoding='utf-8')
 # Preserve the entire picture above its original subtitle band; no interpolation.
 graph=(
 '[0:v]trim=start_frame=0:end_frame=50,setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.25:color=0xf5f1e8,fade=t=out:st=2.35:d=0.15:color=0xf5f1e8[v0];'
 '[1:v]scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p,'
 'colorbalance=rs=.008:bs=-.008:rm=.006:bm=-.006:rh=.004:bh=-.004:pl=1,'
 'drawbox=x=0:y=880:w=iw:h=200:color=0x171713:t=fill,'
 f'ass={sub}:fontsdir=/usr/share/fonts/truetype/dejavu[v1];'
 '[0:v]trim=start_frame=921:end_frame=971,setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.18:color=0xf5f1e8,fade=t=out:st=2.2:d=0.3:color=0xf5f1e8[v2];'
 '[v0][v1][v2]concat=n=3:v=1:a=0,format=yuv420p[v]'
 )
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_threads','2','-filter_complex_threads','2','-i',str(approved),'-i',str(original),'-filter_complex',graph,'-map','[v]','-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart',str(out)],check=True)
def audio_hash(f):
 return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert audio_hash(out)==audio_hash(approved)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971)
assert abs(float(v['duration'])-48.55)<.05
assert s.count('media/price-paradox-v16.mp4')==3
s=s.replace('media/price-paradox-v16.mp4','media/price-paradox-v17.mp4').replace(' · Film Master V16</title>',' · Cinema Edition V17</title>',1)
assert 'scroll-ritual-v15' in s and 'id="transformation"' not in s
p.write_text(s)
print(f'V17: {len(cues)} retypeset original subtitle cues, subtle warm grade, bookend fades, 48.55 seconds, identical approved audio.')
