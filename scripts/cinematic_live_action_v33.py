from pathlib import Path
import sys,subprocess,tempfile,json,hashlib,urllib.request,time
site=Path(sys.argv[1]).resolve();p=site/'index.html';s=p.read_text();media=site/'media'
base=media/'price-paradox-v32.mp4';out=media/'price-paradox-v33.mp4'
assert 'cinematic-structure-v32' in s and s.count('media/price-paradox-v32.mp4')==3
sources={
 'pump':('7250828','hd_720_1280_50fps','82b13fc2ba11bcaa43ef1e0b6dae1d4c45477cda88bce7c18086ba18d3fb5789','Sarah Chai'),
 'matcha':('5976242','hd_1080_2048_30fps','0ad5dcea4fdef9147a0ef67efe97edabab799f68ac6f0e254b4fa2291bf68af0','Roman Odintsov'),
 'fitness':('8893536','hd_1080_2048_24fps','c63aa6fc1005adc58e96e76f77407f81bd14185d01ea4efca3f4ea4f8936cc65','Jill Burrow'),
 'wash':('5422179','hd_1280_720_50fps','bb480a50e27907c2c1138b2e64e51f2e4a3a5de7c14975535567c8a2d5718a83','Kaboompics')
}
def acquire(name,dest):
 i,size,sha,author=sources[name];url=f'https://videos.pexels.com/video-files/{i}/{i}-{size}.mp4'
 local=Path('/tmp/aesop-v33')/(name+'.mp4')
 if local.is_file():dest.write_bytes(local.read_bytes())
 else:
  for attempt in range(3):
   try:
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req,timeout=30) as response:dest.write_bytes(response.read())
    break
   except Exception:
    if attempt==2:raise
    time.sleep(2*(attempt+1))
 assert hashlib.sha256(dest.read_bytes()).hexdigest()==sha,name
# Preserve 3-act structure and original speech alignment. New live footage is
# illustrative, not evidence of real Aesop manufacturing, users or HYROX endorsement.
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 for n in sources:acquire(n,root/(n+'.mp4'))
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base)]
 # Select distinct moving portions of the verified clips.
 for name,start in [('pump',2.2),('matcha',2.0),('fitness',2.0),('wash',2.0)]:
  cmd+=['-ss',str(start),'-i',str(root/(name+'.mp4'))]
 grade='eq=saturation=0.88:contrast=1.025:brightness=-0.012,colorbalance=rs=.012:bs=-.018:rm=.008:bm=-.014:rh=.004:bh=-.008'
 g=[
 # Put the actual refilling action in the original photo panel. The right
 # side retains the animated amber-bottle fill.
 f'[1:v]fps=20,scale=868:1544:flags=lanczos,crop=868:736:0:350,setsar=1,{grade},trim=end_frame=30,setpts=PTS-STARTPTS+158/(20*TB)[pump]',
 "[0:v][pump]overlay=60:72:eof_action=pass:repeatlast=0:enable='gte(t,7.9)*lt(t,9.4)'[v1]",
 # Two simultaneous complementary moving inserts for the single short cue.
 # Portrait crops retain hands/weights and use a dark matte rather than blur.
 f'[2:v]fps=20,scale=640:1214:flags=lanczos,crop=640:816:0:230,setsar=1,{grade},trim=end_frame=40,setpts=PTS-STARTPTS[m]',
 f'[3:v]fps=20,scale=640:1214:flags=lanczos,crop=640:816:0:180,setsar=1,{grade},trim=end_frame=40,setpts=PTS-STARTPTS[f]',
 '[m][f]hstack=inputs=2,pad=1920:880:320:32:color=0x28251e,setpts=PTS-STARTPTS+297/(20*TB)[pair]',
 "[v1][pair]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,14.85)*lt(t,16.85)'[v2]",
 # Live wash after the animated niche-brand bottle, then return to the
 # source naming joke. The original caption band is never overlaid.
 f'[4:v]fps=20,scale=1920:1080:flags=lanczos,crop=1920:880:0:100,setsar=1,{grade},trim=end_frame=61,setpts=PTS-STARTPTS+697/(20*TB)[wash]',
 "[v2][wash]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,34.85)*lt(t,37.9)'[v]"
 ]
 cmd+=['-filter_complex',';'.join(g),'-map','[v]','-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(out)
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (info['width'],info['height'],int(info['nb_frames']))==(1920,1080,971)
assert abs(float(info['duration'])-48.55)<.05
credits=media/'film-photo-credits-v26.txt'
with credits.open('a') as f:
 f.write('\nV33 additional illustrative moving footage (Pexels License: https://www.pexels.com/license/). Not brand endorsements or actual production evidence.\n')
 for n,(i,size,sha,author) in sources.items():f.write(f'{n}: {author} | https://www.pexels.com/video/{i}/ | edited, cropped and color graded\n')
s=s.replace('media/price-paradox-v32.mp4','media/price-paradox-v33.mp4').replace('content="cinematic-structure-v32"','content="cinematic-live-action-v33"',1);p.write_text(s)
(media/'cinematic-live-action-v33.json').write_text(json.dumps({'duration':48.55,'fps':20,'source_hashes':{n:v[2] for n,v in sources.items()},'live_action_frames':[[158,188],[297,337],[697,758]],'audio_md5':ah(out).decode(),'method':'Actual stock video, edited with original procedural object animations; original subtitle band retained'},indent=2))
print('V33: four verified live-action sources integrated in three cue-aligned visual sequences. 971 frames, original synchronized AAC stream.')
