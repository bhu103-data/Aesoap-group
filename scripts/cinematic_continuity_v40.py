from pathlib import Path
import sys,subprocess,tempfile,json,hashlib,urllib.request,time
site=Path(sys.argv[1]).resolve();p=site/'index.html';s=p.read_text();media=site/'media'
base=media/'price-paradox-v39.mp4';out=media/'price-paradox-v40.mp4'
assert 'cinematic-finish-v39' in s and s.count('media/price-paradox-v39.mp4')==3
sources={
 'parcel':('7855142','hd_1920_1080_25fps','2f2e5383c39ccb17b1481b3692a784b83fcd1ce4e4982d8fa5bf136b7fc7ae97'),
 'phone':('6279142','hd_1920_1080_30fps','4ee3fd67c651d2a744859333447c044a9c14e31e0d6a53ee9d297d83e1b2be33'),
 'rain':('5726220','hd_1920_1080_30fps','a2a379f8f946fbff5a952aca9f0cc2e5a3de83dd937f18f65a5239af731ec822')
}
def acquire(name,dest):
 i,size,sha=sources[name];url=f'https://videos.pexels.com/video-files/{i}/{i}-{size}.mp4'
 local=Path('/tmp/aesop-v40')/(name+'.mp4')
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
# The visual arc remains a satire: real-world packaging, scrolling and rain
# are illustrative, not verified brand operations or ingredient evidence.
# Intercut real texture with the established animated visual metaphors.
shots=[('parcel',438,486,2.3),('phone',515,549,1.6),('rain',557,605,1.1)]
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 for n in sources:acquire(n,root/(n+'.mp4'))
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base)]
 for n,a,b,start in shots:cmd+=['-ss',str(start),'-i',str(root/(n+'.mp4'))]
 grade='eq=saturation=0.83:contrast=1.018:brightness=-0.012,colorbalance=rs=.008:bs=-.012:rm=.007:bm=-.008:rh=.003:bh=-.005,vignette=angle=PI/12'
 g=[];last='[0:v]'
 for i,(name,a,b,start) in enumerate(shots,1):
  # The lower 200px of the inherited master are intentionally untouched.
  g.append(f'[{i}:v]fps=20,scale=1920:1080:flags=lanczos,crop=1920:880:0:100,setsar=1,{grade},trim=end_frame={b-a},setpts=PTS-STARTPTS+{a}/(20*TB)[p{i}]')
  dst=f'[v{i}]';g.append(f"{last}[p{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,{a/20})*lt(t,{b/20})'{dst}");last=dst
 cmd+=['-filter_complex',';'.join(g),'-map',last,'-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
with (media/'film-photo-credits-v26.txt').open('a') as f:
 f.write('\nV40 illustrative moving footage (Pexels License: https://www.pexels.com/license/). Not actual brand operations, endorsements, or ingredient evidence.\n')
 for n,(i,size,sha) in sources.items():f.write(f'{n}: https://www.pexels.com/video/{i}/ | edited and graded\n')
s=s.replace('media/price-paradox-v39.mp4','media/price-paradox-v40.mp4').replace('content="cinematic-finish-v39"','content="cinematic-continuity-v40"',1);p.write_text(s)
(media/'cinematic-continuity-v40.json').write_text(json.dumps({'duration':48.55,'fps':20,'shots':shots,'source_hashes':{n:v[2] for n,v in sources.items()},'audio_md5':ah(out).decode(),'captions':'Inherited V39 original words and onsets, 28 cues; no new subtitle retiming','method':'Intercut actual stock action with existing object animation, preserving three-act narrative.'},indent=2))
print('V40: 130 frames / 6.50 seconds of new live action, original V39 caption timing and synchronized audio preserved.')
