from pathlib import Path
import sys,subprocess,tempfile,json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance,ImageFilter
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v36.mp4';out=media/'price-paradox-v37.mp4'
assert 'physical-label-v36' in s and s.count('media/price-paradox-v36.mp4')==3
# The price question runs 10.90–12.00s. Use its lead-in and pause, not the
# next response. A stylized projected hand shadow expresses hesitation.
W,H=960,440
source=ImageOps.exif_transpose(Image.open(media/'01f76a5892d6052b5eab.jpg')).convert('RGB')
source=ImageEnhance.Color(source).enhance(.87)
back=ImageOps.fit(source,(W,H),method=Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(26))
back=ImageEnhance.Brightness(back).enhance(.64)
fg=ImageOps.contain(source,(800,H),method=Image.Resampling.LANCZOS)
mask=np.tile(np.uint8(np.minimum(1,np.minimum(np.arange(fg.width),np.arange(fg.width)[::-1])/48)*255),(fg.height,1))
back.paste(fg,((W-fg.width)//2,0),Image.fromarray(mask,'L'))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',38)
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
# Construct an intentionally soft projected shadow: wrist, palm and
# separated fingers on a plane. No falsely represented live-action hand.
def hand_shadow(x,y):
 im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
 d.polygon([(-30,y+76),(x-99,y+18),(x-56,y-13),(x+2,y+12),(x-42,y+68),(-30,y+125)],fill=102)
 d.ellipse((x-91,y-30,x+12,y+58),fill=102)
 for i,(dx,dy,l) in enumerate([(0,-26,75),(7,-11,97),(10,6,84),(1,22,64)]):
  a=x+dx-23;b=y+dy
  d.rounded_rectangle((a,b-8,a+l,b+9),radius=8,fill=102)
 d.line([(x-43,y+27),(x+3,y+61),(x+30,y+48)],fill=102,width=21,joint='curve')
 return im.filter(ImageFilter.GaussianBlur(15))
def picture(n):
 t=(n-211)/36
 # Anticipation, reach, pause on the question, then withdraw.
 if t<.43:reach=ease(t/.43)
 elif t<.67:reach=1
 else:reach=1-ease((t-.67)/.33)
 im=back.copy().convert('RGBA')
 sh=Image.new('RGBA',(W,H),(20,17,12,0));sh.putalpha(hand_shadow(round(215+165*reach),235))
 im=Image.alpha_composite(im,sh);d=ImageDraw.Draw(im)
 # A hanging paper price tag is a prop, not a separate explanatory card.
 # Its price comes from the dialogue's satire, not the real retailer listing.
 theta=math.radians(7*math.sin(t*math.pi*2.3)*(1-.63*t))
 anchor=(526,121);length=117
 cx=anchor[0]+math.sin(theta)*length+100;cy=anchor[1]+math.cos(theta)*length+49
 d.line([anchor,(cx-47,cy-46)],fill=(185,165,128,255),width=2)
 label=Image.new('RGBA',(138,82),(232,218,190,255));ld=ImageDraw.Draw(label)
 ld.rounded_rectangle((1,1,136,80),radius=4,outline=(144,122,91),width=2)
 ld.ellipse((7,7,14,14),outline=(138,118,89),width=1)
 box=ld.textbbox((0,0),'$100',font=font,anchor='ls')
 ld.text((69-(box[0]+box[2])/2,55),'$100',font=font,anchor='ls',fill=(48,37,25))
 label=label.rotate(-math.degrees(theta),Image.Resampling.BICUBIC,expand=True)
 xy=(round(cx-label.width/2),round(cy-label.height/2))
 shadow=Image.new('RGBA',(W,H));sd=ImageDraw.Draw(shadow)
 sd.rounded_rectangle((xy[0]+5,xy[1]+7,xy[0]+label.width+5,xy[1]+label.height+7),radius=5,fill=(18,13,8,102))
 im=Image.alpha_composite(im,shadow.filter(ImageFilter.GaussianBlur(8)))
 im.alpha_composite(label,xy)
 return im.convert('RGB').resize((1920,880),Image.Resampling.LANCZOS)
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 for n in range(211,248):picture(n).save(root/f'{n-211:04d}.jpg',quality=95,subsampling=0)
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base),'-framerate','20','-i',str(root/'%04d.jpg'),'-filter_complex',"[1:v]setpts=PTS-STARTPTS+211/(20*TB)[p];[0:v][p]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,10.55)*lt(t,12.4)'[v]",'-map','[v]','-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
s=s.replace('media/price-paradox-v36.mp4','media/price-paradox-v37.mp4').replace('content="physical-label-v36"','content="buyer-hesitation-v37"',1);p.write_text(s)
(media/'buyer-hesitation-v37.json').write_text(json.dumps({'duration':48.55,'fps':20,'edited_frames':[211,248],'question_frames':[218,240],'audio_md5':ah(out).decode(),'method':'Animated projected hand shadow, swinging physical price tag and student concept bottle. $100 is a satirical dialogue price, not retail data.'},indent=2))
print('V37: 37-frame buyer hesitation visual, unchanged original speech and caption band; V36 physical-label finale retained.')
