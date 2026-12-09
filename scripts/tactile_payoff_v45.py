from pathlib import Path
import sys,subprocess,tempfile,json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter,ImageEnhance
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v44.mp4';out=media/'price-paradox-v45.mp4'
assert 'hero-reveal-v44' in s and s.count('media/price-paradox-v44.mp4')==3
def run(a):subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(f)]))['streams'][0]
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
def pixels(f,count):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:v:0','-an','-frames:v',str(count),'-f','hash','-hash','sha256','-']).strip()
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
W,H=960,440
photo=ImageOps.exif_transpose(Image.open(media/'3dbc29b84f33b0bce1a2.jpg')).convert('RGB')
photo=ImageEnhance.Color(photo).enhance(.87)
Y,X=np.mgrid[0:H,0:W];rng=np.random.default_rng(45);noise=rng.normal(0,.85,(H,W))
light=np.clip(1-np.sqrt(((X-220)/760)**2+((Y-90)/500)**2),0,1)
bg=Image.fromarray(np.uint8(np.clip(np.array([43,36,26])+light[:,:,None]*np.array([105,95,75])+noise[:,:,None],0,255)),'RGB')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',46)
tilefont=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',34)
def centered(d,t,x,y,f=font,c=(49,40,28)):
 b=d.textbbox((0,0),t,font=f,anchor='ls');d.text((round(x-(b[0]+b[2])/2),round(y)),t,font=f,anchor='ls',fill=c)
def paper(w,h):
 a=np.array([231,218,192])+rng.normal(0,.9,(h,w,1))
 return Image.fromarray(np.uint8(np.clip(a,0,255)),'RGB')
stock=paper(352,170)
def place(im,obj,x,y,angle=0):
 obj=obj.convert('RGBA').rotate(angle,Image.Resampling.BICUBIC,expand=True)
 x=round(x-obj.width/2);y=round(y-obj.height/2)
 shadow=Image.new('RGBA',(W,H));d=ImageDraw.Draw(shadow)
 d.rounded_rectangle((x+5,y+7,x+obj.width+5,y+obj.height+7),radius=4,fill=(10,7,3,112))
 im=Image.alpha_composite(im,shadow.filter(ImageFilter.GaussianBlur(8)))
 im.alpha_composite(obj,(x,y));return im
def tile(ch):
 im=Image.new('RGBA',(49,57));d=ImageDraw.Draw(im)
 d.rounded_rectangle((1,1,47,55),radius=3,fill=(132,99,60),outline=(93,70,42))
 d.rounded_rectangle((1,1,45,50),radius=3,fill=(218,193,149),outline=(170,145,105))
 centered(d,ch,23,39,tilefont)
 return im
tiles={ch:tile(ch) for ch in set('AESOP')}
def frame(n):
 t=ease((n-758)/212);im=bg.copy().convert('RGBA')
 # Slow push on the existing product photograph; keep all objects legible.
 ww=round(510+18*t);hh=round(440+16*t)
 ph=ImageOps.fit(photo,(ww,hh),method=Image.Resampling.LANCZOS,centering=(.45,.43))
 ph=ImageOps.fit(ph,(510,440))
 a=np.tile(np.uint8(np.minimum(1,np.arange(510)/82)*255),(440,1))
 im.paste(ph,(450,0),Image.fromarray(a,'L'))
 # Paper slides in on the question, then the physical letters settle on it.
 entry=ease((n-758)/24);cy=220+48*(1-entry)
 label=stock.copy();d=ImageDraw.Draw(label)
 d.rectangle((9,9,342,160),outline=(162,144,117),width=1)
 d.line((22,34,329,34),fill=(171,155,131),width=1)
 d.line((22,136,329,136),fill=(171,155,131),width=1)
 if n<788:d.line((112,92,240,92),fill=(166,149,121),width=1)
 if n>=897:centered(d,'AESOP.',176,104)
 # On the last spoken word the loose type blocks become a printed label,
 # not a text screen. Before this moment the final spelling never appears.
 im=place(im,label,237,cy,-2*(1-entry))
 if 788<=n<897:
  # Keep a distinct word gap. E moves from above only on its spoken cue.
  letters=[('A',120),('S',215),('O',269),('A',323),('P',377)]
  for j,(ch,x) in enumerate(letters):
   f=ease((n-788-j*2)/14)
   if f<=0:continue
   obj=tiles[ch];im=place(im,obj,x,cy+5-48*(1-f),-5*(1-f))
  if n>=828:
   f=ease((n-828)/17)
   im=place(im,tiles['E'],171,cy+5-112*(1-f),8*(1-f))
  if n>=857:
   # A subtle moving shadow indicates the type is being pressed.
   sh=Image.new('RGBA',(W,H));dd=ImageDraw.Draw(sh)
   x=60+350*ease((n-857)/39)
   dd.ellipse((x-95,cy-90,x+95,cy+95),fill=(24,18,10,35))
   im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(22)))
 # Keep the final printed label and bottle together through the end card.
 # Fade only after the last syllable. No premature brand reveal.
 if n>=951:im=Image.blend(im,Image.new('RGBA',(W,H),(28,25,20,255)),.85*ease((n-951)/19))
 return im.convert('RGB').resize((1920,880),Image.Resampling.LANCZOS)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);folder=root/'frames';folder.mkdir()
 for n in range(758,971):frame(n).save(folder/f'{n-758:04d}.jpg',quality=96,subsampling=0)
 run(['-i',base,'-map','0:v:0','-an','-c:v','copy','-f','segment','-segment_times','37.9','-reset_timestamps','1',root/'seg-%d.mp4'])
 assert [int(probe(root/f'seg-{i}.mp4')['nb_frames']) for i in range(2)]==[758,213]
 tail=root/'tail.mp4'
 run(['-ss','37.9','-i',base,'-framerate','20','-i',folder/'%04d.jpg','-filter_complex_threads','2','-filter_complex','[0:v][1:v]overlay=0:0:shortest=1[v]','-map','[v]','-an','-frames:v','213','-c:v','libx264','-threads','2','-preset','fast','-crf','14','-profile:v','high','-level:v','4.0','-pix_fmt','yuv420p','-r','20',tail])
 assert int(probe(tail)['nb_frames'])==213
 (root/'list.txt').write_text("file 'seg-0.mp4'\nduration 37.9\nfile 'tail.mp4'\n")
 joined=root/'joined.mp4'
 run(['-f','concat','-safe','0','-i',root/'list.txt','-map','0:v:0','-c:v','copy',joined])
 run(['-i',joined,'-i',base,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',out])
v=probe(out)
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05,v
assert ah(base)==ah(out) and pixels(base,758)==pixels(out,758)
ts=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(out)]))['frames']
assert len(ts)==971 and all(abs(float(x['best_effort_timestamp_time'])-i/20)<.001 for i,x in enumerate(ts))
s=s.replace('media/price-paradox-v44.mp4','media/price-paradox-v45.mp4').replace('content="hero-reveal-v44"','content="tactile-payoff-v45"',1);p.write_text(s)
(media/'tactile-payoff-v45.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_picture_frames':[758,971],'unchanged_decoded_frames':758,'audio_md5':ah(out).decode(),'method':'Moving physical letter tiles, printed-label reveal on the final spoken cue, existing product photograph and continuous closing fade. All subtitle timing and original audio retained. Satirical naming sequence, not actual brand history.'},indent=2))
print('V45: 213 redesigned finale frames; 758 exactly preserved decoded frames; unchanged audio and exact 20fps timeline.')
