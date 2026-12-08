from pathlib import Path
import sys,subprocess,tempfile,json,hashlib,urllib.request,math
from PIL import Image,ImageOps,ImageEnhance
import numpy as np
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v41.mp4';out=media/'price-paradox-v42.mp4'
assert 'opening-cinema-v41' in s and s.count('media/price-paradox-v41.mp4')==3
def run(args):subprocess.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
def pixels(f,start=0):
 # Hash every decoded frame in the unchanged tail, not just sample frames.
 return subprocess.check_output(['ffmpeg','-v','error','-ss',str(start),'-i',str(f),'-map','0:v:0','-an','-f','hash','-hash','sha256','-']).strip()
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(f)]))['streams'][0]
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);pump=root/'pump.mp4';local=Path('/tmp/aesop-v33/pump.mp4')
 if local.is_file():pump.write_bytes(local.read_bytes())
 else:
  url='https://videos.pexels.com/video-files/7250828/7250828-hd_720_1280_50fps.mp4'
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=40) as r:pump.write_bytes(r.read())
 assert hashlib.sha256(pump.read_bytes()).hexdigest()=='82b13fc2ba11bcaa43ef1e0b6dae1d4c45477cda88bce7c18086ba18d3fb5789'
 # Replace the old split-screen with a single image: actual dispenser
 # action, followed by a match-dissolve into the amber concept product.
 # Both are illustrative, not actual brand manufacturing footage.
 folder=root/'frames';folder.mkdir()
 run(['-ss','2.2','-i',pump,'-vf','fps=20,crop=720:330:0:385,scale=1920:880:flags=lanczos,setsar=1,eq=saturation=0.8:brightness=-0.035:contrast=1.04,colorbalance=rs=.012:bs=-.015:rm=.008:bm=-.01','-frames:v','27',folder/'raw-%04d.png'])
 hero=ImageOps.exif_transpose(Image.open(media/'01f76a5892d6052b5eab.jpg')).convert('RGB')
 hero=ImageEnhance.Color(hero).enhance(.88)
 def product(t):
  # 2% camera advance, full-width photographic composition.
  zoom=1+.025*t;w,h=hero.size;target=1920/880
  cw=min(w,h*target)/zoom;ch=cw/target
  # Center the bottle without losing the pump or the base.
  x=(w-cw)/2;y=(h-ch)*.52
  im=hero.crop((round(x),round(y),round(x+cw),round(y+ch))).resize((1920,880),Image.Resampling.LANCZOS)
  return im
 for n in range(50):
  if n<20:im=Image.open(folder/f'raw-{n+1:04d}.png').convert('RGB')
  elif n<27:
   f=(n-19)/7;f=f*f*(3-2*f)
   im=Image.blend(Image.open(folder/f'raw-{n+1:04d}.png').convert('RGB'),product(0),f)
  else:im=product((n-27)/22)
  im.save(folder/f'edit-{n:04d}.png')
 # The existing 9.4s cut is an IDR/keyframe. Only the first GOP is
 # encoded; the rest of the video bitstream and all audio are copied.
 head=root/'head.mp4';tail=root/'tail.mp4';joined=root/'joined.mp4'
 run(['-i',base,'-framerate','20','-i',folder/'edit-%04d.png','-filter_complex_threads','2','-filter_complex',"[1:v]setpts=PTS-STARTPTS+138/(20*TB)[p];[0:v][p]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,6.9)*lt(t,9.4)'[v]",'-map','[v]','-an','-frames:v','188','-c:v','libx264','-threads','2','-preset','slow','-crf','14','-profile:v','high','-level:v','4.0','-pix_fmt','yuv420p','-r','20',head])
 run(['-ss','9.4','-i',base,'-map','0:v:0','-an','-c:v','copy',tail])
 assert int(probe(head)['nb_frames'])==188 and int(probe(tail)['nb_frames'])==783
 (root/'list.txt').write_text("file 'head.mp4'\nduration 9.4\nfile 'tail.mp4'\n")
 run(['-f','concat','-safe','0','-i',root/'list.txt','-map','0:v:0','-c:v','copy',joined])
 run(['-i',joined,'-i',base,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',out])
v=probe(out)
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05,v
assert ah(base)==ah(out)
assert pixels(base,9.4)==pixels(out,9.4),'Unchanged tail differs after splice'
s=s.replace('media/price-paradox-v41.mp4','media/price-paradox-v42.mp4').replace('content="opening-cinema-v41"','content="product-matchcut-v42"',1);p.write_text(s)
(media/'product-matchcut-v42.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_picture_frames':[138,188],'encoded_frames':188,'unchanged_decoded_frames':783,'audio_md5':ah(out).decode(),'tail_sha256':pixels(out,9.4).decode(),'method':'Dispenser footage to photographic product reveal; untouched tail stream-copied and decoded hashes compared. Original captions and audio retained. No restoration of previously lost detail claimed.'},indent=2))
print('V42: single-image product transformation; 783/971 decoded video frames exactly preserved, original audio unchanged.')
