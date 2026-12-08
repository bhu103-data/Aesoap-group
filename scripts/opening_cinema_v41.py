from pathlib import Path
import sys,subprocess,tempfile,json,hashlib,urllib.request,time
from PIL import Image,ImageDraw,ImageFont
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v40.mp4';out=media/'price-paradox-v41.mp4'
assert 'cinematic-continuity-v40' in s and s.count('media/price-paradox-v40.mp4')==3
sources={
 'soap':('7250832','hd_720_1280_50fps','c755c80161ff444379b22d2a10161331d4d547f6c09416e973f3997ca9ea4e27'),
 'lather':('10574228','hd_2048_1080_25fps','dd257181e452085baf22c07a389b4a12fde808f5e3a978e77a33ea1a3a532143')
}
def acquire(name,dest):
 i,size,sha=sources[name];url=f'https://videos.pexels.com/video-files/{i}/{i}-{size}.mp4'
 local=Path('/tmp/aesop-v41')/(name+'.mp4')
 if local.is_file():dest.write_bytes(local.read_bytes())
 else:
  for attempt in range(3):
   try:
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=35) as r:dest.write_bytes(r.read())
    break
   except Exception:
    if attempt==2:raise
    time.sleep(2*(attempt+1))
 assert hashlib.sha256(dest.read_bytes()).hexdigest()==sha,name
# Preserve the visual establishing beat, then reveal actual hands reaching
# for a soap bar. Cut to a held bar on the price cue while retaining the
# original right-hand object animation and all subsequent visual sequences.
# The stock clip is actually a solid shampoo bar, illustrative only.
cues=json.loads((media/'cinematic-finish-v39.json').read_text())['captions']
before=' '.join(c['text'] for c in cues)
i=next(i for i,c in enumerate(cues) if c['start_frame']==438)
assert cues[i]['text']=='We send it to some white girls and the most'
assert cues[i+1]['text']=='iconic gay influencer on the internet.'
# Word-level source ASR locates "and" at ~23.10s in the corrected master.
# Split at the grammatical boundary instead of severing "most iconic".
cues[i].update(text='We send it to some white girls',end_exclusive=463,lines=['We send it to some white girls'])
cues[i+1].update(text='and the most iconic gay influencer on the internet.',start_frame=463,lines=['and the most iconic gay influencer','on the internet.'])
for c in cues:
 c['cps']=round(len(c['text'])*20/(c['end_exclusive']-c['start_frame']),1)
assert ' '.join(c['text'] for c in cues)==before
assert all(a['end_exclusive']<=b['start_frame'] for a,b in zip(cues,cues[1:]))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',60)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
def caption(file,lines):
 im=Image.new('RGB',(1920,200),'#191815');d=ImageDraw.Draw(im)
 def line(txt,f,y,col):
  b=d.textbbox((0,0),txt,font=f,anchor='ls');x=(1920-(b[2]-b[0]))//2-b[0]
  assert abs((x+b[0])-(1920-x-b[2]))<=1 and x+b[0]>=100 and x+b[2]<=1820
  d.text((x,y),txt,font=f,anchor='ls',fill=col)
 for txt,y in zip(lines,[128] if len(lines)==1 else [60,128]):line(txt,font,y,'#f7f5ed')
 line('Illustrative satire · Not actual brand history, pricing or customer data.',small,180,'#d7cdbd')
 im.save(file)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 for n in sources:acquire(n,root/(n+'.mp4'))
 for j,c in enumerate(cues[i:i+2]):caption(root/f'c{j}.png',c['lines'])
 for n in range(438,515):
  (root/f'{n-438:04d}.png').symlink_to(root/('c0.png' if n<463 else 'c1.png'))
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base),'-ss','1.0','-i',str(root/'lather.mp4'),'-ss','2.0','-i',str(root/'soap.mp4'),'-framerate','20','-i',str(root/'%04d.png')]
 grade='eq=saturation=0.83:contrast=1.025:brightness=-0.025,colorbalance=rs=.012:bs=-.018:rm=.008:bm=-.012:rh=.004:bh=-.006'
 g=[
 f'[1:v]fps=20,scale=1920:1012:flags=lanczos,crop=1920:880:0:66,setsar=1,{grade},vignette=angle=PI/12,trim=end_frame=53,setpts=PTS-STARTPTS+56/(20*TB)[opening]',
 "[0:v][opening]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,2.8)*lt(t,5.45)'[v1]",
 f'[2:v]fps=20,scale=868:1544:flags=lanczos,crop=868:736:0:384,setsar=1,{grade},trim=end_frame=29,setpts=PTS-STARTPTS+109/(20*TB)[soap]',
 "[v1][soap]overlay=60:72:eof_action=pass:repeatlast=0:enable='gte(t,5.45)*lt(t,6.9)'[v2]",
 '[3:v]setpts=PTS-STARTPTS+438/(20*TB)[cap]',
 "[v2][cap]overlay=0:880:eof_action=pass:repeatlast=0:enable='gte(t,21.9)*lt(t,25.75)'[v]"
 ]
 cmd+=['-filter_complex',';'.join(g),'-map','[v]','-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
def tc(n):
 ms=n*50;h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);sec,ms=divmod(ms,1000)
 return f'{h:02}:{m:02}:{sec:02}.{ms:03}'
(media/'price-paradox-v41.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f"{tc(c['start_frame'])} --> {tc(c['end_exclusive'])}\n"+'\n'.join(c['lines']) for c in cues)+'\n')
with (media/'film-photo-credits-v26.txt').open('a') as f:
 f.write('\nV41 illustrative solid shampoo bar and hand-washing footage (Pexels License: https://www.pexels.com/license/). Not actual brand production evidence.\n')
 for n,(id,size,sha) in sources.items():f.write(f'{n}: https://www.pexels.com/video/{id}/ | edited and graded\n')
s=s.replace('media/price-paradox-v40.mp4','media/price-paradox-v41.mp4').replace('content="cinematic-continuity-v40"','content="opening-cinema-v41"',1);p.write_text(s)
(media/'opening-cinema-v41.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_picture_frames':[[56,109],[109,138]],'captions':cues,'source_hashes':{n:v[2] for n,v in sources.items()},'audio_md5':ah(out).decode(),'note':'Two stock inserts, unchanged source words, phrase boundary adjusted using approximate ASR word timing. No independent human listening assessment.'},indent=2))
print('V41: 82 new moving frames, opening action and solid-bar closeup; two subtitle cues resegmented, every original word and synchronized audio preserved.')
