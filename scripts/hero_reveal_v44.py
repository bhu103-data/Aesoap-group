from pathlib import Path
import sys,subprocess,tempfile,json,math
from PIL import Image,ImageDraw,ImageOps,ImageEnhance,ImageFilter
import numpy as np
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v43.mp4';out=media/'price-paradox-v44.mp4'
assert 'ritual-continuity-v43' in s and s.count('media/price-paradox-v43.mp4')==3
def run(args):subprocess.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(f)]))['streams'][0]
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
def pixels(f,start=0,count=None):
 cmd=['ffmpeg','-v','error','-ss',str(start),'-i',str(f),'-map','0:v:0','-an']
 if count is not None:cmd+=['-frames:v',str(count)]
 return subprocess.check_output(cmd+['-f','hash','-hash','sha256','-']).strip()
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
W,H=960,440
source=ImageOps.exif_transpose(Image.open(media/'01f76a5892d6052b5eab.jpg')).convert('RGB')
# Use the actual existing student concept product as the hero. Unbranded
# abstract paper cartons represent a visual contrast, not competitor products.
source=ImageEnhance.Color(source).enhance(.88)
rng=np.random.default_rng(44)
def carton(w,h,col):
 im=Image.new('RGBA',(w+22,h+20));d=ImageDraw.Draw(im)
 d.polygon([(w,18),(w+19,3),(w+19,h),(w,h+17)],fill=tuple(int(c*.65) for c in col))
 d.polygon([(1,18),(20,3),(w+19,3),(w,18)],fill=tuple(min(255,int(c*1.12)) for c in col))
 arr=np.array(col)[None,None,:]+rng.normal(0,1.0,(h-1,w-1,1))+np.linspace(1.07,.87,w-1)[None,:,None]*6
 front=Image.fromarray(np.uint8(np.clip(arr,0,255)),'RGB')
 im.paste(front,(1,18));d=ImageDraw.Draw(im)
 d.line((2,19,2,h+15),fill=tuple(min(255,c+12) for c in col),width=1)
 d.line((12,h-5,w-10,h-5),fill=tuple(int(c*.86) for c in col),width=1)
 return im
boxes=[carton(102,259,(176,160,136)),carton(88,222,(202,190,168)),carton(90,236,(153,151,133)),carton(113,269,(189,176,153))]
def picture(n):
 t=n/50;e=ease(t)
 # The photo remains legible from start to finish, with a slow camera advance.
 w=round(960*(1+.018*e));h=round(source.height*w/source.width)
 im=source.resize((w,h),Image.Resampling.LANCZOS)
 x=(w-W)//2;y=round((h-H)*.52)
 bg=im.crop((x,y,x+W,y+H)).convert('RGBA')
 # Project moving shadows before compositing each carton, with distinct
 # depths and timing. No labels or fictitious competitor branding.
 for i,(x0,x1,y0) in enumerate([(280,-118,110),(365,70,131),(520,770,121),(608,1000,105)]):
  f=ease((t-i*.045)/.82)
  x=round(x0+(x1-x0)*f);y=round(y0+7*f)
  box=boxes[i]
  shade=Image.new('RGBA',(W,H));d=ImageDraw.Draw(shade)
  d.ellipse((x-12,y+box.height-26,x+box.width+32,y+box.height+16),fill=(23,18,11,95))
  bg=Image.alpha_composite(bg,shade.filter(ImageFilter.GaussianBlur(13)))
  bg.alpha_composite(box,(x,y))
 return bg.convert('RGB').resize((1920,880),Image.Resampling.LANCZOS)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);folder=root/'frames';folder.mkdir()
 for n in range(51):picture(n).save(folder/f'{n:04d}.png')
 run(['-i',base,'-map','0:v:0','-an','-c:v','copy','-f','segment','-segment_times','12.4,19.4','-reset_timestamps','1',root/'seg-%d.mp4'])
 assert [int(probe(root/f'seg-{i}.mp4')['nb_frames']) for i in range(3)]==[248,140,583]
 mid=root/'mid.mp4'
 run(['-ss','12.4','-i',base,'-framerate','20','-i',folder/'%04d.png','-filter_complex_threads','2','-filter_complex',"[1:v]setpts=PTS-STARTPTS+89/(20*TB)[p];[0:v][p]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,4.45)*lt(t,7)'[v]",'-map','[v]','-an','-frames:v','140','-c:v','libx264','-threads','2','-preset','slow','-crf','14','-profile:v','high','-level:v','4.0','-pix_fmt','yuv420p','-r','20',mid])
 assert int(probe(mid)['nb_frames'])==140
 (root/'list.txt').write_text("file 'seg-0.mp4'\nduration 12.4\nfile 'mid.mp4'\nduration 7.0\nfile 'seg-2.mp4'\n")
 joined=root/'joined.mp4'
 run(['-f','concat','-safe','0','-i',root/'list.txt','-map','0:v:0','-c:v','copy',joined])
 run(['-i',joined,'-i',base,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',out])
v=probe(out)
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05,v
assert ah(base)==ah(out)
assert pixels(base,0,248)==pixels(out,0,248)
assert pixels(base,19.4)==pixels(out,19.4)
ts=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(out)]))['frames']
assert len(ts)==971 and all(abs(float(x['best_effort_timestamp_time'])-i/20)<.001 for i,x in enumerate(ts))
s=s.replace('media/price-paradox-v43.mp4','media/price-paradox-v44.mp4').replace('content="ritual-continuity-v43"','content="hero-reveal-v44"',1);p.write_text(s)
(media/'hero-reveal-v44.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_picture_frames':[337,388],'encoded_frames':140,'unchanged_decoded_frames':831,'audio_md5':ah(out).decode(),'method':'Animated unbranded tactile paper cartons part around existing photographic concept bottle; unchanged sections stream copied and decoded hashes verified. Original dialogue and caption timeline retained.'},indent=2))
print('V44: 51 revised picture frames, 831 exact decoded frames retained; original synchronized audio and 20fps timeline.')
