from pathlib import Path
import sys,subprocess,tempfile,json,hashlib,urllib.request,time
site=Path(sys.argv[1]).resolve();p=site/'index.html';s=p.read_text();media=site/'media'
base=media/'price-paradox-v37.mp4';out=media/'price-paradox-v38.mp4'
assert 'buyer-hesitation-v37' in s and s.count('media/price-paradox-v37.mp4')==3
sources={
 'pay':('8830801','hd_1920_1080_25fps','5bb4b4d4e4ab420d67baf93f00d35437355a0ba8dd802cb20fa078a0a1f80e66','Kampus Production'),
 'shop':('7754528','hd_1920_1080_30fps','7b359cbb0f72d4883723f0a6d44a5a3326c9e6bb3c7ee93b306a883031c7a2d5','RDNE Stock project')
}
def acquire(name,dest):
 i,size,sha,author=sources[name];url=f'https://videos.pexels.com/video-files/{i}/{i}-{size}.mp4'
 local=Path('/tmp/aesop-v38')/(name+'.mp4')
 if local.is_file():dest.write_bytes(local.read_bytes())
 else:
  for attempt in range(3):
   try:
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=30) as r:dest.write_bytes(r.read())
    break
   except Exception:
    if attempt==2:raise
    time.sleep(2*(attempt+1))
 assert hashlib.sha256(dest.read_bytes()).hexdigest()==sha,name
# Match-on-action: the shadow reaches toward the bottle, then a real hand
# offers a card; the next shot shows a shopper comparing products.
# All clips are illustrative, never presented as actual brand customers.
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 for n in sources:acquire(n,root/(n+'.mp4'))
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base),'-ss','2.0','-i',str(root/'pay.mp4'),'-ss','2.0','-i',str(root/'shop.mp4')]
 grade='eq=saturation=0.77:contrast=1.025:brightness=-0.025,colorbalance=rs=.015:bs=-.023:rm=.012:bm=-.016:rh=.005:bh=-.008'
 g=[
 f'[1:v]fps=20,scale=1920:1080:flags=lanczos,crop=1920:880:0:100,setsar=1,{grade},trim=end_frame=24,setpts=PTS-STARTPTS+224/(20*TB)[pay]',
 "[0:v][pay]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,11.2)*lt(t,12.4)'[v1]",
 f'[2:v]fps=20,scale=1920:1080:flags=lanczos,crop=1920:880:0:100,setsar=1,{grade},trim=end_frame=49,setpts=PTS-STARTPTS+248/(20*TB)[shop]',
 "[v1][shop]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,12.4)*lt(t,14.85)'[v]"
 ]
 cmd+=['-filter_complex',';'.join(g),'-map','[v]','-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
with (media/'film-photo-credits-v26.txt').open('a') as f:
 f.write('\nV38 illustrative shopping and payment footage (Pexels License: https://www.pexels.com/license/). Not actual Aesop customers, sales or endorsements.\n')
 for n,(i,size,sha,author) in sources.items():f.write(f'{n}: {author} | https://www.pexels.com/video/{i}/ | edited and graded\n')
s=s.replace('media/price-paradox-v37.mp4','media/price-paradox-v38.mp4').replace('content="buyer-hesitation-v37"','content="buyer-montage-v38"',1);p.write_text(s)
(media/'buyer-montage-v38.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_frames':[[224,248],[248,297]],'sources':{n:v[2] for n,v in sources.items()},'audio_md5':ah(out).decode(),'method':'Real stock action follows the stylized price-question shot; target audience is illustrative, not observed brand demographics.'},indent=2))
print('V38: 73 new live-action frames, price question to payment to product selection; original synchronized audio, captions and finale retained.')
