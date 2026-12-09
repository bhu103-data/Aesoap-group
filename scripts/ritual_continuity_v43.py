from pathlib import Path
import sys,subprocess,tempfile,json,hashlib,urllib.request,math
from PIL import Image,ImageOps,ImageEnhance,ImageFilter
import numpy as np
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v42.mp4';out=media/'price-paradox-v43.mp4'
assert 'product-matchcut-v42' in s and s.count('media/price-paradox-v42.mp4')==3
def run(args):subprocess.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(f)]))['streams'][0]
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
def pixels(f,start=0,count=None):
 cmd=['ffmpeg','-v','error','-ss',str(start),'-i',str(f),'-map','0:v:0','-an']
 if count is not None:cmd+=['-frames:v',str(count)]
 return subprocess.check_output(cmd+['-f','hash','-hash','sha256','-']).strip()
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);rain=root/'rain.mp4';local=Path('/tmp/aesop-v40/rain.mp4')
 if local.is_file():rain.write_bytes(local.read_bytes())
 else:
  url='https://videos.pexels.com/video-files/5726220/5726220-hd_1920_1080_30fps.mp4'
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=40) as r:rain.write_bytes(r.read())
 assert hashlib.sha256(rain.read_bytes()).hexdigest()=='a2a379f8f946fbff5a952aca9f0cc2e5a3de83dd937f18f65a5239af731ec822'
 folder=root/'frames';folder.mkdir()
 # Extend the same live-action leaf shot without replaying its earlier frames.
 grade='eq=saturation=0.83:contrast=1.018:brightness=-0.012,colorbalance=rs=.008:bs=-.012:rm=.007:bm=-.008:rh=.003:bh=-.005,vignette=angle=PI/12'
 run(['-ss','3.5','-i',rain,'-vf','fps=20,scale=1920:1080:flags=lanczos,crop=1920:880:0:100,setsar=1,'+grade,'-frames:v','48',folder/'raw-%04d.png'])
 hero=ImageOps.exif_transpose(Image.open(media/'01f76a5892d6052b5eab.jpg')).convert('RGB')
 hero=ImageEnhance.Color(hero).enhance(.87)
 Y,X=np.mgrid[0:880,0:1920]
 # Soft practical-light movement over the surrounding stone-colored field,
 # not a moving text card or an invented claim about ingredients.
 def product(t):
  w=round(1450+18*ease(t));h=round(hero.height*w/hero.width)
  im=hero.resize((w,h),Image.Resampling.LANCZOS);top=(h-880)//2
  im=im.crop((0,top,w,top+880))
  bg=Image.new('RGB',(1920,880),(94,78,59))
  a=np.minimum(np.arange(w),np.arange(w)[::-1]);mask=Image.fromarray(np.tile(np.uint8(np.minimum(a/100,1)*255),(880,1)),'L')
  bg.paste(im,((1920-w)//2,0),mask)
  # Subtle projected leaf-shadow movement confined to the outer backdrop.
  arr=np.asarray(bg).astype(np.float32)
  light=1-.13*np.exp(-((X-(180+65*ease(t)))/320)**2)*(.5+.5*np.cos(Y*.018+X*.005+1.1*t))
  light-=.07*np.exp(-((X-1730)/310)**2)*(.5+.5*np.cos(Y*.016-X*.008-t))
  return Image.fromarray(np.uint8(np.clip(arr*light[:,:,None],0,255)),'RGB')
 # 30.25–32.65: real rainfall; last eight frames dissolve into the
 # product, then hold the photographed bottle through "niche brand".
 for n in range(92):
  if n<40:im=Image.open(folder/f'raw-{n+1:04d}.png').convert('RGB')
  elif n<48:im=Image.blend(Image.open(folder/f'raw-{n+1:04d}.png').convert('RGB'),product(0),ease((n-39)/8))
  else:im=product((n-48)/43)
  im.save(folder/f'edit-{n:04d}.png')
 # Split at existing keyframes. Only the middle GOP range is encoded.
 run(['-i',base,'-map','0:v:0','-an','-c:v','copy','-f','segment','-segment_times','25.75,37.9','-reset_timestamps','1',root/'seg-%d.mp4'])
 assert [int(probe(root/f'seg-{i}.mp4')['nb_frames']) for i in range(3)]==[515,243,213]
 mid=root/'mid.mp4'
 run(['-ss','25.75','-i',base,'-framerate','20','-i',folder/'edit-%04d.png','-filter_complex_threads','2','-filter_complex',"[1:v]setpts=PTS-STARTPTS+90/(20*TB)[p];[0:v][p]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,4.5)*lt(t,9.1)'[v]",'-map','[v]','-an','-frames:v','243','-c:v','libx264','-threads','2','-preset','slow','-crf','14','-profile:v','high','-level:v','4.0','-pix_fmt','yuv420p','-r','20',mid])
 assert int(probe(mid)['nb_frames'])==243
 (root/'list.txt').write_text("file 'seg-0.mp4'\nduration 25.75\nfile 'mid.mp4'\nduration 12.15\nfile 'seg-2.mp4'\n")
 joined=root/'joined.mp4'
 run(['-f','concat','-safe','0','-i',root/'list.txt','-map','0:v:0','-c:v','copy',joined])
 run(['-i',joined,'-i',base,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',out])
v=probe(out)
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05,v
assert ah(base)==ah(out)
assert pixels(base,0,515)==pixels(out,0,515),'prefix pixels differ'
assert pixels(base,37.9)==pixels(out,37.9),'tail pixels differ'
ts=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(out)]))['frames']
assert len(ts)==971 and all(abs(float(x['best_effort_timestamp_time'])-i/20)<.001 for i,x in enumerate(ts))
s=s.replace('media/price-paradox-v42.mp4','media/price-paradox-v43.mp4').replace('content="product-matchcut-v42"','content="ritual-continuity-v43"',1);p.write_text(s)
(media/'ritual-continuity-v43.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_picture_frames':[605,697],'encoded_frames':243,'unchanged_decoded_frames':728,'audio_md5':ah(out).decode(),'prefix_sha256':pixels(out,0,515).decode(),'tail_sha256':pixels(out,37.9).decode(),'method':'Continued real rain footage, soft photographic amber-bottle reveal and animated practical-light treatment. All remaining caption timing and original audio retained. Illustrative footage, not actual brand ingredient evidence.'},indent=2))
print('V43: 92 revised picture frames, 728 unchanged decoded frames, identical audio and exact 20fps timeline.')
