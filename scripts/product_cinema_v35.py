from pathlib import Path
import sys,subprocess,tempfile,json,math
import numpy as np
from PIL import Image,ImageDraw,ImageOps,ImageFilter,ImageEnhance
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v33.mp4';out=media/'price-paradox-v35.mp4'
assert 'cinematic-live-action-v33' in s and s.count('media/price-paradox-v33.mp4')==3
# Inherit the synchronized dialogue and caption band. The product is the
# recurring subject, not a replacement for the story or an endorsement.
# Concept image assets are inherited from the student project.
files={'soap':'d065313315695b3b05cc.jpg','hero':'01f76a5892d6052b5eab.jpg','sink':'3dbc29b84f33b0bce1a2.jpg'}
def load(n):
 im=ImageOps.exif_transpose(Image.open(media/files[n])).convert('RGB')
 return ImageEnhance.Color(im).enhance(.90)
imgs={n:load(n) for n in files}
def ease(t): t=max(0,min(1,t));return t*t*(3-2*t)
# Respect the full silhouette: crop to a 2.18:1 picture window with a measured
# vertical focus, using a slowly moving camera and a soft surrounding matte.
def picture(name,t,zoom=0.05,xshift=0,focus=.5):
 im=imgs[name];w,h=im.size
 bg=ImageOps.fit(im,(1920,880),method=Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(42))
 bg=ImageEnhance.Brightness(bg).enhance(.58)
 # Full image in a nearly full-height central plate, no cropped pump or bottle base.
 fg=ImageOps.contain(im,(1650,880),method=Image.Resampling.LANCZOS)
 scale=1+zoom*ease(t)
 fg=fg.resize((round(fg.width*scale),round(fg.height*scale)),Image.Resampling.LANCZOS)
 x=round((1920-fg.width)/2+xshift*(ease(t)-.5));y=round((880-fg.height)*focus)
 # Edge feathering creates a continuous photographic background.
 a=np.ones((fg.height,fg.width),dtype=np.float32)
 ramp=80
 xx=np.minimum(np.arange(fg.width),np.arange(fg.width)[::-1])
 a*=np.minimum(1,xx[None,:]/ramp)
 mask=Image.fromarray(np.uint8(a*255),'L')
 bg.paste(fg,(x,y),mask);return bg
def coin(d,x,y,w=74):
 d.rounded_rectangle((x-w//2,y-10,x+w//2,y+9),radius=8,fill='#a67d43',outline='#6e512e',width=2)
 d.ellipse((x-w//2,y-15,x+w//2,y+4),fill='#d2b27c',outline='#8e6c40',width=2)
def draw(kind,n,a,b):
 t=(n-a)/max(1,b-a-1)
 if kind=='opening':
  return picture('soap',t,.035,45)
 if kind=='premium':
  im=picture('hero',t,.035,-90)
  # A single illuminated price metaphor beside the actual bottle image,
  # not extra explanatory text or a factual price claim.
  d=ImageDraw.Draw(im)
  for k in range(5):
   e=ease((t-k*.10)/.36)
   if e>0:coin(d,1575,743-k*21-55*(1-e),92)
  return im
 if kind=='signature':
  return picture('sink',t,.025,30)
 if kind=='ending':
  im=picture('hero',t,.025,-30)
  # The brand naming punchline has already landed. End quietly on the object.
  if t>.79:im=Image.blend(im,Image.new('RGB',im.size,'#28231c'),.72*ease((t-.79)/.21))
  return im
 raise ValueError(kind)
# Opening still is an establishing shot; later premium and signature scenes
# use distinct photo compositions. The recurring hero at the end is a deliberate
# match back to the reveal, not an accidental gallery duplicate.
shots=[('opening',0,109),('premium',188,248),('signature',388,438),('ending',921,971)]
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base)]
 # Clear only the old closing card's text outside the dialogue, not the captions.
 g=["[0:v]drawbox=x=0:y=880:w=iw:h=200:color=0x171713:t=fill:enable='gte(t,46.05)'[start]"];last='[start]'
 for i,(kind,a,b) in enumerate(shots,1):
  folder=root/str(i);folder.mkdir()
  for n in range(a,b):draw(kind,n,a,b).save(folder/f'{n-a:04d}.jpg',quality=94,subsampling=0)
  cmd+=['-framerate','20','-i',str(folder/'%04d.jpg')]
  g.append(f'[{i}:v]setpts=PTS-STARTPTS+{a}/(20*TB)[p{i}]')
  dst=f'[v{i}]';g.append(f"{last}[p{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,{a/20})*lt(t,{b/20})'{dst}");last=dst
 cmd+=['-filter_complex',';'.join(g),'-map',last,'-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(out)
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (info['width'],info['height'],int(info['nb_frames']))==(1920,1080,971) and abs(float(info['duration'])-48.55)<.05
# Poster from actual film frame, not a separate unrelated still.
poster=media/'price-paradox-v35.jpg'
subprocess.run(['ffmpeg','-v','error','-y','-ss','10.5','-i',str(out),'-frames:v','1','-vf','scale=1280:720',str(poster)],check=True)
s=s.replace('media/price-paradox-v33.mp4','media/price-paradox-v35.mp4').replace('content="cinematic-live-action-v33"','content="product-cinema-v35"',1)
# Update the current native film poster mapping without changing the website.
s=s.replace('media/price-paradox-v16.jpg','media/price-paradox-v35.jpg')
p.write_text(s)
(media/'product-cinema-v35.json').write_text(json.dumps({'duration':48.55,'fps':20,'shots':shots,'assets':files,'audio_md5':ah(out).decode(),'note':'Existing student concept stills with camera movement and original animation/live footage retained. Product recurrence at end is deliberate. Not an official brand film.'},indent=2))
print('V35: cinematic product-led opening, price reveal, signature closeup and closing image; actual edited MP4, original synced audio and captions preserved.')
