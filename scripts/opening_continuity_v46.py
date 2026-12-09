from pathlib import Path
import sys,subprocess,tempfile,json,hashlib,urllib.request
from PIL import Image,ImageDraw,ImageFont
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v45.mp4';out=media/'price-paradox-v46.mp4'
assert 'tactile-payoff-v45' in s and s.count('media/price-paradox-v45.mp4')==3
def run(a):subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(f)]))['streams'][0]
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
def pixels(f):return subprocess.check_output(['ffmpeg','-v','error','-ss','9.4','-i',str(f),'-map','0:v:0','-an','-f','hash','-hash','sha256','-']).strip()
cues=json.loads((media/'opening-cinema-v41.json').read_text())['captions']
assert cues[0]['text']=='All right, mate.' and cues[1]['text']=="We're gonna be rich."
# Approximate existing source ASR: 2.50 / 3.38 seconds. Do not rewrite the dialogue.
cues[0].update(start_frame=50,end_exclusive=68)
cues[1].update(start_frame=68)
for c in cues:c['cps']=round(len(c['text'])*20/(c['end_exclusive']-c['start_frame']),1)
assert all(a['end_exclusive']<=b['start_frame'] for a,b in zip(cues,cues[1:]))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',60)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
def caption(file,lines):
 im=Image.new('RGB',(1920,200),'#191815');d=ImageDraw.Draw(im)
 def line(t,f,y,color):
  b=d.textbbox((0,0),t,font=f,anchor='ls');x=(1920-(b[2]-b[0]))//2-b[0]
  d.text((x,y),t,font=f,anchor='ls',fill=color)
 for t,y in zip(lines,[128] if len(lines)==1 else [60,128]):line(t,font,y,'#f7f5ed')
 line('Illustrative satire · Not actual brand history, pricing or customer data.',small,180,'#d7cdbd')
 im.save(file)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);src=root/'soap.mp4';local=Path('/tmp/aesop-v41/soap.mp4')
 if local.is_file():src.write_bytes(local.read_bytes())
 else:
  url='https://videos.pexels.com/video-files/7250832/7250832-hd_720_1280_50fps.mp4'
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=40) as r:src.write_bytes(r.read())
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='c755c80161ff444379b22d2a10161331d4d547f6c09416e973f3997ca9ea4e27'
 for i,c in enumerate(cues[:2]):caption(root/f'c{i}.png',c['lines'])
 for n in range(50,89):(root/f'{n-50:04d}.png').symlink_to(root/('c0.png' if n<68 else 'c1.png'))
 # The same verified stock shot is now used in a continuous single-image close-up
 # instead of the former side-by-side diagram. Illustrative solid shampoo bar.
 grade='eq=saturation=0.83:contrast=1.025:brightness=-0.025,colorbalance=rs=.012:bs=-.018:rm=.008:bm=-.012:rh=.004:bh=-.006'
 g=[f'[1:v]fps=20,crop=720:330:0:445,scale=1920:880:flags=lanczos,setsar=1,{grade},vignette=angle=PI/12,trim=end_frame=29,setpts=PTS-STARTPTS+109/(20*TB)[soap]',"[0:v][soap]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,5.45)*lt(t,6.9)'[v1]",'[2:v]setpts=PTS-STARTPTS+50/(20*TB)[c]',"[v1][c]overlay=0:880:eof_action=pass:repeatlast=0:enable='gte(t,2.5)*lt(t,4.45)'[v]"]
 head=root/'head.mp4';tail=root/'tail.mp4';joined=root/'joined.mp4'
 run(['-i',base,'-ss','2.0','-i',src,'-framerate','20','-i',root/'%04d.png','-filter_complex_threads','2','-filter_complex',';'.join(g),'-map','[v]','-an','-frames:v','188','-c:v','libx264','-threads','2','-preset','fast','-crf','14','-profile:v','high','-level:v','4.0','-pix_fmt','yuv420p','-r','20',head])
 run(['-ss','9.4','-i',base,'-map','0:v:0','-an','-c:v','copy',tail])
 assert int(probe(head)['nb_frames'])==188 and int(probe(tail)['nb_frames'])==783
 (root/'list.txt').write_text("file 'head.mp4'\nduration 9.4\nfile 'tail.mp4'\n")
 run(['-f','concat','-safe','0','-i',root/'list.txt','-map','0:v:0','-c:v','copy',joined])
 run(['-i',joined,'-i',base,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',out])
v=probe(out)
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
assert ah(base)==ah(out) and pixels(base)==pixels(out)
ts=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(out)]))['frames']
assert len(ts)==971 and all(abs(float(x['best_effort_timestamp_time'])-i/20)<.001 for i,x in enumerate(ts))
def tc(n):
 ms=n*50;h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);sec,ms=divmod(ms,1000)
 return f'{h:02}:{m:02}:{sec:02}.{ms:03}'
(media/'price-paradox-v46.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f"{tc(c['start_frame'])} --> {tc(c['end_exclusive'])}\n"+'\n'.join(c['lines']) for c in cues)+'\n')
s=s.replace('media/price-paradox-v45.mp4','media/price-paradox-v46.mp4').replace('content="tactile-payoff-v45"','content="opening-continuity-v46"',1);p.write_text(s)
(media/'opening-continuity-v46.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_picture_frames':[109,138],'unchanged_decoded_frames':783,'captions':cues,'audio_md5':ah(out).decode(),'note':'Existing illustrative stock shot reframed as a continuous closeup. Two caption starts adjusted using approximate source ASR; spoken words and original audio preserved. No independent listening review.'},indent=2))
print('V46: continuous solid-bar closeup; opening caption timing refined; 783 exact decoded frames preserved.')
