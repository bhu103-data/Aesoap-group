from pathlib import Path
import sys,subprocess,tempfile,json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter,ImageEnhance
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v35.mp4';out=media/'price-paradox-v36.mp4'
assert 'product-cinema-v35' in s and s.count('media/price-paradox-v35.mp4')==3
# Keep all speech and the V31 corrected timeline. Turn the final naming
# joke into a physical label design rather than a full-screen text card.
W,H=960,440
im=ImageOps.exif_transpose(Image.open(media/'3dbc29b84f33b0bce1a2.jpg')).convert('RGB')
photo=ImageOps.fit(im,(505,440),method=Image.Resampling.LANCZOS,centering=(.44,.42))
photo=ImageEnhance.Color(photo).enhance(.84)
Y,X=np.mgrid[0:H,0:W];rng=np.random.default_rng(36);grain=rng.normal(0,.8,(H,W))
light=np.clip(1-np.sqrt(((X-190)/670)**2+((Y-95)/480)**2),0,1)
pix=np.array([49,40,29])+light[:,:,None]*np.array([104,92,72])+grain[:,:,None]
bg=Image.fromarray(np.uint8(np.clip(pix,0,255)),'RGB')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',43)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
def centered(d,t,x,y,f=font,color=(49,39,28)):
 box=d.textbbox((0,0),t,font=f,anchor='ls')
 d.text((round(x-(box[2]+box[0])/2),round(y)),t,font=f,anchor='ls',fill=color)
# Off-white paper and fine tactile grain; no additional words or subtitles.
paper=np.array([228,216,190])+rng.normal(0,.85,(170,350,1))
paper=Image.fromarray(np.uint8(np.clip(paper,0,255)),'RGB')
def shot(n):
 t=(n-758)/162;canvas=bg.copy()
 # Crop moves by a few pixels while preserving pump, neck and bottle.
 shift=round(8*ease(t));ph=photo.resize((505+shift,440+shift),Image.Resampling.LANCZOS)
 ph=ImageOps.fit(ph,(505,440),centering=(.5,.5))
 # Soft join into a photographed product close-up.
 alpha=np.repeat(np.uint8(np.minimum(1,np.arange(505)/85)*255)[None,:],440,axis=0)
 canvas.paste(ph,(455,0),Image.fromarray(alpha,'L'))
 # Physical card is introduced on the question, settles before the joke.
 entry=ease((n-758)/26);cx=239;cy=232+round(38*(1-entry))
 angle=-3+2*ease((n-758)/40)
 label=paper.copy();d=ImageDraw.Draw(label)
 d.rectangle((10,10,339,159),outline=(155,138,112),width=1)
 d.line((24,36,326,36),fill=(148,132,109),width=1)
 d.line((24,132,326,132),fill=(148,132,109),width=1)
 # Preserve the timing of the source dialogue and avoid revealing the pun early.
 if n>=788 and n<828:centered(d,'A SOAP',175,104)
 elif 828<=n<857:
  e=ease((n-828)/20)
  centered(d,'A',77,104);centered(d,'SOAP',226,104)
  # E is a separate movable printing tile that slides into the gap.
  x=130;y=104-47*(1-e)
  d.rounded_rectangle((x-18,y-40,x+18,y+7),radius=2,fill=(212,195,160),outline=(161,139,104))
  centered(d,'E',x,y)
 elif 857<=n<897:
  e=ease((n-857)/38)
  centered(d,'A',77+25*e,104);centered(d,'E',130+11*e,104)
  # Separate type blocks converge. Keep the final spelling for the last cue.
  centered(d,'SOAP',226-15*e,104)
 elif n>=897:centered(d,'AESOP.',175,104)
 else:
  # An empty label is the question's visual answer.
  d.line((112,102,238,102),fill=(163,143,114),width=1)
 card=label.convert('RGBA').rotate(angle,Image.Resampling.BICUBIC,expand=True)
 sh=Image.new('RGBA',(W,H));sd=ImageDraw.Draw(sh)
 sd.rounded_rectangle((cx-card.width//2+7,cy-card.height//2+9,cx+card.width//2+7,cy+card.height//2+9),radius=9,fill=(8,6,3,125))
 sh=sh.filter(ImageFilter.GaussianBlur(12))
 canvas=Image.alpha_composite(canvas.convert('RGBA'),sh)
 canvas.alpha_composite(card,(cx-card.width//2,cy-card.height//2))
 return canvas.convert('RGB').resize((1920,880),Image.Resampling.LANCZOS)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 for n in range(758,921):shot(n).save(root/f'{n-758:04d}.jpg',quality=95,subsampling=0)
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base),'-framerate','20','-i',str(root/'%04d.jpg'),'-filter_complex',"[1:v]setpts=PTS-STARTPTS+758/(20*TB)[p];[0:v][p]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,37.9)*lt(t,46.05)'[v]",'-map','[v]','-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
# Poster is the product-only end shot, before the fade, not a frame with dialogue.
poster=media/'price-paradox-v36.jpg'
subprocess.run(['ffmpeg','-v','error','-y','-ss','46.5','-i',str(out),'-frames:v','1','-vf','scale=1280:720',str(poster)],check=True)
s=s.replace('media/price-paradox-v35.mp4','media/price-paradox-v36.mp4').replace('content="product-cinema-v35"','content="physical-label-v36"',1).replace('media/price-paradox-v35.jpg','media/price-paradox-v36.jpg')
p.write_text(s)
(media/'physical-label-v36.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_frames':[758,921],'audio_md5':ah(out).decode(),'method':'Physical-paper concept animation with existing product photo; original punchline and synced caption area preserved; not a literal origin story'},indent=2))
print('V36: paper-label typography and moving type blocks in the naming reveal, actual product imagery, new clean poster; original synchronized audio and 971-frame timeline.')
