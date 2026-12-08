from pathlib import Path
import sys,subprocess,tempfile,ast,json,math
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance
site=Path(sys.argv[1]).resolve();p=site/'index.html';s=p.read_text();media=site/'media'
base=media/'price-paradox-v20.mp4';previous=media/'price-paradox-v28.mp4';out=media/'price-paradox-v30.mp4'
assert 'director-cut-v28' in s and s.count('media/price-paradox-v28.mp4')==3
tree=ast.parse(Path(__file__).with_name('cinema_caption_v17.py').read_text())
cues=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cues' for t in n.targets))
assert len(cues)==28
# Original source cue times + 2.5 seconds of opening, exact at 20fps.
cues=[(round((a+2.5)*20),round((b+2.5)*20),t) for a,b,t in cues]
assert all(a<b and b<=921 for a,b,t in cues)
assert all(x[1]<=y[0] for x,y in zip(cues,cues[1:]))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',53)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26)
def width(t):
 b=font.getbbox(t);return b[2]-b[0]
def wrap(t):
 if len(t)<=42 and width(t)<=1420:return [t]
 w=t.split();pairs=[(' '.join(w[:i]),' '.join(w[i:])) for i in range(1,len(w))]
 good=[q for q in pairs if max(map(len,q))<=42 and max(map(width,q))<=1420]
 assert good,t
 # Favor syntactic phrases over visually even but awkward fragments.
 return list(min(good,key=lambda q:abs(width(q[0])-width(q[1]))+ (400 if q[0].split()[-1].lower() in ('a','the','to','of','and','in','on','that','some','most') else 0)))
def caption(file,t=''):
 im=Image.new('RGB',(1920,200),'#171713');d=ImageDraw.Draw(im)
 def line(txt,f,baseline,fill):
  b=d.textbbox((0,0),txt,font=f,anchor='ls');x=(1920-(b[2]-b[0]))//2-b[0]
  assert abs((x+b[0])-(1920-x-b[2]))<=1 and x+b[0]>=100 and x+b[2]<=1820
  d.text((x,baseline),txt,font=f,anchor='ls',fill=fill)
 if t:
  ll=wrap(t)
  for txt,y in zip(ll,[118] if len(ll)==1 else [58,118]):line(txt,font,y,'#f5f4ee')
 line('Illustrative satire · Not actual brand history, pricing or customer data.',small,178,'#d4cdc1')
 im.save(file)
# Three illustrated sequences follow the actual dialogue, not a slideshow.
# 5.45–10.55: bar / liquid / bottle / price. 14.85–16.85: matcha / wellness.
# 25.75–27.45: post sharing. The reactions, brand joke and bookends remain intact.
blocks=[(109,211),(297,337),(515,549)]
INK='#352b20';GOLD='#b79260';PAPER='#e9dfcb';AMBER='#9b5b2d';LIGHT='#f7eddb';DARK='#302a21'
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
def photo(file):
 im=ImageOps.exif_transpose(Image.open(media/file)).convert('RGB')
 return ImageEnhance.Color(ImageOps.fit(im,(434,368),method=Image.Resampling.LANCZOS)).enhance(.92)
photos={n:photo(f) for n,f in [('soap','v26-soap.jpg'),('liquid','v26-liquid.jpg'),('matcha','v26-matcha.jpg'),('wellness','472dc2e849c10ee4dfa3.jpg'),('social','v26-social.jpg')]}
def drop(d,x,y,r,color=AMBER):
 d.polygon([(x,y-r*1.8),(x-r*.84,y-r*.05),(x+r*.84,y-r*.05)],fill=color)
 d.ellipse((x-r,y-r*.5,x+r,y+r*1.5),fill=color)
def bottle(d,x,y,fill=1):
 d.rounded_rectangle((x-48,y-110,x+48,y+106),radius=18,fill='#6e421f',outline=INK,width=2)
 d.rounded_rectangle((x-40,y+96-194*fill,x+40,y+96),radius=9,fill='#a96b36')
 d.rounded_rectangle((x-37,y-26,x+37,y+54),radius=2,fill=PAPER)
 d.line((x-23,y-9,x+23,y-9),fill='#8f8068',width=2)
 d.line((x-21,y+1,x+15,y+1),fill='#8f8068',width=1)
 d.rectangle((x-20,y-126,x+20,y-108),fill=INK)
 d.rounded_rectangle((x-23,y-148,x+23,y-126),radius=4,fill=INK)
 d.rounded_rectangle((x-5,y-153,x+49,y-141),radius=4,fill=INK)
def coin(d,x,y):
 d.rounded_rectangle((x-33,y-9,x+33,y+9),radius=8,fill='#b48b4d',outline='#795a32',width=1)
 d.ellipse((x-33,y-15,x+33,y+2),fill='#d6b77d',outline='#967442',width=1)
def draw_frame(n):
 # Deliberately stylized animation, not a simulation of actual soap production.
 im=Image.new('RGB',(960,440),PAPER);d=ImageDraw.Draw(im)
 for y in range(440):
  q=y/439;d.line((0,y,960,y),fill=(round(235-18*q),round(225-21*q),round(207-22*q)))
 d.rectangle((20,20,940,420),outline='#b9aa91',width=1)
 d.line((480,36,480,404),fill='#b9aa91',width=1)
 if n<211:
  phase='soap' if n<138 else 'liquid'
  im.paste(photos[phase],(30,36));d=ImageDraw.Draw(im)
  d.line((515,343,907,343),fill='#aa9475',width=1)
  if n<138:
   t=(n-109)/28;y=190+65*ease(t)
   d.ellipse((591,331,825,350),fill='#c6b69a')
   d.rounded_rectangle((583,y-58,825,y+36),radius=18,fill='#c6ac78',outline='#8d7650',width=2)
   d.rounded_rectangle((583,y-72,825,y+18),radius=18,fill='#f0dbab',outline='#ac956a',width=2)
   d.arc((613,y-58,795,y+4),0,180,fill='#d1b77e',width=2)
  elif n<158:
   t=(n-138)/19
   d.arc((618,280,790,346),0,180,fill=GOLD,width=2)
   for k in range(3):
    z=(t+k*.27)%1;drop(d,664+40*k,115+185*z,10+3*k)
   d.ellipse((630,310,778,342),fill='#b37943',outline='#98643c',width=2)
  elif n<188:
   t=ease((n-158)/29);bottle(d,713,228,.15+.85*t)
   if t<.9:drop(d,713,52+36*t,9)
  else:
   t=(n-188)/22;bottle(d,643,228,1)
   for k in range(5):
    f=ease((t-k*.12)/.4)
    if f>0:coin(d,809,330-k*17-38*(1-f))
 elif n<337:
  # Both photos occur only during the actual matcha/HYROX cue.
  if n<317:
   t=(n-297)/19;im.paste(photos['matcha'],(30,36));d=ImageDraw.Draw(im)
   d.ellipse((583,309,843,340),fill='#c7b698')
   d.rounded_rectangle((618,182,805,307),radius=23,fill='#d1c4a6',outline=INK,width=2)
   d.ellipse((618,154,805,209),fill='#858a53',outline=INK,width=2)
   d.arc((635,165,788,200),0,310,fill='#d8d6a6',width=3)
   for k in range(3):
    yy=130-35*ease((t+k*.16)%1);x=650+k*54
    d.arc((x,yy-55,x+33,yy+5),75,270,fill='#998c72',width=2)
  else:
   t=(n-317)/19;im.paste(photos['wellness'],(30,36));d=ImageDraw.Draw(im)
   # A neutral motion motif for activity, without suggesting real buyer data.
   d.ellipse((596,96,844,344),outline='#b6a384',width=2)
   d.arc((596,96,844,344),-90,-90+int(355*ease(t)),fill=AMBER,width=6)
   pts=[(610,231),(650,231),(675,190),(700,266),(727,176),(753,230),(831,230)]
   d.line(pts[:max(2,min(len(pts),int(2+6*ease(t))))],fill=INK,width=4,joint='curve')
 else:
  t=(n-515)/33;im.paste(photos['social'],(30,36));d=ImageDraw.Draw(im)
  d.rounded_rectangle((635,65,795,362),radius=20,fill=DARK)
  d.rounded_rectangle((644,80,786,347),radius=12,fill=LIGHT)
  d.rounded_rectangle((658,99,772,204),radius=5,fill='#ae8b5f')
  d.ellipse((693,127,737,171),fill='#dfc8a1')
  for k in range(3):d.line((660,225+k*12,758-k*12,225+k*12),fill='#a4947c',width=2)
  for k,(x,y) in enumerate([(550,120),(850,164),(555,296)]):
   f=ease((t-k*.16)/.53)
   if f<=0:continue
   xx=715+(x-715)*f;yy=210+(y-210)*f
   d.line((715,210,xx,yy),fill=GOLD,width=2)
   d.rounded_rectangle((xx-35,yy-22,xx+35,yy+22),radius=6,fill=LIGHT,outline=GOLD,width=2)
   d.ellipse((xx-24,yy-12,xx-8,yy+4),fill='#a27b49')
   d.line((xx-1,yy-8,xx+22,yy-8),fill=INK,width=2)
   d.line((xx-1,yy+2,xx+16,yy+2),fill=INK,width=2)
 return im.resize((1920,880),Image.Resampling.LANCZOS)
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);cap=t/'caps';cap.mkdir()
 blank=cap/'blank.png';caption(blank)
 cards=[]
 for i,(a,b,txt) in enumerate(cues):
  q=cap/f'cue-{i}.png';caption(q,txt);cards.append(q)
 for n in range(971):
  k=next((i for i,(a,b,txt) in enumerate(cues) if a<=n<b),None)
  (cap/f'{n:04d}.png').symlink_to(blank if k is None else cards[k])
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base),'-framerate','20','-i',str(cap/'%04d.png')]
 g=["[0:v][1:v]overlay=0:880:enable='gte(t,2.5)*lt(t,46.05)'[c]"];last='[c]'
 for i,(a,b) in enumerate(blocks,2):
  folder=t/f'block{i}';folder.mkdir()
  for n in range(a,b):draw_frame(n).save(folder/f'{n-a:04d}.jpg',quality=94,subsampling=0)
  cmd+=['-framerate','20','-i',str(folder/'%04d.jpg')]
  g.append(f'[{i}:v]setpts=PTS-STARTPTS+{a}/(20*TB)[p{i}]')
  dst=f'[v{i}]';g.append(f"{last}[p{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,{a/20})*lt(t,{b/20})'{dst}");last=dst
 cmd+=['-filter_complex',';'.join(g),'-map',last,'-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(previous)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
def tc(n):
 ms=n*50; h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);sec,ms=divmod(ms,1000)
 return f'{h:02}:{m:02}:{sec:02}.{ms:03}'
(media/'price-paradox-v30.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f'{tc(a)} --> {tc(b)}\n'+ '\n'.join(wrap(txt)) for a,b,txt in cues)+'\n')
(media/'director-animation-v30.json').write_text(json.dumps({'duration':48.55,'fps':20,'blocks':blocks,'captions':[{'start_frame':a,'end_exclusive':b,'text':txt,'lines':wrap(txt),'cps':round(len(txt)*20/(b-a),1)} for a,b,txt in cues],'audio_md5':ah(out).decode(),'source':'existing cue transcription; original audio retained; not a new speech alignment','method':'illustrative procedural animation; no new AI video generation'},indent=2))
s=s.replace('media/price-paradox-v28.mp4','media/price-paradox-v30.mp4').replace('content="director-cut-v28"','content="director-animation-v30"',1)
p.write_text(s)
print('V30: 176 animated frames in 3 sequences; 28 cues fixed baseline and balanced line breaks; identical audio, 971 frames, 48.55 seconds.')
