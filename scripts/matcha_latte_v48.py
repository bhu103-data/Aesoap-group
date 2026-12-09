from pathlib import Path
import sys,subprocess,tempfile,json,hashlib,urllib.request,time
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v47.mp4';out=media/'price-paradox-v48.mp4'
assert 'matcha-hyrox-v47' in s and s.count('media/price-paradox-v47.mp4')==3
sources={'latte':('5928820','download','ea6c77c367300d593e7c31b304f0a4cdb000e07d47b713df68f0a3bc25d521ee','Charlotte May')}
def run(a):subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(f)]))['streams'][0]
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
def pixels(f,start=0,count=None):
 cmd=['ffmpeg','-v','error','-ss',str(start),'-i',str(f),'-map','0:v:0','-an']
 if count is not None:cmd+=['-frames:v',str(count)]
 return subprocess.check_output(cmd+['-f','hash','-hash','sha256','-']).strip()
def acquire(n,dest):
 i,size,sha,author=sources[n];local=Path('/tmp/aesop-v48/candidate-0.mp4')
 if local.is_file():dest.write_bytes(local.read_bytes())
 else:
  url=f'https://www.pexels.com/download/video/{i}/'
  for attempt in range(3):
   try:
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=40) as r:dest.write_bytes(r.read())
    break
   except Exception:
    if attempt==2:raise
    time.sleep(2)
 assert hashlib.sha256(dest.read_bytes()).hexdigest()==sha
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 for n in sources:acquire(n,root/(n+'.mp4'))
 # Use the actual cafe iced matcha latte shot, not tea ceremony.
 # Only frames 297–317 change visually; the inherited sled shot remains.
 grade='eq=saturation=0.96:contrast=1.02:brightness=-0.008,colorbalance=rs=.006:bs=-.008'
 g=[f'[1:v]fps=20,crop=1664:762:128:150,scale=1920:880:flags=lanczos,setsar=1,{grade},trim=end_frame=21,setpts=PTS-STARTPTS+49/(20*TB)[latte]',
 "[0:v][latte]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,2.45)*lt(t,3.5)'[v]"]
 run(['-i',base,'-map','0:v:0','-an','-c:v','copy','-f','segment','-segment_times','12.4,19.4','-reset_timestamps','1',root/'seg-%d.mp4'])
 assert [int(probe(root/f'seg-{i}.mp4')['nb_frames']) for i in range(3)]==[248,140,583]
 mid=root/'mid.mp4'
 run(['-ss','12.4','-i',base,'-ss','3.0','-i',root/'latte.mp4','-filter_complex_threads','2','-filter_complex',';'.join(g),'-map','[v]','-an','-frames:v','140','-c:v','libx264','-threads','2','-preset','fast','-crf','14','-profile:v','high','-level:v','4.0','-pix_fmt','yuv420p','-r','20',mid])
 assert int(probe(mid)['nb_frames'])==140
 (root/'list.txt').write_text("file 'seg-0.mp4'\nduration 12.4\nfile 'mid.mp4'\nduration 7.0\nfile 'seg-2.mp4'\n")
 joined=root/'joined.mp4'
 run(['-f','concat','-safe','0','-i',root/'list.txt','-map','0:v:0','-c:v','copy',joined])
 run(['-i',joined,'-i',base,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',out])
v=probe(out)
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
assert ah(base)==ah(out)
assert pixels(base,0,248)==pixels(out,0,248) and pixels(base,19.4)==pixels(out,19.4)
ts=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(out)]))['frames']
assert len(ts)==971 and all(abs(float(x['best_effort_timestamp_time'])-i/20)<.001 for i,x in enumerate(ts))
with (media/'film-photo-credits-v26.txt').open('a') as f:
 f.write('\nV48 cafe iced matcha latte footage (Pexels License: https://www.pexels.com/license/). Illustrative lifestyle footage, not brand customer evidence.\n')
 for n,(i,size,sha,author) in sources.items():f.write(f'{n}: {author} | https://www.pexels.com/video/{i}/ | edited and graded\n')
s=s.replace('media/price-paradox-v47.mp4','media/price-paradox-v48.mp4').replace('content="matcha-hyrox-v47"','content="matcha-latte-v48"',1);p.write_text(s)
(media/'matcha-latte-v48.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_picture_frames':[[297,318]],'unchanged_decoded_frames':831,'audio_md5':ah(out).decode(),'sources':sources,'note':'Cafe iced matcha latte replaces tea ceremony; existing sled footage retained. All original captions and audio retained.'},indent=2))
print('V48: 21 revised frames, 831 unchanged decoded frames; original audio and exact 20fps timeline.')
