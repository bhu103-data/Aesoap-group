from pathlib import Path
import sys,subprocess,tempfile,json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter,ImageEnhance
site=Path(sys.argv[1]).resolve();media=site/'media';p=site/'index.html';s=p.read_text()
base=media/'price-paradox-v38.mp4';out=media/'price-paradox-v39.mp4'
assert 'buyer-montage-v38' in s and s.count('media/price-paradox-v38.mp4')==3
old=json.loads((media/'director-animation-v30.json').read_text())['captions']
# Preserve the onset of every source dialogue cue and every word.
# Only extend fast captions into existing silent gaps, at most 350ms.
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',60)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
def width(t):
 b=font.getbbox(t);return b[2]-b[0]
def wrap(t):
 if len(t)<=40 and width(t)<=1560:return [t]
 w=t.split();pairs=[(' '.join(w[:i]),' '.join(w[i:])) for i in range(1,len(w))]
 good=[a for a in pairs if max(map(width,a))<=1560 and max(map(len,a))<=42]
 assert good,t
 return list(min(good,key=lambda a:abs(width(a[0])-width(a[1]))+550*(a[0].split()[-1].lower() in ('a','the','to','of','and','in','on','that','some','most'))))
cues=[]
for i,c in enumerate(old):
 a,b,t=c['start_frame'],c['end_exclusive'],c['text']
 end=b
 if i+1<len(old) and c['cps']>20:
  end=max(b,min(b+7,old[i+1]['start_frame']-1,a+len(t)))
 cues.append(dict(start_frame=a,end_exclusive=end,source_end_exclusive=b,text=t,lines=wrap(t),cps=round(len(t)*20/(end-a),1)))
assert all(a['end_exclusive']<=b['start_frame'] for a,b in zip(cues,cues[1:]))
def caption(file,lines):
 im=Image.new('RGB',(1920,200),'#191815');d=ImageDraw.Draw(im)
 def line(txt,f,baseline,fill):
  b=d.textbbox((0,0),txt,font=f,anchor='ls');x=(1920-(b[2]-b[0]))//2-b[0]
  assert abs((x+b[0])-(1920-x-b[2]))<=1 and x+b[0]>=100 and x+b[2]<=1820
  d.text((x,baseline),txt,font=f,anchor='ls',fill=fill)
 for txt,y in zip(lines,[128] if len(lines)==1 else [60,128]):line(txt,font,y,'#f7f5ed')
 line('Illustrative satire · Not actual brand history, pricing or customer data.',small,180,'#d7cdbd')
 im.save(file)
# Rework the two remaining flat illustration passages as tactile tabletop
# motion design, keeping all stock action, price-question and naming payoff.
W,H=960,440;Y,X=np.mgrid[0:H,0:W];rng=np.random.default_rng(39);noise=rng.normal(0,1.1,(H,W))
def surface(dark=False):
 l=np.clip(1-np.sqrt(((X-230)/850)**2+((Y-85)/480)**2),0,1)
 lo=np.array([32,32,24] if dark else [125,105,78]);hi=np.array([90,91,59] if dark else [229,211,180])
 px=lo+l[:,:,None]*(hi-lo)+noise[:,:,None]
 return Image.fromarray(np.uint8(np.clip(px,0,255)),'RGB')
BG=[surface(),surface(True)]
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
def shadow(im,bounds,r=14,opacity=108):
 sh=Image.new('RGBA',(W,H));d=ImageDraw.Draw(sh);d.rounded_rectangle(bounds,radius=12,fill=(15,10,4,opacity))
 return Image.alpha_composite(im.convert('RGBA'),sh.filter(ImageFilter.GaussianBlur(r)))
def tile(im,x,y,w,h,angle,kind):
 # Text-free packing material, an object not a floating UI card.
 card=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(card)
 d.rounded_rectangle((1,1,w-2,h-2),radius=5,fill=(224,207,175),outline=(153,130,94),width=1)
 if kind=='parcel':
  d.rectangle((3,3,w-4,h-4),fill=(170,128,82))
  d.rectangle((int(w*.43),1,int(w*.57),h-2),fill=(217,190,147))
  d.line((1,h//2,w-2,h//2),fill=(127,95,59),width=2)
  d.rounded_rectangle((int(w*.10),int(h*.16),int(w*.37),int(h*.38)),radius=2,fill=(232,221,193))
 else:
  d.rectangle((8,8,w-9,h-9),outline=(171,149,114),width=1)
  # A hand-inked seal, no claim of actual endorsement.
  d.ellipse((w//2-15,h//2-15,w//2+15,h//2+15),outline=(132,109,72),width=2)
  d.line((w//2-8,h//2,w//2+8,h//2),fill=(132,109,72),width=1)
 card=card.rotate(angle,Image.Resampling.BICUBIC,expand=True)
 x=round(x-card.width/2);y=round(y-card.height/2)
 im=shadow(im,(x+8,y+10,x+card.width+8,y+card.height+10),10,135)
 im.alpha_composite(card,(x,y));return im
def parcel(n,a,b):
 t=(n-a)/(b-a-1);im=BG[0].copy().convert('RGBA')
 # Three parcels slide into distinct delivery positions from one source.
 for i,(x,y,ang) in enumerate([(235,187,9),(481,245,-4),(726,172,-8)]):
  f=ease((t-i*.13)/.58)
  if f<=0:continue
  xx=480+(x-480)*f;yy=372+(y-372)*f
  im=tile(im,xx,yy,178,126,ang*f,'parcel')
 # An unprinted paper insert appears after the first package; no extra words.
 f=ease((t-.32)/.56)
 if f>0:im=tile(im,485+100*f,281-78*f,108,76,12*f,'note')
 return im.convert('RGB').resize((1920,880),Image.Resampling.LANCZOS)
def leaf(d,x,y,angle,L,col):
 ux,uy=math.cos(angle),math.sin(angle);vx,vy=-uy,ux
 pts=[]
 for i in range(25):
  t=i/24;w=math.sin(math.pi*t)**.83*L*.23;pts.append((x+L*t*ux+w*vx,y+L*t*uy+w*vy))
 for i in range(24,-1,-1):
  t=i/24;w=math.sin(math.pi*t)**.83*L*.23;pts.append((x+L*t*ux-w*vx,y+L*t*uy-w*vy))
 d.polygon(pts,fill=col);d.line((x,y,x+L*ux,y+L*uy),fill=(161,164,113,225),width=1)
def botanical(n,a,b):
 t=(n-a)/(b-a-1);im=BG[1].copy().convert('RGBA')
 plant=Image.new('RGBA',(W,H));d=ImageDraw.Draw(plant)
 # Larger overlapping sprigs; a practical-light shadow anchors the botanical motif.
 for j,(x,y,ang) in enumerate([(230,393,-1.22),(450,421,-1.57),(700,390,-1.87)]):
  f=ease((t-j*.09)/.56);L=330*f
  if L<1:continue
  ux,uy=math.cos(ang),math.sin(ang);pts=[(x+L*i/32*ux+10*math.sin(i/32*3),y+L*i/32*uy) for i in range(33)]
  d.line(pts,fill=(147,153,104,255),width=3)
  for k in range(2,10):
   g=ease((f-k*.052)/.3)
   if g<=0:continue
   xx,yy=pts[min(32,k*3)];leaf(d,xx,yy,ang+(-.93 if k%2 else .98),(70+8*(k%3))*g,(80+j*11,105+j*6,59+j*7,255))
 sh=Image.new('RGBA',(W,H),(10,13,7,0));sh.putalpha(plant.getchannel('A').point(lambda x:int(x*.48)));sh=sh.filter(ImageFilter.GaussianBlur(8))
 im.alpha_composite(sh,(13,9));im.alpha_composite(plant)
 # Amber essence drop in the foreground, with a moving specular highlight.
 f=ease((t-.32)/.42);d=ImageDraw.Draw(im)
 if f>0:
  x=748;y=250+45*f;r=14+8*f
  d.polygon([(x,y-r*1.8),(x-r*.84,y),(x+r*.84,y)],fill=(168,110,47))
  d.ellipse((x-r,y-r*.4,x+r,y+r*1.1),fill=(181,124,56),outline=(220,169,93),width=1)
  d.ellipse((x-r*.45,y-r*.20,x-r*.12,y+r*.45),fill=(241,207,147))
 return im.convert('RGB').resize((1920,880),Image.Resampling.LANCZOS)
shots=[('parcel',438,515),('botanical',557,668)]
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);cap=root/'cap';cap.mkdir();blank=cap/'blank.png';caption(blank,[])
 cards=[]
 for i,c in enumerate(cues):
  q=cap/f'cue-{i}.png';caption(q,c['lines']);cards.append(q)
 for n in range(971):
  k=next((i for i,c in enumerate(cues) if c['start_frame']<=n<c['end_exclusive']),None)
  (cap/f'{n:04d}.png').symlink_to(blank if k is None else cards[k])
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-i',str(base),'-framerate','20','-i',str(cap/'%04d.png')]
 g=[];last='[0:v]'
 for i,(kind,a,b) in enumerate(shots,2):
  folder=root/str(i);folder.mkdir()
  for n in range(a,b):
   (parcel if kind=='parcel' else botanical)(n,a,b).save(folder/f'{n-a:04d}.jpg',quality=94,subsampling=0)
  cmd+=['-framerate','20','-i',str(folder/'%04d.jpg')]
  g.append(f'[{i}:v]setpts=PTS-STARTPTS+{a}/(20*TB)[p{i}]')
  dst=f'[v{i}]';g.append(f"{last}[p{i}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,{a/20})*lt(t,{b/20})'{dst}");last=dst
 # Grade only the picture, not the captions. Keep the same uniform picture
 # window and use a subtle warm, restrained master correction.
 g += [f'{last}split=2[upper][whole]',
 '[upper]crop=1920:880:0:0,eq=brightness=-0.009:contrast=1.018:saturation=0.93,colorbalance=rs=.007:bs=-.01:rm=.006:bm=-.009:rh=.003:bh=-.006,vignette=angle=PI/12[grade]',
 '[whole][grade]overlay=0:0[g]',
 "[g][1:v]overlay=0:880:enable='gte(t,2.5)*lt(t,46.05)'[v]"]
 cmd+=['-filter_complex',';'.join(g),'-map','[v]','-map','0:a:0','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-r','20','-c:a','copy','-movflags','+faststart','-t','48.55',str(out)]
 subprocess.run(cmd,check=True)
def ah(f):return subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a:0','-c:a','copy','-f','md5','-']).strip()
assert ah(base)==ah(out)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',str(out)]))['streams'][0]
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,971) and abs(float(v['duration'])-48.55)<.05
def tc(n):
 ms=n*50;h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);sec,ms=divmod(ms,1000)
 return f'{h:02}:{m:02}:{sec:02}.{ms:03}'
(media/'price-paradox-v39.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f"{tc(c['start_frame'])} --> {tc(c['end_exclusive'])}\n"+'\n'.join(c['lines']) for c in cues)+'\n')
poster=media/'price-paradox-v39.jpg'
subprocess.run(['ffmpeg','-v','error','-y','-ss','46.5','-i',str(out),'-frames:v','1','-vf','scale=1280:720',str(poster)],check=True)
s=s.replace('media/price-paradox-v38.mp4','media/price-paradox-v39.mp4').replace('content="buyer-montage-v38"','content="cinematic-finish-v39"',1).replace('media/price-paradox-v36.jpg','media/price-paradox-v39.jpg');p.write_text(s)
(media/'cinematic-finish-v39.json').write_text(json.dumps({'duration':48.55,'fps':20,'shots':shots,'captions':cues,'audio_md5':ah(out).decode(),'extended_cues':sum(c['end_exclusive']!=c['source_end_exclusive'] for c in cues),'fast_cues_before':sum(c['cps']>20 for c in old),'fast_cues_after':sum(c['cps']>20 for c in cues),'note':'Source cue onsets and words retained; selected fast cues held into available gaps only. Original audio unchanged; procedural tactile animations and picture-only master grade. No new speech transcription.'},indent=2))
print('V39: whole-film master grade, 188 revised motion frames, 60px balanced captions; source audio and 971-frame duration unchanged.')
